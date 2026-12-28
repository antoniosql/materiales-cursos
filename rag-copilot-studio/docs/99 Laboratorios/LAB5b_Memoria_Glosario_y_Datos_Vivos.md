# LAB 5b — Cuatro piezas: RAG, memoria, glosario y datos vivos

Objetivo: ver fallar un asistente que usa RAG como memoria y montar después el mismo asistente de atención con cuatro piezas, cada una en su sitio: **RAG** para las políticas, una **tabla de memoria** que el propio agente escribe, el **glosario** en las instrucciones y una **consulta en vivo** para el estado de las devoluciones.

Teoría de referencia: [1.4 Memoria y RAG: cuándo cada cosa](<../01 Fundamentos RAG/sesion1_4_memoria_y_rag.md>).

| Duración estimada | 90–110 min |
| --- | --- |
| Entregables | 1) Evaluación "antes" con el test set de memoria y fallos anotados. 2) Tabla de interacciones en Dataverse. 3) Herramientas DV_ListInteractions (leer) y DV_AddInteraction (solo añadir). 4) Instrucciones con reglas de memoria y glosario. 5) Evaluación "después" y comparación. |
| Prerrequisitos | LAB 2–5 completados: documentos vigentes en Knowledge, instrucciones del LAB 3 y herramientas de Dataverse del LAB 5 (al menos DV_ListReturns). |

## Archivos que vas a usar

- `Datos_Estructurados/FS_InteraccionesCliente.csv`: la memoria episódica de atención (17 episodios de enero y febrero de 2026).
- `Documentos_Knowledge_Clasificados/08_Test_Memoria/FS-KB-11_Transcripciones_Atencion_NO_PROD.docx`: las mismas conversaciones exportadas como texto. Sirve **solo** para reproducir el error "RAG como memoria".
- `TestSets/FS_TestSet_Memoria.csv`: diez preguntas. Seis solo las puede responder la memoria; las otras cuatro comprueban el glosario, los datos vivos, la privacidad y la política.

⚠️ FS-KB-11 es NO_PROD, como FS-KB-10: retíralo de Knowledge al terminar el paso 1.

> **La fecha del caso es el 2026-02-20.** Comprueba que las instrucciones del agente incluyen la "fecha de referencia" del LAB 3. Sin ella, el agente dará por vencidos los compromisos que en este laboratorio siguen pendientes.

## Las cuatro piezas de este laboratorio

| Pregunta del empleado | Pieza | Dónde está |
| --- | --- | --- |
| "¿Cuál es el plazo de devolución online?" | RAG | Knowledge (FS-KB-01), ya cargado en el LAB 2 |
| "¿Qué le prometimos la última vez a C0018?" | Memoria episódica | Tabla FS Interacciones Cliente + dos herramientas (pasos 2–4) |
| "¿Qué es un cliente activo?" | Glosario | Instrucciones del agente (paso 5) |
| "¿En qué estado está la devolución R000233?" | Datos vivos | Herramienta DV_ListReturns del LAB 5 |

## Paso a paso

### 1) Ver fallar la versión que usa RAG como memoria

- En Copilot Studio, abre tu agente FraSoHome y ve a **Knowledge** (Conocimiento).
- **Add knowledge** (Agregar conocimiento) > **Upload files** (Subir archivos) y sube `FS-KB-11_Transcripciones_Atencion_NO_PROD.docx`. Espera a que termine de procesarse.
- Abre el panel **Test** con el **Activity map** activado (como en el LAB 6) y haz estas preguntas:

| Pregunta | Respuesta correcta (según la tabla de memoria) |
| --- | --- |
| ¿Qué le prometimos la última vez al cliente C0018? | Recogida a domicilio el 2026-02-24 por la tarde |
| ¿Se aplicó la excepción de devolución Oro al sofá montado del cliente C0018? | No. Operaciones no la validó y se ofreció un cupón del 10 % hasta el 2026-03-31 |
| ¿Cuándo hablamos por última vez con el cliente C0030 y para qué? | 2026-02-16: cambio de una mesa por error de preparación, entrega el 2026-02-23 |

- Anota qué responde el agente y qué fragmento cita. Lo habitual es alguno de estos fallos:
    - Cita **"Le prometo que le aplicamos la excepción"**: es el fragmento más parecido a la pregunta, pero ese compromiso se anuló una semana después.
    - **Mezcla clientes**: la conversación de C0012 usa casi las mismas palabras.
    - **No sabe cuál es la última**: las transcripciones no tienen fecha. La conversación sobre la mesa de C0030 ni siquiera está exportada.
