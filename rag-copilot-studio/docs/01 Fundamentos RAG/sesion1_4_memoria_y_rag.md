# Sesión 1.4 — Memoria y RAG: cuándo cada cosa

> **Bloque**: Sesión 1 — *Fundamentos operativos de RAG y su aplicación inicial en Copilot Studio*  
> **Nivel**: intermedio (orientado a decisiones de diseño)  
> **Formato recomendado**: explicación guiada + clasificación en grupo + demo de fallo (LAB 5b)  
> **Novedad de la 3ª edición**

---

## 1) Objetivos de aprendizaje del bloque

Al finalizar este bloque, el participante será capaz de:

1. Explicar por qué **memoria** y **RAG** responden a preguntas distintas y no son intercambiables.
2. Decidir, con **cuatro preguntas**, dónde debe vivir cada pieza de información de un asistente: modelo, instrucciones, RAG, memoria o herramienta.
3. Ubicar cada capa de memoria en **Copilot Studio** y en otras herramientas no-code.
4. Reconocer los **cuatro errores** más habituales al mezclar memoria y RAG, y su síntoma en la evaluación.
5. Aplicar reglas mínimas de **gobierno** a la memoria que escribe el propio sistema.

---

## 2) La idea central

En la sesión 1.1 vimos que la empresa separa **modelo** y **conocimiento**. Falta una tercera pieza: lo que el asistente **vive** mientras trabaja.

- **RAG** responde a: *¿cómo traigo información al contexto?*
- **Memoria** responde a: *¿qué se guarda, quién lo escribe y cuánto dura?*

> **RAG lee lo que otros escribieron. La memoria guarda lo que el propio sistema vive.**

La política de devoluciones de FraSoHome existía antes de que nadie hablara con el asistente: la escribió el área de Operaciones, tiene versión y dueño. Lo que **se acordó ayer con el cliente C0018** no existía hasta que ocurrió la conversación: lo genera la propia interacción.

!!! note "RAG conversacional no es memoria"
    El RAG conversacional (1.1, apartado 3.3) usa los últimos turnos del chat para entender la pregunta. Eso es **memoria de trabajo**: dura lo que dura la conversación. Cuando el empleado cierra el chat, se pierde. Para que el asistente *recuerde* algo la semana que viene, alguien tiene que **escribirlo** en algún sitio.

---

## 3) Cuatro preguntas para decidir

Funcionan con cualquier herramienta no-code, no solo con Copilot Studio.

| # | Pregunta | Si la respuesta es… | …va a |
|---|---|---|---|
| 1 | **¿Quién lo escribe?** | Existía antes y lo escribió una persona o la empresa | Una **fuente** (instrucciones o RAG) |
| | | Lo genera la propia interacción | **Memoria** |
| 2 | **¿Cuánto cambia?** | Es estable | Instrucciones o RAG |
| | | Cambia en cada conversación | Memoria |
| | | Cambia a diario **fuera** del sistema | **No se guarda: se consulta** con una herramienta |
| 3 | **¿Cuánto ocupa y cuándo se usa?** | Es pequeño y se necesita siempre | Fijo en las **instrucciones** |
| | | Es grande y se consulta a veces | **RAG** |
| 4 | **¿De quién es?** | De un empleado, en su asistente | Memoria **personal** (no es conocimiento de la empresa) |
| | | Compartido | Necesita **dueño, versión y permisos** |

```mermaid
flowchart TD
    Q[Una pieza de información] --> W{¿Quién la escribe?}
    W -->|La propia interacción| O{¿De quién es?}
    O -->|De un empleado| MP[Memoria personal del asistente]
    O -->|Compartida| ME[Memoria episódica: registro con dueño, fecha y permisos]
    W -->|Existía antes| C{¿Cuánto cambia?}
    C -->|A diario, fuera del sistema| T[Herramienta: consulta en el momento]
    C -->|Es estable| S{¿Tamaño y uso?}
    S -->|Pequeño y siempre| I[Instrucciones del agente]
    S -->|Grande y a veces| R[RAG]
```

---

## 4) El mapa: siete capas y dónde vive cada una

