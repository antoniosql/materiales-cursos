# Sesión 1.4 — Embeddings, índices y bases vectoriales

> **Bloque**: Sesión 1 — *Del documento al índice*  
> **Idea que te llevas**: un *embedding* convierte el significado en una posición. Buscar por significado es buscar **lo que está cerca**, que no siempre es lo correcto.

---

## 1) Objetivos

1. Entender qué es un *embedding* y cómo se mide la similitud, sin matemáticas avanzadas.
2. Diferenciar el **índice vectorial** del **índice invertido**.
3. Saber qué guarda y qué hace una **base vectorial**.
4. Prever el coste de elegir y cambiar un modelo de *embeddings*.

---

## 2) Del texto a la posición

Un **modelo de embeddings** recibe un texto y devuelve una lista de números, un **vector**. Textos con significado parecido reciben vectores cercanos, aunque no compartan palabras:

- "Quiero devolver el sofá porque no me convence"
- "Devolución voluntaria por cambio de opinión"

Los vectores reales tienen cientos o miles de números y ninguno tiene un significado que podamos leer. Para entender la idea, imagina solo tres: cuánto habla el texto de **devolver**, de **dinero** y de **almacén**.

| Texto | Devolver | Dinero | Almacén | Similitud con la pregunta |
|---|---:|---:|---:|---:|
| *Pregunta: ¿cómo me devuelven el dinero?* | 0,9 | 0,4 | 0,1 | — |
| Política de reembolsos | 0,8 | 0,6 | 0,1 | **0,97** |
| Conciliación de pagos | 0,2 | 0,9 | 0,1 | 0,60 |
| Regla de stock disponible | 0,1 | 0,1 | 0,9 | 0,24 |

La similitud es el **coseno** del ángulo entre los dos vectores: cerca de 1, apuntan al mismo sitio; cerca de 0, no tienen relación. Otras medidas habituales son el producto escalar y la distancia euclídea. Lo que manda es usar la que recomienda el modelo.

### Lo que un *embedding* no sabe

| No distingue bien… | Ejemplo en FraSoHome |
|---|---|
| Lo vigente de lo obsoleto | Las políticas v1.2 y v1.3 casi ocupan el mismo lugar |
| Una negación | "Se admite" y "no se admite" se parecen mucho |
| Códigos y números exactos | R03 y R04; 30 días y 45 días |
| Lo que es verdad | Mide parecido, no veracidad |

Para eso están las palabras exactas, los metadatos y el reordenado (bloque 2.1).

---

## 3) Dos índices distintos

### Índice vectorial

Guarda los vectores y encuentra los más cercanos. Comparar la pregunta con todos sería lento con millones de fragmentos, así que se usan algoritmos de **vecinos aproximados** (ANN): recorren atajos y aceptan perder algún resultado a cambio de velocidad.

### Índice invertido

Es el índice del final de un libro: para cada palabra, en qué fragmentos aparece. Encuentra `FSH-DEC-ILU-0456` sin dudar, pero no sabe que "arrepentirse" y "cambio de opinión" son lo mismo.

Hay dos versiones:

- **De texto completo**: indexa todas las palabras y puntúa según su frecuencia y su rareza (la familia BM25).
- **Económica**: guarda solo unas pocas palabras clave por fragmento. No llama a ningún modelo y no consume *tokens*, pero pierde calidad.

| | Vectorial | Texto completo | Palabras clave |
|---|---|---|---|
| Encuentra sinónimos | ✅ | ❌ | ❌ |
| Encuentra códigos exactos | Regular | ✅ | Solo si el código está entre las claves |
| Coste al indexar | *Tokens* de *embedding* | Bajo | Sin modelo |
| Funciona entre idiomas | Con un modelo multilingüe | ❌ | ❌ |

---

## 4) Qué es una base vectorial

Es una base de datos preparada para buscar por cercanía. Cada registro contiene:

