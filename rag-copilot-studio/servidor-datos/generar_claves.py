"""Genera las claves de acceso de los alumnos al servidor de datos.

    python generar_claves.py 35                      -> crea ~/frasohome-claves.csv (alumno01..alumno35 + profesor)
    python generar_claves.py --env ~/frasohome-claves.csv  -> imprime el valor de FS_CLAVES para el despliegue

El CSV es el reparto: envía a cada alumno solo su fila. No lo guardes en el repositorio.
"""

import argparse
import csv
import secrets
from pathlib import Path

POR_DEFECTO = Path.home() / "frasohome-claves.csv"


def generar(n: int, destino: Path) -> None:
    if destino.exists():
        raise SystemExit(f"{destino} ya existe. Bórralo a mano si quieres regenerar todas las claves.")
    filas = [("profesor", "fs-" + secrets.token_urlsafe(18))]
    filas += [(f"alumno{i:02d}", "fs-" + secrets.token_urlsafe(18)) for i in range(1, n + 1)]
    with open(destino, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["alumno", "clave"])
        w.writerows(filas)
    print(f"{len(filas)} claves en {destino}")


def como_variable(origen: Path) -> str:
    with open(origen, encoding="utf-8") as f:
        return ",".join(f"{r['alumno']}:{r['clave']}" for r in csv.DictReader(f))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("alumnos", nargs="?", type=int, help="número de alumnos")
    p.add_argument("--fichero", type=Path, default=POR_DEFECTO)
    p.add_argument("--env", type=Path, help="CSV de claves del que sacar FS_CLAVES")
    a = p.parse_args()
    if a.env:
        print(como_variable(a.env))
    elif a.alumnos:
        generar(a.alumnos, a.fichero)
    else:
        p.print_help()
