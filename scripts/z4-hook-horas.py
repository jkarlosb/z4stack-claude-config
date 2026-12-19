#!/usr/bin/env python3
"""Hook PreToolUse (Edit, Write, MultiEdit): para la escritura si el texto nuevo trae una hora de hoy
posterior a la actual (regla «Fechas, siempre de `date`», CLAUDE.md global, sección I).

Solo mira los ficheros de estado y reglas: CLAUDE.md y los .md dentro de una carpeta `.claude/`
(pendientes, hechos, memoria, skills). Las fechas futuras no se paran (pueden ser plazos); solo
las horas de hoy que aún no han llegado, como hace `z4_fechas.py --solo-horas`.

Sale con 2 (Claude Code bloquea la herramienta y le enseña el mensaje a Claude) o con 0.
Ante cualquier fallo propio sale con 0: un hook roto no debe impedir trabajar.
Carlos, 19-dic-2026: escribí «04:1x» y «04:2x» en pendientes a las 04:08; lo vio sync.sh al subir.

En agent-hz498 solo valen los hooks de la política gestionada (allowManagedHooksOnly): se instala con
agent-hz498/scripts/z4-instala-hook-horas.sh, que copia este fichero y z4_fechas.py a una carpeta de root.
Importa z4_fechas.py de su misma carpeta.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def textos(entrada):
    """Texto nuevo que la herramienta va a escribir."""
    ti = entrada.get("tool_input") or {}
    if "content" in ti:
        return [ti.get("content") or ""]
    if "edits" in ti:
        return [e.get("new_string") or "" for e in ti.get("edits") or []]
    return [ti.get("new_string") or ""]


def vigilado(ruta):
    if not ruta.endswith(".md"):
        return False
    partes = ruta.split(os.sep)
    return os.path.basename(ruta) == "CLAUDE.md" or ".claude" in partes[:-1]


def main():
    try:
        entrada = json.load(sys.stdin)
        ruta = (entrada.get("tool_input") or {}).get("file_path") or ""
        if not vigilado(ruta):
            return 0
        import z4_fechas
        avisos = []
        for t in textos(entrada):
            avisos += z4_fechas.horas_futuras(t)
        if not avisos:
            return 0
        ahora = z4_fechas.ahora().strftime("%H:%M")
        lineas = "\n".join(f"  {lit}: {lin.strip()[:160]}" for _, lit, lin in avisos)
    except Exception:
        return 0
    print(f"z4-hook-horas: hora futura en {ruta} (ahora son las {ahora}, hora de Madrid). "
          f"Las horas salen de `date` en el momento de escribir (CLAUDE.md global, sección I):\n{lineas}",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
