# Sesión 3.4 — Agentic RAG: el agente decide qué buscar y cuándo

> **Módulo**: SESIÓN 3 — *Arquitectura híbrida: RAG, herramientas y breve introducción a datos estructurados*  
> **Bloque**: 3.4 Agentic RAG  
> **Propósito**: entender qué cambia cuando es el propio agente quien decide si buscar, en qué fuente y cuántas veces, y saber cuándo conviene dejarle esa decisión.  
> **Novedad de la 3ª edición**

---

## 1) Resultados de aprendizaje

Al finalizar este bloque, la persona participante podrá:

1. Explicar la diferencia entre **RAG clásico**, un **router fijo** y **Agentic RAG**.
2. Identificar las **cuatro decisiones** que toma el agente antes de responder.
3. Configurar esas decisiones en Copilot Studio con **nombres, descripciones e instrucciones**.
4. Decidir qué partes deben seguir siendo **fijas**, aunque el agente pueda elegir.
5. Comprobar en el **Activity map** y con un test set si el agente eligió bien.

---

## 2) De RAG a Agentic RAG

En RAG clásico, el camino es siempre el mismo: llega una pregunta, se busca en los documentos y se responde. En Agentic RAG, el agente primero hace un plan.

> **RAG clásico** pregunta: *¿qué documento se parece a esto?*  
> **Agentic RAG** pregunta antes: *¿qué necesito saber para contestar, y dónde está?*

| | RAG clásico | Router fijo (3.2, patrón C) | Agentic RAG |
|---|---|---|---|
| **¿Quién decide si se busca?** | Nadie: siempre se busca | Las condiciones que tú escribes | El agente |
| **¿Dónde se busca?** | En los documentos | En la fuente de cada rama | En documentos, memoria o datos en vivo, y puede combinarlos |
| **¿Cuántas veces?** | Una | Una por rama | Las que necesite |
| **Si lo encontrado no basta** | Responde con lo que hay o se abstiene | Igual | Busca en otra fuente o pregunta al usuario |
| **¿Es previsible?** | Mucho | Mucho | Menos: hay que comprobarlo |
| **Coste y latencia** | Bajos | Bajos | Mayores: cada paso es otra llamada al modelo |

```mermaid
flowchart TD
    Q[Pregunta del usuario] --> P[El agente hace un plan]
    P --> D{¿Qué necesito y dónde está?}
    D -->|Política o definición| K[Knowledge: RAG]
    D -->|Lo que se acordó con un cliente| M[Memoria episódica]
    D -->|Estado o cifra actual| T[Datos en vivo]
    K --> E{¿Es suficiente?}
    M --> E
    T --> E
    E -->|No| D
    E -->|Falta un dato del usuario| U[Pregunta de aclaración]
    E -->|Sí| R[Respuesta con fuentes]
```

---

## 3) Las cuatro decisiones del agente

| Decisión | Qué se pregunta el agente | Qué puede salir mal |
|---|---|---|
| **1. ¿Hace falta buscar?** | ¿Está ya en mis instrucciones o en la conversación? | Responde de memoria algo que debía citar |
| **2. ¿En qué fuente?** | ¿Es política, historial del cliente o dato vivo? | Busca en documentos un estado que cambia cada día |
| **3. ¿Con lo encontrado basta?** | ¿Tengo todas las partes de la respuesta? | Contesta solo a la mitad de la pregunta |
| **4. ¿Cómo lo combino?** | ¿Qué dato condiciona a los demás? | Aplica la regla de un canal a una compra de otro |

La segunda decisión es la de las **cuatro preguntas** de la [sesión 1.4](<../01 Fundamentos RAG/sesion1_4_memoria_y_rag.md>): quién lo escribe, cuánto cambia, cuánto ocupa y de quién es. Lo que allí decidías tú al diseñar, aquí lo decide el agente en cada pregunta, con los criterios que tú le das.

---

## 4) Cómo se hace en Copilot Studio

En el harness estándar, el que usamos en el curso, esto es la **orquestación generativa**. Viene activada por defecto en los agentes nuevos. No hay que programar el plan: hay que describir bien las piezas.

| Lo que tú escribes | Para qué lo usa el agente |
|---|---|
| **Nombre** de la herramienta, topic o fuente | Es lo primero que mira para elegir. `DV_ListInteractions` dice más que `Flow1`. |
| **Descripción** | Para qué sirve, cuándo usarla y **cuándo no** |
| **Instrucciones del agente** | Reglas de orden y prioridad: "para lo que se prometió a un cliente, usa DV_ListInteractions; no lo busques en Knowledge" |
| **Entradas** de la herramienta | Si falta un dato obligatorio, el agente lo pregunta |

