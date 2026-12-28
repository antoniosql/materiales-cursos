# LAB 7 — Knowledge Pipeline: preguntas y respuestas (opcional)

| | |
|---|---|
| **Objetivo** | Montar una canalización que indexe una hoja de preguntas frecuentes |
| **Teoría** | [1.2](<../01 Del documento al indice/sesion1_2_fuentes_extraccion_limpieza.md>), apartado 6, y [1.3](<../01 Del documento al indice/sesion1_3_chunking.md>), apartado 5.3 |
| **Tiempo** | 40 min |
| **Fichero** | `FS_FAQ_QA.csv` |

## Paso a paso

1. **Knowledge** > **Classic** > **Create** > **Build a custom knowledge base**.
2. Elige la plantilla **Simple Q&A**. Mira **Details** antes de usarla.
3. En el lienzo, identifica las piezas de la teoría: la fuente de datos, el nodo que extrae las parejas y la base de conocimiento.
4. Abre el nodo de preguntas y respuestas y comprueba los **números de columna**: la pregunta está en la primera del CSV y la respuesta en la segunda. Verifica en la prueba que coinciden; algunas interfaces empiezan a contar en cero.
5. En el nodo de la base, revisa: estructura **Q&A**, índice **High Quality** y tu modelo de *embeddings*.
6. Haz una prueba, corrige lo que falle y pulsa **Publish**.

!!! warning "Antes de publicar"
    La estructura de fragmentos no se puede cambiar después.

7. Añade `FS_FAQ_QA.csv` como documento y espera a que se procese.

**Qué debes ver**: **6 parejas**, una por fila.

## Comparar

En **Retrieval Testing**, lanza estas preguntas aquí y en `FS-Conocimiento`:

1. `¿Y si no trae el ticket?`
2. `¿Se puede devolver un sofá ya montado?`
3. `¿Qué beneficios tiene un cliente Oro?`

Las dos primeras deberían ir mejor aquí, porque se compara pregunta con pregunta. La tercera no está en la hoja: esta base no puede contestarla. Las FAQ **complementan** los documentos, no los sustituyen.

## Exportar

Exporta la canalización como fichero **DSL**. Es un texto que describe todo lo que has montado, sin los documentos. Sirve para guardarlo, compartirlo o repetirlo en otro espacio.

## Para ir más lejos

- Mira la plantilla **Convert to Markdown** y piensa qué documentos de tu empresa mejorarían.
- La plantilla **LLM Generated Q&A** crea las parejas con un modelo. ¿Quién las revisaría?

## Comprobación

- [ ] La base tiene seis parejas y las columnas no están cambiadas.
- [ ] Sabes qué pregunta resuelve mejor cada base.
