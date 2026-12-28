# LAB 4 — Conectar el servidor de datos de FraSoHome (MCP)

Objetivo: dar al agente acceso a los datos estructurados del caso (ventas, devoluciones, stock y memoria de atención) conectando una sola herramienta: el **servidor MCP de FraSoHome** que ha desplegado el profesor.

| Duración estimada | 20–30 min |
| --- | --- |
| Entregables | 1) Herramienta *FraSoHome datos* añadida al agente, con sus 8 herramientas activas. 2) Una prueba en el panel Test con el Activity map, donde se vea qué herramienta se llamó y qué devolvió. |
| Prerrequisitos | LAB 2 y LAB 3 completados. La **URL del servidor** y **tu clave personal**, que te envía el profesor por el Campus. |

## Por qué un servidor y no tablas

Los datos de ventas o de stock cambian a diario **fuera** del agente. No se indexan ni se copian: se **consultan** en el momento con una herramienta (sesión 1.4, capa de datos vivos, y sesión 3.1). En una empresa, esa herramienta sería una API de su ERP o de su CRM. Aquí es un servidor **MCP** (*Model Context Protocol*), el estándar con el que los agentes se conectan a sistemas externos (sesión 3.2, apartado 3.4).

El servidor ya hace los cálculos con las fórmulas de FS-KB-03 y devuelve, junto a cada cifra, **la fórmula, la fuente y la consulta** que ha usado. El agente no suma ni filtra: explica.

## Qué ofrece el servidor

| Herramienta | Qué responde | La usarás en |
| --- | --- | --- |
| `ventas_netas` | Ventas netas y pedidos por periodo, canal y tienda; qué tienda o día vendió más | LAB 5 |
| `tasa_devolucion_importe` | Devoluciones aprobadas / ventas netas | LAB 5 |
| `buscar_devoluciones` | Listado de devoluciones por motivo, canal o tienda (sin datos de clientes) | LAB 5 |
| `alertas_quiebra_stock` | SKUs en quiebra de stock, por prioridad | LAB 5 |
| `stock_disponible` | Stock de un SKU por tienda | LAB 5 |
| `estado_devolucion` | Estado de una devolución concreta | LAB 5b |
| `historial_cliente` | Memoria de atención de **un** cliente | LAB 5b |
| `registrar_interaccion` | Añadir un episodio a la memoria (nunca edita ni borra) | LAB 5b |

Los datos van del 2026-01-01 al **2026-02-20**, la fecha de referencia del caso.

## Paso a paso

### 0) Comprueba la orquestación generativa

Las herramientas MCP solo funcionan con **orquestación generativa**: es el agente quien decide qué herramienta usar a partir de su descripción.

- En tu agente, ve a **Settings** (Configuración) > **Generative AI** (IA generativa).
- En **Orchestration**, comprueba que está seleccionada la opción generativa (*Use generative AI orchestration…*). En el harness estándar viene así por defecto.

### 1) Añadir el servidor MCP

- Ve a la pestaña **Tools** (Herramientas) > **Add a tool** (Agregar una herramienta) > **New tool** (Nueva herramienta) > **Model Context Protocol**.
- Rellena el asistente:

| Campo | Valor |
| --- | --- |
| Server name | `FraSoHome datos` |
| Server description | El texto del bloque de abajo |
| Server URL | La URL que te ha dado el profesor. Termina en `/mcp`. |
| Authentication | **API key** |
| Type | **Header** |
| Header name | `X-API-Key` |

```text
Datos estructurados de FraSoHome a fecha 2026-02-20: ventas netas, pedidos, devoluciones, tasa de devolución,
stock y alertas de quiebra, y la memoria de atención de cada cliente. Úsalo para cifras, estados y lo que se
habló o prometió a un cliente concreto. No contiene políticas ni definiciones oficiales: están en Knowledge.
```

- Pulsa **Create** (Crear) y después **Next** (Siguiente).
- En **Add tool**, elige **Create a new connection** (Crear una conexión nueva), pega **tu clave** y pulsa **Create**.
- Selecciona **Add to agent** (Agregar al agente).

!!! warning "Tu clave es personal"
    La clave identifica tu espacio en la memoria de atención: lo que registres en el LAB 5b solo lo verás tú. No la compartas ni la pegues en el chat del agente.

### 2) Revisa las herramientas

- En **Tools**, abre *FraSoHome datos*. Verás las 8 herramientas que publica el servidor, cada una con su descripción.
- Déjalas todas activas. Lee las descripciones: son lo que el agente lee para decidir cuál usar. Fíjate en que `historial_cliente` dice que solo sirve para **un** cliente y que `buscar_devoluciones` no devuelve datos de clientes.

### 3) Primera prueba

- Abre el panel **Test** con el **Activity map** activado (menú … del panel).
- Pregunta: `¿Qué SKUs tienen alerta de quiebra de stock a fecha 2026-02-20?`
- En el Activity map, comprueba que el agente ha llamado a `alertas_quiebra_stock`. Abre el detalle de la llamada y mira lo que devolvió el servidor:

| Campo de la respuesta | Para qué sirve |
| --- | --- |
| `alertas` y `skus_distintos` | El dato: 5 SKUs (FSH-EXT-JAR-1029, FSH-MUE-DOR-1015, FSH-DEC-PAR-1024, FSH-DEC-ILU-1017 y FSH-MUE-SIL-1008) en las 3 tiendas |
| `regla` | La definición de quiebra de stock de FS-KB-03 que se ha aplicado |
| `fuente` y `consulta` | De qué tabla sale y con qué consulta exacta: la **trazabilidad** de la cifra (sesión 4.4) |

- Pide después: `¿De dónde sale ese dato?`. El agente debería contestar con la fuente sin volver a llamar al servidor.

## Problemas frecuentes

| Síntoma | Causa probable | Qué hacer |
| --- | --- | --- |
| Error 401 o "Falta la clave" | Clave mal copiada (con espacios) o *Header name* distinto de `X-API-Key` | Edita la conexión en **Tools** > *FraSoHome datos* y vuelve a pegarla |
| El agente no llama al servidor y contesta de Knowledge | Orquestación clásica o descripción del servidor demasiado vaga | Revisa el paso 0 y la *Server description* |
| No aparece la opción *Model Context Protocol* o se bloquea al crear | Política de datos (DLP) del entorno que no permite conectores personalizados | Usa tu entorno de prueba de Copilot Studio, no el de tu empresa |
| La primera llamada tarda o falla y la segunda funciona | El servidor estaba arrancando | Repite la pregunta |
| "fecha_inicio debe tener formato AAAA-MM-DD" | El agente pasó la fecha en otro formato | El propio mensaje le dice cómo corregirlo; si insiste, escribe la fecha como 2026-02-01 |

## Checklist de entrega

- ✅ Herramienta *FraSoHome datos* añadida con autenticación por clave y sus 8 herramientas activas.
- ✅ Prueba de las alertas de stock con el Activity map: herramienta llamada, resultado y consulta revisados.