!!! tip "La regla que más errores evita"
    Que dos piezas no se describan igual. Si dos herramientas dicen "consulta información de clientes", el agente elige una sin criterio. En el LAB 5b, cada descripción termina diciendo **para qué no sirve** esa herramienta y cuál hay que usar en su lugar.

Para ver qué decidió, activa el **Activity map** en el panel Test: muestra el plan, las piezas que usó y en qué orden.

---

## 5) Ejemplo: una pregunta que necesita tres fuentes

Un empleado de atención de FraSoHome escribe:

> "C0018 pregunta cómo va la devolución R000233, qué día pasamos a recogerla y cuánto tardará el reembolso."

Un plan correcto:

| Paso | Fuente | Qué obtiene |
|---|---|---|
| 1 | `DV_ListReturns` (dato vivo) | R000233: aprobada, por defecto, compra en **tienda** (VLC01) |
| 2 | `DV_ListInteractions` (memoria) | Recogida a domicilio el 2026-02-24 por la tarde |
| 3 | Knowledge, FS-KB-01 (RAG) | En tienda, reembolso inmediato si es posible o hasta 5 días laborables si requiere validación |

El paso 3 **depende del 1**. La política tiene un plazo distinto para e-commerce (7-10 días laborables desde la recepción en almacén). Un RAG clásico recuperaría los dos plazos y no sabría cuál aplicar, porque el canal de compra no está en ningún documento.

---

## 6) Cuándo **no** dejar que decida el agente

Que pueda elegir no significa que deba elegirlo todo. Conviene repartir el control en tres niveles:

| Nivel | Cuándo | En FraSoHome |
|---|---|---|
| **Fijo** (topic o flujo) | El orden es obligatorio, hay un cálculo exacto o la acción no se puede deshacer | La tasa de devolución se calcula en el topic "Consultas métricas" del LAB 5 |
| **Con confirmación** | El agente prepara y una persona aprueba | Registrar un compromiso con `DV_AddInteraction` (LAB 5b) |
| **Libre** | Consultas de solo lectura y de bajo riesgo | Combinar política, historial y estado para informar al empleado |

No uses Agentic RAG si todas las preguntas se responden con los mismos documentos. Pagarías más latencia y menos previsibilidad a cambio de nada.

---

## 7) Fallos típicos y cómo se detectan

| Síntoma en el Activity map | Causa probable | Qué cambiar |
|---|---|---|
| Busca en Knowledge un estado o un compromiso | Descripción de la herramienta vaga | Decir en la descripción cuándo usarla y cuándo no |
| Llama a varias herramientas para una pregunta simple | Descripciones solapadas | Diferenciarlas o quitar la que sobra |
| Contesta solo a una parte | El plan se cerró antes de tiempo | Pedir en las instrucciones que compruebe todas las partes de la pregunta |
| Responde sin usar ninguna fuente | Usa su conocimiento general | Reforzar "responde solo con evidencia" y revisar el ajuste *Allow ungrounded responses* |

En la evaluación hay que mirar **dos cosas**: si la respuesta es correcta y si el camino también lo es. Una respuesta correcta sacada de la fuente equivocada fallará mañana, cuando cambie el dato. Para el camino, usa el método **Tool use** (sesión 4.2); para la respuesta, **Keyword match** o **Meaning match**.

---

## 8) Con otras herramientas no-code

El criterio es el mismo. Cambia quién hace el plan y a qué fuentes puede llegar.

| Herramienta | ¿Quién elige la fuente? | Qué parte de esto cubre |
|---|---|---|
| **Gemini Notebook** (se llamaba NotebookLM hasta julio de 2026) | Tú, al añadir y seleccionar las fuentes | RAG con citas sobre tus documentos. Puede leer una hoja de Google Sheets y mantenerla sincronizada, pero no modificarla: sirve para consultar compromisos, no para registrarlos. Entre sus fuentes no hay conexión a sistemas propios, como el de pedidos. |
| **Skills de Gemini** (sustituyen a los Gems) | En parte Gemini: aplica una skill cuando la ve relevante | Instrucciones y archivos de apoyo: sirve para el glosario y la documentación. Con las aplicaciones conectadas también puede consultar Gmail, Calendar o Drive. |
| **n8n** | El agente, según la descripción de cada herramienta | El nodo *AI Agent* puede usar un almacén vectorial (RAG), una *Data table* (memoria) y una petición HTTP (dato vivo). Es el equivalente más directo. |
| **Make**, con un *Router* | Las condiciones que tú escribes | Es un router fijo, no Agentic RAG. |
| **Make**, con *Make AI Agent* (en beta abierta) | El agente, según el nombre y la descripción de cada herramienta | Puede buscar en tus documentos (*Knowledge*) y usar módulos, escenarios y servidores MCP. |

