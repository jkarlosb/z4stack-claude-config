#!/usr/bin/env python3
# Z4 (7-dic-2026): qué ha hecho Claude en agent-hz498, por fecha. Solo lectura.
# Lee los registros de las sesiones de Claude Code del usuario agent (~/.claude/projects/*/*.jsonl,
# también los de subagentes) y saca, en orden, cada orden de Bash, cada fichero escrito o editado
# y cada llamada a un conector (Docs, Drive, Sheets...), con fecha y hora de Madrid.
# Uso (como agent, o Carlos desde akuario con: sudo -u agent <ruta del script> ...):
#   z4-ordenes-claude.py                       últimas 40 acciones
#   z4-ordenes-claude.py -n 100                últimas 100
#   z4-ordenes-claude.py 2026-12-07            todo lo de ese día
#   z4-ordenes-claude.py 2026-12-06 2026-12-07 de un día a otro (ambos incluidos)
#   añadir -b para ver solo las órdenes de Bash
# Lo que se ejecutó con sudo en el propio hz498 lo registra además el sistema (ver --help).
import argparse, glob, json, os
from datetime import datetime, date
from zoneinfo import ZoneInfo

MAD = ZoneInfo("Europe/Madrid")
p = argparse.ArgumentParser(
    description="Acciones de Claude en agent-hz498 por fecha (solo lectura).",
    epilog="sudo en hz498 (como akuario): sudo journalctl _COMM=sudo --since 2026-12-07 | grep 'agent :' ; "
           "y por la auditoría del kernel (todo lo que agent ejecutó como root; -ts admite today, yesterday, this-week o 12/07/2026): "
           "sudo ausearch -k exec_commands -ua agent -ts this-week --format text | grep 'acting as root'")
p.add_argument("desde", nargs="?", help="AAAA-MM-DD")
p.add_argument("hasta", nargs="?", help="AAAA-MM-DD (por defecto, el mismo día que desde)")
p.add_argument("-n", type=int, default=40, help="sin fechas: cuántas acciones mostrar (40)")
p.add_argument("-b", action="store_true", help="solo órdenes de Bash")
p.add_argument("--raiz", default=os.path.expanduser("~agent/.claude/projects"))
a = p.parse_args()

d1 = date.fromisoformat(a.desde) if a.desde else None
d2 = date.fromisoformat(a.hasta) if a.hasta else d1

def resumen(nombre, ent):
    if nombre == "Bash":
        return ent.get("command", "")
    if nombre in ("Edit", "Write", "Read", "NotebookEdit"):
        return ent.get("file_path", "")
    for k in ("documentId", "spreadsheetId", "url", "file_path", "session_id", "query", "prompt"):
        if k in ent:
            return f"{k}={str(ent[k])[:120]}"
    return ""

filas = []
for f in glob.glob(os.path.join(a.raiz, "*", "**", "*.jsonl"), recursive=True):
    ses = os.path.basename(f)[:8]
    try:
        lineas = open(f, encoding="utf-8")
    except OSError:
        continue
    for linea in lineas:
        try:
            r = json.loads(linea)
        except ValueError:
            continue
        if r.get("type") != "assistant" or "timestamp" not in r:
            continue
        cont = (r.get("message") or {}).get("content")
        if not isinstance(cont, list):
            continue
        t = datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")).astimezone(MAD)
        if d1 and not (d1 <= t.date() <= d2):
            continue
        for c in cont:
            if not isinstance(c, dict) or c.get("type") != "tool_use":
                continue
            nombre = c.get("name", "")
            if a.b and nombre != "Bash":
                continue
            if nombre in ("Read", "ToolSearch", "TodoWrite"):
                continue  # leer no cambia nada; se omite para que la lista sea corta
            texto = " ⏎ ".join(resumen(nombre, c.get("input") or {}).splitlines())
            filas.append((t, ses, nombre.replace("mcp__claude_ai_", ""), texto))

filas.sort(key=lambda x: x[0])
if not d1:
    filas = filas[-a.n:]
for t, ses, nombre, texto in filas:
    print(f"{t:%Y-%m-%d %H:%M:%S}  {ses}  {nombre:<28.28}  {texto[:400]}")
print(f"-- {len(filas)} acciones (sesión = primeros 8 caracteres del fichero de registro)")
