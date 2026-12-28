# Sesión 1.3 — Chunking: cómo se corta el conocimiento

> **Bloque**: Sesión 1 — *Del documento al índice*  
> **Idea que te llevas**: el sistema no recupera documentos, recupera **fragmentos**. Un fragmento bueno se entiende solo: si se lo das a una persona sin nada más, sabe de qué habla.

---

## 1) Objetivos

1. Explicar los tres parámetros básicos: **separador**, **longitud máxima** y **solapamiento**.
2. Elegir entre las estructuras **general**, **padre-hijo** y **pregunta-respuesta**.
3. Reconocer un corte malo y saber qué parámetro lo corrige.
4. Mejorar fragmentos con ediciones, resúmenes y palabras clave.

---

## 2) Por qué se corta

- **Para encontrar**. Un texto largo habla de muchas cosas y su significado queda "promediado". Un fragmento con un solo tema se encuentra mejor.
- **Para caber**. El modelo tiene una ventana de contexto y pagas por lo que entra en ella.
- **Para citar**. "Lo dice el apartado 6" sirve. "Lo dice este documento de 40 páginas", no.

El problema es que hay dos deseos opuestos:

| | Fragmentos pequeños | Fragmentos grandes |
|---|---|---|
| Encontrar el punto exacto | ✅ Mejor | ❌ Peor: el tema se diluye |
| Dar contexto para responder | ❌ Falta información | ✅ Mejor |
| Número de fragmentos | Muchos | Pocos |
| Fallo típico | Respuesta correcta a medias | Respuesta que mezcla temas |

Todo el chunking consiste en gestionar esa tensión.

---

## 3) Los tres parámetros

### Separador (*delimiter*)

Es la marca por la que se corta: un párrafo (`\n\n`), una línea (`\n`), un título o un símbolo propio como `###`. Tres detalles importan:

- El separador suele **desaparecer** al cortar. Usa marcas que no formen parte del contenido.
- Depende de **cómo se extrajo el texto**. Un documento sin saltos dobles no se cortará por párrafos aunque tú los veas en pantalla.
- Hay troceadores que **unen** trozos cortos hasta llegar al máximo y otros que **no**. Si no los une, separar por línea convierte cada línea en un fragmento.

### Longitud máxima (*maximum chunk length*)

Es un **límite**, no un objetivo. Actúa cuando un trozo se pasa: entonces se corta a la fuerza, por donde toque. Comprueba la unidad: unas herramientas cuentan caracteres y otras *tokens*.

### Solapamiento (*overlap*)

Repite el final de un fragmento al principio del siguiente para no partir una idea. Un 10–20 % es un punto de partida habitual, no una regla. Más solapamiento implica más fragmentos casi iguales compitiendo entre sí. Y no arregla un corte mal elegido: solo lo disimula.

---

## 4) Un corte malo, de verdad

Este es el apartado 6 de la política de devoluciones de FraSoHome, cortado de dos maneras.

**Con máximo de 200 caracteres**, el fragmento que contiene la respuesta queda así:

```text
|
| Pago mixto (tarjeta + efectivo) | Primero se reembolsa a tarjeta hasta el importe
pagado con tarjeta; el resto en efectivo.
```

No dice que habla de **reembolsos en devoluciones**, ni de qué documento sale. El título se quedó en otro fragmento.

**Con máximo de 1.024 caracteres**, el apartado entra completo (617 caracteres):

```text
6. Reembolsos y método de pago
Regla general: el reembolso se realiza al método de pago original.
| Escenario | Regla de reembolso |
| Pago único (tarjeta) | Reembolso íntegro a la misma tarjeta. |
| Pago mixto (tarjeta + efectivo) | Primero se reembolsa a tarjeta… |
```

¿Entonces 1.024 es "el bueno"? No. Con ese mismo valor, el **diccionario de KPI** se rompe, porque su tabla es más larga. Un fragmento termina así:

```text
| Ventas netas | Ventas brutas menos descuentos comerciales, menos descuento por puntos,
menos devoluciones.
```

y el siguiente empieza con la fórmula, **sin decir de qué KPI es**:

```text
| Ventas brutas - Descuentos comerciales - Descuento por puntos - Devoluciones | …
| Margen bruto | Ventas netas menos coste de mercancía vendida …
```

Un asistente que reciba solo el segundo fragmento puede atribuir la fórmula de ventas netas a otro indicador.

> **No existe un tamaño universal.** Se mira el documento más difícil, se previsualiza y se ajusta. Documentos con formas muy distintas pueden necesitar ajustes distintos.

---

## 5) Tres estructuras de fragmento

### 5.1 General

Un solo nivel. El fragmento que coincide con la pregunta es el que se entrega al modelo.

- **Para**: contenido con apartados cortos y autosuficientes, glosarios, normas.
- **Ventaja**: simple y fácil de revisar.

### 5.2 Padre-hijo (*parent-child*)

Dos niveles. Se **busca** con fragmentos pequeños (hijos) y se **entrega** el grande que los contiene (padre).