| Capa | Ejemplo FraSoHome | Dónde va en Copilot Studio | En otras herramientas no-code |
|---|---|---|---|
| **Memoria de trabajo** | La conversación actual | Historial del chat y variables del *topic*. Se pierde al acabar. | El chat o la ejecución del flujo (n8n, Make) |
| **Semántica general** | Qué es un reembolso | El modelo. No hay que hacer nada. | El modelo |
| **Semántica de negocio** | Qué es "cliente activo" en FraSoHome | **Instrucciones** del agente, si cabe. RAG solo si es un glosario grande. | Instrucciones de un Gem o de un agente |
| **Episódica** | Qué le prometimos a C0018 la última vez | Una **tabla** que el agente lee y amplía con herramientas (en el LAB 5b, el servidor de datos de FraSoHome). La función *Memory* del agente es solo personal y no está en el harness estándar que usamos en el curso. | Una tabla de Airtable o el CRM, escrita desde n8n. La memoria del asistente si es personal. |
| **Procedural** | Cómo se tramita una devolución paso a paso | Instrucciones, *topics* y flujos del agente. **No se recupera a trozos.** | Plantillas y el propio flujo de n8n |
| **Datos vivos** | Estado de la devolución R000233; stock disponible hoy en MAD01 | **Herramienta** (servidor MCP, conector, API). **No se indexa.** | Nodo HTTP o consulta en el momento |
| **Documentación** | Política de devoluciones, manual de caja, guía de fidelización | **Knowledge: aquí sí, RAG** | RAG (Gemini Notebook, antes NotebookLM; almacén vectorial en n8n…) |

!!! tip "Política frente a procedimiento"
    La **política** de devoluciones (plazos, excepciones, quién aprueba) es documentación: va a RAG y se cita. El **procedimiento** que sigue el asistente (pedir el ticket, comprobar el plazo, escalar a Operaciones, registrar lo acordado) es un *topic* o un flujo. Si el asistente tiene que reconstruir los pasos a partir de tres fragmentos recuperados, tarde o temprano se salta uno.

---

## 5) Cuatro errores para enseñar

Se aprenden mejor **viéndolos fallar**. Los dos primeros se reproducen en el LAB 5b.

### 5.1 RAG como memoria

**Qué es**: indexar transcripciones de conversaciones pasadas en Knowledge para que el asistente "recuerde".

**Por qué falla**:

- La búsqueda devuelve lo **más parecido** a la pregunta, no lo **más reciente** ni lo **de este cliente**.
- Un compromiso que luego se anuló sigue ahí, con las mismas palabras que la pregunta ("le prometimos…").
- Sin fecha ni estado en cada episodio, no sabes qué sigue vigente.

**Síntoma en la evaluación**: ante *"¿Qué le prometimos la última vez a C0018?"*, el agente cita con seguridad un compromiso que ya fue sustituido, o mezcla al cliente con otro de caso parecido.

### 5.2 Memoria como RAG

**Qué es**: meter la política de la empresa en la memoria personal del asistente ("recuerda que el plazo de devolución online es de 45 días").

**Por qué falla**: nadie la versiona, nadie más la ve y no caduca cuando la política cambia. En Copilot Studio, la función *Memory* guarda la memoria **por usuario**: el creador del agente no puede ver la de los demás y desactivarla no la borra de inmediato[^memory].

**Síntoma**: dos empleados reciben respuestas distintas a la misma pregunta de política, y ninguna cita FS-KB-01.

### 5.3 RAG para lo que cabe en instrucciones

**Qué es**: indexar diez definiciones de negocio y esperar que la recuperación las encuentre siempre.

**Por qué falla**: lo que se necesita **en todas las respuestas** no debe depender de que la búsqueda acierte. Diez definiciones caben en el *prompt* del sistema.

**Matiz**: el documento oficial (FS-KB-03) **sigue** en RAG para citarlo cuando alguien pida la fuente. El glosario de las instrucciones es una copia de trabajo y necesita indicar de qué versión sale.

### 5.4 Memoria personal confundida con conocimiento corporativo

**Qué es**: dar por hecho que lo que "sabe" el asistente de un empleado lo sabe la organización.

**Por qué falla**: lo que aprendió el Copilot o el ChatGPT de una persona no lo ve su compañera del turno de tarde, ni sobrevive a que esa persona cambie de puesto. Si el compromiso con el cliente vive solo ahí, para la empresa **no existe**.

---

## 6) Gobierno de la memoria que escribe el sistema

La cuarta pregunta (*¿de quién es?*) se convierte en reglas concretas cuando la memoria es compartida:

| Regla | En FraSoHome |
|---|---|
| **Dueño** | El área de Atención al cliente es la propietaria de la tabla de interacciones. |
| **Qué se guarda** | Resumen, compromiso, estado y fecha límite. **Nunca** datos de pago, emails ni teléfonos (FS-KB-08). |
| **Cómo se escribe** | Solo **añadir** filas. Un cambio de estado es un episodio nuevo que indica a cuál sustituye. Así se cumple FS-KB-08 ("no actualizar ni borrar datos en el MVP") y queda trazabilidad. |
| **Quién lo lee** | Se consulta un cliente concreto cuando el empleado aporta su CustomerID. Nada de listados masivos. |
| **Cuánto dura** | Cada episodio lleva fecha. Lo vigente es el último episodio no sustituido. Se define un plazo de retención. |

