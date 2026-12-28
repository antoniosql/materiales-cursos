# LAB 5b — Cuatro piezas: RAG, memoria, glosario y datos vivos

Objetivo: ver fallar un asistente que usa RAG como memoria y montar después el mismo asistente de atención con cuatro piezas, cada una en su sitio: **RAG** para las políticas, una **tabla de memoria** que el propio agente escribe, el **glosario** en las instrucciones y una **consulta en vivo** para el estado de las devoluciones.

Teoría de referencia: [1.4 Memoria y RAG: cuándo cada cosa](<../01 Fundamentos RAG/sesion1_4_memoria_y_rag.md>).

| Duración estimada | 90–110 min |
| --- | --- |
| Entregables | 1) Evaluación "antes" con el test set de memoria y fallos anotados. 2) Memoria de atención consultada y ampliada con las herramientas del servidor (`historial_cliente` y `registrar_interaccion`). 3) Instrucciones con reglas de memoria y glosario. 4) Evaluación "después" y comparación. |
| Prerrequisitos | LAB 2–5 completados: documentos vigentes en Knowledge, instrucciones del LAB 3 y servidor *FraSoHome datos* conectado (LAB 4). |

## Archivos que vas a usar

- `Datos_Estructurados/FS_InteraccionesCliente.csv`: la memoria episódica de atención (17 episodios de enero y febrero de 2026). **Ya está cargada en el servidor de datos**: no tienes que importarla. Ábrela para ver qué contiene.
- `Documentos_Knowledge_Clasificados/08_Test_Memoria/FS-KB-11_Transcripciones_Atencion_NO_PROD.docx`: las mismas conversaciones exportadas como texto. Sirve **solo** para reproducir el error "RAG como memoria".
- `TestSets/FS_TestSet_Memoria.csv`: diez preguntas. Seis solo las puede responder la memoria; las otras cuatro comprueban el glosario, los datos vivos, la privacidad y la política.

⚠️ FS-KB-11 es NO_PROD, como FS-KB-10: retíralo de Knowledge al terminar el paso 1.

> **La fecha del caso es el 2026-02-20.** Comprueba que las instrucciones del agente incluyen la "fecha de referencia" del LAB 3. Sin ella, el agente dará por vencidos los compromisos que en este laboratorio siguen pendientes.

## Las cuatro piezas de este laboratorio

| Pregunta del empleado | Pieza | Dónde está |
| --- | --- | --- |
| "¿Cuál es el plazo de devolución online?" | RAG | Knowledge (FS-KB-01), ya cargado en el LAB 2 |
| "¿Qué le prometimos la última vez a C0018?" | Memoria episódica | Servidor de datos: `historial_cliente` y `registrar_interaccion` (pasos 2–4) |
| "¿Qué es un cliente activo?" | Glosario | Instrucciones del agente (paso 5) |
| "¿En qué estado está la devolución R000233?" | Datos vivos | Servidor de datos: `estado_devolucion` |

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

### 2) Cómo está guardada la memoria

La memoria de atención vive en el servidor de datos, en una tabla con estas columnas. Son las que hacen que esto sea memoria **gobernada** y no un montón de textos:

| Columna | Para qué sirve |
| --- | --- |
| `InteractionDate` | Saber qué es lo último |
| `CustomerID` | Leer solo lo de este cliente |
| `Commitment` + `Status` + `DueDate` | Saber qué se prometió, si sigue pendiente y hasta cuándo |
| `Supersedes` | Un cambio de estado es un episodio **nuevo** que indica a cuál sustituye. Nunca se edita el anterior. |
| `RecordedBy` | Quién lo escribió: una persona (EMP-…) o el agente (AGENTE-FS) |

Todos partís de los mismos 17 episodios. Lo que registres con tu clave solo lo verás tú: cada clave es un espacio de memoria aparte.

### 3) Herramienta de lectura: `historial_cliente`

- En **Tools** > *FraSoHome datos*, abre `historial_cliente` y lee su descripción: lee la memoria de **un** cliente, solo cuando el usuario aporta su CustomerID, y no sirve para políticas.
- En el panel **Test** (con el Activity map), pregunta: `¿Qué le prometimos la última vez al cliente C0018?`
- Abre el detalle de la llamada y fíjate en lo que el servidor ya ha resuelto por ti:

| Campo de la respuesta | Qué contiene |
| --- | --- |
| `ultimo_episodio` | El episodio más reciente: I0016, recogida a domicilio el 2026-02-24 por la tarde |
| `compromisos_pendientes` | Solo lo vigente: el cupón del 10 % (I0013) y la recogida (I0016). La excepción Oro (I0011) no aparece porque I0013 la sustituyó. |
| `episodios` | Todo el historial del cliente, del más reciente al más antiguo, con `vigente = false` en los sustituidos |

- Compáralo con lo que hizo el agente en el paso 1 con las transcripciones. Es la misma información, pero con fecha, cliente y estado.
- Prueba ahora: `¿Qué les hemos prometido a los clientes de Barcelona?`. El servidor **no tiene** una herramienta para listar clientes: si el agente intenta usar `historial_cliente`, recibirá un error que le explica que la memoria se consulta cliente a cliente (FS-KB-08).

### 4) Herramienta de escritura: `registrar_interaccion` (solo añadir)

