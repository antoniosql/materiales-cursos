"""Datos estructurados del caso FraSoHome, cargados desde los CSV del pack.

Los CSV se cargan en una base SQLite en memoria al arrancar. Los datos son de
solo lectura: ninguna herramienta los modifica. Cada función devuelve, además
del resultado, la fórmula aplicada, la fuente y la consulta SQL, para que el
agente pueda explicar de dónde sale cada cifra (trazabilidad, sesión 4.4).
"""

from __future__ import annotations

import csv
import re
import sqlite3
from datetime import date
from pathlib import Path

TABLAS = {
    "FS_Tiendas": "FS_Tiendas.csv",
    "FS_Productos": "FS_Productos.csv",
    "FS_Clientes": "FS_Clientes.csv",
    "FS_VentasResumenDiario": "FS_VentasResumenDiario.csv",
    "FS_DevolucionesFact": "FS_DevolucionesFact.csv",
    "FS_StockDiario": "FS_StockDiario.csv",
    "FS_Alertas_Stockout": "FS_Alertas_Stockout.csv",
    "FS_InteraccionesCliente": "FS_InteraccionesCliente.csv",
}

NUMERICAS = {
    "GrossSalesEUR", "DiscountsEUR", "PointsDiscountEUR", "ReturnsEUR", "NetSalesEUR",
    "Orders", "Units", "RefundAmountEUR", "OnHandUnits", "ReservedUnits", "BlockedUnits",
    "AvailableUnits", "SalesUnitsLast7d", "StandardCostEUR", "ListPriceEUR",
}

CANALES = ("Online", "Tienda", "Ambos")


class ErrorConsulta(ValueError):
    """Parámetros no válidos. El mensaje se devuelve al agente para que corrija la llamada."""


def _fecha(valor: str, nombre: str) -> str:
    try:
        return date.fromisoformat(valor.strip()).isoformat()
    except Exception as exc:  # noqa: BLE001
        raise ErrorConsulta(f"{nombre} debe tener formato AAAA-MM-DD (recibido: {valor!r}).") from exc


def _canal(valor: str | None) -> str:
    v = (valor or "Ambos").strip().capitalize()
    if v not in CANALES:
        raise ErrorConsulta(f"canal debe ser Online, Tienda o Ambos (recibido: {valor!r}).")
    return v


def _r2(x: float | None) -> float:
    return round(float(x or 0), 2)