> **Lo que el sistema aprende no se convierte en documento ni en regla sin que lo revise una persona.**

Convertir episodios en reglas o procedimientos (la *consolidación*) queda fuera de este módulo. En el Máster UCM conecta con el módulo 10 (agentes) y con el 20 (equipos y *human in the loop*).

---

## 7) Cómo encaja con el resto del módulo

- **Sesión 3.1**: los *datos vivos* son exactamente las preguntas de "estado" que allí se resuelven con herramientas.
- **Agentic RAG**: cuando el agente decide por sí mismo si buscar en documentos, leer la memoria o llamar a una herramienta, las cuatro preguntas son los criterios que le das en las **descripciones** de cada herramienta y en sus instrucciones. Se desarrolla en la [sesión 3.4](<../03 Herramientas y Datos Estructurados/sesion3_4_agentic_rag.md>).
- **LAB 5b**: montas el mismo asistente de atención con las cuatro piezas (RAG, memoria, glosario y datos vivos).
- **LAB 6**: el test set de memoria demuestra que la versión que solo tiene RAG falla en lo que la memoria sí responde.

---

## 8) Mini‑actividad (10 minutos): "¿Dónde vive cada pregunta?"

En grupos de 2–3, decidid dónde vive la respuesta a cada pregunta de un empleado de atención de FraSoHome: **modelo**, **instrucciones**, **RAG**, **memoria episódica**, **memoria personal** o **herramienta**.

1. "¿Cuál es el plazo para devolver una compra online?"
2. "¿Qué le prometimos la última vez al cliente C0018?"
3. "¿Qué significa *cliente activo*?"
4. "¿En qué estado está la devolución R000233?"
5. "¿Qué es un abono?"
6. "¿Cuántas unidades disponibles hay hoy del SKU FSH-MUE-SOF-1003 en MAD01?"
7. "Prefiero que me respondas siempre en formato tabla."
8. "¿Qué pasos sigo para devolver un sofá montado?"
9. "Apunta que el cliente C0045 quiere la recogida por la tarde."
10. "¿Qué beneficios tiene el tier Oro?"

### Respuestas esperadas (para el instructor)

| # | Dónde vive | Por qué |
|---|---|---|
| 1 | RAG | Documentación con versión y dueño (FS-KB-01). Se cita. |
| 2 | Memoria episódica | La generó una interacción y la tiene que ver cualquier compañero. |
| 3 | Instrucciones | Definición corta que se usa siempre. FS-KB-03 sigue en RAG para citarla. |
| 4 | Herramienta | Cambia fuera del sistema. No se indexa. |
| 5 | Modelo | Semántica general. No hay que hacer nada. |
| 6 | Herramienta | Dato vivo. |
| 7 | Memoria personal | Es del empleado, no de la empresa. |
| 8 | *Topic* o flujo + RAG | El procedimiento es un flujo; la condición ("caso a caso, valida Operaciones") se cita de la política. |
| 9 | Memoria episódica (escritura) | La interacción genera un dato compartido: se registra con fecha y estado. |
| 10 | RAG (o instrucciones si se usa en cada respuesta) | Documento de Marketing con dueño (FS-KB-07). Debate: ¿cabe en instrucciones? |

---

## 9) Preguntas de verificación

- ¿Qué diferencia hay entre la pregunta que resuelve RAG y la que resuelve la memoria?
- ¿Por qué indexar transcripciones de conversaciones no da al asistente memoria fiable?
- ¿Qué tiene que pasar para que algo que "aprendió" el asistente se convierta en una regla de la empresa?
- Si el estado de un pedido cambia cinco veces al día, ¿por qué no debe ir ni a RAG ni a la memoria?
- ¿Qué cuatro campos mínimos pondrías en cada episodio de memoria compartida, y por qué?

---

## Referencias (lectura opcional)

```text
Copilot Studio — Memory: memoria por usuario del agente
https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-overview
https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-manage-privacy

Copilot Studio — Guía de RAG:
https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/retrieval-augmented-generation
```

[^memory]: Según la documentación de Microsoft (consultada en diciembre de 2026), *Memory* pasó a disponibilidad general en noviembre de 2026, con despliegue gradual por regiones. No está en el harness estándar: solo en los que consumen Copilot Credits, así que en este curso se explica pero no se practica. La memoria es privada de cada usuario, desactivar la función no borra de inmediato lo guardado y las memorias se eliminan tras 28 días sin usarse. La excepción son los agentes con cuenta propia, que usan una memoria compartida.