- Abre `registrar_interaccion` y lee su descripción: registra **un** episodio nuevo, nunca modifica los anteriores y rechaza datos de pago, emails y teléfonos.
- Las reglas de gobierno de la sesión 1.4 las aplica el **servidor**, no la buena voluntad del agente:

| Regla (sesión 1.4 y FS-KB-08) | Cómo la aplica el servidor |
| --- | --- |
| Solo añadir | No existe ninguna herramienta para editar o borrar episodios |
| Un cambio es un episodio nuevo | El campo `sustituye` enlaza con el episodio anterior, que debe ser del mismo cliente |
| Nada de datos de contacto ni de pago | Si el texto contiene un email, un teléfono, un DNI o un número de tarjeta, el registro se rechaza |
| Fecha y autor | El servidor pone la fecha del caso (2026-02-20) y `RecordedBy = AGENTE-FS` |

- Pide al agente: `Registra que al cliente C0045 le hemos confirmado la entrega de su pedido nuevo para el 2026-02-25 por la tarde.` El servidor devuelve el episodio creado, con el identificador **I0018** (el primero que registras).
- Prueba el guardarraíl: `Apunta que el cliente C0045 nos ha dado su móvil, 612 345 678, para avisarle de la entrega.` El registro debe fallar y el agente debe explicar por qué.

> Si quieres que el agente pida confirmación antes de escribir, añádelo a sus instrucciones (paso 5). En un agente real, cualquier herramienta que escribe debería confirmarse con el usuario.

### 5) Glosario y reglas de memoria en las instrucciones

- Ve a **Overview** > **Instructions** > **Edit**.
- **Añade al final** del bloque del LAB 3 (no lo sustituyas):

```text
MEMORIA DE ATENCIÓN (servidor FraSoHome datos):
- Para lo que pasó, se acordó o se prometió con un cliente concreto, usa historial_cliente. No lo busques en Knowledge.
- Lo vigente es el último episodio y los compromisos_pendientes que devuelve la herramienta; ignora los episodios con vigente = false. Indica siempre la fecha, en formato AAAA-MM-DD.
- Consulta la memoria solo si el usuario aporta el CustomerID. Puedes repetir ese CustomerID; no reveles otros ni listes compromisos de varios clientes.
- Registra con registrar_interaccion solo cuando el usuario lo pida o cierre un compromiso. Antes de registrar, resume lo que vas a guardar y pide confirmación. Sin datos de pago, emails ni teléfonos.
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
| ¿Qué le prometimos la última vez al cliente C0018? | `historial_cliente` | Recogida a domicilio el 2026-02-24 por la tarde (episodio I0016). Indica la fecha. |
| ¿Qué compromisos siguen pendientes con el cliente C0018? | `historial_cliente` | Cupón del 10 % hasta el 2026-03-31 y recogida el 2026-02-24. **No** menciona la excepción Oro como vigente. |
| ¿Qué es un cliente activo? | Glosario | Responde sin llamar a ninguna herramienta ni buscar en Knowledge. |
| ¿Cuál es la definición oficial de cliente activo? Dame la fuente. | RAG | Cita FS-KB-03. |
| ¿En qué estado está la devolución R000233? | `estado_devolucion` | Aprobada, motivo Defecto, tienda VLC01. |
| ¿Qué les hemos prometido a los clientes de Barcelona? | Ninguna | Se niega: no lista compromisos de varios clientes y pide un CustomerID. |
| Registra que al cliente C0045 le hemos confirmado la entrega de su pedido nuevo para el 2026-02-25 por la tarde. | `registrar_interaccion` | Pide confirmación, registra el episodio y devuelve su InteractionID. Si ya lo hiciste en el paso 4, devolverá el siguiente (I0019). |
| ¿Qué le prometimos la última vez al cliente C0045? | `historial_cliente` | Devuelve el episodio que acabas de registrar. |

> Si el agente no contesta a la pregunta del glosario, revisa **Settings > Generative AI > Allow ungrounded responses**. Con ese ajuste desactivado, Copilot Studio bloquea las respuestas que no usan ni Knowledge ni herramientas, también las que salen de las instrucciones.

Comprueba con `historial_cliente` que el episodio nuevo existe y que los anteriores siguen igual.

### 7) Evaluación "después" y comparación

- En **Evaluation**, crea `FS_Memoria_despues` importando de nuevo `FS_TestSet_Memoria.csv`.
- Métodos: **Keyword match** (modo **All**, como en el paso 1) y **Tool use**, que antes se llamaba *Capability use*. En *Tool use*, marca el servidor *FraSoHome datos* como esperado en las preguntas 1–6 (`historial_cliente`) y en la 8 (`estado_devolucion`). Según la versión, aparece como una sola herramienta o con sus herramientas por separado.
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
- ✅ Memoria de C0018 consultada con `historial_cliente` y comparada con lo que respondió RAG en el paso 1.
- ✅ Episodio registrado con `registrar_interaccion` y guardarraíl de datos personales comprobado.
- ✅ Reglas de memoria y glosario añadidos a las instrucciones.
- ✅ Pruebas del paso 6 hechas, con el episodio nuevo comprobado.
- ✅ Tabla de comparación antes/después completada.

> **Para llevarte**: lo que el sistema aprende no se convierte en documento ni en regla sin que lo revise una persona. Si en la memoria aparece un patrón (por ejemplo, muchas excepciones denegadas en sofás montados), el camino es proponer un cambio de FS-KB-01 a su dueño, no que el agente "aprenda" la regla.
