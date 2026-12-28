# LAB 6 — Agentic RAG

| | |
|---|---|
| **Objetivo** | Comparar una base que controlas con otra que se organiza sola, y dejar que un agente elija dónde buscar |
| **Teoría** | [2.3 Agentic RAG](<../02 De la pregunta a la respuesta/sesion2_3_agentic_rag.md>) y [2.1](<../02 De la pregunta a la respuesta/sesion2_1_recuperacion.md>), apartado 8 |
| **Tiempo** | 75 min |
| **Necesitas** | Modelos por defecto de razonamiento, *embeddings* y **rerank** |

!!! warning "Función en beta y más consumo"
    Las bases de tipo **Agent** están en beta (diciembre de 2026). Además, un modelo lee y organiza cada documento, así que indexar **gasta más**. Usamos solo cuatro documentos. Si te quedan pocos créditos, haz las partes A y C, o usa la alternativa del final.

## Parte A — Una base que se organiza sola

1. En **Knowledge**, cambia a la pestaña **Agent** y pulsa **Create**.
2. Crea dos bases:

| Base | Documentos | Descripción |
|---|---|---|
| `FS-Devoluciones` | FS-KB-01, FS-KB-04 | Úsala para plazos, excepciones, reembolsos y procedimientos de tienda. No la uses para fórmulas de indicadores. |
| `FS-Indicadores` | FS-KB-03 | Úsala para definiciones y fórmulas de KPI. No la uses para políticas de devolución. |

3. Espera a que los documentos estén en **Ready** y abre FS-KB-01. Revisa el índice de apartados, sus resúmenes y sus fragmentos.
4. Compara con tu base clásica: ¿dónde ha cortado distinto? ¿La tabla de pagos sigue entera? Es habitual que las tablas largas se dividan por filas.

## Parte B — Tres profundidades

En `FS-Devoluciones`, abre **Retrieval Test** y lanza la misma pregunta con **Fast**, **Deep** y **Research**:

> ¿Qué dicen la política y el manual de tienda sobre el reembolso de pagos mixtos, y en qué se diferencian?

Anota los fragmentos que llegan y el tiempo. Después lanza `¿Qué plazo hay para devolver online?` en **Fast**. ¿Habría compensado usar **Research**?

**Dato para comprobar**: los dos documentos coinciden en tarjeta y efectivo. Solo el manual explica **tarjeta más tarjeta regalo**: primero la tarjeta regalo.

## Parte C — Preguntas de oro y conflictos

1. Cuando una pregunta devuelva los fragmentos correctos, pulsa **Keep golden question** y marca cuáles deben volver. Guarda al menos tres.
2. Cambia el **Top K** y ejecuta **Quality** > **Evaluations** > **Run evaluation**. ¿Siguen pasando todas?
3. Sube **FS-KB-02** (la obsoleta). Abre **Tidy**, activa **Enable Tidy** y espera al análisis.
4. Revisa si señala solapamientos o datos contradictorios, como 30 y 45 días. No dejes que el sistema elija la versión buena: **desactiva** FS-KB-02 tú.

## Parte D — El agente

1. En **Agents**, pulsa **Create** > **Create from Blank** y llámalo `Agente FraSoHome`.
2. Elige un modelo reciente que admita llamadas a herramientas.
3. En el **Prompt**, escribe:

```text
Ayudas al personal de tienda de FraSoHome.
Antes de responder, busca en las bases de conocimiento. No uses conocimiento general.
Si la pregunta tiene varias partes, comprueba que has encontrado evidencia para todas.
Si falta alguna, di cuál. No apruebes excepciones ni inventes cifras de ventas o stock.
```

4. En **Knowledge Retrieval**, añade las dos bases. En **Advanced Settings** puedes afinar el nombre y la descripción que ve el agente.
5. En **Chat Features**, activa **Citations and Attributions**.
6. Prueba y despliega los pasos de cada respuesta para ver **qué buscó, dónde y con qué palabras**:

| Pregunta | Camino esperado |
|---|---|
| ¿Qué plazo hay para devolver en tienda? | Solo `FS-Devoluciones` |
| ¿Cómo se calcula la tasa de devolución en importe? | Solo `FS-Indicadores` |
| ¿Cómo reembolso un pago mixto y cómo afecta a las ventas netas? | Las dos |
| ¿Cuánto vendimos ayer? | Dice que no tiene ese dato |

7. **Rompe la descripción**: pon "Documentos de FraSoHome" en las dos bases, repite y observa si el agente duda. Después déjala como estaba.

!!! note "El agente busca siempre en Fast"
    La profundidad que elijas en la base no se aplica cuando busca el agente. Si no encuentra algo, prueba su misma consulta en **Retrieval Test** con **Fast**.

## Parte E — ¿Cuál pondrías en producción?

| | Chatflow (LAB 5) | Agente |
|---|---|---|
| Cumple siempre la abstención | | |
| Resuelve preguntas con dos fuentes | | |
| Puedes explicar cada paso | | |
| Consumo por respuesta | | |

Escribe tu decisión en tres líneas. No hay una respuesta única, pero debe apoyarse en lo que has medido.

## Alternativa sin modelo de rerank

Crea el agente con tus bases **clásicas** `FS-Conocimiento` y `LAB1-C-PadreHijo`, con descripciones diferenciadas. Puedes hacer las partes D y E. Ten en cuenta que, con bases clásicas, el agente **no muestra citas** y recorta los fragmentos de más de 2.000 caracteres.

## Comprobación

- [ ] Dos bases con descripciones que dicen cuándo usarlas y cuándo no.
- [ ] Tres preguntas de oro que pasan la evaluación.
- [ ] Has visto el camino del agente en las cuatro preguntas.
- [ ] La tabla de la parte E, rellena.

**Siguiente**: [LAB 7](LAB7_Knowledge_Pipeline.md) (opcional) o [proyecto final](PROYECTO_Final.md)
