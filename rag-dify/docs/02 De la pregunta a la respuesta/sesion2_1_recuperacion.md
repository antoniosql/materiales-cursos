# Sesión 2.1 — Recuperación: encontrar el fragmento correcto

> **Bloque**: Sesión 2 — *De la pregunta a la respuesta*  
> **Idea que te llevas**: recuperar es un embudo. Primero filtras lo que no puede valer, luego buscas de varias maneras y al final ordenas. Cada etapa corrige un tipo de error distinto.

---

## 1) Objetivos

1. Elegir entre búsqueda **vectorial**, de **texto completo** e **híbrida**.
2. Ajustar **pesos**, **reordenado**, **top K** y **umbral** sabiendo qué cambia cada uno.
3. Usar **metadatos** para que una regla se cumpla siempre.
4. Saber cuándo compensa una recuperación más profunda.

---

## 2) El embudo

```mermaid
flowchart LR
  P[Pregunta] --> F[Filtro por metadatos]
  F --> V[Búsqueda vectorial]
  F --> T[Texto completo]
  V --> U[Fusión]
  T --> U
  U --> R[Reordenado]
  R --> K[Top K y umbral]
  K --> C[Contexto para el modelo]
```

---

## 3) Tres formas de buscar

| Búsqueda | Pregunta que resuelve bien | Pregunta que falla |
|---|---|---|
| **Vectorial** | "Me he arrepentido de la compra" | "¿Qué es el motivo R04?" |
| **Texto completo** | "FSH-DEC-ILU-0456" | "Me he arrepentido de la compra" |
| **Híbrida** | Las dos | Depende de cómo combine |

Las personas mezclan ambas cosas en la misma frase: *"¿puedo devolver un OUTLET si me arrepiento?"*. Por eso la híbrida suele ser el mejor punto de partida en una empresa.

### Cómo se combinan los resultados

**Con pesos.** Cada fragmento recibe una nota por significado y otra por palabras, y se suman según la importancia que decidas. Con 0,7 para significado y 0,3 para palabras:

| Fragmento | Significado | Palabras | Total (0,7 / 0,3) |
|---|---:|---:|---:|
| X: habla del tema, sin el código | 0,82 | 0,10 | 0,604 |
| Y: contiene el código exacto | 0,64 | 0,95 | **0,733** |

Solo por significado habría ganado X. No cuesta nada extra, pero los pesos se eligen probando.

**Por posición.** Se tiene en cuenta el puesto en cada lista, no la nota. Lo que sale bien colocado en las dos sube. La técnica más conocida es RRF (*Reciprocal Rank Fusion*).

**Con un modelo de reordenado.** Es el siguiente apartado.

---

## 4) Reordenado (*rerank*)

La búsqueda vectorial compara dos vectores que se calcularon por separado. Un **modelo de reordenado** lee **la pregunta y el fragmento juntos** y puntúa si uno responde a la otra. Es más preciso y más lento, así que se aplica solo a los candidatos.

- **Mejora** el orden: el fragmento bueno pasa del puesto 6 al 1.
- **No rescata** lo que la búsqueda no trajo. Si el fragmento no está entre los candidatos, no hay nada que reordenar.
- **Tiene coste** y añade latencia en cada pregunta.
- Si hay imágenes, el modelo de reordenado también debe ser multimodal.

---

## 5) Cuántos y con qué exigencia

### Top K

Es el número máximo de fragmentos que pasan.

- **Muy bajo**: falta parte de la respuesta.
- **Muy alto**: entra ruido, sube el coste y el modelo puede fijarse en lo que no debe.

Empieza con 3 a 5 y sube solo si las preguntas necesitan varias fuentes.

### Umbral de puntuación (*score threshold*)

Es la nota mínima para pasar. Es la única pieza de la recuperación que permite devolver **nada**, y devolver nada es la condición para que el asistente diga "no lo sé".

Sin umbral, la búsqueda trae siempre los K más parecidos, aunque la pregunta sea sobre recetas de cocina.

!!! warning "Las puntuaciones no son porcentajes"
    Un 0,5 no significa "50 % seguro". La escala cambia con el modelo y con el método de búsqueda. Si cambias cualquiera de los dos, vuelve a calibrar el umbral con tus preguntas.

**Cómo calibrarlo**: lanza cinco preguntas con respuesta y cinco sin ella. Anota la mejor puntuación de cada una. El umbral va entre los dos grupos. Si se solapan, el problema está antes: en el chunking o en la búsqueda.

