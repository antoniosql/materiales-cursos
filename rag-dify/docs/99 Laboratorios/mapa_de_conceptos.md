# Mapa de conceptos: de la teoría a Dify

En la teoría usamos nombres generales. Aquí tienes cómo se llama cada concepto en **Dify**, dónde se explica y dónde se practica. Las filas sin laboratorio se ven en un vídeo o quedan como referencia.

*Verificado con la documentación oficial de Dify Cloud en diciembre de 2026.*

## Bases de conocimiento

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Base con control manual | **Classic knowledge base** | Tú decides corte, índice y búsqueda | 1.3, 1.4 | LAB 1 y 2 |
| Base que se organiza sola | **Agent knowledge base** (beta) | Un modelo corta, resume y relaciona | 1.3 (5.4), 2.1 (8) | LAB 6 |
| Pasar de una a otra | **Upgrade** | Crea una base agéntica nueva; no hay vuelta atrás | 1.3 | — |
| Base externa | **External knowledge base** y **External Knowledge API** | Consulta un buscador que ya tienes | 1.2 | — |
| Canalización | **Knowledge Pipeline** | Fuente, extractor, troceador y base en un lienzo | 1.2 | LAB 7 |
| Permisos de la base | **Permissions** | Quién del espacio de trabajo puede verla | 2.5 | — |

## Fuentes y preparación

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Archivo | **Import from file** | Sube documentos | 1.2 | LAB 1 |
| Documento en línea | **Notion** y otras fuentes | Importa páginas conectadas | 1.2 | — |
| Web | **Website crawl** (Firecrawl, Jina Reader…) | Rastrea páginas, con límite, profundidad y rutas | 1.2 | — |
| Unidad en la nube | **Online drive** | Importa archivos de una unidad | 1.2 | — |
| Sincronización | **Sync policy** (base agéntica) | Cada cuánto se actualiza una fuente | 1.2, 2.5 | — |
| Extractor | **Doc Extractor**, **Dify Extractor**, Unstructured | Convierte el archivo en texto | 1.2 | LAB 7 |
| Limpieza | **Text Pre-processing Rules** | Espacios, URL y correos | 1.2 | LAB 1 |

## Chunking

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Fragmento | **Chunk** | Unidad que se busca y se devuelve | 1.3 | LAB 1 |
| Separador | **Delimiter** | Marca por la que se corta | 1.3 | LAB 1 |
| Longitud máxima | **Maximum chunk length** | Tope en caracteres | 1.3 | LAB 1 |
| Solapamiento | **Chunk overlap** | Texto repetido entre vecinos | 1.3 | LAB 1 |
| Un nivel | **General** | Se busca y se entrega el mismo fragmento | 1.3 | LAB 1 y 2 |
| Dos niveles | **Parent-child** | Se busca el hijo y se entrega el padre | 1.3 | LAB 1 |
| Padre por apartado o completo | **Paragraph** / **Full Doc** | Tamaño del padre. *Full Doc* solo procesa los primeros 10.000 *tokens* | 1.3 | LAB 1 |
| Parejas | **Q&A** | Se busca por la pregunta | 1.3 | LAB 7 |
| Vista previa | **Preview Chunk** | Ver el corte antes de indexar | 1.3 | LAB 1 |
| Resumen | **Summary**, **Summary Auto-Gen** | Descripción que también se busca | 1.3 | LAB 1 (extra) |
| Desactivar | **Enable / Disable** | Quita de la búsqueda sin borrar | 1.3, 2.5 | LAB 6 |

## Índice y búsqueda

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Índice con vectores | **High Quality** | Usa un modelo de *embeddings* | 1.4 | LAB 2 |
| Índice de palabras clave | **Economical** (**Inverted Index**) | Diez palabras clave por fragmento, sin *tokens* | 1.4 | LAB 2 (extra) |
| Modelo de *embeddings* | **Embedding Model** | Convierte texto en vectores | 1.4 | LAB 0 y 2 |
| Imágenes | Modelos con etiqueta **Vision** | Buscar texto e imagen en el mismo espacio | 1.2, 1.4 | — |
| Por significado | **Vector Search** | Fragmentos cercanos | 2.1 | LAB 2 |
| Por palabras | **Full-Text Search** | Coincidencia de términos | 2.1 | LAB 2 |
| Combinada | **Hybrid Search** | Las dos a la vez | 2.1 | LAB 2 |
| Pesos | **Weighted Score** | Reparto entre significado y palabras | 2.1 | LAB 2 |
| Reordenado | **Rerank Model** | Un modelo reordena los candidatos | 2.1 | LAB 2 (extra) y 6 |
| Cuántos | **Top K** | Máximo de fragmentos | 2.1 | LAB 2 |
| Exigencia | **Score Threshold** | Nota mínima | 2.1 | LAB 2 |
| Metadatos | **Metadata**, **Metadata Filtering** | Etiquetas para filtrar, en manual o automático | 2.1 | LAB 4 |
| Varias bases | **Multi-path retrieval** | Busca en todas y reordena | 2.1 | LAB 6 |
| Profundidad | **Fast / Deep / Research** | Hasta dónde investiga una base agéntica | 2.1 | LAB 6 |
| Grafo | **Knowledge graph** | Temas y relaciones entre fragmentos | 2.1 | LAB 6 |

