# Servidor de datos FraSoHome (MCP)

Servidor **MCP** que da a los agentes de Copilot Studio los datos estructurados del caso FraSoHome. Lo despliega el profesor **una vez** en Azure. Cada alumno solo añade al agente una herramienta **Model Context Protocol** con la URL y su clave ([LAB 4](<../docs/99 Laboratorios/LAB4_Conectar_Servidor_Datos_MCP.md>)).

Lo usan los LAB 4, 5 y 5b.

## Por qué así

- **El alumno no necesita conocer Power Platform.** Conectar la herramienta lleva unos minutos: no hay que importar CSV, revisar nombres internos de columnas ni escribir Power Fx.
- **El cálculo lo hace el sistema, no el modelo.** Cada herramienta devuelve la cifra, la fórmula de FS-KB-03, la fuente y la consulta SQL. Es lo que enseña la sesión 3.1 (datos vivos → herramienta) y la 4.4 (trazabilidad).
- **MCP es estándar.** El mismo servidor sirve para n8n, Claude, Foundry o VS Code.

## Herramientas

| Herramienta | Para qué | Laboratorio |
|---|---|---|
| `ventas_netas` | Ventas netas y pedidos por periodo, canal y tienda; desglose opcional por tienda, canal o día | LAB 5 |
| `tasa_devolucion_importe` | Devoluciones aprobadas / ventas netas | LAB 5 |
| `buscar_devoluciones` | Listado filtrado (motivo, canal, tienda), sin CustomerID | LAB 5 |
| `estado_devolucion` | Estado de una devolución por su ReturnID | LAB 5b |
| `stock_disponible` | Stock de un SKU por tienda | LAB 5 (opcional) |
| `alertas_quiebra_stock` | SKUs en quiebra de stock por prioridad | LAB 5 |
| `historial_cliente` | Memoria de atención de **un** cliente, con lo vigente y lo pendiente | LAB 5b |
| `registrar_interaccion` | Añade un episodio a la memoria; nunca edita; rechaza emails, teléfonos y datos de pago | LAB 5b |

Reglas que aplica el servidor, no el agente:

- **Datos de solo lectura**, cargados de `materiales/Datos_Estructurados/` al arrancar. La fecha del caso es el 2026-02-20.
- **Memoria por alumno**: todos parten de los 17 episodios de `FS_InteraccionesCliente.csv`. Lo que registra cada uno solo lo ve él (su clave es su espacio). Los episodios nuevos se numeran desde I0018.
- **Sin listados de clientes**: la memoria se consulta cliente a cliente (FS-KB-08).

## Arquitectura

```text
Copilot Studio (agente del alumno)
   │  MCP · Streamable HTTP · cabecera X-API-Key
   ▼
Azure Container Apps ── frasohome-datos (Python, 1 réplica)
   │   └─ CSV del caso en SQLite en memoria (solo lectura)
   ▼
Azure Table Storage ── tabla "interacciones" (memoria; una partición por alumno)
```

## Probar en local

```bash
cd rag-copilot-studio/servidor-datos
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python -m pytest -q                                     # 17 pruebas de extremo a extremo
FS_SIN_CLAVE=1 python -m frasohome_mcp                  # http://localhost:8000/mcp sin clave
```

Para explorarlo a mano: `npx @modelcontextprotocol/inspector`, transporte *Streamable HTTP*, URL `http://localhost:8000/mcp`.

## Desplegar en Azure

Desde **Azure Cloud Shell** (bash), con la suscripción de los créditos seleccionada (`az account set -s <id>`):

```bash
git clone https://github.com/antoniosql/materiales-cursos.git
cd materiales-cursos/rag-copilot-studio/servidor-datos
python generar_claves.py 35        # crea ~/frasohome-claves.csv: profesor + alumno01..alumno35
./desplegar.sh                     # unos 10 minutos la primera vez
python -m pip install --user -r requirements.txt
python probar.py https://<fqdn> <clave del profesor>
```

`desplegar.sh` crea, en el grupo `rg-frasohome-mcp`: un Azure Container Registry, una cuenta de almacenamiento, un entorno de Container Apps y la aplicación `frasohome-datos`. Las claves y la cadena de conexión van como **secretos** de la aplicación. Se puede volver a ejecutar para publicar cambios: reutiliza los recursos.

- **Si `az acr build` falla** con *TasksOperationsNotAllowed* (algunas suscripciones de créditos no permiten ACR Tasks), repite con `CONSTRUIR=local ./desplegar.sh` desde un equipo con Docker.
- **Más alumnos**: borra `~/frasohome-claves.csv`, genera otro y vuelve a desplegar. Las claves anteriores dejan de valer.

### Repartir las claves

`~/frasohome-claves.csv` es el reparto: a cada alumno, **solo su fila** (mensaje privado del Campus). Guarda el fichero fuera del repositorio; `.gitignore` lo excluye por si acaso.

## Operación durante el curso

| Qué | Cómo |
|---|---|
| ¿Está vivo? | Abre `https://<fqdn>/`: muestra el estado y cuántos alumnos tiene configurados |
| Ver errores | `az containerapp logs show -n frasohome-datos -g rg-frasohome-mcp --follow` |
| Reiniciar la memoria de todos | `az storage table delete -n interacciones --account-name <cuenta>` y `az containerapp revision restart …` (la tabla se recrea al arrancar) |
| Ahorrar fuera de la semana del módulo | `MIN_REPLICAS=0 ./desplegar.sh` (la primera llamada tras un rato parado tarda unos segundos) |
| Apagar al terminar | `az group delete -n rg-frasohome-mcp` |

**Coste orientativo**: con una réplica siempre encendida (0,5 vCPU, 1 GiB) más el registro Basic, del orden de unas decenas de euros al mes; con `MIN_REPLICAS=0` queda casi en el coste del registro. Compruébalo en la calculadora de Azure para tu región. Para la semana del módulo, deja `MIN_REPLICAS=1`: evita que la primera pregunta de un alumno coincida con el arranque en frío.

## Seguridad

- Los datos son **ficticios**. Aun así, el servidor exige clave en `/mcp` y devuelve 401 sin ella.
- La memoria rechaza emails, teléfonos, DNI/NIE y números de tarjeta o cuenta antes de guardar.
- No hay herramientas de borrar ni de modificar: es el diseño "solo añadir" del LAB 5b y de FS-KB-08.
- El protocolo MCP en Copilot Studio crea un **conector personalizado** en el entorno del alumno. En un entorno de prueba propio no hay problema; en el tenant de una empresa, una política DLP puede bloquearlo.

## Ficheros

| Fichero | Qué es |
|---|---|
| `frasohome_mcp/datos.py` | Carga de los CSV y consultas |
| `frasohome_mcp/memoria.py` | Memoria episódica (Table Storage o SQLite local) |
| `frasohome_mcp/servidor.py` | Herramientas MCP, clave por alumno y aplicación HTTP |
| `tests/test_servidor.py` | Pruebas: cifras esperadas de los LAB 5 y 5b, aislamiento entre alumnos, rechazo de datos personales |
| `Dockerfile` | Imagen (contexto: carpeta `rag-copilot-studio`) |
| `desplegar.sh` | Despliegue en Azure Container Apps |
| `generar_claves.py` | Claves de los alumnos |
| `probar.py` | Comprobación del servidor desplegado |
