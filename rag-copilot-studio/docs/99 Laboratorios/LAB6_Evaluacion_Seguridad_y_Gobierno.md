# LAB 6 — Evaluación, seguridad y gobierno del asistente

Objetivo: ejecutar una evaluación automatizada (test sets), revisar trazas con Activity Map y dejar el agente preparado para un ciclo de mejora/gobierno (con control de documentos, versiones y conexiones).

| Duración estimada | 60–90 min |
| --- | --- |
| Entregables | 1) 2 evaluaciones ejecutadas (documental y métrica). 2) Lista de fallos y acciones correctivas. 3) Checklist de gobierno (qué documentos quedan, qué se retira para producción). |
| Prerrequisitos | LAB 2–5 completados. Tools Dataverse configurados y topics guardados. |

## Archivos que vas a usar

Ubicación en el pack: TestSets/

- FS_TestSet_Documental.csv (preguntas documentales + respuestas esperadas)

- FS_TestSet_Metrico_Mixto.csv (preguntas métricas + expectativas de uso de tools)

- FS_TestSet_Memoria.csv (preguntas que solo responde la memoria episódica, más controles de glosario, datos vivos, privacidad y política; ver LAB 5b)

## Paso a paso

### 1) Prueba manual rápida con Activity Map (diagnóstico)

- En Copilot Studio, abre tu agente.

- Pulsa Test (Probar) para abrir el panel de pruebas.

- En el menú de los tres puntos (…) del panel Test, activa: Show activity map when testing (Mostrar mapa de actividad al probar).

- (Opcional) Activa también Track between topics (Rastrear entre temas) para ver el salto entre topics.

- Haz una pregunta documental y una métrica (ejemplos abajo) y observa el plan: qué topic se dispara, qué tool se llama y qué fuentes usa.

#### Preguntas para esta prueba rápida:

- ¿Cuál es el plazo de devolución para compras online?

- Dame las ventas netas online entre 2026-02-01 y 2026-02-15

### 2) Crear la evaluación 1 (documental) importando un test set

- Ve a la pestaña Evaluation (Evaluación) del agente.

- Selecciona New evaluation (Nueva evaluación) y después Single responses (Respuestas individuales).

- Elige Import test cases from a file (Importar casos desde archivo).

- Arrastra el archivo FS_TestSet_Documental.csv a la zona de carga (o Browse para seleccionarlo).

- Asigna un nombre al test set, por ejemplo: 'FS_Documental_v1'.

- Selecciona los métodos de evaluación (recomendado): Keyword match (modo **Any**) + Meaning match. No uses Text match aquí: compara la redacción, y nuestras respuestas esperadas son listas de ideas, no frases.

- Verifica que cada test case tiene su Expected response (se importa desde la columna 'Expected response').

- Verifica también las palabras clave de Keyword match. En los CSV van separadas por punto y coma: si aparecen todas juntas en una sola entrada, sepáralas con **+ Add**. Un caso sin palabras clave da el resultado *Invalid*.

- La evaluación se ejecuta con el usuario con el que has iniciado sesión: comprueba en Manage profile and connections que las conexiones están activas.

- Guarda el test set y ejecuta la evaluación (Run / Ejecutar).

> Los métodos han cambiado de nombre: *General quality* es ahora **Answer quality**, *Compare meaning* es **Meaning match**, *Text similarity* es **Text match** y *Capability use* es **Tool use**. Si tu entorno muestra los antiguos, son los mismos.

### 3) Revisar resultados de la evaluación documental

- Abre los resultados y revisa el estado (Pass/Fail) por pregunta.

- En las preguntas fallidas, abre el detalle y revisa:

- Transcript: qué contestó el agente.

- Resources used: qué documento citó/usó.

- Activity map: qué plan siguió (si se fue a un topic incorrecto, o no citó).

- Exporta los resultados a CSV si quieres conservarlos: Copilot Studio los guarda 89 días.

