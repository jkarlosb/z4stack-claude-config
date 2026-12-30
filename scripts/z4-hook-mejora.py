#!/usr/bin/env python3
"""z4-hook-mejora.py — hook Stop: una tarea no se cierra sin decir qué queda mejorado para la próxima vez.

Por qué (Carlos, 30-dic-2026): «si es buena idea debes ponerla en el protocolo/skill para la próxima vez, esto siempre
debes pensarlo […] lo ponemos con hook. La idea es siempre auto-mejorarse y mejorar el protocolo y docu». La regla
(«boy scout») ya estaba en el CLAUDE.md global. Medido ese día: de 657 respuestas finales en 7 días, 40 cerraban con
«Qué falta» y ninguna decía qué mejoraba.

Si el último mensaje tiene un título «Qué falta» (el cierre de tarea, global, J) y no lleva una línea que empiece por
«Para la próxima vez:», devuelve la respuesta UNA vez.
- Solo una vez: con `stop_hook_active` deja terminar siempre. Solo para el usuario `agent`. Si algo falla, no dice nada.
Límite: ve que la línea está, no que sea verdad ni que la mejora sea buena; y no ve un cierre sin ese título.
"""
import json
import os
import pwd
import re
import sys

CIERRE = re.compile(r"^#{1,6} .*\bqué falta\b", re.I | re.M)
LINEA = re.compile(r"^[\s>*_-]*para la próxima vez[*_]*\s*:[*_]*\s*\S", re.I | re.M)


def revisa(datos):
    if datos.get("stop_hook_active"):
        return None
    m = datos.get("last_assistant_message") or ""
    if not isinstance(m, str):
        return None
    m = re.sub(r"```.*?(?:```|\Z)", " ", m, flags=re.S)
    if not CIERRE.search(m) or LINEA.search(m):
        return None
    return ("z4-hook-mejora: cierras una tarea sin decir qué queda mejorado para la próxima vez. Repasa lo hecho: ¿algo "
            "ha funcionado mejor que lo escrito, faltaba en el protocolo o la skill, estaba anticuado o ha fallado? "
            "Si es mecánico, script; si no, protocolo de Drive (sugerencia) y skill (con OK de Carlos: diff y pregunta "
            "numerada). Añade una línea «Para la próxima vez: <qué> → <dónde ha quedado, con enlace, o en qué punto se "
            "lo propones a Carlos>», o «Para la próxima vez: nada nuevo, porque <motivo>». No repitas la respuesta entera.")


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
