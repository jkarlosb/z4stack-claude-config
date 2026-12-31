#!/usr/bin/env python3
"""z4-hook-root.py — hook Stop: no pedir una firma de root sin decir por qué no basta el usuario estándar.

Por qué (Carlos, 31-dic-2026): «no hemos quedado en que hay un usuario estandar? es necesario root para esto?».
La regla está en ~/work/CLAUDE.md desde el 9-dic y en la skill z4-accesos-servidor, y me la salté el 24, el 25,
el 28 y el 31-dic: un texto no garantiza nada.

Mira el último mensaje. Si lleva una orden `z4-firma root-…` y no lleva la frase «Por qué no basta el estándar»,
devuelve la respuesta UNA vez, diciendo si ese servidor tiene entrada estándar (`Host <servidor>-web`) en
~/.ssh/config: el servidor sale del nombre de la llave (`z4-<servidor>.pub`).
- Solo una vez: si `stop_hook_active` es verdadero, deja terminar siempre. No puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro). Zentralita comparte la política de /etc/claude-code.
- Si algo falla, deja terminar sin decir nada.
Límites: no ve si se pide root sin la orden, ni si la explicación es buena.
"""
import json
import os
import pwd
import re
import sys

ORDEN = re.compile(r"z4-firma\s+root-[\w-]+")
LLAVE = re.compile(r"z4-firma\s+root-[^\n]*?/z4-([\w-]+?)\.pub")
FRASE = re.compile(r"por\s+qu[eé]\s+no\s+basta\s+(?:con\s+)?el\s+(?:usuario\s+)?est[aá]ndar", re.I)
CONFIG = os.path.expanduser("~/.ssh/config")


def sin_citas(t):
    return "\n".join(x for x in t.split("\n") if not x.lstrip().startswith(">"))


def con_estandar(config):
    """Servidores con una entrada `Host <servidor>-web`."""
    s = set()
    for x in config.split("\n"):
        p = x.split()
        if p and p[0].lower() == "host":
            s.update(h[:-4] for h in p[1:] if h.endswith("-web"))
    return s


def revisa(datos, config):
    if datos.get("stop_hook_active"):
        return None
    mensaje = datos.get("last_assistant_message") or ""
    if not isinstance(mensaje, str):
        return None
    t = sin_citas(mensaje)
    if not ORDEN.search(t) or FRASE.search(t):
        return None
    tienen = con_estandar(config)
    niveles = "; ".join(f"{s}: " + ("SÍ tiene usuario estándar" if s in tienen else "NO tiene usuario estándar")
                        for s in sorted(set(LLAVE.findall(t)))) or "no reconozco el servidor en la orden"
    return ("z4-hook-root: pides una firma de root sin decir por qué no basta otro nivel. Según ~/.ssh/config: "
            + niveles + ". Repasa la skill `z4-accesos-servidor`: ¿basta lectura, z4-logs o el estándar? Si basta, "
            "cambia la petición. Si el servidor no lo tiene y la tarea lo pide, propón darlo de alta. Si de verdad "
            "hace falta root, añade junto a la orden una línea que empiece por «Por qué no basta el estándar:» con "
            "el motivo concreto. Si la orden solo se nombra y no se pide, termina sin repetir la respuesta.")


def main():
    try:
        if pwd.getpwuid(os.getuid()).pw_name != "agent":
            return
        try:
            with open(CONFIG, encoding="utf-8", errors="replace") as f:
                config = f.read()
        except OSError:
            config = ""
        r = revisa(json.load(sys.stdin), config)
    except Exception:
        return
    if r:
        print(json.dumps({"decision": "block", "reason": r}, ensure_ascii=False))


if __name__ == "__main__":
    main()