| Campo | Ejemplo |
|---|---|
| Identificador | `FS-KB-01#11` |
| Vector | `[0.013, -0.482, …]` |
| Texto | "6. Reembolsos y método de pago…" |
| Metadatos | `estado: Vigente`, `area: Operaciones`, `version: 1.3` |

Y ofrece cuatro operaciones: **insertar**, **buscar los más cercanos**, **filtrar por metadatos** y **borrar o actualizar**.

Puede ser un producto dedicado, una extensión de una base relacional o una pieza que tu herramienta no-code gestiona sin enseñártela. En los tres casos hace lo mismo.

> La base vectorial es un **índice reconstruible**, no el archivo de la empresa. Los originales se guardan en otro sitio: si se pierde el índice, se vuelve a generar.

### Cuánto ocupa

El tamaño de los vectores no depende de lo que pese el archivo, sino de:

**número de fragmentos × dimensiones × 4 bytes** (con números de precisión habitual)

Los ocho documentos vigentes de FraSoHome dan 76 fragmentos con un corte por apartados. Con 1.536 dimensiones son unos **0,47 MB** de vectores. Con 3.072 dimensiones, el doble. En padre-hijo se cuentan los hijos, así que ocupa más. A eso se añaden el texto, los metadatos y las estructuras del índice.

---

## 5) Elegir el modelo de embeddings

| Criterio | Pregunta |
|---|---|
| **Idioma** | ¿Está entrenado para español? ¿Mezclas idiomas? |
| **Dimensiones** | ¿Compensa el doble de espacio? |
| **Longitud máxima** | ¿Admite tus fragmentos sin recortarlos? |
| **Multimodal** | ¿Necesitas buscar dentro de imágenes? |
| **Precio y datos** | ¿Cuánto cuesta y dónde se procesa el texto? |

!!! warning "Los vectores de dos modelos no se mezclan"
    Cada modelo tiene su propio mapa. La pregunta y los documentos deben usar **el mismo**. Cambiar de modelo obliga a recalcular **todos** los vectores y a pagarlo otra vez. Decídelo con pocos documentos cargados.

### Embeddings multimodales

Un modelo multimodal coloca textos e imágenes en el mismo mapa. Permite tres búsquedas:

- **Texto → imagen**: "el organigrama" encuentra el diagrama.
- **Imagen → imagen**: una foto encuentra otra parecida.
- **Imagen → texto**: una foto lleva a la ficha que la describe. A menudo se resuelve pidiendo a un modelo con visión que describa la imagen y buscando esa descripción.

---

## 6) Actividad (6 minutos)

¿Qué índice encuentra mejor la respuesta?

1. "¿Qué es FSH-MUE-SOF-0123?"
2. "Me he arrepentido de comprar la lámpara"
3. "What is the return period for online orders?"
4. "Motivo R06"

??? success "Orientación"
    1. Palabras: es un código. 2. Vectorial: la política habla de "devolución voluntaria". 3. Vectorial con un modelo multilingüe. 4. Palabras. Como no sabes qué escribirá cada persona, en la práctica se combinan los dos (bloque 2.1).

---

## 7) Preguntas de verificación

- ¿Por qué una similitud de 0,95 no garantiza que el fragmento sea correcto?
- ¿Qué tienes que volver a hacer si cambias de modelo de *embeddings*?
- ¿Por qué el tamaño del PDF no dice cuánto ocupará en el índice?

---

## Cierre de la sesión 1

Ya tienes el conocimiento preparado: fuentes elegidas, texto limpio, fragmentos que se entienden solos y un índice en el que buscar. En la [sesión 2](<../02 De la pregunta a la respuesta/sesion2_1_recuperacion.md>) llega la pregunta.

**Práctica**: [LAB 1](<../99 Laboratorios/LAB1_Chunking.md>) y [LAB 2](<../99 Laboratorios/LAB2_Indices_y_Recuperacion.md>)
