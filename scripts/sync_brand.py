#!/usr/bin/env python3
"""Copia la marca Dataging (repo dataging-brand) a las webs MkDocs de los cursos.

    python scripts/sync_brand.py                       # busca ../dataging-brand
    python scripts/sync_brand.py --from C:/repos/dataging-brand

Por qué una copia y no un submódulo: este repo es público y lo clonan alumnos;
un submódulo les dejaría una carpeta vacía (o rota, si dataging-brand es privado)
y obligaría al workflow de Pages a autenticarse. Además, MkDocs solo publica lo
que está dentro de docs_dir, así que el CSS tiene que estar en cada curso.

Para cada carpeta con mkdocs.yml escribe <curso>/docs/assets/brand/ (no editar a
mano: se sobrescribe) y deja en brand.lock qué versión de la marca se copió.
Python estándar, sin dependencias.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    "dist/mkdocs/dataging.css": "dataging.css",
    "assets/logo/svg/dataging-isotype-color.svg": "dataging-isotype-color.svg",
    "assets/logo/svg/dataging-isotype-mono-white.svg": "dataging-isotype-mono-white.svg",
    "assets/logo/svg/dataging-logo-full-color.svg": "dataging-logo-full-color.svg",
    "assets/logo/svg/dataging-logo-full-negative.svg": "dataging-logo-full-negative.svg",
    "assets/favicon/favicon.svg": "favicon.svg",
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--from", dest="src", default=str(ROOT.parent / "dataging-brand"),
                    help="checkout de dataging-brand (por defecto, ../dataging-brand)")
    src = Path(ap.parse_args().src).resolve()

    tokens = src / "tokens" / "tokens.json"
    if not tokens.exists():
        print(f"No encuentro dataging-brand en {src}. Usa --from <ruta>.", file=sys.stderr)
        return 1
    missing = [f for f in FILES if not (src / f).exists()]
    if missing:
        print("Faltan ficheros en dataging-brand (¿has ejecutado build.py?):\n  " + "\n  ".join(missing), file=sys.stderr)
        return 1

    version = json.loads(tokens.read_text(encoding="utf-8"))["meta"]["version"]["$value"]
    try:
        commit = subprocess.run(["git", "-C", str(src), "describe", "--tags", "--always", "--dirty"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        commit = "desconocido"

    courses = sorted(p.parent for p in ROOT.glob("*/mkdocs.yml"))
    for course in courses:
        dest = course / "docs" / "assets" / "brand"
        dest.mkdir(parents=True, exist_ok=True)
        for rel, name in FILES.items():
            shutil.copyfile(src / rel, dest / name)
        print(f"  {course.name}/docs/assets/brand/  ({len(FILES)} ficheros)")

    lock = {
        "dataging-brand": version,
        "git": commit,
        "copiado": dt.date.today().isoformat(),
        "cursos": [c.name for c in courses],
        "ficheros": sorted(FILES.values()),
    }
    (ROOT / "brand.lock").write_text(json.dumps(lock, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Marca Dataging {version} ({commit}) copiada a {len(courses)} cursos. Detalle en brand.lock.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
