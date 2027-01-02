#!/usr/bin/env python3
"""z4-hook-copias.py — hook Stop: no digo que una web no tiene copias sin haber mirado en Drive o en el inventario.

Por qué (OK de Carlos, 1-ene-2027): el 31-dic-2026 le dije, en una tabla para decidir, que iosxtreme.com no tenía
«ninguna» copia en Drive. Las había de 2023. Había mirado el registro de subidas del servidor (fallaban) y no Drive ni
el inventario. Mismo patrón («dato sin comprobar contado como seguro») el 27, 28 y 29-dic: regla sola no basta.

Si una línea de la respuesta dice que algo no tiene copias, mira qué webs (dominios) y servidores (nombre-hzNNN) nombra
esa línea o, si no nombra ninguno, las webs de su párrafo o tabla. Cada uno tiene que salir en una búsqueda hecha en
este chat: search_files del conector de Drive, o una línea de una orden con inv.tsv (inventario de Drive), «rclone ls…»,
z4-copia-drive o z4-copias-de. Un servidor, solo con z4-copias-de.sh <servidor>: sus copias están con nombres antiguos
(2-ene-2027: dije que resources-hz458 y foros-hz470 no tenían, buscados por su nombre de hoy; estaban en «hz401» y
«matriculas»). Si falta alguno, devuelve la respuesta UNA vez, diciendo cuáles. Si no se nombra a nadie, calla.
- `stop_hook_active`: deja terminar siempre; no puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code.
- Si algo falla, deja terminar sin decir nada.
Límites: reconoce frases parecidas a esa, no todas; no sabe si se leyó bien el resultado de la búsqueda; no ve una
web nombrada sin dominio («Corner Salud»); el inventario es del 16-dic-2026;
una búsqueda con el nombre en una variable no cuenta (devuelve una vez de más).
Medido el 1-ene-2027 con 1.870 respuestas de 20 días: saltaría 12 veces, dos de ellas por errores de verdad
(z4studios.com, 18-dic; iosxtreme.com, 31-dic).
Instalador: agent-hz498/scripts/z4-instala-hook-copias.sh.
"""
import json
import os
import pwd
import re
import sys

COPIA = r"(?:copias?(?: de seguridad)?|backups?)"
NIEGA = re.compile(
    r"(?:\b(?:no (?:tiene|tienen|hay|existe|existen|consta|constan|encuentro|aparece|aparecen)|ningun[ao]?|ningún)"
    r"\b[^.|;:\n]{0,25}\b" + COPIA + r"\b)"
    r"|(?:\bsin (?:tener )?(?:ninguna? )?" + COPIA + r"\b)"
    r"|(?:\b" + COPIA + r"\b[^.;\n]{0,40}(?:\||:|\bhay\b)\s*ningun[ao]\b)", re.I)
# «sin copiar», «sin copia a mano», «no hay copias nuevas»… hablan de otra cosa
AJENO = re.compile(r"\bsin (?:hacer |una? )?" + COPIA + r" (?:previa|antes|a mano)|copias? (?:nuevas?|locales?|en GitHub|de los chats|autom[aá]ticas?)\b", re.I)
DOMINIO = re.compile(r"(?<![\w@./-])(?:www\.)?([a-z0-9][a-z0-9-]{2,})\.(?:com|es|net|org|eu|info|cat)\b", re.I)
SERVIDOR = re.compile(r"(?<![\w@./-])([a-z0-9][a-z0-9-]{2,}-hz\d{3})\b", re.I)
# Consultas de verdad: «rclone» a secas también sale al leer un registro, y eso no es mirar en Drive
BUSCA = re.compile(r"inv\.tsv|\brclone\b.{0,60}?\b(?:ls|lsf|lsl|lsd|lsjson|size|tree|md5sum|check)\b|z4-copia-drive|z4-copias-de")


def limpia(t):
    """La respuesta sin bloques de código, citas (>), texto entre « », direcciones ni negritas."""
    t = re.sub(r"```.*?(?:```|\Z)", " ", t, flags=re.S)
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"https?://\S+|«[^»]*»", " ", t)
    t = "\n".join(x for x in t.split("\n") if not x.lstrip().startswith(">"))
    return re.sub(r"[*_`]", "", t)


def sospechosos(t):
    """Webs y servidores de los que se dice que no tienen copias: los de esa línea o, si no nombra ninguno, las webs
    de su párrafo o tabla (la cabecera)."""
    r = []
    for parrafo in re.split(r"\n\s*\n", limpia(t)):
        for x in parrafo.split("\n"):
            if NIEGA.search(x) and not AJENO.search(x):
                r += DOMINIO.findall(x) + SERVIDOR.findall(x) or DOMINIO.findall(parrafo)
    return [d for d in dict.fromkeys(d.lower() for d in r) if not d.startswith("agent-hz")]


def busqueda(linea):
    """El texto de las búsquedas de copias de una línea del transcript ('' si no hay)."""
    if "search_files" not in linea and not BUSCA.search(linea):
        return ""
    try:
        d = json.loads(linea)
    except ValueError:
        return ""
    c = (d.get("message") or {}).get("content")
    if d.get("type") != "assistant" or not isinstance(c, list):
        return ""
    r = []
    for b in c:
        if not isinstance(b, dict) or b.get("type") != "tool_use":
            continue
        e = b.get("input") or {}
        if "search_files" in str(b.get("name")):
            r.append(json.dumps(e, ensure_ascii=False).lower())
        elif b.get("name") == "Bash":  # el nombre y la consulta, en la misma línea de la orden
            r += [x.lower() for x in str(e.get("command")).split("\n") if BUSCA.search(x)]
    return "\n".join(r)


def mirado(d, texto):
    """Una web, con un trozo de su nombre (en Drive hay carpetas con erratas); un servidor, solo con z4-copias-de.sh."""
    if re.search(r"-hz\d{3}$", d):
        return re.search(r"z4-copias-de[^|;&\n]*" + re.escape(d), texto) is not None
    return d[:7] in texto


def sin_mirar(dominios, texto):
    return [d for d in dominios if not mirado(d, texto)]


def revisa(d):
    if d.get("stop_hook_active"):
        return None
    ds = sospechosos(d.get("last_assistant_message") or "")
    if not ds:
        return None
    with open(d["transcript_path"], encoding="utf-8", errors="replace") as f:
        faltan = sin_mirar(ds, "\n".join(filter(None, map(busqueda, f))))
    if not faltan:
        return None
    return ("z4-hook-copias: dices que no hay copias y en este chat no has buscado en Drive ni en el inventario: "
            + ", ".join(faltan) + ". Míralo ahora: `~/claude-config/scripts/z4-copias-de.sh " + " ".join(faltan) + "` (saca también "
            "lo que dicen nuestros ficheros y todas las carpetas: puede estar con un nombre antiguo) y `search_files` en "
            "«Backups webs» para lo de después del inventario. Que fallen las subidas no quiere decir "
            "que no haya copias de antes. Si las hay, corrígelo lo primero (skill z4-error); si no, o si hablabas de "
            "otra cosa, termina con una línea que lo diga, sin repetir la respuesta.")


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
