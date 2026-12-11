# Construir el primer agente


## Ejercicio 1 — Crear y probar

1. Desde la raíz, ejecute `node scripts/prepare.mjs --lab 02-01`.
2. Abra `.work/02-01` en VS Code. Inspeccione `appPackage/manifest.json`, `declarativeAgent.json` e `instruction.txt`.
3. Cambie nombre, descripción e instrucciones para un agente de soporte de Contoso. Identifique la diferencia entre el manifiesto de aplicación y el manifiesto del agente.
4. Inicie sesión en Toolkit, aprovisione y abra el agente en Copilot. Envíe una pregunta de soporte y compruebe que responde siguiendo su rol.
5. Modifique una instrucción, vuelva a aprovisionar y pruebe en una conversación nueva.

## Ejercicio 2 — Añadir conocimiento

1. Cargue los 8 DOCX de `upstream/first-agent/assets/` en la carpeta compartida `Products`.
2. Ejecute `node scripts/prepare.mjs --lab 02-02 --documents-url 'https://URL_DE_TU_CARPETA'`.
3. Revise `capabilities`, `OneDriveAndSharePoint` e `items_by_url` en el manifiesto. El script sustituye la variable de la URL; no sube documentos.
4. Aprovisione y pregunte por un producto cuyo nombre haya leído en uno de los DOCX.
5. Abra la cita y compruebe el documento, el modelo y el dato concreto. Pruebe también un dato que no figure en los documentos.

## Ejercicio 3 — Iniciadores de conversación

1. Ejecute `node scripts/prepare.mjs --lab 02-03 --documents-url 'https://URL_DE_TU_CARPETA'`.
2. Revise el array `conversation_starters`. Edite títulos y preguntas para que el alumno pueda probar las capacidades reales.
3. Aprovisione y abra una conversación nueva para verlos. Use cada iniciador y verifique las fuentes.
4. Añada un iniciador de comparación entre dos modelos de los documentos. Evite prometer información que no está en la fuente.

## Criterios de aceptación

El agente se instala, aplica instrucciones, responde con documentos accesibles, cita una fuente pertinente y muestra los iniciadores. La solución de cada etapa está en su carpeta incremental. Los originales completos permanecen en `upstream/first-agent`.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
