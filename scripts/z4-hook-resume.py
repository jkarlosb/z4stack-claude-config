#!/usr/bin/env python3
"""z4-hook-resume.py — hook UserPromptSubmit: si Carlos escribe «resume preguntas», pone delante la regla del formato.

Por qué (Carlos, 31-dic-2026, OK al aviso automático): pidió «resume respuestas» y «resumen preguntas» y recibió dos
veces la lista sin la letra de cada bloque y en frases que no se entendían solas. La regla existe desde el 30-dic en
~/.claude/output-styles/z4-formato.md, pero tras una compactación solo quedaba su versión de una línea (errores.md,
31-dic, patrón «pregunta sin contexto», que ya había pasado el 29-dic).
La regla no se copia aquí: se lee de z4-formato.md cada vez, así vale también cuando cambie. Nunca bloquea: solo
añade contexto. Si el fichero o la regla no están, lo dice y manda leerlo.
Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code y no usa ese formato.
Instalador: agent-hz498/scripts/z4-instala-hook-resume.sh.
"""
import json
import os
import pwd
import re
import sys

# «resume preguntas», «resumen de preguntas», «resúmeme las preguntas», «resume respuestas»…
PIDE = re.compile(r"\bres[uú]m\w*\s+(?:\w+\s+){0,2}(?:preguntas|respuestas)\b", re.I)
MARCA = "- **«Resume preguntas»"


def regla(formato):
    try:
        with open(formato, encoding="utf-8") as f:
            for linea in f:
                if linea.startswith(MARCA):
                    return linea.strip()
    except OSError:
        pass
    return None


def aviso(mensaje, formato):
    if not PIDE.search(mensaje):
        return None
    r = regla(formato)
    t = ("z4-hook-resume: Carlos pide «resume preguntas». Si en realidad pide resumir otra cosa (las respuestas de un "
         "tercero, un documento), no hagas caso de este aviso. ")
    if r:
        t += "Regla literal de z4-formato.md, que se cumple entera: " + r + " "
    else:
        t += ("No encuentro la regla en " + formato + ": lee ese fichero entero antes de contestar y dile a Carlos que "
              "este aviso no la ha encontrado. ")
    return t + ("La lista es la última «[n] Qué necesito de ti» de este chat (si se ha compactado, mira el fichero de "
                "tarea); quita lo que ya haya contestado.")


def main():
    try:
        u = pwd.getpwuid(os.getuid())
        if u.pw_name != "agent":
            return
        r = aviso(json.load(sys.stdin).get("prompt") or "", os.path.join(u.pw_dir, ".claude/output-styles/z4-formato.md"))
    except Exception:
        return
    if r:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": r}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
