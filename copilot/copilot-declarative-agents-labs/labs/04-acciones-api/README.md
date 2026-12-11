# Acciones con una API: Ristorante


## Demostración local

Desde la raíz, ejecute `npm run demo:restaurant`. Exponga el contrato de la solución y pruebe:

```powershell
$menu = Invoke-RestMethod 'http://127.0.0.1:7071/api/dishes'
$menu.dishes | Select-Object -First 3
$body = @{ dishes = @(@{ name = $menu.dishes[0].name; quantity = 2 }) } | ConvertTo-Json -Depth 4
Invoke-RestMethod 'http://127.0.0.1:7071/api/orders' -Method Post -ContentType 'application/json' -Body $body
```

Este servidor ejecuta los handlers TypeScript de la solución mediante un adaptador de pruebas. No sustituye a Azure Functions ni proporciona un túnel HTTPS. Los pedidos devuelven un identificador aleatorio y un total; no se guardan ni se envían a un restaurante.

## Ejercicio

1. Prepare el `starter`: `node scripts/prepare.mjs --lab 04 --starter`.
2. Abra su carpeta. Revise `src/functions/dishes.ts`, `placeOrder.ts` y `src/data.json`.
3. En `appPackage/ai-plugin.json`, declare las funciones `getDishes` y `placeOrder`, runtime `OpenApi` y el contrato `apiSpecificationFile/ristorante.yml`. Revise los nombres contra `operationId`.
4. Añada la acción al manifiesto del agente. Escriba instrucciones para consultar el menú y confirmar con el usuario antes de pedir.
5. Ejecute `npm ci` y `npm run build` en la copia. Inicie F5 con la configuración del proyecto y la cuenta de Microsoft 365. El Toolkit inicia Functions y el túnel; compruebe que `OPENAPI_SERVER_URL` corresponde a ese túnel.
6. Pruebe la API con `api.http`. Después pida al agente platos sin un alérgeno presente en el menú, seleccione un plato y confirme un pedido.

## Solución y comprobaciones

Prepare `node scripts/prepare.mjs --lab 04` para comparar. Incluye plugin, acción e instrucciones. En `solution` se corrigieron validación de JSON nulo, cantidades negativas/fraccionarias, platos ambiguos, normalización de alérgenos y suma en céntimos.

Revise que una consulta use GET y que un pedido confirmado use POST. Compruebe errores 400 para un pedido vacío y un plato inexistente. No considere validada una respuesta si el agente inventa el menú o no invoca la función. La API anónima sigue siendo un ejemplo de formación: use datos de muestra y cierre el túnel al finalizar.


Consulte [preparación](../../docs/preparacion.md) y [cobertura oficial](../../docs/cobertura.md).
