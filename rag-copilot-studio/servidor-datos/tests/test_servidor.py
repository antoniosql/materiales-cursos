"""Pruebas de extremo a extremo: arrancan el servidor y lo llaman como lo hará Copilot Studio (MCP por HTTP)."""

import asyncio
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import httpx
import pytest
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client  # noqa: F401

RAIZ = Path(__file__).resolve().parents[1]


def _puerto_libre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="module")
def url(tmp_path_factory):
    puerto = _puerto_libre()
    env = {**os.environ,
           "FS_CLAVES": "alumno01:clave-uno,alumno02:clave-dos",
           "FS_MEMORIA_SQLITE": str(tmp_path_factory.mktemp("mem") / "memoria.db")}
    env.pop("FS_TABLA_CONEXION", None)
    proc = subprocess.Popen([sys.executable, "-m", "uvicorn", "frasohome_mcp.servidor:app", "--port", str(puerto)],
                            cwd=RAIZ, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{puerto}"
    for _ in range(100):
        try:
            if httpx.get(base + "/").status_code == 200:
                break
        except httpx.HTTPError:
            time.sleep(0.1)
    yield base
    proc.terminate()
    proc.wait(timeout=10)


def llamar(url, herramienta, argumentos, clave="clave-uno"):
    async def _run():
        async with streamablehttp_client(url + "/mcp", headers={"X-API-Key": clave}) as (r, w, _):
            async with ClientSession(r, w) as s:
                await s.initialize()
                res = await s.call_tool(herramienta, argumentos)
                texto = res.content[0].text if res.content else ""
                return res.isError, (texto if res.isError else json.loads(texto))
    return asyncio.run(_run())


def test_salud_y_clave(url):
    assert httpx.get(url + "/").json()["alumnos_configurados"] == 2
    assert httpx.post(url + "/mcp", json={}).status_code == 401
    assert httpx.post(url + "/mcp", json={}, headers={"X-API-Key": "mala"}).status_code == 401


def test_lista_herramientas(url):
    async def _run():
        async with streamablehttp_client(url + "/mcp", headers={"X-API-Key": "clave-uno"}) as (r, w, _):
            async with ClientSession(r, w) as s:
                await s.initialize()
                return sorted(t.name for t in (await s.list_tools()).tools)
    assert asyncio.run(_run()) == sorted(["ventas_netas", "tasa_devolucion_importe", "buscar_devoluciones",
                                          "estado_devolucion", "stock_disponible", "alertas_quiebra_stock",
                                          "historial_cliente", "registrar_interaccion"])


# ---- cifras esperadas en el LAB 5 y en FS_TestSet_Metrico_Mixto.csv
def test_ventas_netas_online(url):
    err, r = llamar(url, "ventas_netas", {"fecha_inicio": "2026-02-01", "fecha_fin": "2026-02-15", "canal": "Online"})
    assert not err and r["NetSalesEUR"] == 21429.39 and r["Orders"] == 272


def test_tienda_con_mas_ventas(url):
    err, r = llamar(url, "ventas_netas", {"fecha_inicio": "2026-02-10", "fecha_fin": "2026-02-10", "canal": "Tienda", "agrupar_por": "tienda"})
    assert not err and r["grupos"][0]["grupo"] == "MAD01"


def test_pedidos_tienda(url):
    err, r = llamar(url, "ventas_netas", {"fecha_inicio": "2026-02-01", "fecha_fin": "2026-02-07", "canal": "Tienda"})
    assert not err and r["Orders"] == 215


def test_tasa_devolucion_online_febrero(url):
    err, r = llamar(url, "tasa_devolucion_importe", {"fecha_inicio": "2026-02-01", "fecha_fin": "2026-02-28", "canal": "Online"})
    assert not err
    assert r["Importe_devoluciones_EUR"] == 22849.89 and r["NetSalesEUR"] == 26971.17 and r["tasa_pct"] == 84.7


def test_discrepancia_devoluciones_visible(url):
    err, r = llamar(url, "ventas_netas", {"fecha_inicio": "2026-02-01", "fecha_fin": "2026-02-28", "canal": "Online"})
    assert r["desglose_eur"]["ReturnsEUR"] == 1312.45


def test_devoluciones_r04_enero(url):
    err, r = llamar(url, "buscar_devoluciones", {"fecha_inicio": "2026-01-01", "fecha_fin": "2026-01-31", "motivo": "R04"})
    assert not err
    assert [d["ReturnID"] for d in r["devoluciones"]] == ["R000005", "R000016", "R000018", "R000022", "R000043"]
    assert all("CustomerID" not in d for d in r["devoluciones"])


def test_alertas(url):
    err, r = llamar(url, "alertas_quiebra_stock", {"fecha": "2026-02-20"})
    assert r["skus_distintos"] == sorted(["FSH-EXT-JAR-1029", "FSH-MUE-DOR-1015", "FSH-DEC-PAR-1024", "FSH-DEC-ILU-1017", "FSH-MUE-SIL-1008"])


def test_estado_devolucion(url):
    err, r = llamar(url, "estado_devolucion", {"return_id": "R000233"})
    assert r["estado"] == "Aprobada" and r["ReasonDesc"] == "Defecto" and r["StoreID"] == "VLC01"


def test_stock(url):
    err, r = llamar(url, "stock_disponible", {"sku": "FSH-MUE-SOF-1003", "tienda": "MAD01"})
    assert not err and r["fecha_consultada"] == "2026-02-20" and len(r["stock"]) == 1
    assert r["stock"][0]["Date"] == "2026-02-19" and r["stock"][0]["AvailableUnits"] == 9


def test_errores_de_parametros(url):
    err, msg = llamar(url, "ventas_netas", {"fecha_inicio": "01/02/2026", "fecha_fin": "2026-02-15"})
    assert err and "AAAA-MM-DD" in msg


# ---- memoria (LAB 5b y FS_TestSet_Memoria.csv)
def test_historial_c0018(url):
    err, r = llamar(url, "historial_cliente", {"customer_id": "C0018"})
    assert r["ultimo_episodio"]["InteractionID"] == "I0016"
    pendientes = {p["InteractionID"] for p in r["compromisos_pendientes"]}
    assert pendientes == {"I0013", "I0016"}  # la excepción Oro (I0011) está sustituida


def test_historial_no_lista(url):
    err, msg = llamar(url, "historial_cliente", {"customer_id": "Barcelona"})
    assert err and "listados" in msg


def test_registrar_y_aislamiento(url):
    err, r = llamar(url, "registrar_interaccion", {"customer_id": "C0045", "canal": "Teléfono", "tema": "Entrega",
                                                   "resumen": "Confirmamos la entrega del pedido nuevo.",
                                                   "compromiso": "Entrega el 2026-02-25 por la tarde", "fecha_limite": "2026-02-25"})
    assert not err and r["episodio"]["InteractionID"] == "I0018" and r["episodio"]["InteractionDate"] == "2026-02-20"
    _, propio = llamar(url, "historial_cliente", {"customer_id": "C0045"})
    assert propio["ultimo_episodio"]["InteractionID"] == "I0018"
    _, ajeno = llamar(url, "historial_cliente", {"customer_id": "C0045"}, clave="clave-dos")
    assert ajeno["ultimo_episodio"]["InteractionID"] == "I0017"


def test_registrar_rechaza_pii(url):
    err, msg = llamar(url, "registrar_interaccion", {"customer_id": "C0045", "canal": "Email", "tema": "Entrega",
                                                     "resumen": "Su correo es cliente@ejemplo.com y su móvil 612 345 678"})
    assert err and "email" in msg and "teléfono" in msg


def test_sustituye_mismo_cliente(url):
    err, msg = llamar(url, "registrar_interaccion", {"customer_id": "C0045", "canal": "Chat", "tema": "Devolución",
                                                     "resumen": "Cambio de compromiso.", "sustituye": "I0016"})
    assert err and "mismo cliente" in msg