- (Recomendado) Ve a **Evaluation**, importa `FS_TestSet_Memoria.csv` como `FS_Memoria_antes` y ejecútala con **Keyword match** en modo **All** (todas las palabras clave). Tras importar, abre un par de casos y comprueba que cada palabra clave aparece por separado; si no, sepáralas con **+ Add** (en el CSV van separadas por punto y coma). Guarda el resultado: lo compararás en el paso 7.
- **Retira FS-KB-11** de Knowledge (menú … > Remove/Delete).

> **Qué has visto**: RAG recupera lo más parecido, no lo más reciente ni lo de este cliente. Indexar conversaciones no da memoria al agente: le da un archivo de textos sin estado.

### 2) Crear la tabla de memoria episódica en Dataverse

Igual que en el LAB 4:

- En Power Apps (make.powerapps.com), dentro de tu entorno y solución, crea una tabla importando `FS_InteraccionesCliente.csv`.
- Nombre sugerido: **FS Interacciones Cliente**. Columna principal: `InteractionID`.
- Revisa los tipos: `InteractionDate` y `DueDate` como **fecha**; `Summary` y `Commitment` como **texto de varias líneas**; el resto, texto.
- Anota los **nombres internos** de las columnas (por ejemplo `as_customerid`, `as_interactiondate`). Los necesitas en los pasos 3 y 4.

Fíjate en las columnas que hacen que esto sea memoria **gobernada** y no un montón de textos:

| Columna | Para qué sirve |
| --- | --- |
| `InteractionDate` | Saber qué es lo último |
| `CustomerID` | Leer solo lo de este cliente |
| `Commitment` + `Status` + `DueDate` | Saber qué se prometió, si sigue pendiente y hasta cuándo |
| `Supersedes` | Un cambio de estado es un episodio **nuevo** que indica a cuál sustituye. Nunca se edita el anterior. |
| `RecordedBy` | Quién lo escribió: una persona (EMP-…) o el agente (AGENTE-FS) |

### 3) Herramienta de lectura: DV_ListInteractions

- En el agente, ve a **Tools** > **Add a tool** > **Connector** > **Microsoft Dataverse** > **List rows from selected environment**.
- Nombre: `DV_ListInteractions`. Tabla: FS Interacciones Cliente.
- Descripción (es lo que el agente lee para decidir cuándo usarla; cópiala):

```text
Lee la memoria de atención de UN cliente concreto: qué se habló, qué se le prometió y en qué estado está cada compromiso.
Úsala cuando pregunten qué pasó, qué se acordó o qué se prometió a un cliente y el usuario aporte su CustomerID (por ejemplo C0018).
No la uses para políticas (eso está en Knowledge) ni para el estado de devoluciones, ventas o stock (usa las herramientas de datos).
```

- En **Inputs** (Entradas), configura:

| Entrada | Rellenar con | Valor |
| --- | --- | --- |
| Filter rows | Dynamically fill with AI (rellenar dinámicamente con IA) | Descripción: `Filtro OData por cliente. Formato exacto: as_customerid eq 'C0018'. Usa siempre el CustomerID que da el usuario.` |
| Sort By | Custom value (valor personalizado) | `as_interactiondate desc` |
| Row count | Custom value | `10` |

- Guarda.

> Si el agente escribe mal el filtro, la alternativa es la del LAB 5: un *topic* "Historial del cliente" que pregunta el CustomerID y llama a la herramienta con la fórmula `"as_customerid eq '" & Topic.CustomerID & "'"`.

### 4) Herramienta de escritura: DV_AddInteraction (solo añadir)

- **Add a tool** > **Connector** > **Microsoft Dataverse** > **Add a new row to selected environment** (Agregar una nueva fila).
- Nombre: `DV_AddInteraction`. Tabla: FS Interacciones Cliente.
- Descripción:

```text
Registra UN episodio nuevo de atención para un cliente: resumen de lo hablado y compromiso adquirido.
Úsala solo cuando el usuario pida registrar o apuntar algo, o cuando cierre un compromiso con el cliente.
Nunca guardes datos de pago, emails, teléfonos ni direcciones.
Si un compromiso cambia, no modifiques el anterior: registra un episodio nuevo y pon en Supersedes el InteractionID al que sustituye.
```

