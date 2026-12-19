#!/usr/bin/env python3
"""z4-tarea-fichero: hook SessionStart (source «compact») de Claude Code (Carlos, 19-dic-2026).

Piloto «una tarea = un chat = un fichero de tarea»: justo después de cada
compactación (a mano o automática) devuelve a Claude el fichero de tarea de ese
chat, tal como está en disco, para que el objetivo, lo aprobado por Carlos y el
siguiente paso no dependan del resumen de la compactación.

Qué fichero: el `tarea-*.md` de `<cwd>/.claude/` o de `~/work/.claude/` que lleve
el id local del chat (el UUID de `claude --resume`) en su cabecera (primeros
CABECERA caracteres). Sin fichero, no dice nada.

Claude Code corta a 10.000 caracteres lo que un hook añade al contexto (doc
oficial de hooks: «capped at 10,000 characters»; lo que pasa se queda en una
vista previa de 2.000). Por eso el fichero entra entero solo hasta TOPE; si mide
más, entran los primeros TOPE caracteres y se manda leer el resto con Read.

Silencioso en las tareas de Telegram (Z4_TAREA), que tienen su fichero en la
bandeja. Nunca falla el arranque: ante cualquier error, sale con 0 sin decir nada.
"""
import glob, json, os, re, sys

UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
LIMITE = 10_000    # caracteres que Claude Code deja pasar de un hook al contexto
TOPE = 9_500       # caracteres del fichero que entran; el resto, hasta LIMITE, es el texto de alrededor
CABECERA = 2_000   # el id del chat tiene que estar en los primeros caracteres del fichero
MAXIMO = 1 << 20   # un fichero de tarea de más de 1 MB no se lee


def id_local(e):
    """El UUID local del chat: en la app, el session_id del hook puede ser el «cse_…» y no vale."""
    for c in (os.environ.get("CLAUDE_CODE_SESSION_ID", ""), e.get("session_id") or "",
              os.path.splitext(os.path.basename(e.get("transcript_path") or ""))[0]):
        if UUID.match(c):
            return c
    return ""


def ficheros(sid, cwd):
    carpetas = []
    for c in (os.path.join(cwd, ".claude") if cwd else "", os.path.expanduser("~/work/.claude")):
        c = os.path.realpath(c) if c else ""
        if c and c not in carpetas:
            carpetas.append(c)
    for c in carpetas:
        for f in sorted(glob.glob(os.path.join(c, "tarea-*.md"))):
            try:
                st = os.lstat(f)
                # Solo ficheros normales del propio usuario: ni enlaces ni cosas de otros.
                if not os.path.isfile(f) or os.path.islink(f) or st.st_uid != os.getuid() or st.st_size > MAXIMO:
                    continue
                with open(f, encoding="utf-8", errors="replace") as h:
                    t = h.read()
            except OSError:
                continue
            if sid in t[:CABECERA]:
                yield f, t


def main():
    if os.environ.get("Z4_TAREA"):
        return
    e = json.load(sys.stdin)
    if e.get("source") != "compact":
        return
    sid = id_local(e)
    if not sid:
        return
    hallados = list(ficheros(sid, e.get("cwd") or ""))
    if not hallados:
        return
    ruta, t = hallados[0]
    texto = (f"[z4-tarea-fichero] Este chat se acaba de compactar. Este es su fichero de tarea ({ruta}, "
             f"{len(t)} caracteres), tal como está ahora en disco: objetivo, lo aprobado por Carlos y el siguiente "
             f"paso. Si el resumen de la compactación y el fichero no cuadran, compruébalo antes de seguir.")
    if len(hallados) > 1:
        texto += " Hay más ficheros con el id de este chat: " + ", ".join(f for f, _ in hallados[1:]) + "."
    if len(t) > TOPE:
        texto += (f" SOLO VAN LOS PRIMEROS {TOPE} CARACTERES: léelo entero con Read antes de seguir y recórtalo "
                  f"por debajo de {TOPE}.")
        t = t[:TOPE]
    texto = (texto + "\n\n" + t)[:LIMITE]
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": texto}},
                     ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
