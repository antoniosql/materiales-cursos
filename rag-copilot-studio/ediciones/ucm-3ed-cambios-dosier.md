# Módulo 11 (RAG) — cambios para el dosier de la 3ª edición

> **Estado (diciembre de 2026): NO APLICADO EN EL DOSIER.** El dosier ya no admite cambios y se queda con el texto actual. **Los contenidos sí mantienen lo que aquí se propone**: el bloque de memoria y RAG (1.4), el LAB 5b y su evaluación. Este documento se conserva como registro de la propuesta.
>
> Qué implica para la clase:
>
> - "Memoria y RAG" se imparte aunque no aparezca en el dosier. Conviene presentarlo como parte de "Enfoque RAG".
> - El dosier vigente sí anuncia **Agentic RAG** como cierre del módulo. Lo cubre el bloque 3.4.
> - El dosier habla de **herramientas no-code** en plural. La práctica es en Copilot Studio; las equivalencias están en 1.4 (apartado 4) y 3.4 (apartado 8).

**Documento afectado**: *Dosier Máster en IA Generativa No-Code (UCM), octubre 2026*, ficha del módulo 11 "RAG: Indexación de documentos y búsqueda con lenguaje humano".  
**Motivo**: se añade una unidad que distingue **memoria** y **RAG**, con su práctica y su evaluación.  
**Alcance**: tres cambios de texto y una línea nueva en "Contenidos". El título del módulo no cambia.

---

## 1. Párrafo nuevo (después del primero)

Se inserta como segundo párrafo, justo después de *"…construida a partir de tus propios documentos."* y antes de *"Aprende a indexar documentos correctamente…"*.

**Texto propuesto**

> Distingue memoria y RAG: RAG lee lo que otros escribieron y la memoria guarda lo que el propio sistema vive. Decide con cuatro preguntas (quién lo escribe, cuánto cambia, cuánto ocupa y de quién es) qué va en las instrucciones, qué se indexa, qué se recuerda y qué se consulta en el momento, y evita errores habituales como usar RAG para recordar conversaciones o guardar las políticas de la empresa en la memoria personal de un asistente.

**Versión corta** (si no cabe en la maqueta):

> Distingue memoria y RAG: RAG lee lo que otros escribieron y la memoria guarda lo que el propio sistema vive. Aprende a decidir qué se indexa, qué se recuerda y qué se consulta en el momento.

---

## 2. Párrafo de evaluación (se amplía)

**Texto actual**

> Evalúa la calidad de un sistema RAG: mide si las respuestas que genera son precisas, están bien fundamentadas en tus fuentes y responden realmente a lo que se pregunta. Detecta errores habituales, como respuestas poco fundamentadas o búsquedas que no recuperan la información correcta, y aprende a corregirlos.

**Texto propuesto**

> Evalúa la calidad de un sistema RAG: mide si las respuestas que genera son precisas, están bien fundamentadas en tus fuentes y responden realmente a lo que se pregunta. Detecta errores habituales, como respuestas poco fundamentadas o búsquedas que no recuperan la información correcta, y aprende a corregirlos. **Incluye preguntas que solo la memoria puede responder y comprueba por qué falla un sistema que solo tiene RAG.**

---

## 3. Párrafo de Agentic RAG (se precisa)

**Texto actual**

> Termina el módulo dando un paso más allá con el Agentic RAG: sistemas capaces de decidir por sí mismos cuándo buscar información, qué fuentes consultar y cómo combinar varios pasos de razonamiento antes de responder. Aplica todo lo aprendido para construir soluciones de búsqueda más intuitivas, accesibles y fiables.

**Texto propuesto**

> Termina el módulo dando un paso más allá con el Agentic RAG: sistemas capaces de decidir por sí mismos cuándo buscar información, qué fuentes consultar **(documentos, memoria o datos en vivo)** y cómo combinar varios pasos de razonamiento antes de responder. Aplica todo lo aprendido para construir soluciones de búsqueda más intuitivas, accesibles y fiables.

---

## 4. Lista de "Contenidos"

**Actual**

```text
➔ Enfoque RAG.
➔ Cómo Funciona RAG.
➔ Herramientas NoCode para Implementar RAG.
➔ Indexación de Documentos.
➔ Creación de un Flujo de Búsqueda Optimizado.
➔ Evaluación de la Calidad de un Sistema RAG.
➔ Agentic RAG.
```

**Propuesta** (una línea nueva, en tercera posición)

```text
➔ Enfoque RAG.
➔ Cómo Funciona RAG.
➔ Memoria y RAG: Cuándo Usar Cada Uno.
➔ Herramientas NoCode para Implementar RAG.
➔ Indexación de Documentos.
➔ Creación de un Flujo de Búsqueda Optimizado.
➔ Evaluación de la Calidad de un Sistema RAG.
➔ Agentic RAG.
```

Se mantiene el formato de la ficha actual: sin sububicaciones (◆), igual que el resto de líneas del módulo 11.

---

## 5. Lo que no cambia en el dosier

- **Título del módulo**, metodología y forma de evaluación (práctica, sin examen).
- **La consolidación** (convertir episodios en reglas o procedimientos) **no** entra en el módulo 11. En el módulo solo se dice que lo que el sistema aprende no se convierte en documento ni en regla sin que lo revise una persona.

## 6. Coordinación con otros módulos

| Módulo | Qué avisar al profesorado |
|---|---|
| 10 — Agentes de IA y chatbots | La consolidación de memoria (de episodios a reglas) se queda aquí. El módulo 11 deja el agente con memoria episódica de solo añadir. |
| 20 — Ética, equipos y metodologías ágiles | *Human in the loop*: revisión humana antes de convertir lo aprendido en política. El módulo 11 lo menciona y remite aquí. |
| 23 — Diseño e integración de soluciones | Ya elige entre asistente, RAG, automatización o agente. Puede reutilizar las cuatro preguntas como criterio sin volver a explicarlas. |
| 6 y 9 — Gemini/NotebookLM y Make/n8n | El mapa de capas incluye la equivalencia en Gems y n8n para quien venga de esos módulos. La práctica del 11 se hace en Copilot Studio. |

## 7. Correspondencia con los materiales

| Cambio del dosier | Material |
|---|---|
| Párrafo nuevo + línea "Memoria y RAG" | `docs/01 Fundamentos RAG/sesion1_4_memoria_y_rag.md` |
| Práctica | `docs/99 Laboratorios/LAB5b_Memoria_Glosario_y_Datos_Vivos.md` |
| Evaluación con preguntas de memoria | `materiales/TestSets/FS_TestSet_Memoria.csv` + LAB 5b (pasos 1 y 7) + LAB 6 (paso 4b) |
| Agentic RAG con documentos, memoria o datos en vivo | `docs/03 Herramientas y Datos Estructurados/sesion3_4_agentic_rag.md` + descripciones de las herramientas del LAB 5b (el agente decide cuál usar) |