## Aplicaciones y flujo

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Generador | **Text Generator** | Una entrada, una salida | 2.2 | — |
| Asistente simple | **Chatbot** | *Prompt* y base clásica | 2.2 | — |
| Flujo conversacional | **Chatflow** | Se ejecuta en cada mensaje | 2.2 | LAB 3 |
| Flujo de trabajo | **Workflow** | Una ejecución, a mano o con un disparador (**Trigger**) | 2.2 | — |
| Recuperación | **Knowledge Retrieval** / **Agent Knowledge Retrieval** | Nodo de búsqueda para cada tipo de base | 2.1, 2.2 | LAB 3 |
| Modelo | **LLM** (con **Context**) | Redacta con lo recuperado | 2.2 | LAB 3 |
| Condición | **IF/ELSE** | Decide con datos exactos | 2.2 | LAB 3 |
| Clasificador | **Question Classifier** | Decide con un modelo | 2.2 | LAB 4 |
| Extraer datos | **Parameter Extractor** | Saca campos de una frase | 2.2 | — |
| Repetir | **Iteration**, **Loop** | Por elemento o hasta una condición | 2.2 | — |
| Persona | **Human Input** | Pausa y pide una decisión | 2.2, 2.3 | LAB 4 (extra) |
| Sistemas externos | **HTTP Request**, **Tool** | Consulta o actúa fuera | 2.2, 2.3 | — |
| Transformar | **Code**, **Template**, **Variable Aggregator**, **List Operator** | Preparan datos | 2.2 | — |
| Final | **Answer** (Chatflow), **Output** (Workflow) | Lo que se devuelve | 2.2 | LAB 3 |
| Variables | De entrada, de nodo, **Conversation**, **Environment** | Datos que circulan por el flujo | 2.2 | LAB 3 |
| Memoria de la conversación | **Memory** en el nodo LLM | Turnos anteriores | 2.2 | LAB 3 (extra) |
| Citas | **Citations and Attributions** | Enlazan la respuesta y el fragmento | 2.2 | LAB 3 |
| Respuesta fijada | **Annotation Reply** | Devuelve una respuesta aprobada | 2.2 | LAB 5 |
| Filtro de contenido | **Content Moderation** | Bloquea entradas o salidas | 2.5 | — |

## Agentes

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Agente | **Agent** (nuevo) | Trabaja solo o como paso de un flujo | 2.3 | LAB 6 |
| Agente anterior | **Agent** (*legacy*) y nodo clásico | Modelo con herramientas y estrategia | 2.3 | — |
| Agente externo | **External agent** (A2A) | Uno que se ejecuta fuera | 2.3 | — |
| Estrategia | **Function Calling**, **ReAct** | Cómo decide el nodo clásico | 2.3 | — |
| Procedimiento | **Skill** | Instrucciones para una tarea concreta | 2.3 | — |
| Archivo de apoyo | **Files** | Documento que lee entero | 2.3 | — |
| Límite de llamadas | **Call limit per run** | Máximo por herramienta | 2.3 | — |
| Conexión estándar | **MCP** | Usar herramientas o publicarse como una | 2.3 | — |

## Calidad y operación

| Concepto | En Dify | En una frase | Teoría | Práctica |
|---|---|---|---|---|
| Prueba sin modelo | **Retrieval Testing** | Ver qué fragmentos vuelven | 2.4 | LAB 1 y 2 |
| Pregunta de oro | **Golden question** (base agéntica) | Debe pasar siempre | 2.4 | LAB 6 |
| Caso fallido | **Bad case** (base agéntica) | Fallo con su causa | 2.4 | LAB 6 |
| Repetir pruebas | **Evaluation** (base agéntica) | Pasa todas las de oro | 2.4 | LAB 6 |
| Duplicados y conflictos | **Tidy** (base agéntica) | Detecta copias y contradicciones | 2.5 | LAB 6 |
| Variables de una ejecución | **Variable Inspector** | Qué recibió cada paso | 2.4 | LAB 3 |
| Registros | **Logs** | Conversaciones reales | 2.4 | LAB 5 |
| Métricas | **Monitoring** | Mensajes, personas y *tokens* | 2.4, 2.5 | LAB 5 |
| Trazas externas | Langfuse, LangSmith, Opik… | Observabilidad avanzada | 2.4 | — |
| Versiones | **Version Control** | Publicar, nombrar y volver | 2.5 | LAB 5 |
| Exportar | **App package** y **DSL** | El diseño, sin los documentos | 1.1, 2.5 | LAB 7 |
| Publicar | **Web app**, **API**, **Embed**, **MCP Server** | Formas de ofrecer el asistente | 2.5 | LAB 3 |
| Modelos | **Model Provider**, **Default Models** | De dónde salen los modelos | 1.4 | LAB 0 |
| Cuotas | **AI credits**, **App runs**, límites por minuto | Lo que incluye tu plan | 2.5 | LAB 0 |

## Referencias oficiales

- [Bases de conocimiento: los dos tipos](https://docs.dify.ai/en/cloud/use-dify/knowledge/overview)
- [Ajustes de fragmentos](https://docs.dify.ai/en/cloud/use-dify/knowledge/create-knowledge/chunking-and-cleaning-text)
- [Índice y recuperación](https://docs.dify.ai/en/cloud/use-dify/knowledge/create-knowledge/setting-indexing-methods)
- [Conceptos clave](https://docs.dify.ai/en/learn/key-concepts)
- [Precios y límites](https://dify.ai/pricing)
