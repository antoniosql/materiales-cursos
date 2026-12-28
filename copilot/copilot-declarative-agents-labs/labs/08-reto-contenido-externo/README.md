# Reto: conversar con contenido externo


## Tres ejercicios

1. Crear un conector e ingerir los documentos externos.
2. Crear el agente declarativo.
3. Fundamentar sus respuestas en la conexión, verificar búsqueda y citas.

El contenido del reto son los 22 Markdown públicos del ejemplo de políticas: IT, servicios financieros y salud. Están incluidos en `solution/connector/content`. El alumno puede construir su conector a partir del módulo 7. La solución docente de este reto utiliza un programa Node sin dependencias, de ejecución única, para que la lógica Graph pueda estudiarse y probarse de forma aislada.

## Ejecutar la solución

Desde la raíz:

```powershell
node scripts/prepare.mjs --lab 08-connector
Set-Location .work/08-connector
node ingest.mjs
Copy-Item .env.example .env
# Edite .env: TENANT_ID, CLIENT_ID, CLIENT_SECRET y CONNECTION_ID.
# Tras crear la aplicación y conceder los permisos indicados en docs/preparacion.md:
node --env-file=.env ingest.mjs --apply
```

Sin `--apply`, el programa solo lee los documentos y muestra el plan: no solicita un token ni llama a Microsoft Graph. `--apply` crea o reutiliza la conexión, comprueba el esquema, registra mediante PATCH si falta, espera la operación asíncrona y envía un PUT por documento. Los IDs se derivan de la ruta relativa: repetir la carga actualiza el mismo elemento. No elimina elementos retirados de la carpeta.

Después, vuelva a la raíz del repositorio y ejecute:

```powershell
node scripts/prepare.mjs --lab 08 --connection-id policieslab08
```

Abra `.work/08` y aprovisione el agente. Si usó otro `CONNECTION_ID`, sustituya el argumento. Para el trabajo del alumno: `node scripts/prepare.mjs --lab 08 --starter` prepara un agente básico sin la solución de conocimiento.

## Qué debe comprobar

1. Hay 22 documentos en el plan y en los elementos cargados; los IDs son distintos y repetibles.
2. El esquema tiene título y URL recuperables y una etiqueta semántica de título.
3. La ingesta termina después del registro asíncrono del esquema. Un fallo detiene la carga y no se presenta como éxito.
4. En Microsoft Search/centro de administración, configure la visibilidad y la presentación de resultados cuando lo requiera el tenant. Espere a la indexación y busque una frase exacta del contenido antes de probar Copilot.
5. Pregunte al agente por una política de seguridad, otra financiera y otra sanitaria. Compare cada respuesta con el documento y abra las citas HTTPS.
6. Pregunte algo no respaldado por la colección; el agente debe explicarlo y no inventar una política.

El conector de la solución no crea una vertical de búsqueda ni un diseño personalizado de resultados. La experiencia administrativa depende del tenant. Sus ACL `everyone` son exclusivas de esta colección pública de formación. La URL base apunta al repositorio público, no a un servidor local.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
