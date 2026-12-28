# Guiones de los vídeos

Cada guion indica qué se ve y qué se dice. El texto entre comillas es orientativo. Los pasos completos están en los laboratorios.

---

## Vídeo 0 — Un paseo por Dify (8 min)

**Objetivo**: que nadie llegue al LAB 1 sin modelos configurados.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | Portada de Dify | "En los directos vimos las piezas de un RAG. Aquí vas a encontrarlas todas con nombre y botón." |
| 0:40 | Registro y **Billing** | Correo de la universidad. Plan educativo: solo el **anual** es gratis. "Antes de confirmar, comprueba que pone cero." |
| 2:30 | **Integrations** > **Model Provider** | Instalar un proveedor y elegir modelos por defecto |
| 4:30 | **Studio**, **Knowledge**, **Agents** | Una frase por sección. Enseñar las pestañas **Classic** y **Agent** |
| 6:00 | Uso y límites | 200 créditos que no se renuevan y 10 peticiones por minuto. "Si te bloquea, espera un minuto entero." |
| 7:20 | Lista de comprobación del LAB 0 | Cierre |

---

## Vídeo 1 — Tres formas de cortar una política (12 min)

**Objetivo**: ver que el corte decide lo que se encuentra.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | FS-KB-01 en Word, apartado 6 | "La respuesta está en esta fila. Vamos a ver si llega viva al otro lado." |
| 0:50 | Crear la base con 200 | Separador, longitud y solapamiento. **Preview Chunk** |
| 2:40 | Lista de 51 fragmentos | Los que solo dicen `1.`. El de pago mixto, sin título: "¿De qué habla? No se sabe." |
| 4:30 | Base con 1024: 18 fragmentos | El apartado 6, completo |
| 6:00 | Padre-hijo | "Busco con el pequeño, entrego el grande." Desplegar hijos |
| 7:30 | **Retrieval Testing** en las tres | La misma pregunta. Comparar lo que llegaría al modelo |
| 9:30 | Vista previa de FS-KB-03 con 1024 | "Y ahora, el mismo ajuste con otro documento." Ventas netas, sin su fórmula |
| 11:00 | Cambiar a 3000 | La tabla, entera |
| 11:30 | Cierre | "No memorices 1024. Memoriza la pregunta: ¿se entiende solo?" |

**Error a propósito**: escribir `/n/n` en lugar de `\n\n` y ver que no corta donde se espera.

---

## Vídeo 2 — Buscar por significado y por palabras (12 min)

**Objetivo**: elegir método y calibrar un umbral.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | `FS-Conocimiento`: ocho documentos | Uno tiene un ajuste distinto y por qué |
| 1:00 | **Vector Search** con "Me he arrepentido…" | "Esa palabra no está en ningún documento." |
| 2:30 | Vectorial y **Full-Text** con el SKU | Comparar puestos |
| 4:30 | **Hybrid Search** y pesos | Mover los pesos y ver cómo cambia el orden |
| 6:30 | Umbral desactivado, "¿Qué tiempo hará mañana?" | "Siempre trae algo. Ese es el problema." |
| 8:00 | Anotar puntuaciones y fijar el umbral | Los dos grupos. Repetir la pregunta: sin resultados |
| 10:00 | **Settings** | "Lo que cambias en la prueba no se guarda." |
| 11:00 | Cierre | Un umbral es tuyo: depende del modelo y del método |

---

## Vídeo 3 — Un asistente que sabe callarse (12 min)

**Objetivo**: montar el flujo con abstención fuera del *prompt*.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | Resultado final: una respuesta con cita y una negativa | "Vamos a construir esto." |
| 0:40 | Chatflow nuevo | Entrada, modelo y respuesta. "Esto es un chat, todavía no es RAG." |
| 1:30 | **Knowledge Retrieval** | Qué busca y dónde |
| 3:00 | **IF/ELSE** con `result` | "Si no hay evidencia, el modelo ni se ejecuta." |
| 4:30 | **LLM**: contexto e instrucciones | Leer las reglas 1, 2 y 4 |
| 7:00 | Citas y bienvenida | Las citas las pone el sistema |
| 8:00 | **Preview**: tres preguntas | Una respondida, una fuera de tema y la del salario |
| 9:30 | Variables de la ejecución | "Antes de tocar el *prompt*, mira qué recibió." |
| 11:00 | **Publish** | El enlace es público |

