# Sesión 1.1 — Qué es RAG y cómo funciona

> **Bloque**: Sesión 1 — *Del documento al índice*  
> **Idea que te llevas**: un sistema RAG son dos procesos distintos. Uno prepara el conocimiento y otro responde. Casi todos los fallos se entienden mejor si sabes en cuál de los dos ocurren.

---

## 1) Objetivos

Al terminar este bloque sabrás:

1. Explicar qué problema resuelve RAG y cuál no.
2. Separar el **proceso de indexación** del **proceso de consulta**.
3. Decidir entre RAG, contexto largo, ajuste fino (*fine-tuning*) y herramientas.
4. Reconocer los tipos de RAG que veremos en el módulo.

---

## 2) El problema: el modelo no conoce tu empresa

Un modelo de lenguaje ha aprendido de textos públicos hasta una fecha. No sabe cuál es el plazo de devolución de **FraSoHome**, nuestra cadena ficticia de muebles. Si se lo preguntas, puede responder con un plazo que suena bien y es falso.

**RAG** (*Retrieval Augmented Generation*, generación aumentada con recuperación) cambia el orden: primero **busca** en tus documentos y después **redacta** con lo que ha encontrado.

| Pieza | Qué aporta | Quién la controla |
|---|---|---|
| **Modelo** | Comprensión y redacción | El proveedor |
| **Conocimiento** | Políticas, manuales, definiciones, con versión y dueño | Tu organización |

Esta separación tiene una consecuencia práctica: cuando cambia la política, se actualiza el documento. No hay que entrenar ningún modelo.

---

## 3) Los dos procesos

```mermaid
flowchart LR
  subgraph I[Indexación: antes de que nadie pregunte]
    direction LR
    F[Fuentes] --> E[Extracción y limpieza] --> C[Chunking] --> V[Embeddings] --> X[(Índice)]
  end
  subgraph Q[Consulta: en cada pregunta]
    direction LR
    P[Pregunta] --> R[Recuperación] --> S[Selección y orden] --> G[Generación] --> A[Respuesta con citas]
  end
  X --> R
```

- **Indexación**. Se hace una vez por documento y se repite cuando cambia. Aquí se decide **qué se podrá encontrar**.
- **Consulta**. Se hace en cada pregunta. Aquí se decide **qué se encuentra y qué se responde**.

> El modelo solo ve los fragmentos que le llegan. Si la recuperación falla, el mejor modelo del mercado redactará muy bien una respuesta incompleta.

### Dónde mirar cuando algo falla

| Síntoma | Proceso sospechoso | Bloque |
|---|---|---|
| El dato está en el documento, pero nunca aparece | Indexación | 1.2, 1.3 |
| Aparece un fragmento parecido, pero no el correcto | Recuperación | 2.1 |
| El fragmento es correcto y la respuesta no | Generación | 2.2 |
| Responde con una versión antigua | Metadatos y gobierno | 2.1, 2.5 |

---

## 4) Cuándo usar RAG y cuándo no

| Opción | Encaja cuando… | No encaja cuando… |
|---|---|---|
| **Instrucciones** | La información es corta y se necesita siempre | Son decenas de páginas |
| **Contexto largo** (pegar el documento entero) | Es un documento, una vez | Hay muchos documentos o muchas consultas: pagas el texto completo en cada pregunta |
| **RAG** | Hay muchos documentos y cada pregunta usa una parte pequeña | La respuesta exige leerlo todo o hacer cálculos |
| **Ajuste fino** | Quieres cambiar el estilo o el formato | Quieres que aprenda datos que cambian |
| **Herramienta** (consulta a un sistema) | El dato cambia cada día: stock, estado de un pedido | El dato es texto estable |

Tres preguntas de FraSoHome para distinguirlas:

- *"¿Qué plazo hay para devolver una compra online?"* → **RAG**. Está escrito en la política.
- *"¿Cuántas ventas netas hubo ayer?"* → **Herramienta**. Hay que calcularlo con datos.
- *"¿Cuántas políticas mencionan al Store Manager?"* → **RAG clásico falla**. Recupera unos pocos fragmentos y aquí hay que revisarlos todos.

---

## 5) Tipos de RAG

| Tipo | Qué añade | Bloque |
|---|---|---|
| **Básico** | Busca por significado y responde | 1.3 y 1.4 |
| **Híbrido** | Combina significado y palabras exactas, y reordena | 2.1 |
| **Conversacional** | Usa los turnos anteriores para entender la pregunta | 2.2 |
| **Multimodal** | Busca también en imágenes | 1.4 |
| **Con grafo** | Sigue las relaciones entre temas de varios documentos | 2.1 |
| **Agéntico** | Decide si busca, dónde y cuántas veces | 2.3 |

No son niveles que haya que ir superando. Un RAG híbrido bien ajustado resuelve muchas preguntas de empresa con menos coste que uno agéntico.

---

## 6) Qué pedir a una herramienta no-code de RAG

Antes de elegir producto, conviene saber qué decisiones te deja tomar. Estas son las que importan:

- **Fuentes**: ¿qué formatos y conexiones admite?, ¿se actualizan solas?
- **Chunking**: ¿puedes elegir cómo se corta y verlo antes de indexar?
- **Búsqueda**: ¿solo por significado o también por palabras?, ¿se puede reordenar?
- **Metadatos**: ¿puedes filtrar por versión, área o país?
- **Prueba**: ¿puedes ver los fragmentos recuperados sin pasar por el modelo?
- **Citas y registros**: ¿sabes de dónde salió cada respuesta?
- **Salida**: ¿puedes exportar lo que construyes o quedas atado?

Cuanto más automática es una herramienta, menos de estas decisiones ves. Es cómodo hasta el día en que falla. En los laboratorios usaremos una que las deja a la vista.

---

## 7) Actividad (6 minutos)

Clasifica cada pregunta: **instrucciones, RAG o herramienta**.

1. ¿Qué significa el código de devolución R04?
2. ¿Queda stock del sofá Liria en Madrid?
3. ¿Qué tono debe usar el asistente con el cliente?
4. ¿Qué beneficios tiene un cliente Oro?
5. ¿En qué estado está la devolución R000233?

??? success "Respuestas"
    1. RAG: está en la política de devoluciones. 2. Herramienta: cambia cada día. 3. Instrucciones: se necesita siempre. 4. RAG: está en la guía de fidelización. 5. Herramienta: es un dato vivo.

---

## 8) Preguntas de verificación

- ¿Por qué cambiar de modelo no arregla un fallo de recuperación?
- ¿Qué parte del trabajo se repite cuando cambia un documento?
- ¿Por qué RAG no es buena opción para contar o sumar?

---

## Lecturas

- [Patrones RAG vs. Agentes en el Desarrollo de Soluciones de IA Generativa](https://www.linkedin.com/pulse/patrones-rag-vs-agentes-en-el-desarrollo-de-soluciones-antonio-soto-4puuf), en Dataging.
- *La IA Real*, capítulo 6: por qué el contexto de una empresa es más que RAG.

**Siguiente**: [1.2 Fuentes, extracción y limpieza](sesion1_2_fuentes_extraccion_limpieza.md)