- Anota 2–3 cambios concretos para mejorar (por ejemplo: ajustar la descripción del topic, mejorar instrucciones, limitar Knowledge en un nodo, etc.).

### 4) Crear la evaluación 2 (métrica/híbrida) importando el segundo test set

- En Evaluation, crea otra evaluación: New evaluation.

- Importa FS_TestSet_Metrico_Mixto.csv.

- Nombre sugerido: 'FS_MetricoMixto_v1'.

- Selecciona métodos de evaluación (recomendado):

- Keyword match (para validar que menciona periodo/canal/NetSalesEUR/etc.)

- Tool use (para exigir que use las Tools Dataverse en preguntas métricas).

- En 'Tool use', marca en cada pregunta los tools que creaste y que debería usar: DV_ListSalesSummary (ventas y pedidos), DV_ListReturns (devoluciones), los dos en la tasa de devolución y DV_ListStockoutAlerts (alertas de quiebra). Si no creaste este último en el LAB 5, elimina esa pregunta: no puede acertarla.

- Ejecuta la evaluación.

### 4b) Evaluación 3 (memoria) como regresión

- Si hiciste el LAB 5b, vuelve a ejecutar `FS_Memoria_despues` (o crea una evaluación nueva importando FS_TestSet_Memoria.csv).

- Métodos: Keyword match (modo All) + Tool use (DV_ListInteractions en las preguntas 1–6; DV_ListReturns en la 8).

- Comprueba que los cambios de este laboratorio no han roto la memoria: si la pregunta 1 vuelve a citar la excepción Oro de C0018, algo está recuperando de Knowledge lo que debería leerse de la tabla.

### 5) Interpretar resultados y cerrar 'lista de acciones'

Completa esta mini-matriz de cierre (ejemplo):

| Fallo observado | Dónde se ve | Causa probable | Acción correctiva |
| --- | --- | --- | --- |
| No cita fuentes en documental | Evaluación documental / Transcript | Instrucciones insuficientes o nodo generativo sin prompt modification | Añadir prompt modification / reforzar instrucciones |
| Usa política obsoleta (FS-KB-02) | Pregunta conflicto | Falta regla de versionado o demasiadas fuentes | Instrucciones: priorizar VIGENTE; retirar obsoleta en prod |
| No llama a Tool en pregunta métrica | Evaluación métrica / Tool use fail | Topic no se dispara o tool mal descrita | Mejorar la descripción del topic y la del tool; revisar variables obligatorias |
| Responde un compromiso anulado o de otro cliente | Evaluación de memoria / Resources used | Busca en Knowledge en vez de leer la tabla, o no ordena por fecha | Retirar transcripciones de Knowledge; reforzar la descripción de DV_ListInteractions y el orden `desc` |

### 6) Checklist de gobierno (antes de pensar en producción)

- ✅ Documentos en Knowledge: solo VIGENTES (retirar FS-KB-02, FS-KB-10 y FS-KB-11 antes de producción).

- ✅ Seguridad: instrucciones del agente incluyen rechazo a prompt injection y no exfiltración de datos (ver FS-KB-08).

- ✅ Créditos: el agente sigue en el harness estándar y sin publicar. La facturación empieza al publicar, así que esa decisión la toma quien gestiona la capacidad del entorno.

- ✅ Conexiones/Tools: revisa credenciales y permisos. Evita exponer conexiones innecesarias.

- ✅ Versionado: define un proceso simple (quién actualiza, cómo se retira obsoleto, cómo se comunica).

- ✅ Memoria (si hiciste el LAB 5b): la tabla tiene dueño (Atención al cliente), solo hay herramientas de leer y añadir, no guarda datos de pago ni contacto, y está definido el plazo de retención.

- ✅ Lo aprendido no se convierte en regla sola: cualquier cambio de política que sugiera la memoria pasa por el dueño del documento.

- ✅ Evaluación continua: conserva los test sets como regresión y ejecútalos tras cada cambio relevante.