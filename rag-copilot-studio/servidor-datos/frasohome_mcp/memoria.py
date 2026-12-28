"""Memoria episódica de atención al cliente (LAB 5b).

- Todos los alumnos parten de los mismos 17 episodios (FS_InteraccionesCliente.csv).
- Lo que registra cada alumno se guarda aparte, en su propio espacio (su clave),
  así que nadie ve lo que han escrito los demás.
- Solo se añade: nunca se edita ni se borra un episodio. Un cambio de estado es
  un episodio nuevo que indica a cuál sustituye (columna Supersedes).

Almacenamiento: Azure Table Storage si existe FS_TABLA_CONEXION; si no, un
fichero SQLite local (útil para probar en el portátil).
"""

from __future__ import annotations

import os
import re
import sqlite3
import threading
from typing import Protocol

from .datos import Datos, ErrorConsulta, _fecha

CAMPOS = ["InteractionID", "InteractionDate", "CustomerID", "Channel", "Topic", "RelatedID", "Summary",
          "Commitment", "Status", "DueDate", "Supersedes", "RecordedBy"]
CANALES = ("Teléfono", "Chat", "Email", "Tienda")
ESTADOS = ("Pendiente", "Cumplido", "Cancelado")

# Datos que la política FS-KB-08 prohíbe guardar en la memoria.
PATRONES_PII = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "teléfono": re.compile(r"(?<!\d)(?:\+?34[\s.-]?)?[6789]\d{2}[\s.-]?\d{3}[\s.-]?\d{3}(?!\d)"),
    "tarjeta o cuenta": re.compile(r"(?<!\d)(?:\d[\s-]?){13,19}(?!\d)|\bES\d{2}[\s]?\d{4}"),
    "DNI/NIE": re.compile(r"\b(?:\d{8}|[XYZ]\d{7})[A-Z]\b"),
}


class Almacen(Protocol):
    def leer(self, espacio: str) -> list[dict]: ...
    def anadir(self, espacio: str, registro: dict) -> None: ...


