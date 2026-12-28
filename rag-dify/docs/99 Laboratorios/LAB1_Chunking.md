# LAB 1 — Chunking: la misma política, tres cortes

| | |
|---|---|
| **Objetivo** | Ver cómo cambia lo que se recupera según cómo se corta |
| **Teoría** | [1.3 Chunking](<../01 Del documento al indice/sesion1_3_chunking.md>) |
| **Tiempo** | 60 min |
| **Documentos** | FS-KB-01 (política de devoluciones) y FS-KB-03 (diccionario de KPI) |
| **Al terminar tendrás** | Tres bases con el mismo documento y un criterio propio para elegir |

## Parte A — Fragmentos pequeños

1. Ve a **Knowledge**. Si aparecen las pestañas **Classic** y **Agent**, elige **Classic**: es la que te deja controlar el corte.
2. Pulsa **Create** > **Create a ready-to-use knowledge base** > **Import from file** y sube `FS-KB-01_Politica_Devoluciones_v1.3_Vigente.docx`.
3. En **Chunk Settings**, elige **General** y escribe:

| Campo | Valor |
|---|---|
| Delimiter | `\n\n` |
| Maximum chunk length | `200` |
| Chunk overlap | `1` |
| Replace consecutive spaces, newlines and tabs | Activado |
| Delete all URLs and email addresses | Desactivado |

4. Pulsa **Preview Chunk** y lee los primeros fragmentos. La vista previa enseña solo una muestra.
5. En **Index Method** deja **High Quality** y tu modelo de *embeddings*.
6. Pulsa **Save & Process**. Cuando termine, renombra la base como `LAB1-A-Pequenos`.
7. Abre el documento y revisa la lista completa.

**Qué debes ver**: unos **51 fragmentos**. Doce son casi inútiles: contienen solo `1.`, `3.` o una palabra suelta. El límite de 200 ha obligado a cortar por los puntos, y los números de los títulos se han quedado solos.

Busca el fragmento que empieza por `Pago mixto`. ¿Sabrías decir de qué documento sale?

## Parte B — Un fragmento por apartado

Repite los pasos con estos valores y llama a la base `LAB1-B-Apartados`:

| Campo | Valor |
|---|---|
| Delimiter | `\n\n` |
| Maximum chunk length | `1024` |
| Chunk overlap | `50` |

**Qué debes ver**: **18 fragmentos**. El apartado *6. Reembolsos y método de pago* está completo, con su título, la regla general y la tabla.

Localiza el que empieza por "Para devoluciones por incidencia, el plazo de reporte es de 72 horas". Se ha quedado separado del título "3. Plazos". Incluso un buen ajuste deja algún corte mejorable.

## Parte C — Padre-hijo

Repite con **Parent-child** y llama a la base `LAB1-C-PadreHijo`:

| Campo | Valor |
|---|---|
| Parent-chunk for Context | **Paragraph** |
| Delimiter y longitud del padre | `\n\n` · `1024` |
| Delimiter y longitud del hijo | `\n` · `512` |

**Qué debes ver**: los mismos **18** fragmentos padre y unos **83** hijos. Cada fila de una tabla es un hijo.

!!! note "La estructura no se cambia"
    Después de crear la base puedes ajustar separador y longitud, pero no pasar de **General** a **Parent-child**. Por eso creamos bases distintas.

## Parte D — Las mismas preguntas en las tres

En cada base abre **Retrieval Testing**. Pon **Vector Search** con **Top K** en 3 y lanza:

1. `¿Cómo se reembolsa un pago con tarjeta y efectivo?`
2. `¿Qué plazo tengo para devolver una compra online?`
3. `¿Un cliente Oro puede tener una excepción?`

Son nueve pruebas. En Sandbox, haz una pausa antes de llegar a diez por minuto.

| | A · Pequeños | B · Apartados | C · Padre-hijo |
|---|---|---|---|
| ¿Está la respuesta en los tres primeros? | | | |
| ¿El fragmento dice de qué habla? | | | |
| ¿Trae las excepciones cercanas? | | | |
| ¿Trae texto que sobra? | | | |

En la base C, despliega un resultado para ver **qué hijo** ha coincidido y **qué padre** se devuelve.

## Parte E — Cuando el ajuste "bueno" falla

Aquí basta con la vista previa: no hace falta guardar.

1. Empieza a crear otra base con `FS-KB-03_Diccionario_KPI_Reglas_Calculo_v1.0.docx`, en **General**, `\n\n`, `1024` y `50`. Pulsa **Preview Chunk**.
2. Busca **Ventas netas**. Su definición cierra un fragmento y su fórmula abre el siguiente, **sin el nombre del KPI**.
3. Cambia la longitud máxima a `3000` y vuelve a previsualizar. La tabla entera cabe en un solo fragmento, y el documento pasa de **8 a 6**.
4. Sal sin guardar.

**Conclusión**: el mismo valor que funcionaba con la política rompe el diccionario. En el LAB 2 usarás un ajuste distinto para este documento.

## Comprobación

- [ ] Tres bases creadas, con 51, 18 y 18 fragmentos aproximadamente.
- [ ] La tabla comparativa rellena.
- [ ] Una frase que explique qué base usarías para la política y por qué.
- [ ] Sabes por qué el diccionario necesita otro valor.

??? question "Si algo no cuadra"
    - **Un fragmento por línea**: has escrito `\n` en lugar de `\n\n`.
    - **Un solo fragmento enorme**: el separador no aparece en el texto. Revisa que esté escrito `\n\n`, con barras invertidas.
    - **El documento no termina de procesarse**: mira si has llegado al límite de peticiones o de créditos.

## Para ir más lejos

- En la base C, edita un hijo del apartado 5 y escribe `me arrepentí, cambié de opinión, no me gusta`. Prueba esa pregunta antes y después. Acabas de crear un gancho.
- Añade un resumen (**Summary**) a la tabla del apartado 6 de la base B y repite la pregunta 1.

**Siguiente**: [LAB 2](LAB2_Indices_y_Recuperacion.md)
