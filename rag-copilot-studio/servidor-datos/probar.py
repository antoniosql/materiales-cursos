"""Comprueba un servidor desplegado como lo usará Copilot Studio.

    python probar.py https://<tu-app>.azurecontainerapps.io <clave>
"""

import asyncio
import json
import sys

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def main(base: str, clave: str) -> None:
    async with streamablehttp_client(base.rstrip("/") + "/mcp", headers={"X-API-Key": clave}) as (r, w, _):
        async with ClientSession(r, w) as s:
            await s.initialize()
            herramientas = [t.name for t in (await s.list_tools()).tools]
            print("Herramientas:", ", ".join(herramientas))
            res = await s.call_tool("ventas_netas", {"fecha_inicio": "2026-02-01", "fecha_fin": "2026-02-15", "canal": "Online"})
            datos = json.loads(res.content[0].text)
            ok = datos["NetSalesEUR"] == 21429.39 and datos["Orders"] == 272
            print("Ventas netas online 1-15 feb:", datos["NetSalesEUR"], "EUR,", datos["Orders"], "pedidos", "-> OK" if ok else "-> NO CUADRA")
            res = await s.call_tool("historial_cliente", {"customer_id": "C0018"})
            print("Último episodio de C0018:", json.loads(res.content[0].text)["ultimo_episodio"]["InteractionID"], "(esperado I0016)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    asyncio.run(main(sys.argv[1], sys.argv[2].strip()))