```mermaid
flowchart LR
  Q[¿Cómo se reembolsa un pago mixto?] --> H[Hijo: fila de la tabla<br/>'Pago mixto…']
  H --> P[Padre: apartado 6 completo<br/>título, regla general y tabla]
  P --> M[Modelo]
```

El padre puede ser:

- **Un párrafo o apartado**: para documentos largos con secciones que se entienden solas.
- **El documento completo**: para textos breves en los que hace falta todo. Suele tener un tope de tamaño, y lo que lo supera se pierde.

Los hijos también sirven como **ganchos**: puedes reescribir un hijo con las palabras que usa la gente ("me arrepentí de la compra") y seguirá llevando a su padre.

- **Para**: manuales, políticas, documentación técnica.
- **Coste**: más vectores, porque se indexan los hijos.

### 5.3 Pregunta-respuesta (*Q&A*)

Cada unidad es una pareja. Se busca **por la pregunta** y se devuelve la respuesta. Comparar pregunta con pregunta funciona muy bien, porque se parecen en la forma.

- **Para**: preguntas frecuentes y tablas de casos.
- **Origen**: una hoja con dos columnas, o un modelo que genera las parejas a partir del texto. Si las genera un modelo, alguien tiene que revisarlas.

### Comparación

| | General | Padre-hijo | Pregunta-respuesta |
|---|---|---|---|
| Se busca en | El fragmento | El hijo | La pregunta |
| Se entrega | El fragmento | El padre | La pregunta y su respuesta |
| Preparación | Baja | Media | Alta |
| Encaja con | Normas breves, glosarios | Manuales y políticas | FAQ |

!!! warning "Es una decisión de partida"
    La longitud y el separador se suelen poder cambiar después. La **estructura** normalmente no: habría que crear otra base. Por eso se prueba con uno o dos documentos antes de cargarlos todos.

### 5.4 Corte por significado

Otra familia deja que un modelo decida los cortes: detecta los cambios de tema, crea apartados y resume cada uno. Funciona bien en textos sin buenos títulos. A cambio, cuesta *tokens*, es menos predecible y cambia si cambias de modelo. Tu forma de influir es escribir mejor el documento: un tema por apartado y títulos claros.

Algunas herramientas permiten pasar una base de corte manual a corte por significado, pero no al revés. Es otro motivo para probar antes con pocos documentos.

---

## 6) Mejorar los fragmentos después de cortar

| Técnica | Qué hace | Cuándo |
|---|---|---|
| **Editar** | Corrige el texto del fragmento | Un corte malo puntual |
| **Desactivar** | Lo saca de la búsqueda sin borrarlo | Índices, portadas, avisos |
| **Resumen** | Añade una descripción que también se busca | Tablas, código o textos muy formales |
| **Resumen compartido** | El mismo resumen en varios fragmentos | Quieres que se recuperen juntos |
| **Palabras clave** | Términos añadidos a mano | Búsqueda por palabras |

Recuerda el coste oculto: una edición manual se **pierde** al volver a cargar el documento. Si el problema se repite, corrige el original.

---

## 7) Método en cinco pasos

1. Elige el **documento más difícil**, no el más bonito.
2. Escribe **tres preguntas reales** y localiza dónde está cada respuesta.
3. **Previsualiza** el corte y busca esos tres pasajes.
4. Aplica la prueba: *¿se entiende este fragmento sin ver el resto?*
5. Cambia **un parámetro cada vez** y repite.

### Diagnóstico rápido

| Lo que ves | Causa probable | Prueba |
|---|---|---|
| Fragmentos de dos o tres caracteres | Longitud máxima demasiado baja | Súbela |
| Un fragmento por línea | Separador demasiado fino | Separa por párrafo o título |
| La fila de una tabla sin su cabecera | La tabla supera el máximo | Sube el máximo o usa padre-hijo |
| Un fragmento con tres temas | Separador que no aparece en el texto | Revisa la extracción |
| Resultados casi repetidos | Mucho solapamiento o documentos duplicados | Reduce y elimina copias |

---

## 8) Actividad (8 minutos)

Elige estructura y justifícala en una frase:

1. FAQ de operaciones: seis preguntas con su respuesta.
2. Manual de caja: ocho apartados con pasos numerados.
3. Diccionario de KPI: una tabla de trece filas.
4. Aviso de una página sobre el horario de Navidad.

??? success "Orientación"
    1. Pregunta-respuesta. 2. Padre-hijo por apartado: se busca el paso y se entrega el procedimiento completo. 3. General con un máximo que mantenga la tabla entera, o una fila por fragmento repitiendo la cabecera. 4. Documento completo como un único padre.

---

## 9) Preguntas de verificación

- ¿Por qué subir el solapamiento no arregla la tabla de KPI?
- En padre-hijo, ¿qué fragmento se compara con la pregunta y cuál lee el modelo?
- ¿Qué decisión no podrás cambiar sin crear otra base?

**Siguiente**: [1.4 Embeddings e índices](sesion1_4_embeddings_indices.md) · **Práctica**: [LAB 1](<../99 Laboratorios/LAB1_Chunking.md>)
