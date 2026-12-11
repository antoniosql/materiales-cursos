"""Calcula la cuota renovable de un mes con el desglose de REData."""

import argparse
import json
import math
import sys
from datetime import date
from pathlib import Path


def leer_series(datos):
    """Lee la respuesta de REData y las muestras guardadas con la primera edición del taller."""
    if "series" in datos and "included" not in datos:
        if datos.get("unidad") != "MWh":
            raise ValueError("Se esperaba un desglose en MWh.")
        return datos["mes"], datos["series"]

    if not datos.get("included"):
        raise ValueError("REData no contiene series en el campo included.")
    meses = set()
    series = []
    for entrada in datos["included"]:
        atributos = entrada["attributes"]
        valores = atributos["values"]
        if len(valores) != 1:
            raise ValueError("Pide un solo mes con time_trunc=month y un valor por tecnología.")
        valor = valores[0]
        # La fecha local de REData identifica el mes incluso si en UTC aún es el día anterior.
        fecha = date.fromisoformat(valor["datetime"][:10])
        meses.add(fecha.isoformat()[:7])
        series.append({"tecnologia": entrada["type"], "tipo": atributos["type"], "mwh": valor["value"]})
    if len(meses) != 1:
        raise ValueError("Las tecnologías corresponden a meses diferentes.")
    return meses.pop(), series


def calcular_cuota(datos):
    mes, series = leer_series(datos)
    totales = []
    renovables = []
    detalle = []
    tecnologias = set()
    for fila in series:
        nombre, tipo, mwh = fila["tecnologia"], fila["tipo"], fila["mwh"]
        if nombre in tecnologias:
            raise ValueError(f"Tecnología duplicada: {nombre}.")
        tecnologias.add(nombre)
        if type(mwh) not in (int, float) or not math.isfinite(mwh):
            raise ValueError(f"Falta un valor numérico válido para {nombre}.")
        if tipo == "total":
            totales.append(mwh)
        elif tipo in ("Renovable", "No-Renovable"):
            detalle.append(mwh)
            if tipo == "Renovable":
                renovables.append(mwh)
        else:
            raise ValueError(f"Clasificación desconocida para {nombre}: {tipo}.")

    if len(totales) != 1 or totales[0] <= 0:
        raise ValueError("Se necesita una única fila de generación total positiva.")
    total = totales[0]
    # Las series publicadas pueden tener pequeños redondeos en los decimales de MWh.
    if not detalle or not math.isclose(math.fsum(detalle), total, rel_tol=1e-8, abs_tol=0.01):
        raise ValueError("El desglose por tecnología no suma la generación total.")
    renovable = math.fsum(renovables)
    return {
        "mes": mes,
        "renovable_mwh": round(renovable, 3),
        "total_mwh": round(total, 3),
        "cuota_renovable_pct": round(100 * renovable / total, 2),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="Archivo JSON de un mes")
    args = parser.parse_args()
    try:
        datos = json.loads(args.archivo.read_text(encoding="utf-8-sig"))
        print(json.dumps(calcular_cuota(datos), ensure_ascii=False, indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        print(f"No se pudo calcular la cuota: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
