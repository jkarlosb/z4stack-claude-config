#!/usr/bin/env python3
"""z4-hook-proveedor.py — hook Stop: no mando a Carlos a preguntar a un proveedor sin buscarlo antes en lo nuestro.

Por qué (OK de Carlos, 27-dic-2026): le pedí que preguntara a SiteGround cómo mover webs entre dos Cloud, y Maka ya
había escrito el procedimiento en «Migraciones web».

Si la respuesta propone preguntar, escribir o abrir un ticket a un proveedor y no lleva la línea «Buscado en nuestra
documentación: …», la devuelve. UNA vez por chat: si ya avisó, calla.
- `stop_hook_active`: deja terminar siempre; no puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code.
- Si algo falla, deja terminar sin decir nada.
Límites: no comprueba que la búsqueda sea buena, solo que se declara; no ve proveedores que no estén en PROVEEDOR ni
frases muy distintas (Google está fuera a propósito: casi todo era ruido); en el mismo chat, un segundo tema ya no avisa.
Instalador: agent-hz498/scripts/z4-instala-hook-proveedor.sh.
"""
import json
import os
import pwd
import re
import sys

MARCA = "z4-hook-proveedor:"
PROVEEDOR = (r"(?:SiteGround|OVH|Dinahosting|IONOS|DigitalOcean|Cloudflare|Site24x7|Akeeba|Elementor|WP Rocket|Zoho|"
             r"Hetzner|GoDaddy|Anthropic|GitHub|Asana)\b")
# Solo formas que piden o proponen (preguntar, ¿envías…?, abre): «he preguntado» o «preguntó» no cuentan.
PEDIR = (r"(?<!la )(?<!una )(?<!esa )\b(?:pregunt(?:ar|a|as|e|es|amos)|consult(?:ar|a|as|es)|escrib(?:ir|e|es|as)|env(?:iar|ía|ías|íes)|"
         r"contact(?:ar|a|as|es)|llam(?:ar|a|as|es)|ped(?:ir)|pid(?:e|es|as)|abr(?:ir|e|es|as|imos))(?:se)?(?:l[eo]s?)?\b")
SOPORTE = r"(?:ticket|(?:el|al|del|su|un) (?:chat|soporte)|a soporte)\b(?!@)"
PROPONE = re.compile(
    rf"{PEDIR}[^\n.;|]{{0,60}}?(?:{SOPORTE}[^\n.;|]{{0,40}}?{PROVEEDOR}|\ba su soporte\b(?!@))"
    rf"|(?<!la )(?<!una )(?<!esa )\bpregunt(?:ar|a|as|es|amos)(?:le)?\b[^\n.;|]{{0,30}}?\ba {PROVEEDOR}", re.I)
# Lo que va justo delante y cambia el sentido: contar algo pasado («te mandé a preguntar») o descartarlo («no hace falta
# que preguntes», «sin preguntar»). 27-dic-2026: el primer día saltó por contar el error que lo motivó.
NO_PROPONE = re.compile(
    r"(?:\b(?:mandé|pedí|dije|propuse|hice|recomendé|sugerí)\b[^,.:;\n]{0,30}"
    r"|\bno (?:hace falta|hacía falta|hay que|hay por qué|tienes que|necesitas|te propongo|te pido)\b[^,.:;\n]{0,30}"
    r"|\b(?:sin|antes de|en vez de|en lugar de)\s+)$", re.I)
BUSCADO = re.compile(r"Buscado en nuestra documentación", re.I)


def propone(t):
    """La propuesta, fuera de código, citas (>) y texto entre « »; las negritas y los enlaces no la esconden."""
    t = re.sub(r"```.*?(?:```|\Z)", " ", t, flags=re.S)
    t = "\n".join(x for x in t.split("\n") if not x.lstrip().startswith(">"))
    t = re.sub(r"`[^`\n]*`|«[^»]*»", " ", t)
    t = re.sub(r"\[([^\]\n]*)\]\([^)\s]*\)", r"\1", t).replace("*", "")
    if BUSCADO.search(t):
        return False
    m = PROPONE.search(t)
    while m:   # basta una propuesta de verdad; se sigue desde el carácter siguiente para no saltarse ninguna
        if not NO_PROPONE.search(t[max(0, m.start() - 60):m.start()]):
            return True
        m = PROPONE.search(t, m.start() + 1)
    return False


def avisado(ruta):
    """¿Ya se avisó en este chat? El filtro de texto evita leer como JSON el transcript entero."""
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for linea in f:
            if MARCA not in linea:
                continue
            try:
                d = json.loads(linea)
            except ValueError:
                continue
            c = (d.get("message") or {}).get("content")
            if d.get("type") == "user" and d.get("isMeta"):
                t = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c or [] if isinstance(b, dict))
                if t.startswith("Stop hook feedback"):
                    return True
    return False


def revisa(d):
    if d.get("stop_hook_active") or not propone(d.get("last_assistant_message") or "") or avisado(d["transcript_path"]):
        return None
    return (MARCA + " propones preguntar algo a un proveedor. Antes, búscalo en lo nuestro con las palabras de la "
            "pregunta (qué se quiere hacer), no solo con el nombre del proveedor: Drive (texto completo), los protocolos "
            "a los que se llega desde el Índice General y `~/claude-config/scripts/z4-cerebro-donde.py <tema>`; después, "
            "la ayuda oficial del proveedor. Si la respuesta está, corrige el mensaje. Si no está, termina con una línea "
            "«Buscado en nuestra documentación: <documentos mirados, con enlace> y no está», sin repetir la respuesta.")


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
