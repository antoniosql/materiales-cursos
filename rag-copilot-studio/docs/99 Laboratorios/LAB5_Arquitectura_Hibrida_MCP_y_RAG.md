# LAB 5 — Arquitectura híbrida: datos por MCP + RAG (documentos)

Objetivo: que el agente responda preguntas métricas con cifras que calcula el **servidor de datos** y, en la misma respuesta, cite la **definición oficial** del KPI desde la base documental (RAG).

| Duración estimada | 60–75 min |
| --- | --- |
| Entregables | 1) Bloque "DATOS Y MÉTRICAS" añadido a las instrucciones. 2) Pruebas métricas del paso 3 con cifra, periodo, canal y fórmula citada. 3) Respuesta razonada al ejercicio de calidad de datos. |
| Prerrequisitos | LAB 2–4 completados: documentos vigentes en Knowledge, instrucciones del LAB 3 y servidor *FraSoHome datos* conectado. |

## Material del lab

Documentos de conocimiento que deben estar cargados (LAB 2):

- FS-KB-03_Diccionario_KPI_Reglas_Calculo_v1.0.docx (definiciones KPI)
- FS-KB-08_Politica_Datos_y_Permisos_Asistente_v1.0.docx (permisos y uso de datos)

Herramientas del servidor que vas a usar: `ventas_netas`, `tasa_devolucion_importe`, `buscar_devoluciones`, `alertas_quiebra_stock` y, opcionalmente, `stock_disponible`.

## La decisión de arquitectura de este laboratorio

Hay dos formas de que un agente dé una cifra:

| Opción | Quién calcula | Riesgo |
| --- | --- | --- |
| Traer las filas y que el agente (o un *topic* con fórmulas) filtre y sume | El agente | Demasiadas filas para el contexto, filtros mal escritos, sumas que no se pueden auditar |
| Llamar a una herramienta que devuelve la cifra ya calculada | El sistema | Que la herramienta no exista para lo que se pregunta: el agente debe decirlo, no improvisar |

En este laboratorio el cálculo vive en el servidor. El agente hace tres cosas: **pedir los parámetros que falten**, **elegir la herramienta** y **explicar el resultado con su fórmula y su fuente**.

## Paso a paso

### 1) Instrucciones para las métricas

- Ve a **Overview** > **Instructions** > **Edit**.
- **Añade al final** del bloque del LAB 3 (no lo sustituyas):

```text
DATOS Y MÉTRICAS (servidor FraSoHome datos):
- Las cifras salen SIEMPRE de las herramientas del servidor. No calcules ni estimes por tu cuenta.
- Si faltan el periodo o el canal, pregúntalos antes de llamar a la herramienta. Las fechas van en formato AAAA-MM-DD.
- En cada cifra indica periodo, canal y tienda, y la fórmula que devuelve la herramienta.
- Si te piden la definición oficial de un KPI, cítala desde Knowledge (FS-KB-03).
- Si te preguntan de dónde sale una cifra, muestra la fuente y la consulta que devolvió la herramienta.
- Si ninguna herramienta responde a lo que se pide, dilo. No inventes cifras.
```

- Guarda.

### 2) Prueba de parámetros que faltan

- En el panel **Test**, pregunta: `¿Cuánto hemos vendido?`
- El agente debe **preguntar** periodo y canal antes de llamar a `ventas_netas`. Si llama sin preguntar y se inventa un periodo, refuerza la segunda línea de las instrucciones.

### 3) Pruebas guiadas (con resultados esperados)

Con el **Activity map** activado, copia y pega cada pregunta:

| Pregunta | Herramienta | Resultado esperado |
| --- | --- | --- |
| Dame las ventas netas online entre 2026-02-01 y 2026-02-15 | `ventas_netas` | NetSalesEUR = 21.429,39 € y 272 pedidos. Indica periodo y canal. |
| ¿Cuál fue la tienda con más ventas netas el 2026-02-10? | `ventas_netas` (agrupar por tienda) | MAD01 |
| ¿Cuántos pedidos hubo en tienda entre 2026-02-01 y 2026-02-07? | `ventas_netas` | 215 pedidos |
| Calcula la tasa de devolución en importe para Online en febrero 2026 y explícame la fórmula | `tasa_devolucion_importe` + Knowledge | Importe devuelto 22.849,89 €; ventas netas 26.971,17 €; tasa 84,7 %. Cita la fórmula de FS-KB-03. |
| Lista 5 devoluciones aprobadas con motivo R04 en enero 2026 | `buscar_devoluciones` | R000005, R000016, R000018, R000022 y R000043, sin datos de clientes |
| ¿Qué SKUs tienen alerta de quiebra de stock a fecha 2026-02-20? | `alertas_quiebra_stock` | FSH-EXT-JAR-1029, FSH-MUE-DOR-1015, FSH-DEC-PAR-1024, FSH-DEC-ILU-1017 y FSH-MUE-SIL-1008, en las 3 tiendas |
| (Opcional) ¿Cuánto stock disponible hay del FSH-MUE-SOF-1003 en MAD01? | `stock_disponible` | 9 unidades, según el último recuento (2026-02-19) |

En la pregunta de la tasa de devolución, comprueba en el Activity map que el agente usa **dos** fuentes: la herramienta para la cifra y Knowledge para la definición. Es el patrón "datos en vivo + Knowledge" de la sesión 3.4.

### 4) Trazabilidad: ¿de dónde sale la cifra?

- Después de la pregunta de ventas netas, pregunta: `¿De dónde sale esa cifra?`
- La respuesta debe nombrar la fuente (`FS_VentasResumenDiario`), la fórmula y el filtro aplicado. Compáralo con el campo `consulta` que verás en el detalle de la llamada del Activity map.

!!! question "¿Una tasa de devolución del 84,7 %? Ejercicio de calidad de datos"
    El cálculo es correcto. Lo que no es creíble es el dato, porque las dos tablas no cuadran entre sí. Pídele al agente las ventas netas online de febrero y mira el desglose que devuelve `ventas_netas`:

    | Devoluciones online de febrero (hasta el día 20) | Importe | Tasa sobre ventas netas |
    | --- | --- | --- |
    | `tasa_devolucion_importe`: devoluciones aprobadas de FS_DevolucionesFact | 22.849,89 € | 84,7 % |
    | `ventas_netas`: campo ReturnsEUR del desglose (FS_VentasResumenDiario) | 1.312,45 € | 4,9 % |

    Es la fragmentación entre sistemas que describe el caso. Para debatir:

    - ¿Qué tabla debería ser la oficial para este KPI, según FS-KB-03? ¿Quién tiene que decidirlo?
    - ¿Qué debe hacer el agente: dar la cifra sin más, avisar de la discrepancia o abstenerse?
    - ¿Qué habría pasado si solo hubieras comprobado que la fórmula está bien citada?

## Checklist de entrega

- ✅ Bloque "DATOS Y MÉTRICAS" añadido a las instrucciones.
- ✅ El agente pregunta periodo y canal cuando faltan.
- ✅ Pruebas del paso 3 hechas, con resultados coherentes con los esperados.
- ✅ Definición del KPI citada desde FS-KB-03 en la tasa de devolución.
- ✅ Trazabilidad comprobada y discrepancia de las devoluciones comentada.
