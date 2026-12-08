# Reto: conversar con datos de Northwind


## Cuatro ejercicios

1. **Contrato OpenAPI:** documente la API pública Northwind de solo lectura y las operaciones para listar clientes, recuperar un cliente y listar pedidos filtrados por cliente. Fije `$format=json`; use páginas pequeñas.
2. **Agente declarativo:** cree un asistente de ventas y delimite lo que puede responder.
3. **Acción:** conecte las operaciones del contrato con el plugin; los nombres de función y `operationId` deben coincidir.
4. **Tarjetas:** muestre un cliente individual y los pedidos. Distinga un objeto de una colección.

Empiece con `node scripts/prepare.mjs --lab 06 --starter`. La solución propuesta se prepara con `node scripts/prepare.mjs --lab 06`.

## Archivos de la solución

- `appPackage/apiSpecificationFile/northwind.json`: OpenAPI 3.0.1 con `getCustomers`, `getCustomer` y `getOrders`.
- `appPackage/ai-plugin.json`: runtime sin autenticación para el servicio público, funciones y plantillas de tarjeta.
- `cards/`: plantillas de cliente y pedido para trabajar en la presentación.
- `api.http`: peticiones de contraste al servicio.
- `appPackage/instruction.txt`: limita páginas, obliga a usar datos recuperados y evita conclusiones sobre totales globales a partir de una muestra.

## Comprobación antes de clase

Desde la raíz ejecute `npm run check:northwind`. Comprueba tres peticiones reales, el formato JSON y los campos clave. Necesita conexión a Internet. Si falla, revise el servicio público antes de depurar el agente. Las pruebas offline usan fixtures sintéticos: no prueban disponibilidad ni exactitud actual del servicio.

```http
GET https://services.odata.org/northwind/northwind.svc/Customers?$top=5&$format=json
Accept: application/json

GET https://services.odata.org/northwind/northwind.svc/Customers('ALFKI')?$format=json
Accept: application/json

GET https://services.odata.org/northwind/northwind.svc/Orders?$filter=CustomerID%20eq%20'ALFKI'&$top=5&$orderby=OrderDate%20desc&$format=json
Accept: application/json
```

El contrato espera colecciones en `value` y un cliente individual como objeto. Si el servicio devuelve XML, verifique `$format=json`; si devuelve otra estructura, adapte contrato, `data_path` y pruebas antes de continuar. No confunda las fechas históricas de Northwind con pedidos del año actual.

## Pruebas en Copilot

Pida cinco clientes de Alemania; consulte el cliente ALFKI; pida sus cinco pedidos más recientes; solicite un cliente inexistente. Contraste los valores y las tarjetas con `api.http`. Pregunte por el total de pedidos de toda la empresa: debe advertir que los resultados paginados no permiten inferirlo. No se implementan cambios de datos.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