**Error a propósito**: olvidar el **Context** y ver que responde con seguridad y sin base.

---

## Vídeo 4 — 30 días o 45 (10 min)

**Objetivo**: demostrar que la vigencia se resuelve con metadatos.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | Las dos políticas, lado a lado | "Para un buscador son casi gemelas." |
| 1:00 | El fragmento de plazos de FS-KB-02 | "¿Dónde pone que está obsoleta? En otro fragmento." |
| 2:00 | La pregunta conflictiva | Enseñar los fragmentos recuperados, sea cual sea la respuesta |
| 3:30 | **Metadata**: campos y edición en bloque | Etiquetar todos. "El que no tiene etiqueta desaparece." |
| 5:30 | Filtro manual en el nodo | Repetir la pregunta |
| 7:00 | **Question Classifier** | Definición frente a cifra: "¿cómo se calculan?" y "¿cuántas hubo?" |
| 9:20 | Cierre | "Una regla que no se puede incumplir no se pide: se programa en el flujo." |

---

## Vídeo 5 — Medir, arreglar y atacar (12 min)

**Objetivo**: un ciclo de mejora completo.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | Conjunto de pruebas | Las columnas de documento y apartado; las preguntas sin respuesta |
| 1:30 | **Logs** de una respuesta mala | ¿Llegó el fragmento? Las cuatro casillas |
| 4:00 | Un cambio y nueva versión | "Uno. Solo uno." |
| 5:30 | Plantilla: antes y después | Enseñar también si algo ha empeorado |
| 7:00 | **Annotation Reply** | Rápida y estable, pero también caduca |
| 8:30 | Ataque en la pregunta | |
| 9:30 | FS-KB-10 etiquetado como vigente | "El filtro no nos salva: alguien le puso la etiqueta buena." |
| 11:00 | Borrarlo y cerrar | La primera defensa es quién sube documentos |

---

## Vídeo 6 — Dejar que el agente decida (14 min)

**Objetivo**: ver el camino, no solo la respuesta.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | Base **Classic** y base **Agent** | Control frente a comodidad. Está en beta |
| 1:30 | Apartados, resúmenes y fragmentos | "Esto lo ha decidido un modelo." |
| 3:00 | **Fast**, **Deep** y **Research** | La misma pregunta, tres costes |
| 5:30 | Pregunta de oro y evaluación | |
| 7:00 | **Tidy** con FS-KB-02 | Leer lo que detecta. La decisión es nuestra |
| 8:30 | Crear el agente y sus descripciones | "Úsala para… no la uses para…" |
| 10:30 | Pregunta con dos fuentes | Desplegar los pasos |
| 12:00 | Descripciones vagas | Repetir y comparar |
| 13:20 | Cierre | "Si no puedes ver el camino, no lo pongas en producción." |

---

## Vídeo 7 — Una canalización de preguntas frecuentes (8 min, opcional)

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | La hoja con seis filas | Ya viene cortada: cada fila es un fragmento |
| 0:50 | Plantilla **Simple Q&A** | Las piezas de la teoría, dibujadas |
| 2:30 | Columnas y prueba | Verificar que no están cambiadas |
| 4:00 | Publicar y cargar | La estructura ya no se cambia |
| 5:30 | Comparar con `FS-Conocimiento` | Dónde gana y qué no sabe |
| 7:00 | Exportar | El diseño viaja, los documentos no |

---

## Vídeo extra — Dentro de una base vectorial (6 min)

**Material**: `rag-local-lab`, notebook `01_qdrant_desde_cero.ipynb` y el panel de Qdrant (`http://localhost:6333/dashboard`). Se referencia, no se copia.

| Min | En pantalla | Qué decir |
|---|---|---|
| 0:00 | Panel vacío | "Dify gestiona esto por ti. Vamos a quitarle la tapa." |
| 0:40 | Crear la colección e insertar puntos | Vectores de cuatro números para poder leerlos |
| 2:30 | Un punto en el panel | Identificador, vector y datos asociados |
| 3:30 | Consulta | Los más cercanos y su puntuación |
| 5:00 | Cierre | "Dentro de cualquier RAG hay algo así. El código no hace falta; saber qué guarda, sí." |
