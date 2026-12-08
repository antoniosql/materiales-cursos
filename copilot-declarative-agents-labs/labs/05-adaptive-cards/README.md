# Respuestas con Adaptive Cards


## Ejercicio

1. Prepare `node scripts/prepare.mjs --lab 05 --starter`. Este punto de partida ya incluye plugin y acción, pero no la presentación final con tarjetas.
2. Cree `cards/dish.json` para un plato y `cards/order.json` para un pedido. Use Adaptive Cards 1.5 y añada datos de ejemplo `.data.json` para previsualizarlas.
3. En la función `getDishes` del plugin, configure `response_semantics.data_path` como `$.dishes`; la plantilla se aplica a cada objeto del array.
4. En `placeOrder`, configure `data_path` como `$`; la respuesta es un objeto con `order_id`, `status` y `total_price`.
5. Pegue cada plantilla en `static_template` de su función. Los archivos de `cards/` son ayudas de edición: modificar uno no actualiza automáticamente la copia embebida en el plugin.
6. Instale dependencias, compile y pruebe con Toolkit como en el módulo 4. Use la previsualización para revisar textos largos, importes y campos vacíos.

## Solución

`node scripts/prepare.mjs --lab 05` prepara la solución. Revise `cards/` y `appPackage/ai-plugin.json`. La plantilla del pedido usa una interpolación con espacio para representar el identificador numérico como texto.

## Demostración y aceptación

Consulte varios platos, examine sus referencias y tarjetas, y confirme un pedido para visualizar su resultado. Las tarjetas de resultados múltiples pueden aparecer al abrir las citas; el pedido individual puede mostrarse directamente. Compruebe la experiencia real del cliente que utilice en clase.

Los nombres, precios, alérgenos y total deben proceder del JSON real de la API. Cambie un valor en los datos de previsualización y demuestre que eso no modifica el backend. Las tarjetas son de presentación; no añaden una operación de compra nueva.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
