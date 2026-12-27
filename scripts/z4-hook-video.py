#!/usr/bin/env python3
"""z4-hook-video.py — hook UserPromptSubmit: si Carlos pasa un vídeo, le pido la transcripción antes de nada.

Por qué (Carlos, 27-dic-2026): «necesito que te acuerdes SIEMPRE que te dé un vídeo». El 25-dic pasó un Short,
no pude verlo y contesté igual. Desde aquí no se ven vídeos; la transcripción la copia él de YouTube en un momento.
Si el mensaje ya la trae (tres marcas de tiempo o más), no dice nada. Nunca bloquea: solo añade contexto.
Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code y no trabaja así.
Instalador: agent-hz498/scripts/z4-instala-hook-video.sh.
"""
import json
import os
import pwd
import re
import sys

YOUTUBE = re.compile(r"(?:youtube\.com/(?:shorts/|live/|embed/|watch\?(?:[^\s#]*&)?v=)|youtu\.be/)([\w-]{11})(?![\w-])", re.I)
OTROS = re.compile(r"https?://(?:[\w-]+\.)*(?:vimeo\.com/\d+|tiktok\.com/\S+|instagram\.com/reels?/\S+)", re.I)
MARCA = re.compile(r"^\s*\d{1,2}:\d{2}", re.M)


def aviso(mensaje):
    if len(MARCA.findall(mensaje)) >= 3:
        return None
    ids = list(dict.fromkeys(YOUTUBE.findall(mensaje)))
    otros = OTROS.findall(mensaje)
    if not ids and not otros:
        return None
    t = ("z4-hook-video: Carlos ha pasado un vídeo y desde aquí no puedes verlo ni oírlo. Si la tarea depende de lo que "
         "dice, no investigues ni contestes todavía: pídele la transcripción y para. ")
    if ids:
        enlaces = " ".join(f"https://www.youtube.com/watch?v={i}" for i in ids)
        t += (f"Dale este enlace, ya preparado: {enlaces} y los pasos: abrirlo en el navegador, desplegar la descripción, "
              "«Mostrar transcripción», copiar y pegar aquí. Si no sale ese botón, que te cuente en dos frases qué dice. ")
    if otros:
        t += "En los que no son de YouTube, pídele que te cuente en dos frases qué dice. "
    return t + "Si el vídeo es solo para ponerlo en una web, o ya te ha dado lo que dice, sigue con la tarea."


def main():
    try:
        if pwd.getpwuid(os.getuid()).pw_name != "agent":
            return
        r = aviso(json.load(sys.stdin).get("prompt") or "")
    except Exception:
        return
    if r:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": r}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
