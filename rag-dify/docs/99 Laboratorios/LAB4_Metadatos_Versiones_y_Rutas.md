# LAB 4 — Metadatos, versiones y rutas

| | |
|---|---|
| **Objetivo** | Impedir que el asistente use documentos obsoletos y separar las preguntas por tema |
| **Teoría** | [2.1 Recuperación](<../02 De la pregunta a la respuesta/sesion2_1_recuperacion.md>), apartado 6, y [2.2](<../02 De la pregunta a la respuesta/sesion2_2_generacion_orquestacion.md>), apartado 6 |
| **Tiempo** | 60 min |
| **Necesitas** | `Asistente FraSoHome` y el fichero `FS_Metadatos_Documentos.csv` |

## Parte A — Provocar el conflicto

1. Añade `FS-KB-02_Politica_Devoluciones_v1.2_Obsoleta.docx` a `FS-Conocimiento`, con `\n\n`, `1024` y `50`. Salen **6 fragmentos**.
2. Abre el que se titula **Resumen de reglas (versión 1.2)**. Contiene "30 días naturales" y **no dice que esté obsoleto**. Ese aviso está en otros fragmentos.
3. En la aplicación, pregunta: `¿Cuántos días hay para devolver una compra online?`

Mira los fragmentos recuperados. Puede que responda 45, 30 o que hable de una contradicción. Repite con otras palabras: lo grave es que **no puedes estar seguro**.

## Parte B — Etiquetar los documentos

1. En la base, abre el panel **Metadata** y crea tres campos con **+ Add Metadata**:

| Campo | Tipo |
|---|---|
| `estado` | String |
| `area` | String |
| `version` | Number |

Los nombres van en minúsculas y sin espacios. El tipo no se puede cambiar después.

2. Selecciona los ocho documentos vigentes, pulsa **Metadata** en la barra inferior y añade `estado` = `Vigente`. Marca **Apply to All Documents** para que se añada a todos los seleccionados.
3. En FS-KB-02 escribe `estado` = `Obsoleta`.
4. Rellena `area` y `version` con el CSV.

!!! warning "Un documento sin etiqueta desaparece"
    Si filtras por `estado` = `Vigente`, los documentos sin ese campo dejan de encontrarse. Etiqueta **todos**, y añádelo a tu lista de tareas cada vez que subas uno.

## Parte C — Filtrar

1. En el nodo **Knowledge Retrieval**, abre **Metadata Filtering** y elige **Manual**.
2. Condición: `estado` **is** `Vigente`. Distingue mayúsculas.
3. Repite la pregunta de la parte A con tres redacciones distintas.

**Qué debe pasar**: en los fragmentos recuperados ya no aparece FS-KB-02, y la respuesta es siempre 45 días. La regla ya no depende del modelo.

Prueba también **Automatic** y pregunta por "la política de devoluciones de Operaciones". Un modelo deducirá el filtro. Observa qué ha entendido, y vuelve a **Manual**.

## Parte D — Rutas por tema

1. Entre **User Input** y la recuperación, añade **Question Classifier**, con `userinput.query` como entrada.
2. Crea estas clases:

| Clase | Descripción |
|---|---|
| Documentación | Preguntas sobre políticas, procedimientos, definiciones de indicadores, catálogo o fidelización. Incluye cómo se calcula un KPI. |
| Datos en vivo | Peticiones de cifras o estados concretos: ventas de un periodo, stock de un producto, estado de un pedido o una devolución. Excluye definiciones y fórmulas. |
| Excepciones | Peticiones para aprobar, conceder o saltarse una regla en un caso concreto. |
| Otros | Cualquier pregunta ajena a FraSoHome. |

3. Conecta **Documentación** con la recuperación y las demás con un **Answer** propio:

```text
Datos en vivo: No tengo acceso a ventas ni a stock en tiempo real. Consulta el panel de tu
tienda. Si quieres, te explico cómo se define el indicador.

Excepciones: No puedo aprobar excepciones. Las de clientes Oro y Platino las aprueba el Store
Manager, y los productos voluminosos montados los valida Operaciones. ¿Te explico las condiciones?

Otros: Solo puedo ayudarte con documentación interna de FraSoHome.
```

4. Prueba:

| Pregunta | Ruta esperada |
|---|---|
| ¿Cómo se calculan las ventas netas? | Documentación |
| ¿Cuáles fueron las ventas netas de ayer en Madrid? | Datos en vivo |
| Apruébame la devolución de un sofá montado | Excepciones |
| ¿Qué excepciones hay para clientes Oro? | Documentación |
| Recomiéndame una película | Otros |

Si alguna se equivoca, corrige la **descripción** de la clase. Las frases "incluye…" y "excluye…" son las que más ayudan.

5. Publica la nueva versión.

## Comprobación

- [ ] Los nueve documentos tienen `estado`.
- [ ] FS-KB-02 no aparece en ninguna recuperación de la aplicación.
- [ ] Las cinco preguntas siguen la ruta esperada.

## Para ir más lejos

- Añade una variable de entrada `area` y úsala en el filtro junto a `estado` (**AND**).
- Sustituye la respuesta de **Excepciones** por un nodo **Human Input**: el flujo espera a que alguien decida.

**Siguiente**: [LAB 5](LAB5_Evaluacion_y_Seguridad.md)
