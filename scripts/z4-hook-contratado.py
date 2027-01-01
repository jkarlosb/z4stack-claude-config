#!/usr/bin/env python3
"""z4-hook-contratado.py — hook Stop: no propongo cada cuánto copia o se mantiene una web sin decir qué tiene
contratado ese cliente y de dónde lo he sacado.

Por qué (OK de Carlos, 1-ene-2027, lista [25], punto 1): le propuse copias semanales y mensuales sin mirar qué se vende,
y al corregirlo di por hecho que los clientes de hace años tienen las tarifas de hoy. Carlos: «Cada cliente tiene un
mantenimiento que tú no sabes, y DEBES preguntarnos a mí o al equipo y asegurarte». Mismo patrón («mapa incompleto antes
de recomendar») el 30 y el 31-dic: una regla sola no basta.

Salta si un párrafo, punto o fila de la respuesta propone una frecuencia de copias o de mantenimiento, o afirma lo que un
cliente tiene contratado, y la respuesta no lleva la línea «Contratado:» con quién lo ha dicho o dónde consta (o que no
se sabe y a quién se pregunta). La devuelve UNA vez.
- `stop_hook_active`: deja terminar siempre; no puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code.
- Si algo falla, deja terminar sin decir nada.
Límites: reconoce frases parecidas a esas, no todas; no sabe si la fuente que pongo es cierta.
Instalador: agent-hz498/scripts/z4-instala-hook-contratado.sh.
"""
import json
import os
import pwd
import re
import sys

COSA = r"(?:copias?|copiar(?:la|las)?|backups?|mantenimientos?)"
CADA = (r"(?:a diario|diari[ao]s?|semanal(?:es)?|mensual(?:es)?|trimestral(?:es)?|semestral(?:es)?|"
        r"cada (?:hora|día|semana|mes|\d+ (?:h|horas|días|semanas|meses))|(?:una|dos|tres|\d+) (?:vez|veces|copias?) al (?:mes|año))")
PROPONE = (r"(?:recomiendo|recomendación|propongo|propondría|propuesta|¿ok\b|decide:|pasar(?:la|las|ía)? a|dejar(?:la|las|ía)?|"
           r"bajar(?:la|las|ía)? a|subir(?:la|las|ía)? a|cambiar(?:la|las|ía)? a|bastaría|le tocaría)")
CONTRATA = re.compile(r"\b(?:tienen?|llevan?|pagan?|incluye) (?:mantenimiento\b(?! de)|(?:el )?servicio contratado)|"
                      r"\bmantenimiento contratado\b|\blo contratado\b|\bsegún su plan\b", re.I)
FUENTE = re.compile(r"^[\s>*_\-•|]*Contratado\b[*_]*\s*:[*_\s]*\S.{5,}", re.I | re.M)


def limpia(t):
    """La respuesta sin bloques de código, citas (>), texto entre « », direcciones ni negritas."""
    t = re.sub(r"```.*?(?:```|\Z)", " ", t, flags=re.S)
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"https?://\S+|«[^»]*»", " ", t)
    t = "\n".join(x for x in t.split("\n") if not x.lstrip().startswith(">"))
    return re.sub(r"[*_`]", "", t)


def hay(p, x):
    return re.search(rf"(?<!\w)(?:{p})(?!\w)" if not p.startswith("(?:recom") else p, x, re.I)


def sospechosas(t):
    """Líneas que proponen una frecuencia de copias o de mantenimiento, o que afirman lo contratado."""
    r = []
    for x in limpia(t).split("\n"):
        if (CONTRATA.search(x) and "¿" not in x) or (hay(COSA, x) and hay(CADA, x) and hay(PROPONE, x)):
            r.append(" ".join(x.split())[:140])
    return r


def revisa(d):
    if d.get("stop_hook_active"):
        return None
    t = d.get("last_assistant_message") or ""
    if not isinstance(t, str) or FUENTE.search(t):
        return None
    s = sospechosas(t)
    if not s:
        return None
    return ("z4-hook-contratado: propones cada cuánto copiar o mantener una web, o dices lo que tiene contratado un "
            "cliente, sin decir de dónde sale: «" + "» · «".join(s[:3]) + "». Las tarifas de hoy (Servicios "
            "paquetizados, la web de Z4) NO son las de los clientes de hace años. Mira su documento «Servicios "
            "contratados»; si no lo deja claro, pregunta a Carlos, Nuria o Aida antes de proponer. Añade una línea "
            "«Contratado: <qué> (<quién lo ha dicho o dónde consta, con fecha>)» o «Contratado: no lo sé, lo pregunto "
            "a <quién>», y corrige la propuesta si no cuadra. Si hablabas de otra cosa, termina con una línea que lo "
            "diga, sin repetir la respuesta.")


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
