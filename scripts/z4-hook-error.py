#!/usr/bin/env python3
"""z4-hook-error.py — hook Stop: un error mío no se cierra sin causa, opciones y medida (skill z4-error).

Por qué (Carlos, 24-dic-2026): «Cada error que se comete debe ejecutarse unas acciones para prevenir». La regla
ya estaba escrita en el CLAUDE.md global desde el 13-dic y me la salté: un texto no garantiza nada.

Mira el último mensaje. Si reconozco en él un error mío (fuera de citas, tablas y código) y falta alguno de los
tres apartados «Causa», «Opciones» y «Medida» (en negrita o en un título), devuelve la respuesta UNA vez.
- Solo una vez: si `stop_hook_active` es verdadero, deja terminar siempre. No puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro). Zentralita comparte la política de /etc/claude-code y no tiene la skill.
- Si algo falla, deja terminar sin decir nada.
Límite: no ve los errores que no reconozco en el texto.
"""
import json
import pwd
import os
import re
import sys

ERROR = re.compile(r"\b(?:un )?error(?:es)? mí[oa]s?\b|\bme (?:he )?equivo(?:qué|cado)\b|"
                   r"\bel (?:fallo|error) (?:es|fue|ha sido) mío\b|\bte (?:dije|di) mal\b|"
                   r"\bte (?:dije|di|he dicho) [^.\n]{0,160}(?:\*\*)?(?:era|es) falso\b", re.I)
APARTADOS = {"Causa": r"causa|por qué pasó", "Opciones": r"opci(?:ones|ón)", "Medida": r"medida"}


def limpia(t):
    """Sin bloques de código, citas (>), tablas, código en línea ni texto entre « »."""
    t = re.sub(r"```.*?(?:```|\Z)", " ", t, flags=re.S)
    t = "\n".join(x for x in t.split("\n") if not x.lstrip().startswith((">", "|")))
    t = re.sub(r"`[^`\n]*`", " ", t)
    return re.sub(r"«[^»]*»", " ", t)


def faltan(t):
    destacado = "\n".join(re.findall(r"^#{1,6} .*$", t, flags=re.M) + re.findall(r"\*\*[^*\n]+\*\*", t))
    return [n for n, p in APARTADOS.items() if not re.search(rf"\b(?:{p})\b", destacado, re.I)]


def revisa(datos):
    if datos.get("stop_hook_active"):
        return None
    mensaje = datos.get("last_assistant_message") or ""
    if not isinstance(mensaje, str) or not ERROR.search(limpia(mensaje)):
        return None
    f = faltan(mensaje)
    if not f:
        return None
    return ("z4-hook-error: reconoces un error tuyo y falta: " + ", ".join(f) + ". Carga la skill `z4-error` y "
            "completa la respuesta: causa medida, opciones con tu recomendación y medida, y su línea en "
            "~/work/.claude/errores.md. Ninguna otra pregunta hasta cerrarlo. Si no es un error nuevo (ya está "
            "cerrado, o solo lo nombras), termina sin repetir la respuesta.")


def main():
    try:
        if pwd.getpwuid(os.getuid()).pw_name != "agent":
            return
        r = revisa(json.load(sys.stdin))
    except Exception:
        return
    if r:
        print(json.dumps({"decision": "block", "reason": r}, ensure_ascii=False))


if __name__ == "__main__":
    main()
