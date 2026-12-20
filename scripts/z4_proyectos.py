#!/usr/bin/env python3
"""Lista los proyectos que respalda sync.sh, una línea «<carpeta> <ruta>» por proyecto.

Carlos, 20-dic-2026: cada servidor nuevo tiene que quedar respaldado sin que nadie se acuerde de
añadirlo a mano. Junta, sin repetir carpeta:
  1. Las líneas «<carpeta> <ruta>» de <servidor>/proyectos.txt (como hasta ahora).
  2. Por cada línea «* <base>» de proyectos.txt, cada subcarpeta de <base> que tenga CLAUDE.md,
     algún .claude/*.md o memoria de Claude Code (~/.claude/projects/<ruta con guiones>/memory).
     Las carpetas de trabajo sin nada de eso (salidas de tareas, copias) no entran.
  3. Para restaurar un servidor reinstalado: cada <servidor>/<carpeta>/ del repo con CLAUDE.md o
     claude/, con la ruta <base>/<carpeta> de la primera línea «*».
Uso: python3 -I scripts/z4_proyectos.py [raíz del repo]   (por defecto, la carpeta padre de scripts/)
"""
import re
import sys
from pathlib import Path


def memoria(ruta):
    return Path.home() / ".claude/projects" / re.sub(r"[^a-zA-Z0-9]", "-", str(ruta)) / "memory"


def tiene_cerebro(ruta):
    ruta = Path(ruta)
    if (ruta / "CLAUDE.md").is_file() or any((ruta / ".claude").glob("*.md")):
        return True
    m = memoria(ruta)
    return m.is_dir() and any(m.iterdir())


def proyectos(raiz):
    raiz = Path(raiz)
    s = (raiz / ".servidor").read_text().strip()
    lista, vistos, bases = [], set(), []

    def mete(nombre, ruta):
        if nombre not in vistos:
            vistos.add(nombre)
            lista.append((nombre, str(ruta)))

    for linea in (raiz / s / "proyectos.txt").read_text().splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        nombre, ruta = linea.split(None, 1)
        ruta = ruta.strip()
        if nombre == "*":
            bases.append(Path(ruta))
        else:
            mete(nombre, ruta)
    for base in bases:
        if base.is_dir():
            for d in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith(".")):
                if tiene_cerebro(d):
                    mete(d.name, d)
    if bases:
        for d in sorted(p for p in (raiz / s).iterdir() if p.is_dir()):
            if (d / "CLAUDE.md").is_file() or (d / "claude").is_dir():
                mete(d.name, bases[0] / d.name)
    return lista


if __name__ == "__main__":
    raiz = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    for nombre, ruta in proyectos(raiz):
        print(nombre, ruta)