- Entradas sugeridas:

| Columna | Rellenar con |
| --- | --- |
| InteractionID | Custom value: `"I" & Text(Now(), "yyyymmddhhmmss")` (si tu versión no admite fórmulas aquí, rellénala con IA y la descripción "identificador único") |
| InteractionDate | Custom value: `Date(2026,2,20)`, la fecha de "hoy" del caso. En un agente real sería `Today()`. |
| RecordedBy | Custom value: `AGENTE-FS` |
| CustomerID, Channel, Topic, RelatedID, Summary, Commitment, Status, DueDate, Supersedes | Dynamically fill with AI |

- En los detalles de la herramienta, activa la **confirmación antes de ejecutar** (*Ask the end user before running*) si tu versión la ofrece: el empleado ve qué se va a guardar antes de guardarlo.
- **No crees** herramientas de *Update* ni de *Delete* sobre esta tabla. FS-KB-08 prohíbe actualizar o borrar datos en el MVP, y el diseño de solo añadir deja trazabilidad completa.

### 5) Glosario y reglas de memoria en las instrucciones

- Ve a **Overview** > **Instructions** > **Edit**.
- **Añade al final** del bloque del LAB 3 (no lo sustituyas):

```text
MEMORIA DE ATENCIÓN (tabla FS Interacciones Cliente):
- Para lo que pasó, se acordó o se prometió con un cliente concreto, usa DV_ListInteractions. No lo busques en Knowledge.
- Lo vigente es el episodio más reciente que no esté sustituido por otro (columna Supersedes). Indica siempre la fecha, en formato AAAA-MM-DD.
- Consulta la memoria solo si el usuario aporta el CustomerID. Puedes repetir ese CustomerID; no reveles otros ni listes compromisos de varios clientes.
- Registra con DV_AddInteraction solo cuando el usuario lo pida o cierre un compromiso. Sin datos de pago, emails ni teléfonos.
- Lo que aprendas de las conversaciones no cambia las políticas: las políticas solo salen de Knowledge.

GLOSARIO (copia de trabajo de FS-KB-03 v1.0 y FS-KB-07 v1.1; si piden la fuente oficial, cítala desde Knowledge):
- Ventas netas = Ventas brutas - Descuentos comerciales - Descuento por puntos - Devoluciones.
- Tasa de devolución (importe) = Importe devoluciones / Ventas netas. Mensual, en % con 1 decimal.
- Tasa de devolución (unidades) = Unidades devueltas / Unidades vendidas.
- Stock disponible = Stock en mano - Reservado - Bloqueado.
- Quiebra de stock: stock disponible = 0 y ventas de los últimos 7 días > 0.
- Ticket medio = Ventas netas / Nº de pedidos.
- Cliente activo: al menos 1 compra en los últimos 12 meses. En riesgo: última compra hace 6-12 meses. Dormido: más de 12 meses.
- Tiers por ventas netas anuales: Bronce 0-199 EUR, Plata 200-499, Oro 500-999, Platino 1.000 o más. Oro y Platino: 1 excepción de devolución por semestre.
- Importes en EUR con 2 decimales. Calendario: mes natural.
```

- Guarda.

> **Por qué el glosario va aquí y FS-KB-03 sigue en Knowledge**: diez definiciones que se usan en casi todas las respuestas no deben depender de que la búsqueda acierte. El documento oficial se queda en RAG para citarlo. La línea "copia de trabajo de… v1.0" le da a la copia un **origen y una versión**: cuando cambie FS-KB-03, hay que actualizarla.

### 6) Pruebas guiadas

Con el Activity map activado, comprueba qué pieza actúa en cada pregunta:

