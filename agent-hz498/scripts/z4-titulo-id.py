#!/usr/bin/env python3
"""z4-titulo-id: hook SessionStart de Claude Code (Carlos, 18-dic-2026).

Carlos quiere ver en la lista de sesiones de la app el id real de cada sesión,
a la derecha del título: «<título> · <8 primeros del id local>» (el UUID del
.jsonl, el de `claude --resume`). Un hook no puede llamar a herramientas MCP,
así que inyecta una línea para que Claude renombre la sesión con
set_session_title al final de su primer turno.

Solo en las sesiones de la app (CLAUDE_CODE_ENVIRONMENT_KIND=bridge) y nunca en
las tareas de Telegram (Z4_TAREA): z4-tarea ya les pone el id en el título y su
«sesión dueña» se busca por título (cambiarlo rompería los mensajes).
El id sale de CLAUDE_CODE_SESSION_ID: el session_id que llega al hook puede ser
el «cse_…» de la app, que no es el local; solo se usa si parece un UUID.
Nunca falla el arranque: ante cualquier error, sale con 0 sin decir nada.
"""
import json, os, re, sys

UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")


def main():
    if os.environ.get("Z4_TAREA") or os.environ.get("CLAUDE_CODE_ENVIRONMENT_KIND") != "bridge":
        return
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not UUID.match(sid):
        try:
            sid = json.load(sys.stdin).get("session_id") or ""
        except ValueError:
            return
        if not UUID.match(sid):
            return
    texto = ("Regla de Z4 (Carlos, 18-dic-2026): al final de tu primer turno, renombra esta "
             "sesión con set_session_title (session_id: el de get_session sin argumentos), "
             f"poniendo a la derecha de su título actual « · {sid[:8]}». Si ya lo lleva, "
             "no hagas nada. No lo comentes salvo que falle.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                             "additionalContext": texto}},
                     ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
