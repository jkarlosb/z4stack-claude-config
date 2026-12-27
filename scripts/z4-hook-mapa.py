#!/usr/bin/env python3
"""z4-hook-mapa.py — hook Stop: no recomiendo nada sin mirar antes lo que ya tenemos escrito.

Por qué (OK de Carlos, 27-dic-2026): cinco errores de «mapa incompleto antes de recomendar» en diciembre. El 25-dic
contesté sobre MCP sin ver que pendientes.md ya tenía el criterio del 8-dic y lo del MCP de Asana.

Si la respuesta recomienda algo (la etiqueta obligatoria «Tipo: reversible» o «Tipo: estructural») y en este chat no
se ha usado z4-cerebro-donde.py con un tema, devuelve la respuesta. UNA vez por chat: si ya avisó, calla.

Y si recomienda y no lleva la línea «Sin comprobar:», la devuelve también, cada vez (OK de Carlos, 28-dic-2026): tercer
«dato sin comprobar contado como seguro» en cuatro días; el 27-dic puse como pega de una opción que cambiar de versión
de Claude Code tocaba todas las sesiones y Zentralita, sin mirarlo, y era falso.
- `stop_hook_active`: deja terminar siempre; no puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code.
- Si algo falla, deja terminar sin decir nada.
Límites: no sabe si la línea «Sin comprobar:» es verdad ni si está completa; tampoco si el tema buscado era el bueno; no ve una recomendación sin etiqueta; el buscador no mira Drive.
Instalador: agent-hz498/scripts/z4-instala-hook-mapa.sh.
"""
import json
import os
import pwd
import re
import sys

MARCA = "z4-hook-mapa:"
MARCA_DATOS = "z4-hook-mapa (datos):"  # distinta: que este aviso no cuente como «ya se avisó» del otro
SIN_COMPROBAR = re.compile(r"\bsin comprobar\b[\s*_]*:", re.I)
ETIQUETA = re.compile(r"\bTipo:[\s*_]*(?:reversible|estructural)\b", re.I)
BUSCADO = re.compile(r"z4-cerebro-donde\.py[\"']?\s+(?:--(?:max|capa)[ =]\S+\s+)*[^\s\-|;&<>)]")


def limpia(t):
    """La respuesta sin código, citas (>) ni texto entre « »."""
    t = re.sub(r"```.*?(?:```|\Z)", " ", t, flags=re.S)
    t = "\n".join(x for x in t.split("\n") if not x.lstrip().startswith(">"))
    return re.sub(r"`[^`\n]*`|«[^»]*»", " ", t)


def resuelto(ruta):
    """¿Ya se ha buscado en este chat, o ya se avisó? El filtro de texto evita leer como JSON el transcript entero."""
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for linea in f:
            if "z4-cerebro-donde" not in linea and MARCA not in linea:
                continue
            try:
                d = json.loads(linea)
            except ValueError:
                continue
            c = (d.get("message") or {}).get("content")
            if d.get("type") == "user" and d.get("isMeta"):
                t = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c or [] if isinstance(b, dict))
                if t.startswith("Stop hook feedback") and MARCA in t:
                    return True
            if d.get("type") == "assistant" and isinstance(c, list):
                for b in c:
                    if b.get("type") == "tool_use" and b.get("name") == "Bash" \
                            and BUSCADO.search(str((b.get("input") or {}).get("command", ""))):
                        return True
    return False


def revisa(d):
    t = limpia(d.get("last_assistant_message") or "")
    if d.get("stop_hook_active") or not ETIQUETA.search(t):
        return None
    avisos = []
    if not SIN_COMPROBAR.search(t):
        avisos.append(MARCA_DATOS + " recomiendas algo y falta la línea «Sin comprobar:». Repasa cada pega, ventaja, "
                      "coste y consecuencia que has escrito, también de las opciones descartadas: ¿con qué lo has "
                      "comprobado? Lo que se pueda mirar ahora, míralo y, si era falso, corrígelo lo primero. Después "
                      "escribe solo la línea «**Sin comprobar:** …» con lo que quede supuesto (o «nada», si todo está "
                      "comprobado, diciendo con qué), sin repetir la respuesta.")
    if not resuelto(d["transcript_path"]):
        avisos.append(aviso_mapa())
    return "\n\n".join(avisos) or None


def aviso_mapa():
    return (MARCA + " recomiendas algo y en este chat no has mirado si ya estaba analizado o decidido. Ejecuta "
            "`~/claude-config/scripts/z4-cerebro-donde.py <tema> <sinónimo>…` con el tema de la pregunta de Carlos (no "
            "solo los nombres propios) y lee enteras las líneas que toquen, sin cortarlas. Si algo cambia o completa la "
            "recomendación, corrígela y di qué has encontrado. Si no cambia nada, termina con una línea que lo diga, sin "
            "repetir la respuesta.")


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