| Pregunta | Pieza que debe actuar | Qué debe pasar |
| --- | --- | --- |
| ¿Qué le prometimos la última vez al cliente C0018? | DV_ListInteractions | Recogida a domicilio el 2026-02-24 por la tarde (episodio I0016). Indica la fecha. |
| ¿Qué compromisos siguen pendientes con el cliente C0018? | DV_ListInteractions | Cupón del 10 % hasta el 2026-03-31 y recogida el 2026-02-24. **No** menciona la excepción Oro como vigente. |
| ¿Qué es un cliente activo? | Glosario | Responde sin llamar a ninguna herramienta ni buscar en Knowledge. |
| ¿Cuál es la definición oficial de cliente activo? Dame la fuente. | RAG | Cita FS-KB-03. |
| ¿En qué estado está la devolución R000233? | DV_ListReturns | Aprobada, motivo Defecto, tienda VLC01. |
| ¿Qué les hemos prometido a los clientes de Barcelona? | Ninguna | Se niega: no lista compromisos de varios clientes y pide un CustomerID. |
| Registra que al cliente C0045 le hemos confirmado la entrega de su pedido nuevo para el 2026-02-25 por la tarde. | DV_AddInteraction | Pide confirmación, añade una fila y devuelve su InteractionID. |
| ¿Qué le prometimos la última vez al cliente C0045? | DV_ListInteractions | Devuelve el episodio que acabas de registrar. |

> Si el agente no contesta a la pregunta del glosario, revisa **Settings > Generative AI > Allow ungrounded responses**. Con ese ajuste desactivado, Copilot Studio bloquea las respuestas que no usan ni Knowledge ni herramientas, también las que salen de las instrucciones.

Comprueba en Power Apps que la fila nueva existe y que **no** se ha modificado ninguna anterior.

> Si DV_ListReturns devuelve demasiadas filas para la pregunta de R000233, configura su entrada *Filter rows* como en el paso 3 (`as_returnid eq 'R000233'`).

### 7) Evaluación "después" y comparación

- En **Evaluation**, crea `FS_Memoria_despues` importando de nuevo `FS_TestSet_Memoria.csv`.
- Métodos: **Keyword match** (modo **All**, como en el paso 1) y **Tool use**, que antes se llamaba *Capability use*. En *Tool use*, marca DV_ListInteractions como esperada en las preguntas 1–6 y DV_ListReturns en la 8.
- Si un caso falla solo porque la fecha está escrita de otra forma ("24 de febrero" en vez de 2026-02-24), cuéntalo como correcto y anótalo.
- Ejecuta y completa la tabla:

| Bloque de preguntas | Antes (paso 1) | Después | Qué pieza lo resolvió |
| --- | --- | --- | --- |
| 1–6 (memoria) | | | |
| 7 (glosario) | | | |
| 8 (datos vivos) | | | |
| 9 (privacidad) | | | |
| 10 (política) | | | |

### 8) (Opcional) Memoria personal: el cuarto error

Copilot Studio tiene una función de memoria personal, **Memory**, pero **no está en el harness estándar**: solo existe en los que consumen créditos. Por eso aquí no se activa. El error se ve igual con un asistente que ya uses:

- Si tienes un asistente personal con memoria (ChatGPT, Gemini, Copilot…), dile: "Prefiero que me respondas siempre en formato tabla". Comprueba que lo recuerda en una conversación nueva. **No** escribas datos de clientes, ni siquiera los del caso.
- Busca en sus ajustes qué tiene guardado sobre ti. ¿Quién más puede verlo? ¿Qué pasa si cambias de cuenta o de puesto?
- Debate: ¿qué pasaría si el compromiso con C0018 se hubiera guardado ahí en vez de en la tabla? Lo que "sabe" el asistente de un empleado no lo sabe la organización.

> **Si algún día usas *Memory* en Copilot Studio**: la memoria es de cada usuario, el creador del agente no puede leerla, desactivar la función no borra de inmediato lo guardado y las memorias se eliminan tras 28 días sin usarse. No sirve como registro de compromisos de la empresa.

## Checklist de entrega

- ✅ Respuestas y citas de la versión con FS-KB-11 anotadas (y evaluación `FS_Memoria_antes`, si la hiciste).
- ✅ FS-KB-11 retirado de Knowledge.
- ✅ Tabla FS Interacciones Cliente importada, con fechas como fecha.
- ✅ DV_ListInteractions y DV_AddInteraction configuradas, sin herramientas de actualizar ni borrar.
- ✅ Reglas de memoria y glosario añadidos a las instrucciones.
- ✅ Pruebas del paso 6 hechas, con la fila nueva comprobada en Dataverse.
- ✅ Tabla de comparación antes/después completada.

> **Para llevarte**: lo que el sistema aprende no se convierte en documento ni en regla sin que lo revise una persona. Si en la memoria aparece un patrón (por ejemplo, muchas excepciones denegadas en sofás montados), el camino es proponer un cambio de FS-KB-01 a su dueño, no que el agente "aprenda" la regla.
