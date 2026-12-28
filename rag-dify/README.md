---
brain:
  tipo: curso
  titulo: "RAG sin código con Dify"
  temas: [arquitectura-de-rag-en-produccion, riesgo-y-gobierno-de-agentes-autonomos]
  estado: "borrador"
  fecha_prevista: 2027-03-08
  evento: "Máster en IA Generativa No-Code (UCM), 3ª edición, módulo 11"
  comunidad: ""
  url: ""
  video: ""
  area_mvp: ""
  asistentes:
---

# RAG sin código con Dify

Curso de **RAG** (*Retrieval Augmented Generation*) para personas que no programan. La teoría es independiente de la herramienta; las demos y los laboratorios se hacen con **Dify**, que deja ver y ajustar el chunking, los índices y la recuperación.

Es la versión con Dify del seminario [rag-copilot-studio](../rag-copilot-studio/) y usa el mismo caso, **FraSoHome**.

## Formato

| Parte | Duración | Contenido |
|---|---|---|
| Sesión 1 en directo | 2 h | Del documento al índice: qué es RAG, fuentes, chunking, *embeddings* y bases vectoriales |
| Sesión 2 en directo | 2 h | De la pregunta a la respuesta: recuperación, orquestación, Agentic RAG, evaluación, seguridad y operación |
| Vídeos grabados | 8 vídeos de 8 a 14 min, más uno extra | Una demo por laboratorio |
| Laboratorios | 7 h 20 min, más 40 min opcionales | Del entorno a un agente evaluado |
| Proyecto final | — | El mismo método con un caso propio |

## Estructura

| Ruta | Contenido |
|---|---|
| [docs/](docs/index.md) | Todo el material del alumnado. Es la fuente de la web del curso |
| `docs/01 Del documento al indice/` | Teoría de la sesión 1 |
| `docs/02 De la pregunta a la respuesta/` | Teoría de la sesión 2 |
| [docs/03 Videos/](<docs/03 Videos/index.md>) | Lista de vídeos |
| [docs/99 Laboratorios/](<docs/99 Laboratorios/00_indice.md>) | LAB 0 a 7, proyecto final y [mapa de conceptos](<docs/99 Laboratorios/mapa_de_conceptos.md>) |
| [demos/](demos/README.md) | Escaleta de los directos y guiones de los vídeos (para el docente) |
| [materiales/](materiales/) | Conjunto de pruebas, metadatos, FAQ y plantilla de registro |

Los documentos de FraSoHome no se duplican: se descargan de [rag-copilot-studio/materiales](../rag-copilot-studio/materiales/).

## Requisitos

- Navegador y cuenta en [Dify Cloud](https://cloud.dify.ai/). El plan gratuito basta; estudiantes y docentes pueden pedir el educativo.
- Un modelo de razonamiento y otro de *embeddings*. Para el LAB 6, también uno de *rerank*.
- No se instala nada ni se escribe código.

## Ver la web en local

```bash
pip install "mkdocs>=1.6,<2" "mkdocs-material>=9,<10" pymdown-extensions
mkdocs serve
```

El workflow [webs-cursos.yml](../.github/workflows/webs-cursos.yml) publica la web con cada push a `main`.

## Lecturas

- [Patrones RAG vs. Agentes en el Desarrollo de Soluciones de IA Generativa](https://www.linkedin.com/pulse/patrones-rag-vs-agentes-en-el-desarrollo-de-soluciones-antonio-soto-4puuf) (Dataging)
- [Del Prompt Engineering al Context Engineering](https://www.linkedin.com/pulse/del-prompt-engineering-al-context-la-evoluci%C3%B3n-antonio-soto-satrf) (Dataging)
- *La IA Real*, capítulo 6

## Vigencia

Funciones, límites y nombres de Dify verificados en su documentación oficial en **diciembre de 2026** (`verificado: 2026-12`). Las bases de conocimiento de tipo *Agent* están en beta. Repasa el LAB 0 y el LAB 6 antes de cada edición.
