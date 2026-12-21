#!/usr/bin/env python3
"""z4-titulo-id: hook de Claude Code, SessionStart y UserPromptSubmit (Carlos, 18 y 21-dic-2026).

Carlos quiere ver en la lista de sesiones de la app el id real de cada sesión,
a la derecha del título: «<título> · <8 primeros del id local>» (el UUID del
.jsonl, el de `claude --resume`).

Desde el 21-dic-2026 lo pone el propio hook con `sessionTitle` (mismo efecto que
/rename) en cada mensaje, si el título no lo lleva; antes solo se lo pedía a
Claude, y en los chats abiertos por terminal nadie lo hacía.
  - Título sin id, o con el id de otra sesión (un Fork): lo pone o lo cambia.
  - Sin título: en la app, pide a Claude que lo ponga (set_session_title), como
    antes; en la terminal, donde no hay esa herramienta, usa el principio del
    primer mensaje (solo si el chat empieza).
Nunca en las tareas de Telegram (Z4_TAREA): z4-tarea ya les pone el id y su
«sesión dueña» se busca por título. Tampoco en `claude -p`.
El id sale de CLAUDE_CODE_SESSION_ID: el session_id que llega al hook puede ser
el «cse_…» de la app, que no es el local; solo se usa si parece un UUID.
Nunca falla el arranque ni un mensaje: ante cualquier error, sale con 0 sin decir nada.
Pruebas: z4-titulo-id-prueba.sh. Instalar: z4-instala-titulo-id.sh.
"""
import json, os, re, sys

UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
ID_FINAL = re.compile(r"\s*·\s*[0-9a-f]{8}\s*$")
LARGO = 60


def empezado(ent):
    """¿Ya hay mensajes? Entonces puede tener un título puesto desde la app que aquí no se ve: no se pisa."""
    try:
        with open(ent.get("transcript_path") or "", errors="ignore") as f:
            return sum('"type":"user"' in linea for linea in f) > 1
    except OSError:
        return False


def main():
    if os.environ.get("Z4_TAREA"):
        return
    ent = json.load(sys.stdin)
    evento = ent.get("hook_event_name")
    app = os.environ.get("CLAUDE_CODE_ENVIRONMENT_KIND") == "bridge"
    if evento not in ("SessionStart", "UserPromptSubmit"):
        return
    if not app and os.environ.get("CLAUDE_CODE_ENTRYPOINT", "cli") != "cli":
        return
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not UUID.match(sid):
        sid = ent.get("session_id") or ""
        if not UUID.match(sid):
            return
    corto = sid[:8]
    titulo = (ent.get("session_title") or "").strip()
    sal = {"hookEventName": evento}
    if titulo:
        if titulo.endswith("· " + corto):
            return
        sal["sessionTitle"] = f"{ID_FINAL.sub('', titulo)} · {corto}"
    elif app:
        if evento != "SessionStart":
            return
        sal["additionalContext"] = (
            "Regla de Z4 (Carlos, 18-dic-2026): al final de tu primer turno, renombra esta "
            "sesión con set_session_title (session_id: el de get_session sin argumentos), "
            f"poniendo a la derecha de su título actual « · {corto}». Si ya lo lleva, "
            "no hagas nada. No lo comentes salvo que falle.")
    else:
        texto = " ".join((ent.get("prompt") or "").split())
        if evento != "UserPromptSubmit" or not texto or texto[0] in "/<!" or empezado(ent):
            return
        if len(texto) > LARGO:
            texto = texto[:LARGO].rsplit(" ", 1)[0] + "…"
        sal["sessionTitle"] = f"{texto} · {corto}"
    print(json.dumps({"hookSpecificOutput": sal}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
