# Sesión 2.3 — Agentic RAG

> **Bloque**: Sesión 2 — *De la pregunta a la respuesta*  
> **Idea que te llevas**: en RAG clásico tú decides el camino. En Agentic RAG lo decide el modelo, con las opciones que tú le das. Ganas flexibilidad y pierdes previsibilidad.

---

## 1) Objetivos

1. Explicar qué decide un agente que un flujo no puede decidir.
2. Describir bien las bases y herramientas para que el agente elija.
3. Reconocer cuándo **no** conviene.
4. Saber qué revisar en el camino, además de la respuesta.

---

## 2) De un paso fijo a un ciclo

```mermaid
flowchart LR
  P[Pregunta] --> D{¿Qué necesito?}
  D -->|Documentos| B1[Base de políticas]
  D -->|Documentos| B2[Base de KPI]
  D -->|Dato vivo| T[Herramienta]
  B1 --> E{¿Es suficiente?}
  B2 --> E
  T --> E
  E -->|No| D
  E -->|Sí| R[Respuesta]
```

El agente toma cuatro decisiones: **si** busca, **dónde**, **con qué palabras** y **cuándo parar**.

| | RAG clásico | Con rutas (clasificador) | Agéntico |
|---|---|---|---|
| ¿Quién decide la fuente? | Está fija | Tus categorías | El modelo |
| Número de búsquedas | Una | Una por ruta | Las que necesite |
| Previsibilidad | Alta | Alta | Menor |
| Coste por pregunta | Bajo | Bajo | Variable |
| Pregunta típica | "¿Qué plazo hay?" | "Devoluciones o KPI" | "Compara lo que dicen el manual y la política" |

---

## 3) Cómo razona un agente

Dos estrategias habituales:

- **Llamada a funciones** (*function calling*): el modelo está entrenado para pedir una herramienta con sus parámetros. Es la opción normal con modelos recientes.
- **ReAct** (razonar y actuar): escribe en texto qué piensa, qué hace y qué observa, y repite. Sirve con modelos sin llamada a funciones y se lee con facilidad.

En los dos casos hacen falta límites: un **máximo de pasos** y un máximo de llamadas por herramienta. Un agente sin límites puede dar vueltas y gastar.

---

## 4) La descripción es el interruptor

El agente no ve el contenido de tus bases. Elige por su **nombre y descripción**.

| ❌ No ayuda | ✅ Ayuda |
|---|---|
| "Documentos de FraSoHome" | "Úsala para plazos, excepciones y reembolsos de devoluciones. No la uses para fórmulas de KPI ni para ventas." |

Escribe **cuándo usarla y cuándo no**, y evita que dos bases se describan igual.

### ¿Una base o varias?

- **Varias bases separadas** cuando cada una tiene su tema y su público.
- **Una búsqueda conjunta** cuando la respuesta puede estar en cualquiera.

### ¿Base, archivo o procedimiento?

| Le das… | Cuándo |
|---|---|
| **Base de conocimiento** | Mucho contenido, y cada pregunta usa una parte |
| **Archivo** | Un documento breve que debe leer entero, como una plantilla |
| **Procedimiento** (*skill*) | Una forma de hacer una tarea paso a paso |
| **Herramienta** | Un dato vivo o una acción |

---

## 5) Herramientas y conexiones

Un agente puede usar herramientas ya hechas, una API de la empresa, otro flujo publicado o servidores **MCP** (*Model Context Protocol*), un estándar para conectar asistentes con sistemas. También funciona al revés: tu asistente puede ofrecerse como herramienta a otros. Y un flujo puede encargar un paso a un **agente externo**, construido y alojado en otro sitio; en ese caso solo controlas el encargo y el tiempo de espera, no lo que hace por dentro.

Cada herramienta amplía lo que el agente puede hacer, y también lo que puede hacer mal. Empieza con las de **solo lectura**.

### Tres niveles de control

| Nivel | Cuándo | En FraSoHome |
|---|---|---|
| **Fijo** | El orden es obligatorio o hay un cálculo exacto | Calcular la tasa de devolución |
| **Con aprobación** | Hay consecuencias | Conceder una excepción a un cliente Oro |
| **Libre** | Consultas de lectura y bajo riesgo | Combinar política y manual |

Se pueden mezclar: un flujo fijo con un agente encargado de **un solo paso**.

---

## 6) Cuándo no usarlo

- Todas las preguntas se responden con los mismos documentos.
- Necesitas el mismo recorrido siempre, por ejemplo por una auditoría.
- El coste o la espera tienen un límite estricto.
- Todavía no sabes si tu recuperación básica funciona.

> Un agente sobre una mala base no la corrige: busca mal más veces.

Un RAG agéntico es más difícil de auditar que un flujo fijo. Si no puedes ver qué buscó y qué encontró, no lo pongas en producción.

---

## 7) Fallos típicos

| Síntoma | Causa probable | Qué cambiar |
|---|---|---|
| Responde sin buscar | Usa su conocimiento general | Instrucción explícita y mejor descripción |
| Busca en la base equivocada | Descripciones vagas o solapadas | Añadir "no la uses para…" |
| Repite la misma búsqueda | No encuentra o no sabe parar | Límite de pasos y revisar la base |
| Contesta media pregunta | Paró antes de tiempo | Pedir que compruebe todas las partes |

Evalúa dos cosas: **la respuesta** y **el camino**. Una respuesta correcta sacada de la fuente equivocada fallará cuando cambie el dato.

---

## 8) Actividad (5 minutos)

¿Clásico, con rutas o agéntico?

1. "¿Qué plazo tengo para devolver en tienda?"
2. Un asistente que atiende devoluciones y fidelización, con reglas distintas.
3. "¿Qué diferencias hay entre la política y el manual de tienda al reembolsar un pago mixto?"
4. "¿Qué significa stock disponible?"

??? success "Orientación"
    1. Clásico. 2. Con rutas. 3. Agéntico o búsqueda en profundidad: hay que leer dos fuentes y compararlas. 4. Clásico.

---

## 9) Preguntas de verificación

- ¿Qué decide un agente que no decide un clasificador?
- ¿Por qué la descripción debe decir también cuándo no usar la base?
- ¿Qué necesitas poder ver antes de llevar un agente a producción?

## Lecturas

- [El presente y futuro de la IA Generativa: Explorando el poder de los Agentes](https://www.linkedin.com/pulse/el-presente-y-futuro-de-la-ia-generativa-explorando-poder-soto-itovf), en Dataging.
- [Del Prompt Engineering al Context Engineering](https://www.linkedin.com/pulse/del-prompt-engineering-al-context-la-evoluci%C3%B3n-antonio-soto-satrf), en Dataging.

**Siguiente**: [2.4 Evaluación y mejora](sesion2_4_evaluacion_mejora.md) · **Práctica**: [LAB 6](<../99 Laboratorios/LAB6_Agentic_RAG.md>)
