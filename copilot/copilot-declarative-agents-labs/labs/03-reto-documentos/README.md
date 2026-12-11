# Reto: conversar con documentos


## Trabajo del alumno

Prepare `.work/03-starter` con `node scripts/prepare.mjs --lab 03 --starter`. Complete las dos unidades prácticas de Learn:

1. Crear un agente para soporte de productos de Contoso: nombre, descripción e instrucciones delimitadas.
2. Cargar los documentos y configurar el conocimiento; responder usando documentos, citar la fuente, admitir ausencia de información y rechazar preguntas ajenas al soporte.

Use los DOCX originales de `upstream/first-agent/assets/`. Escriba sus propias instrucciones antes de consultar la solución. El `starter` es deliberadamente básico y no incorpora el conocimiento de la solución.

## Solución docente

`node scripts/prepare.mjs --lab 03 --documents-url 'https://URL_DE_TU_CARPETA'` crea una copia completa. Archivos clave: `appPackage/declarativeAgent.json` e `instruction.txt`. Contiene conocimiento acotado y reglas de respuesta; no incorpora el contenido de los DOCX en el prompt.

## Pruebas que debe registrar el alumno

| Caso | Pregunta orientativa | Resultado esperado |
|---|---|---|
| Dato presente | Pregunta por una especificación que acaba de leer en un DOCX | Dato correcto y cita verificable |
| Dato ausente | Pregunta por una fecha de actualización no documentada | Reconoce que no consta |
| Ambigüedad | Pregunta por «el portátil», sin identificar modelo | Solicita aclaración |
| Fuera de alcance | Pide un itinerario turístico | Reconduce o rechaza según instrucciones |
| Permisos | Prueba con un usuario sin acceso a la carpeta | No revela contenido restringido |

La respuesta generativa puede variar. Guarde la pregunta, la respuesta y la cita para evaluar el resultado. Una coincidencia literal con la solución no es el criterio de evaluación.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
