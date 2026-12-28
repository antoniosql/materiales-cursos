"""Servidor MCP de datos de FraSoHome para los laboratorios de Copilot Studio.

Expone por HTTP (transporte Streamable HTTP, ruta /mcp) las herramientas de
datos y de memoria que usan los LAB 4, 5 y 5b. Cada alumno se conecta con su
propia clave (cabecera X-API-Key).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Annotated, Literal

from mcp.server.fastmcp import Context, FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import Field
from starlette.responses import JSONResponse

from .datos import Datos, ErrorConsulta
from .memoria import MemoriaAtencion, almacen_desde_entorno

RAIZ = Path(__file__).resolve().parents[2]
CARPETA_DATOS = Path(os.environ.get("FS_DATOS_DIR", RAIZ / "materiales" / "Datos_Estructurados"))
FECHA_CASO = os.environ.get("FS_FECHA_CASO", "2026-02-20")

INSTRUCCIONES = f"""Datos estructurados de FraSoHome (cadena ficticia de muebles y decoración).
La fecha de referencia del caso es {FECHA_CASO}; los datos van del 2026-01-01 al {FECHA_CASO}.
Usa estas herramientas para cifras, estados y memoria de atención. Las políticas y las
definiciones oficiales están en los documentos (Knowledge), no aquí.
Cada respuesta incluye la fórmula, la fuente y la consulta usadas: cítalas al dar una cifra."""


def _cargar_claves() -> dict[str, str]:
    """FS_CLAVES='alumno01:clave1,alumno02:clave2' -> {clave: alumno}."""
    claves: dict[str, str] = {}
    for par in filter(None, (p.strip() for p in os.environ.get("FS_CLAVES", "").split(","))):
        alumno, _, clave = par.partition(":")
        if alumno and clave:
            claves[clave.strip()] = alumno.strip()
    return claves


CLAVES = _cargar_claves()
SIN_CLAVE = os.environ.get("FS_SIN_CLAVE") == "1"

datos = Datos(CARPETA_DATOS)
memoria = MemoriaAtencion(datos, almacen_desde_entorno(), FECHA_CASO)

mcp = FastMCP(
    "FraSoHome datos",
    instructions=INSTRUCCIONES,
    stateless_http=True,
    json_response=True,
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)


def _espacio(ctx: Context) -> str:
    peticion = getattr(ctx.request_context, "request", None)
    alumno = getattr(getattr(peticion, "state", None), "alumno", None) if peticion is not None else None
    return alumno or "local"


def _ejecutar(funcion, *args, **kwargs):
    try:
        return funcion(*args, **kwargs)
    except ErrorConsulta as exc:
        raise ToolError(str(exc)) from exc


Canal = Literal["Online", "Tienda", "Ambos"]
Tienda = Annotated[str, Field(description="MAD01, BCN01, VLC01, ONLINE o Todas")]
Fecha = Annotated[str, Field(description="Fecha en formato AAAA-MM-DD")]


# ---------------------------------------------------------------- herramientas de datos vivos
@mcp.tool()
def ventas_netas(
    fecha_inicio: Fecha,
    fecha_fin: Fecha,
    canal: Canal = "Ambos",
    tienda: Tienda = "Todas",
    agrupar_por: Annotated[Literal["ninguno", "tienda", "canal", "dia"], Field(description="Desglose opcional, ordenado de mayor a menor")] = "ninguno",
) -> dict:
    """Calcula las ventas netas (NetSalesEUR) y los pedidos (Orders) de FraSoHome en un periodo, por canal y tienda.
    Úsala para ventas, pedidos, ticket medio o para saber qué tienda o día vendió más (agrupar_por).
    Si el usuario no da periodo o canal, pregúntaselo antes de llamarla."""
    return _ejecutar(datos.ventas_netas, fecha_inicio, fecha_fin, canal, tienda, agrupar_por)


@mcp.tool()
def tasa_devolucion_importe(fecha_inicio: Fecha, fecha_fin: Fecha, canal: Canal = "Ambos", tienda: Tienda = "Todas") -> dict:
    """Calcula la tasa de devolución en importe: importe de devoluciones aprobadas / ventas netas del mismo periodo,
    canal y tienda. Devuelve los dos importes, la tasa en % y la fórmula."""
    return _ejecutar(datos.tasa_devolucion_importe, fecha_inicio, fecha_fin, canal, tienda)


@mcp.tool()
def buscar_devoluciones(
    fecha_inicio: Fecha,
    fecha_fin: Fecha,
    motivo: Annotated[str, Field(description="ReasonCode: R01 Cambio de opinión, R02 No encaja, R03 Defecto, R04 Daño transporte, R05 Faltan piezas, R06 Error preparación. Vacío = todos")] = "",
    canal: Canal = "Ambos",
    tienda: Tienda = "Todas",
    solo_aprobadas: bool = True,
    limite: Annotated[int, Field(ge=1, le=20)] = 5,
) -> dict:
    """Lista devoluciones (ReturnID, fecha, tienda, producto, importe, motivo) que cumplen un filtro, ordenadas por fecha.
    Devuelve también cuántas coinciden en total. No incluye datos de clientes."""
    return _ejecutar(datos.buscar_devoluciones, fecha_inicio, fecha_fin, motivo, canal, tienda, solo_aprobadas, limite)


@mcp.tool()
def estado_devolucion(return_id: Annotated[str, Field(description="Identificador de la devolución, por ejemplo R000233")]) -> dict:
    """Consulta el estado actual de UNA devolución por su identificador: si está aprobada, motivo, tienda, producto e importe."""
    return _ejecutar(datos.estado_devolucion, return_id)


@mcp.tool()
def stock_disponible(
    sku: Annotated[str, Field(description="SKU, por ejemplo FSH-MUE-SOF-1003")],
    tienda: Tienda = "Todas",
    fecha: Annotated[str, Field(description="AAAA-MM-DD. Vacío = la última fecha disponible")] = "",
) -> dict:
    """Consulta el stock de un SKU por tienda en una fecha: en mano, reservado, bloqueado y disponible."""
    return _ejecutar(datos.stock_disponible, sku, tienda, fecha)


@mcp.tool()
def alertas_quiebra_stock(
    fecha: Annotated[str, Field(description="AAAA-MM-DD. Vacío = la última fecha con alertas")] = "",
    tienda: Tienda = "Todas",
    limite: Annotated[int, Field(ge=1, le=50)] = 15,
) -> dict:
    """Lista los SKUs en quiebra de stock (disponible = 0 con ventas en los últimos 7 días), por prioridad."""
    return _ejecutar(datos.alertas_quiebra_stock, fecha, tienda, limite)


# ---------------------------------------------------------------- memoria de atención
@mcp.tool()
def historial_cliente(
    ctx: Context,
    customer_id: Annotated[str, Field(description="Un único CustomerID que aporta el usuario, por ejemplo C0018")],
) -> dict:
    """Lee la memoria de atención de UN cliente: qué se habló, qué se le prometió y qué compromisos siguen pendientes.
    Úsala cuando pregunten qué pasó, qué se acordó o qué se prometió a un cliente concreto y el usuario dé su CustomerID.
    No sirve para listar clientes ni para políticas (eso está en Knowledge)."""
    return _ejecutar(memoria.historial, _espacio(ctx), customer_id)


@mcp.tool()
def registrar_interaccion(
    ctx: Context,
    customer_id: Annotated[str, Field(description="CustomerID del cliente, por ejemplo C0045")],
    canal: Annotated[Literal["Teléfono", "Chat", "Email", "Tienda"], Field(description="Canal de la conversación")],
    tema: Annotated[str, Field(description="Tema breve: Devolución, Entrega, Fidelización…")],
    resumen: Annotated[str, Field(description="Una o dos frases sobre lo hablado. Sin datos de pago, emails ni teléfonos")],
    compromiso: Annotated[str, Field(description="Lo que se promete al cliente, si hay algo")] = "",
    estado: Literal["Pendiente", "Cumplido", "Cancelado"] = "Pendiente",
    fecha_limite: Annotated[str, Field(description="AAAA-MM-DD en que vence el compromiso, si lo hay")] = "",
    sustituye: Annotated[str, Field(description="InteractionID del episodio al que sustituye, si cambia un compromiso anterior")] = "",
    relacionado: Annotated[str, Field(description="ReturnID u otro identificador relacionado, si lo hay")] = "",
) -> dict:
    """Registra UN episodio nuevo de atención en la memoria. Úsala solo cuando el usuario pida registrar o apuntar algo,
    o cuando cierre un compromiso con el cliente. Nunca modifica episodios anteriores: si un compromiso cambia,
    registra uno nuevo indicando en 'sustituye' a cuál reemplaza. Rechaza datos de pago, emails y teléfonos."""
    return _ejecutar(memoria.registrar, _espacio(ctx), customer_id, canal, tema, resumen,
                     compromiso, estado, fecha_limite, sustituye, relacionado)


# ---------------------------------------------------------------- aplicación HTTP
class ClaveAPI:
    """Middleware ASGI: exige una clave válida en /mcp y guarda el alumno en la petición."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or not scope["path"].startswith("/mcp"):
            return await self.app(scope, receive, send)
        cabeceras = {k.decode().lower(): v.decode() for k, v in scope.get("headers", [])}
        clave = cabeceras.get("x-api-key") or cabeceras.get("authorization", "").removeprefix("Bearer ").strip()
        alumno = CLAVES.get(clave) if clave else None
        if not alumno and SIN_CLAVE:
            alumno = "local"
        if not alumno:
            respuesta = JSONResponse({"error": "Falta la clave o no es válida. Añádela en la cabecera X-API-Key."}, status_code=401)
            return await respuesta(scope, receive, send)
        scope.setdefault("state", {})["alumno"] = alumno
        return await self.app(scope, receive, send)


@mcp.custom_route("/", methods=["GET"])
async def salud(_request):
    return JSONResponse({"servicio": "FraSoHome datos (MCP)", "estado": "ok", "mcp": "/mcp", "fecha_caso": FECHA_CASO,
                         "alumnos_configurados": len(set(CLAVES.values()))})


def crear_app():
    return ClaveAPI(mcp.streamable_http_app())


app = crear_app()


def main():
    import uvicorn

    uvicorn.run("frasohome_mcp.servidor:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))


if __name__ == "__main__":
    main()