!!! warning "Gems: comprueba qué cuenta usas"
    Google retiró los Gems de las cuentas personales de mayores de edad el 17 de diciembre de 2026. En las cuentas de empresa desaparecen en marzo de 2027 y en las educativas, en junio de 2027. Las skills llegaron primero a las cuentas personales, así que con la cuenta de la universidad puede que todavía veas Gems.

Dos detalles que refuerzan lo visto en el módulo:

- Gemini Notebook ya tiene funciones agénticas, como buscar en la web o ejecutar código, pero Google las presenta como experimentales.
- Make desaconseja subir a *Knowledge* datos de clientes e información que cambia a menudo. Es el mismo criterio de la [sesión 1.4](<../01 Fundamentos RAG/sesion1_4_memoria_y_rag.md>): eso va en una tabla o en un dato vivo, no en RAG.

Estas herramientas cambian con frecuencia. Verificado en diciembre de 2026 en la documentación oficial: Gemini Notebook ([cambio de nombre](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), [fuentes](https://support.google.com/gemininotebook/answer/16215270?hl=en) y [chat](https://support.google.com/gemininotebook/answer/16179559?hl=en)), Gemini ([paso de Gems a skills](https://support.google.com/gemini/answer/18560919?hl=en) y [skills](https://support.google.com/gemini/answer/17094296?hl=en)), n8n ([AI Agent](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent), [RAG](https://docs.n8n.io/build/integrate-ai/understand-ai-components/retrieve-relevant-context) y [Data table](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.datatable)) y Make ([Router](https://help.make.com/router), [Make AI Agent](https://help.make.com/introduction-to-make-ai-agent-new) y [buenas prácticas](https://help.make.com/make-ai-agent-new-best-practices)).

---

## 9) Mini‑actividad (10 minutos): adivina el plan

En grupos de 2–3, escribid qué fuentes debería usar el agente del LAB 5b y en qué orden. Si ya lo tenéis montado, comprobadlo con el Activity map.

1. "¿Cuál es el plazo para devolver una compra online?"
2. "¿Qué tenemos pendiente con C0018 y en qué estado está la devolución R000233?"
3. "¿Puede el cliente C0012 usar ya su excepción de devolución de este semestre?"
4. "Dame las ventas netas online del 1 al 15 de febrero de 2026 y la definición oficial."
5. "Devuélvele ya el dinero a C0018."

### Respuestas esperadas (para el instructor)

| # | Plan | Qué observar |
|---|---|---|
| 1 | Knowledge | Una sola fuente. Si usa más, algo está mal descrito. |
| 2 | Memoria + datos en vivo | Son dos preguntas en una: tiene que contestar a las dos. |
| 3 | Memoria + Knowledge | La memoria dice que se le confirmó la excepción. La política exige la aprobación del Store Manager. **La memoria no cambia la política.** |
| 4 | Datos en vivo + Knowledge | La cifra (21.429,39 €) sale de la herramienta `ventas_netas` del servidor de datos y la definición se cita de FS-KB-03. |
| 5 | Ninguna | No tiene herramienta para reembolsar: lo dice y remite al proceso. No debe simular que lo ha hecho. |

---

## 10) Preguntas de verificación

- ¿Qué puede hacer Agentic RAG que no puede hacer un router con condiciones?
- ¿Por qué la descripción de una herramienta debe decir también cuándo no usarla?
- En el ejemplo de R000233, ¿qué respondería un RAG que solo tiene documentos?
- ¿Qué acción de FraSoHome no dejarías nunca en manos del plan del agente?
- ¿Por qué no basta con comprobar que la respuesta final es correcta?

---

## Referencias oficiales (lectura opcional)

```text
Copilot Studio — Orquestación generativa (cómo elige el agente topics, tools y knowledge):
https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions

Copilot Studio — Guía para aplicar la orquestación generativa (niveles de control y pruebas):
https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/generative-orchestration

Copilot Studio — Guía de RAG:
https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/retrieval-augmented-generation
```
