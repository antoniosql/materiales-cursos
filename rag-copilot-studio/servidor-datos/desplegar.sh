#!/usr/bin/env bash
# Despliega el servidor de datos de FraSoHome en Azure Container Apps.
# Pensado para Azure Cloud Shell (bash), que ya trae az, git y python:
#
#   git clone https://github.com/antoniosql/materiales-cursos.git
#   cd materiales-cursos/rag-copilot-studio/servidor-datos
#   python generar_claves.py 35          # una vez: crea ~/frasohome-claves.csv
#   ./desplegar.sh                       # crea o actualiza el servidor
#
# Variables opcionales: RG (grupo de recursos), LOC (región), SUFIJO (para nombres únicos),
# CLAVES (ruta del CSV de claves), MIN_REPLICAS (1 = siempre encendido, 0 = se apaga sin uso), CONSTRUIR=local (construye con Docker en tu equipo en vez de ACR Tasks).
set -euo pipefail

RG="${RG:-rg-frasohome-mcp}"
LOC="${LOC:-westeurope}"
CLAVES="${CLAVES:-$HOME/frasohome-claves.csv}"
MIN_REPLICAS="${MIN_REPLICAS:-1}"
APP="frasohome-datos"
ENTORNO="cae-frasohome"
IMAGEN="frasohome-mcp:$(date +%Y%m%d%H%M)"
AQUI="$(cd "$(dirname "$0")" && pwd)"
CONTEXTO="$(dirname "$AQUI")"   # carpeta rag-copilot-studio

[[ -f "$CLAVES" ]] || { echo "No encuentro $CLAVES. Ejecuta antes: python generar_claves.py <nº de alumnos>"; exit 1; }

az extension add --name containerapp --upgrade --only-show-errors >/dev/null
az provider register --namespace Microsoft.App --wait >/dev/null
az provider register --namespace Microsoft.OperationalInsights --wait >/dev/null

az group create -n "$RG" -l "$LOC" -o none

# Nombres únicos y estables: se guardan como etiquetas del grupo de recursos
SUFIJO="${SUFIJO:-$(az group show -n "$RG" --query "tags.sufijo" -o tsv 2>/dev/null || true)}"
if [[ -z "$SUFIJO" || "$SUFIJO" == "None" ]]; then
  SUFIJO="$(tr -dc 'a-z0-9' </dev/urandom | head -c 6)"
  az group update -n "$RG" --set tags.sufijo="$SUFIJO" -o none
fi
ACR="acrfrasohome$SUFIJO"
ST="stfrasohome$SUFIJO"

echo "== Registro de contenedores ($ACR)"
az acr show -n "$ACR" -g "$RG" -o none 2>/dev/null || az acr create -n "$ACR" -g "$RG" --sku Basic --admin-enabled true -o none
SERVIDOR_ACR="$(az acr show -n "$ACR" --query loginServer -o tsv)"

echo "== Imagen $IMAGEN"
if [[ "${CONSTRUIR:-acr}" == "local" ]]; then
  az acr login -n "$ACR"
  docker build -f "$AQUI/Dockerfile" -t "$SERVIDOR_ACR/$IMAGEN" "$CONTEXTO"
  docker push "$SERVIDOR_ACR/$IMAGEN"
else
  az acr build -r "$ACR" -t "$IMAGEN" -f "$AQUI/Dockerfile" "$CONTEXTO" -o none \
    || { echo "ACR Tasks no está disponible en esta suscripción. Repite con CONSTRUIR=local (necesita Docker)."; exit 1; }
fi

echo "== Almacenamiento de la memoria ($ST)"
az storage account show -n "$ST" -g "$RG" -o none 2>/dev/null || \
  az storage account create -n "$ST" -g "$RG" -l "$LOC" --sku Standard_LRS --kind StorageV2 --min-tls-version TLS1_2 -o none
CONEXION="$(az storage account show-connection-string -n "$ST" -g "$RG" -o tsv)"
FS_CLAVES="$(python3 "$AQUI/generar_claves.py" --env "$CLAVES")"
USUARIO_ACR="$(az acr credential show -n "$ACR" --query username -o tsv)"
CLAVE_ACR="$(az acr credential show -n "$ACR" --query 'passwords[0].value' -o tsv)"

echo "== Container Apps"
az containerapp env show -n "$ENTORNO" -g "$RG" -o none 2>/dev/null || \
  az containerapp env create -n "$ENTORNO" -g "$RG" -l "$LOC" -o none

if az containerapp show -n "$APP" -g "$RG" -o none 2>/dev/null; then
  az containerapp secret set -n "$APP" -g "$RG" --secrets tabla="$CONEXION" claves="$FS_CLAVES" -o none
  az containerapp update -n "$APP" -g "$RG" --image "$SERVIDOR_ACR/$IMAGEN" --min-replicas "$MIN_REPLICAS" --max-replicas 1 -o none
else
  az containerapp create -n "$APP" -g "$RG" --environment "$ENTORNO" \
    --image "$SERVIDOR_ACR/$IMAGEN" \
    --registry-server "$SERVIDOR_ACR" --registry-username "$USUARIO_ACR" --registry-password "$CLAVE_ACR" \
    --target-port 8000 --ingress external \
    --min-replicas "$MIN_REPLICAS" --max-replicas 1 --cpu 0.5 --memory 1.0Gi \
    --secrets tabla="$CONEXION" claves="$FS_CLAVES" \
    --env-vars FS_TABLA_CONEXION=secretref:tabla FS_CLAVES=secretref:claves \
    -o none
fi

FQDN="$(az containerapp show -n "$APP" -g "$RG" --query properties.configuration.ingress.fqdn -o tsv)"
echo
echo "Servidor listo."
echo "  URL para Copilot Studio:  https://$FQDN/mcp"
echo "  Comprobación:             https://$FQDN/"
echo "  Prueba completa:          python probar.py https://$FQDN <clave del profesor>"
echo "  Al acabar el curso:       az group delete -n $RG"