class Datos:
    def __init__(self, carpeta: Path):
        self.carpeta = Path(carpeta)
        self.db = sqlite3.connect(":memory:", check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        for tabla, fichero in TABLAS.items():
            self._cargar(tabla, self.carpeta / fichero)
        self.tiendas = [r["StoreID"] for r in self.db.execute("SELECT StoreID FROM FS_Tiendas")]
        self.clientes = {r["CustomerID"] for r in self.db.execute("SELECT CustomerID FROM FS_Clientes")}

    def _cargar(self, tabla: str, ruta: Path) -> None:
        with open(ruta, encoding="utf-8-sig", newline="") as f:
            lector = csv.DictReader(f)
            columnas = lector.fieldnames or []
            tipos = ", ".join(f'"{c}" {"REAL" if c in NUMERICAS else "TEXT"}' for c in columnas)
            self.db.execute(f'CREATE TABLE "{tabla}" ({tipos})')
            filas = [[(float(r[c]) if c in NUMERICAS and r[c] != "" else r[c]) for c in columnas] for r in lector]
            marcas = ", ".join("?" for _ in columnas)
            self.db.executemany(f'INSERT INTO "{tabla}" VALUES ({marcas})', filas)

    # ------------------------------------------------------------------ utilidades
    def _tienda(self, valor: str | None) -> str:
        v = (valor or "Todas").strip().upper()
        if v in ("TODAS", ""):
            return "Todas"
        if v not in self.tiendas + ["ONLINE"]:
            raise ErrorConsulta(f"tienda debe ser una de {', '.join(self.tiendas)}, ONLINE o Todas (recibido: {valor!r}).")
        return v

    def _filtros(self, col_fecha: str, desde: str, hasta: str, canal: str, tienda: str):
        where = [f"{col_fecha} BETWEEN ? AND ?"]
        params: list = [desde, hasta]
        if canal != "Ambos":
            where.append("Channel = ?")
            params.append(canal)
        if tienda != "Todas":
            where.append("StoreID = ?")
            params.append(tienda)
        return " AND ".join(where), params

    @staticmethod
    def _sql_legible(sql: str, params: list) -> str:
        texto = " ".join(sql.split())
        for p in params:
            texto = texto.replace("?", repr(p) if isinstance(p, str) else str(p), 1)
        return texto

    # ------------------------------------------------------------------ ventas
    def ventas_netas(self, fecha_inicio: str, fecha_fin: str, canal: str = "Ambos",
                     tienda: str = "Todas", agrupar_por: str = "ninguno") -> dict:
        desde, hasta = _fecha(fecha_inicio, "fecha_inicio"), _fecha(fecha_fin, "fecha_fin")
        if desde > hasta:
            raise ErrorConsulta("fecha_inicio no puede ser posterior a fecha_fin.")
        canal, tienda = _canal(canal), self._tienda(tienda)
        grupo = {"ninguno": None, "tienda": "StoreID", "canal": "Channel", "dia": "Date"}.get((agrupar_por or "ninguno").lower())
        if (agrupar_por or "ninguno").lower() not in ("ninguno", "tienda", "canal", "dia"):
            raise ErrorConsulta("agrupar_por debe ser ninguno, tienda, canal o dia.")
        where, params = self._filtros("Date", desde, hasta, canal, tienda)
        agregados = ("ROUND(SUM(NetSalesEUR),2) AS NetSalesEUR, ROUND(SUM(GrossSalesEUR),2) AS GrossSalesEUR, "
                     "ROUND(SUM(DiscountsEUR),2) AS DiscountsEUR, ROUND(SUM(PointsDiscountEUR),2) AS PointsDiscountEUR, "
                     "ROUND(SUM(ReturnsEUR),2) AS ReturnsEUR, CAST(SUM(Orders) AS INTEGER) AS Orders, COUNT(*) AS filas")
        sql = f"SELECT {agregados} FROM FS_VentasResumenDiario WHERE {where}"
        total = dict(self.db.execute(sql, params).fetchone())
        resultado = {
            "metrica": "Ventas netas",
            "periodo": f"{desde} a {hasta}",
            "canal": canal,
            "tienda": tienda,
            "NetSalesEUR": _r2(total["NetSalesEUR"]),
            "Orders": int(total["Orders"] or 0),
            "ticket_medio_eur": _r2((total["NetSalesEUR"] or 0) / total["Orders"]) if total["Orders"] else None,
            "desglose_eur": {
                "GrossSalesEUR": _r2(total["GrossSalesEUR"]),
                "DiscountsEUR": _r2(total["DiscountsEUR"]),
                "PointsDiscountEUR": _r2(total["PointsDiscountEUR"]),
                "ReturnsEUR": _r2(total["ReturnsEUR"]),
            },
            "filas_usadas": total["filas"],
            "formula": "Ventas netas = Ventas brutas - Descuentos comerciales - Descuento por puntos - Devoluciones (FS-KB-03)",
            "fuente": "FS_VentasResumenDiario",
            "consulta": self._sql_legible(sql, params),
        }
        if grupo:
            sql_g = (f"SELECT {grupo} AS grupo, ROUND(SUM(NetSalesEUR),2) AS NetSalesEUR, CAST(SUM(Orders) AS INTEGER) AS Orders "
                     f"FROM FS_VentasResumenDiario WHERE {where} GROUP BY {grupo} ORDER BY NetSalesEUR DESC")
            resultado["agrupado_por"] = agrupar_por
            resultado["grupos"] = [dict(r) for r in self.db.execute(sql_g, params)]
            resultado["consulta_grupos"] = self._sql_legible(sql_g, params)
        if total["filas"] == 0:
            resultado["aviso"] = "No hay datos para ese filtro. El caso cubre del 2026-01-01 al 2026-02-20."
        return resultado

    # ------------------------------------------------------------------ devoluciones
    def tasa_devolucion_importe(self, fecha_inicio: str, fecha_fin: str, canal: str = "Ambos", tienda: str = "Todas") -> dict:
        ventas = self.ventas_netas(fecha_inicio, fecha_fin, canal, tienda)
        desde, hasta = _fecha(fecha_inicio, "fecha_inicio"), _fecha(fecha_fin, "fecha_fin")
        where, params = self._filtros("ReturnDate", desde, hasta, _canal(canal), self._tienda(tienda))
        sql = (f"SELECT ROUND(SUM(RefundAmountEUR),2) AS importe, COUNT(*) AS n FROM FS_DevolucionesFact "
               f"WHERE {where} AND Approved = 'Sí'")
        fila = self.db.execute(sql, params).fetchone()
        importe = _r2(fila["importe"])
        netas = ventas["NetSalesEUR"]
        return {
            "metrica": "Tasa de devolución (importe)",
            "periodo": ventas["periodo"],
            "canal": ventas["canal"],
            "tienda": ventas["tienda"],
            "Importe_devoluciones_EUR": importe,
            "devoluciones_aprobadas": fila["n"],
            "NetSalesEUR": netas,
            "tasa_pct": round(100 * importe / netas, 1) if netas > 0 else None,
            "formula": "Tasa de devolución (importe) = Importe_devoluciones / Ventas netas (FS-KB-03)",
            "fuentes": {
                "Importe_devoluciones": "FS_DevolucionesFact (solo Approved = 'Sí')",
                "Ventas netas": "FS_VentasResumenDiario",
            },
            "consulta": self._sql_legible(sql, params),
        }

    def buscar_devoluciones(self, fecha_inicio: str, fecha_fin: str, motivo: str | None = None,
                            canal: str = "Ambos", tienda: str = "Todas", solo_aprobadas: bool = True,
                            limite: int = 5) -> dict:
        desde, hasta = _fecha(fecha_inicio, "fecha_inicio"), _fecha(fecha_fin, "fecha_fin")
        where, params = self._filtros("ReturnDate", desde, hasta, _canal(canal), self._tienda(tienda))
        if motivo:
            m = motivo.strip().upper()
            if not re.fullmatch(r"R0[1-9]", m):
                raise ErrorConsulta("motivo debe ser un ReasonCode de R01 a R09 (por ejemplo R04 = Daño transporte).")
            where += " AND ReasonCode = ?"
            params.append(m)
        if solo_aprobadas:
            where += " AND Approved = 'Sí'"
        limite = max(1, min(int(limite or 5), 20))
        cols = "ReturnID, ReturnDate, Channel, StoreID, ProductID, Units, RefundAmountEUR, ReasonCode, ReasonDesc, Approved"
        sql_n = f"SELECT COUNT(*) FROM FS_DevolucionesFact WHERE {where}"
        sql = f"SELECT {cols} FROM FS_DevolucionesFact WHERE {where} ORDER BY ReturnDate, ReturnID LIMIT {limite}"
        return {
            "total_coincidencias": self.db.execute(sql_n, params).fetchone()[0],
            "mostradas": limite,
            "devoluciones": [dict(r) for r in self.db.execute(sql, params)],
            "nota": "Por política de datos (FS-KB-08) los listados no incluyen el CustomerID.",
            "fuente": "FS_DevolucionesFact",
            "consulta": self._sql_legible(sql, params),
        }

    def estado_devolucion(self, return_id: str) -> dict:
        rid = (return_id or "").strip().upper()
        if not re.fullmatch(r"R\d{6}", rid):
            raise ErrorConsulta("return_id debe tener el formato R000123.")
        sql = ("SELECT d.ReturnID, d.ReturnDate, d.Channel, d.StoreID, d.ProductID, p.ProductName, d.Units, "
               "d.RefundAmountEUR, d.ReasonCode, d.ReasonDesc, d.Condition, d.Approved "
               "FROM FS_DevolucionesFact d LEFT JOIN FS_Productos p ON p.ProductID = d.ProductID WHERE d.ReturnID = ?")
        fila = self.db.execute(sql, [rid]).fetchone()
        if not fila:
            return {"encontrada": False, "ReturnID": rid, "mensaje": "No existe ninguna devolución con ese identificador."}
        datos = dict(fila)
        datos["estado"] = "Aprobada" if datos["Approved"] == "Sí" else "No aprobada"
        return {"encontrada": True, **datos, "fuente": "FS_DevolucionesFact", "consulta": self._sql_legible(sql, [rid])}

    # ------------------------------------------------------------------ stock
    def stock_disponible(self, sku: str, tienda: str = "Todas", fecha: str | None = None) -> dict:
        s = (sku or "").strip().upper()
        if not re.fullmatch(r"FSH-[A-Z]{3}-[A-Z]{3}-\d{4}", s):
            raise ErrorConsulta("sku debe tener el formato FSH-MUE-SOF-1003.")
        tienda = self._tienda(tienda)
        if fecha:
            f = _fecha(fecha, "fecha")
        else:
            f = self.db.execute("SELECT MAX(Date) FROM FS_StockDiario").fetchone()[0]
        # Último registro de cada tienda en esa fecha o antes (no todos los SKU se registran a diario)
        where = ("s.ProductID = ? AND s.Date = (SELECT MAX(x.Date) FROM FS_StockDiario x "
                 "WHERE x.ProductID = s.ProductID AND x.StoreID = s.StoreID AND x.Date <= ?)")
        params = [s, f]
        if tienda != "Todas":
            where += " AND s.StoreID = ?"
            params.append(tienda)
        sql = ("SELECT s.Date, s.StoreID, s.ProductID, p.ProductName, s.OnHandUnits, s.ReservedUnits, s.BlockedUnits, "
               f"s.AvailableUnits FROM FS_StockDiario s LEFT JOIN FS_Productos p ON p.ProductID = s.ProductID WHERE {where} ORDER BY s.StoreID")
        filas = [dict(r) for r in self.db.execute(sql, params)]
        for r in filas:
            for c in ("OnHandUnits", "ReservedUnits", "BlockedUnits", "AvailableUnits"):
                r[c] = int(r[c])
        res = {
            "fecha_consultada": f,
            "nota": "Cada fila muestra el último recuento de esa tienda en la fecha consultada o antes (columna Date).",
            "sku": s,
            "stock": filas,
            "formula": "Stock disponible = Stock en mano - Reservado - Bloqueado (FS-KB-03)",
            "fuente": "FS_StockDiario",
            "consulta": self._sql_legible(sql, params),
        }
        if not filas:
            res["aviso"] = "No hay stock registrado para ese SKU, tienda y fecha."
        return res

    def alertas_quiebra_stock(self, fecha: str | None = None, tienda: str = "Todas", limite: int = 15) -> dict:
        tienda = self._tienda(tienda)
        f = _fecha(fecha, "fecha") if fecha else self.db.execute("SELECT MAX(AlertDate) FROM FS_Alertas_Stockout").fetchone()[0]
        where, params = "a.AlertDate = ?", [f]
        if tienda != "Todas":
            where += " AND a.StoreID = ?"
            params.append(tienda)
        limite = max(1, min(int(limite or 15), 50))
        sql = ("SELECT a.AlertDate, a.StoreID, a.ProductID, p.ProductName, a.AvailableUnits, a.SalesUnitsLast7d, a.Priority "
               "FROM FS_Alertas_Stockout a LEFT JOIN FS_Productos p ON p.ProductID = a.ProductID "
               f"WHERE {where} ORDER BY CASE a.Priority WHEN 'Alta' THEN 1 WHEN 'Media' THEN 2 ELSE 3 END, a.SalesUnitsLast7d DESC LIMIT {limite}")
        filas = [dict(r) for r in self.db.execute(sql, params)]
        for r in filas:
            r["AvailableUnits"], r["SalesUnitsLast7d"] = int(r["AvailableUnits"]), int(r["SalesUnitsLast7d"])
        return {
            "fecha": f,
            "tienda": tienda,
            "skus_distintos": sorted({r["ProductID"] for r in filas}),
            "alertas": filas,
            "regla": "Quiebra de stock: stock disponible = 0 y ventas de los últimos 7 días > 0 (FS-KB-03)",
            "fuente": "FS_Alertas_Stockout",
            "consulta": self._sql_legible(sql, params),
        }

    # ------------------------------------------------------------------ memoria (semilla)
    def episodios_semilla(self) -> list[dict]:
        return [dict(r) for r in self.db.execute("SELECT * FROM FS_InteraccionesCliente ORDER BY InteractionID")]