---

## 6) Metadatos: las reglas que no se negocian

El documento obsoleto de FraSoHome dice **30 días** para compras online y el vigente **45**. Para una búsqueda por significado son casi iguales. Peor aún: al cortar la política antigua, el fragmento con los plazos se titula "Resumen de reglas (versión 1.2)". **La palabra "OBSOLETA" se ha quedado en otro fragmento**, así que el modelo ni siquiera puede verla.

Un filtro lo resuelve antes de buscar: `estado = Vigente`.

| Tipo de dato | Operaciones habituales | Ejemplo |
|---|---|---|
| Texto | es, no es, contiene, empieza por, está vacío | `estado` es `Vigente` |
| Número | igual, mayor, menor | `version` ≥ 1.3 |
| Fecha | antes, después, es | `vigente_desde` antes de hoy |

Dos formas de aplicarlo:

- **Manual**: la condición es fija o viene de una variable. Se cumple siempre. Es la opción para reglas: versión, permisos, país.
- **Automático**: un modelo deduce el filtro de la pregunta ("políticas de 2026"). Es cómodo, pero puede equivocarse o no filtrar.

> Si incumplir la regla es un problema, el filtro es **manual**.

### Diseñar los metadatos

- Pocos campos y con un valor controlado: `Vigente` u `Obsoleta`, no texto libre.
- El mismo nombre y tipo en todas las bases que se consulten juntas.
- Piensa el tipo antes de crear el campo: comparar fechas guardadas como texto da problemas.
- Mayúsculas y minúsculas pueden importar: `vigente` no es `Vigente`.

---

## 7) Varias bases a la vez

Cuando una pregunta puede responderse desde varias bases, hay dos caminos:

- **Buscar en todas y unir**. Se recuperan candidatos de cada una y se reordenan juntos. Si las bases usan modelos de *embeddings* distintos, sus notas no son comparables y hace falta un modelo de reordenado.
- **Elegir antes la base**. Un clasificador o un agente decide dónde buscar (bloques 2.2 y 2.3).

También conviene saber que hay **dos capas de ajustes**: los de la base, que determinan los candidatos, y los de la aplicación, que los recortan. Subir el top K de la aplicación no sirve si la base entrega menos.

---

## 8) Profundidad de recuperación

Algunas preguntas no se resuelven con una sola búsqueda. Se pueden distinguir tres niveles:

| Nivel | Qué hace | Para qué | Coste |
|---|---|---|---|
| **Rápida** | Una búsqueda por significado y palabras | Preguntas directas | Bajo |
| **Profunda** | Amplía la búsqueda y sigue temas relacionados | La respuesta está repartida entre asuntos conectados | Medio |
| **Investigación** | Divide la pregunta, busca cada parte y decide qué apartados leer | Comparaciones y preguntas de varios pasos | Alto |

La profunda se apoya en un **grafo de conocimiento**: un mapa de los temas que menciona cada fragmento y sus relaciones. La de investigación usa los títulos y resúmenes de los apartados para decidir qué leer.

Empieza siempre por la rápida. Subir de nivel para tapar un chunking malo sale caro y no lo arregla.

---

## 9) Actividad (8 minutos)

¿Qué ajuste cambiarías primero?

1. El fragmento correcto sale en el puesto 7 y el top K es 3.
2. Pregunta por "R06" y aparecen R03, R04 y R05.
3. A "¿qué tiempo hará mañana?" el sistema trae tres fragmentos de logística.
4. Cita la política obsoleta.
5. El fragmento correcto no aparece ni con top K 20.

??? success "Orientación"
    1. Reordenado; subir K es el parche. 2. Dar más peso a las palabras. 3. Umbral. 4. Filtro por metadatos. 5. No es un problema de recuperación: revisa extracción y chunking.

---

## 10) Preguntas de verificación

- ¿Por qué un modelo de reordenado no arregla un fragmento que no se recuperó?
- ¿Por qué el modelo no puede "darse cuenta" de que el plazo de 30 días está obsoleto?
- ¿Qué pasa con las preguntas fuera de tema si no hay umbral?

**Siguiente**: [2.2 Generación y orquestación](sesion2_2_generacion_orquestacion.md) · **Práctica**: [LAB 2](<../99 Laboratorios/LAB2_Indices_y_Recuperacion.md>) y [LAB 4](<../99 Laboratorios/LAB4_Metadatos_Versiones_y_Rutas.md>)