class AlmacenSQLite:
    def __init__(self, ruta: str):
        self._lock = threading.Lock()
        self.db = sqlite3.connect(ruta, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        cols = ", ".join(f'"{c}" TEXT' for c in CAMPOS)
        self.db.execute(f'CREATE TABLE IF NOT EXISTS episodios (espacio TEXT, {cols}, PRIMARY KEY (espacio, InteractionID))')
        self.db.commit()

    def leer(self, espacio: str) -> list[dict]:
        cur = self.db.execute(f"SELECT {', '.join(CAMPOS)} FROM episodios WHERE espacio = ?", [espacio])
        return [dict(r) for r in cur]

    def anadir(self, espacio: str, registro: dict) -> None:
        with self._lock:
            marcas = ", ".join("?" for _ in range(len(CAMPOS) + 1))
            self.db.execute(f"INSERT INTO episodios VALUES ({marcas})", [espacio] + [registro.get(c, "") for c in CAMPOS])
            self.db.commit()


class AlmacenTabla:
    """Azure Table Storage: PartitionKey = espacio (alumno), RowKey = InteractionID."""

    def __init__(self, conexion: str, tabla: str = "interacciones"):
        from azure.data.tables import TableServiceClient  # import diferido: solo hace falta en Azure

        servicio = TableServiceClient.from_connection_string(conexion)
        self.tabla = servicio.create_table_if_not_exists(tabla)

    def leer(self, espacio: str) -> list[dict]:
        filtro = "PartitionKey eq @p"
        filas = self.tabla.query_entities(filtro, parameters={"p": espacio})
        return [{c: str(e.get(c, "") or "") for c in CAMPOS} for e in filas]

    def anadir(self, espacio: str, registro: dict) -> None:
        entidad = {"PartitionKey": espacio, "RowKey": registro["InteractionID"], **registro}
        self.tabla.create_entity(entidad)  # falla si ya existe: nunca sobrescribe


def almacen_desde_entorno() -> Almacen:
    conexion = os.environ.get("FS_TABLA_CONEXION")
    if conexion:
        return AlmacenTabla(conexion)
    return AlmacenSQLite(os.environ.get("FS_MEMORIA_SQLITE", "memoria.db"))


class MemoriaAtencion:
    def __init__(self, datos: Datos, almacen: Almacen, fecha_caso: str):
        self.datos = datos
        self.almacen = almacen
        self.fecha_caso = fecha_caso
        self.semilla = datos.episodios_semilla()
        self._lock = threading.Lock()

    def _cliente(self, customer_id: str) -> str:
        cid = (customer_id or "").strip().upper()
        if not re.fullmatch(r"C\d{4}", cid):
            raise ErrorConsulta("customer_id debe ser un único identificador con el formato C0018. "
                                "La memoria solo se consulta cliente a cliente: no hay listados.")
        if cid not in self.datos.clientes:
            raise ErrorConsulta(f"No existe el cliente {cid}.")
        return cid

    def _todos(self, espacio: str) -> list[dict]:
        return self.semilla + self.almacen.leer(espacio)

    def historial(self, espacio: str, customer_id: str) -> dict:
        cid = self._cliente(customer_id)
        episodios = [dict(e) for e in self._todos(espacio) if e["CustomerID"] == cid]
        sustituidos = {e["Supersedes"] for e in episodios if e.get("Supersedes")}
        for e in episodios:
            e["vigente"] = e["InteractionID"] not in sustituidos
        episodios.sort(key=lambda e: (e["InteractionDate"], e["InteractionID"]), reverse=True)
        pendientes = [
            {k: e[k] for k in ("InteractionID", "InteractionDate", "Commitment", "DueDate")}
            for e in episodios if e["vigente"] and e["Status"] == "Pendiente" and e["Commitment"]
        ]
        return {
            "CustomerID": cid,
            "fecha_del_caso": self.fecha_caso,
            "ultimo_episodio": episodios[0] if episodios else None,
            "compromisos_pendientes": pendientes,
            "episodios": episodios,
            "como_leerlo": ("Los episodios van del más reciente al más antiguo. Un episodio con vigente = false "
                            "fue sustituido por otro posterior (columna Supersedes) y ya no vale."),
            "fuente": "Memoria de atención (FS_InteraccionesCliente + episodios registrados con tu clave)",
        }

    def registrar(self, espacio: str, customer_id: str, canal: str, tema: str, resumen: str,
                  compromiso: str = "", estado: str = "Pendiente", fecha_limite: str = "",
                  sustituye: str = "", relacionado: str = "") -> dict:
        cid = self._cliente(customer_id)
        canal_n = next((c for c in CANALES if c.lower() == (canal or "").strip().lower()), None)
        if not canal_n:
            raise ErrorConsulta(f"canal debe ser uno de: {', '.join(CANALES)}.")
        estado_n = next((s for s in ESTADOS if s.lower() == (estado or "Pendiente").strip().lower()), None)
        if not estado_n:
            raise ErrorConsulta(f"estado debe ser uno de: {', '.join(ESTADOS)}.")
        if not (resumen or "").strip():
            raise ErrorConsulta("resumen es obligatorio: describe en una o dos frases lo hablado.")
        textos = {"tema": tema, "resumen": resumen, "compromiso": compromiso, "relacionado": relacionado}
        detectado = sorted({nombre for t in textos.values() for nombre, p in PATRONES_PII.items() if t and p.search(t)})
        if detectado:
            raise ErrorConsulta("No se guarda: el texto contiene datos que la política FS-KB-08 no permite en la memoria ("
                                + ", ".join(detectado) + "). Resume sin ellos y vuelve a intentarlo.")
        limite = _fecha(fecha_limite, "fecha_limite") if fecha_limite else ""
        with self._lock:
            todos = self._todos(espacio)
            sust = (sustituye or "").strip().upper()
            if sust:
                previo = next((e for e in todos if e["InteractionID"] == sust), None)
                if not previo or previo["CustomerID"] != cid:
                    raise ErrorConsulta(f"sustituye debe ser un InteractionID existente del mismo cliente ({cid}).")
            nuevo_id = f"I{len(todos) + 1:04d}"
            registro = {
                "InteractionID": nuevo_id,
                "InteractionDate": self.fecha_caso,
                "CustomerID": cid,
                "Channel": canal_n,
                "Topic": (tema or "").strip(),
                "RelatedID": (relacionado or "").strip().upper(),
                "Summary": resumen.strip(),
                "Commitment": (compromiso or "").strip(),
                "Status": estado_n,
                "DueDate": limite,
                "Supersedes": sust,
                "RecordedBy": "AGENTE-FS",
            }
            self.almacen.anadir(espacio, registro)
        return {"registrado": True, "episodio": registro,
                "nota": "Solo se añaden episodios: los anteriores no se modifican."}
