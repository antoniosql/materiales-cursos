# Conector de políticas con Azure Functions


## Preparación

`connector/` es una adaptación del ejemplo PnP `nodejs-typescript-policies`, con su código, infraestructura, contenido y configuración del Toolkit. Se usa como implementación equivalente del escenario del curso; no se ha verificado que sea idéntico al archivo que descargue el enlace corto del módulo.

1. Prepare `node scripts/prepare.mjs --lab 07-connector` y abra `.work/07-connector`.
2. Revise `env/.env.local`, `aad.manifest.json` y `m365agents.local.yml`. El escenario `it` selecciona los documentos IT. `CONNECTOR_ID=policies` + entorno `local` produce `policieslocal`.
3. Instale dependencias con `npm ci` y compile con `npm run build`. Revise las tareas de VS Code para iniciar Azurite y Functions.
4. Aprovisione el registro de aplicación con Toolkit y complete el consentimiento administrativo para los permisos Graph del manifiesto. No almacene el secreto en un archivo versionado.
5. Inicie la depuración. El timer `deployConnection` se ejecuta al arrancar en modo Development: crea la conexión, registra el esquema y carga los documentos.
6. Compruebe en el centro de administración que la conexión existe y que los elementos se indexan. Pruebe la búsqueda de una frase de un documento.
7. Prepare el agente: `node scripts/prepare.mjs --lab 07 --connection-id policieslocal`. Abra esa nueva carpeta y aprovisione el agente.
8. Pregunte por una política concreta, abra la cita y compruebe que lleva al Markdown público correcto.

## Archivos para explicar en clase

`src/functions/connections.ts` coordina la carga; `src/references/schema.json` define los campos y etiquetas semánticas; `src/services/itemsService.ts` lee documentos; `src/custom/getExternalItemFromItem.ts` construye contenido y ACL; `src/schema.ts` registra el esquema; `src/ingest.ts` envía los elementos; el agente usa `GraphConnectors` con un `connection_id` coincidente.

## Cambios de la adaptación

La solución usa PATCH para registrar el esquema y espera hasta 20 minutos a que la conexión quede `ready`. El esquema emplea tipos y booleanos JSON correctos. Las citas se forman con el nombre real del archivo; se sustituyó la URL localhost del ejemplo. Un error de carga ya no queda silenciado. Se desactivó la inscripción del timer que eliminaba la conexión; la función original de eliminación permanece sin programar para poder estudiar el código.

Que la conexión esté `ready` no significa que todos los documentos sean ya consultables. Verifique recuento, búsqueda con el usuario del curso y citas. Las ACL son `everyone` para los documentos de ejemplo. No utilice este valor para contenido empresarial restringido.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
