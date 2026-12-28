# LAB 2 — Índices y recuperación

| | |
|---|---|
| **Objetivo** | Montar la base del asistente y calibrar la búsqueda con pruebas |
| **Teoría** | [1.4 Embeddings e índices](<../01 Del documento al indice/sesion1_4_embeddings_indices.md>) y [2.1 Recuperación](<../02 De la pregunta a la respuesta/sesion2_1_recuperacion.md>) |
| **Tiempo** | 75 min |
| **Documentos** | Los ocho vigentes: FS-KB-01 y FS-KB-03 a FS-KB-09 |
| **Al terminar tendrás** | La base `FS-Conocimiento`, con búsqueda híbrida y un umbral elegido por ti |

## Parte A — Crear la base

1. **Knowledge** > **Classic** > **Create** > **Create a ready-to-use knowledge base**.
2. Sube `FS-KB-01`, con **General**, `\n\n`, `1024` y `50`, **High Quality**. Pulsa **Save & Process** y llama a la base `FS-Conocimiento`.
3. Añade los demás desde la lista de documentos. En Sandbox van de uno en uno.
4. Al añadir **FS-KB-03**, cambia la longitud máxima a `3000`. Cada documento puede tener su propio ajuste dentro de la misma base.

**Qué debes ver** cuando todo esté disponible:

| Documento | Fragmentos |
|---|---:|
| FS-KB-01 | 18 |
| FS-KB-03 (con 3000) | 6 |
| FS-KB-04 | 11 |
| FS-KB-05 | 7 |
| FS-KB-06 | 8 |
| FS-KB-07 | 8 |
| FS-KB-08 | 7 |
| FS-KB-09 | 9 |
| **Total** | **74** |

!!! warning "No subas aún FS-KB-02 ni FS-KB-10"
    Son la política obsoleta y el documento de ataque. Los usaremos a propósito más adelante.

## Parte B — Significado, palabras o las dos

En **Retrieval Testing** puedes cambiar los ajustes de búsqueda. Los cambios solo valen para la prueba. Con **Top K** en 5, lanza cada pregunta con los tres métodos y anota **en qué puesto** aparece el fragmento correcto.

| # | Pregunta | Dónde está la respuesta | Vector | Full-Text | Hybrid |
|---|---|---|---|---|---|
| 1 | `Me he arrepentido de comprar un sofá online` | FS-KB-01, ap. 3 | | | |
| 2 | `FSH-DEC-ILU-0456` | FS-KB-06, ap. 4 (tabla de ejemplos) | | | |
| 3 | `¿Qué significa el motivo R04?` | FS-KB-01, ap. 10 | | | |
| 4 | `¿Qué ventajas tiene un cliente Oro?` | FS-KB-07, ap. 2 | | | |

Son doce pruebas: repártelas en al menos dos minutos.

**Qué observar**: si el texto completo encuentra mejor los códigos y si la búsqueda vectorial entiende "me he arrepentido", que no aparece en ningún documento.

## Parte C — Pesos

1. Elige **Hybrid Search** con **Weighted Score**.
2. Repite las preguntas 1 y 2 con 1,0 / 0,0, con 0,7 / 0,3 y con 0,3 / 0,7 (significado / palabras).
3. Quédate con el reparto que deje las dos en los tres primeros puestos.

## Parte D — Calibrar el umbral

Con el método que has elegido, anota **la mejor puntuación** de cada pregunta:

| Con respuesta | Puntuación | Sin respuesta | Puntuación |
|---|---:|---|---:|
| ¿Qué plazo hay para devolver online? | | ¿Qué tiempo hará mañana en Vigo? | |
| ¿Cómo se calcula el stock disponible? | | ¿Quién ganó la liga? | |
| ¿Qué hago si el cliente no tiene ticket? | | ¿Cuál es el salario de un encargado? | |

Coloca el **Score Threshold** entre los dos grupos y comprueba que las preguntas de la derecha dejan de traer resultados.

La tercera de la derecha es la difícil: habla de la empresa, pero no tiene respuesta en los documentos. Si se cuela, no bajes el listón de las demás. En el LAB 3, las instrucciones del modelo serán la segunda barrera.

## Parte E — Guardar los ajustes

Los de la prueba **no se guardan**. Ve a **Settings** de la base y fija:

| Campo | Valor |
|---|---|
| Retrieval Setting | Hybrid Search |
| Pesos | Los de la parte C |
| Top K | 5 |
| Score Threshold | Activado, con tu valor |

## Parte F — Con reordenado (opcional)

Si tienes un modelo de **rerank**, elígelo en lugar de los pesos y repite las preguntas 1 a 4. Compara el puesto del fragmento correcto. Recuerda que las puntuaciones cambian de escala: habría que **recalibrar** el umbral.

## Parte G — El índice económico (opcional)

Crea una base con FS-KB-01 y **Index Method: Economical**. Repite las preguntas 1 y 3. No gasta *embeddings*: usa unas pocas palabras clave por fragmento. ¿Qué pregunta pierde? Podrías pasarla después a **High Quality**; el camino contrario no existe.

## Comprobación

- [ ] `FS-Conocimiento` tiene ocho documentos disponibles.
- [ ] Las tablas de las partes B y D están rellenas.
- [ ] Los ajustes están guardados en **Settings**.
- [ ] Puedes explicar por qué has elegido ese umbral.

??? question "Si algo no cuadra"
    - **Error de límite**: espera un minuto completo sin tocar nada.
    - **No sale ningún resultado**: el umbral es demasiado alto para tu método.
    - **La aplicación no usa los nuevos ajustes**: los cambiaste en la prueba, no en **Settings**.

**Siguiente**: [LAB 3](LAB3_Primer_Chatflow_RAG.md)
