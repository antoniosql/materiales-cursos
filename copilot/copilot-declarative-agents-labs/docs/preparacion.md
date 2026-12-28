# Preparación del entorno

## Herramientas y versiones

1. Instale Git, VS Code y Microsoft 365 Agents Toolkit (la ruta y algunas carpetas originales todavía usan el nombre Teams Toolkit).
2. Use Node.js 24 para los scripts de la raíz, que utilizan `node:module.stripTypeScriptTypes` y no tienen dependencias npm. La API es experimental en esta versión y puede mostrar un aviso.
3. Para los proyectos de Azure Functions use una versión de Node compatible tanto con el runtime de Functions como con el Toolkit instalado. La ruta menciona Node 18 y algunas unidades Node 20; los ejemplos conservan sus `package-lock.json`. No se ha certificado su despliegue con Node 24. Seleccione el runtime vigente que admita su entorno y compruébelo antes del curso.
4. En una copia de trabajo de las APIs o el conector PnP: ejecute `npm ci` y `npm run build`. Necesita acceso a npm. Instale Azure Functions Core Tools v4 y, para el conector temporizado, Azurite. El conector del módulo 8 no necesita paquetes ni Functions.
5. Se recomienda la extensión Adaptive Card Previewer y REST Client. Abra `copilot-labs.code-workspace` para explorar y una carpeta de proyecto individual para depurar.

## Microsoft 365

Antes de impartir el curso, compruebe en el tenant de formación: acceso a Microsoft 365 Copilot/Chat, modalidad y capacidad habilitadas para agentes con las fuentes utilizadas, posibilidad de cargar aplicaciones personalizadas, acceso a OneDrive/SharePoint, autorización para la API de acciones y permisos administrativos para crear el conector. No asuma que disponer de una cuenta personal de Copilot es suficiente. Las licencias y las políticas deben verificarse en el tenant del curso.

En Toolkit, inicie sesión en la cuenta de trabajo correcta. Abra una copia de proyecto, revise el entorno seleccionado y use **Provision** para los agentes declarativos. En los proyectos de API, use la configuración de depuración de Copilot/F5 que proporciona el proyecto para iniciar Functions y el túnel de desarrollo. Los YAML conservan el esquema de las muestras; si el Toolkit propone migrarlos, hágalo en la copia de trabajo y revise los cambios.

Los manifiestos contienen variables como `TEAMS_APP_ID`, `OPENAPI_SERVER_URL`, `DOCUMENTS_URL` y `CONNECTION_ID`. Las dos últimas debe proporcionarlas el docente; las variables de aplicación y túnel las genera el Toolkit. No cambie un manifiesto de origen por IDs personales: configure la copia `.work`.

## Documentos de Contoso

Los 8 DOCX están en `upstream/first-agent/assets/`. Cargue esos DOCX en una carpeta `Products` de SharePoint o OneDrive accesible por los alumnos. Use la URL de la carpeta, no una ruta de disco ni un enlace de descarga temporal. Pegue la URL en `--documents-url` o sustituya `${{DOCUMENTS_URL}}` en el manifiesto de la copia. Espere a la indexación y valide primero la búsqueda de un documento con la misma identidad que utilizará el agente.

## Conexiones y credenciales

Módulo 7: el conector PnP combina `CONNECTOR_ID=policies` con `TEAMSFX_ENV=local`; el ID efectivo es `policieslocal`. El agente debe usar exactamente ese ID. Revise las variables en `env/.env.local` y las operaciones en `m365agents.local.yml` antes de F5.

Módulo 8: cree una aplicación Entra de laboratorio. Agregue permisos de aplicación Microsoft Graph `ExternalConnection.ReadWrite.OwnedBy` y `ExternalItem.ReadWrite.OwnedBy`, y conceda consentimiento administrativo. Cree una credencial temporal y configure `.env` a partir de `.env.example` en la copia de trabajo. La aplicación que crea la conexión debe ser la que la gestione. No use una conexión ajena con los permisos OwnedBy.

No guarde secretos en `env/.env.local` versionado. Los archivos `.env`, `.env.*.user`, `.localConfigs` y `local.settings.json` están ignorados. Los ejemplos no contienen credenciales ni IDs de un tenant real.

## Cierre

Detenga Functions, Azurite y los túneles. Desinstale los agentes de prueba que ya no necesite. Elimine desde las herramientas administrativas las conexiones y registros de aplicación creados para la sesión y revoque sus credenciales. La eliminación de la conexión del módulo 7 no se ejecuta automáticamente al iniciar el proyecto. El conector del módulo 8 no implementa ninguna operación DELETE.
