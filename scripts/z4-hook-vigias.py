#!/usr/bin/env python3
"""z4-hook-vigias.py — hook Stop: si digo que un vigía o un aviso nuestro está activo, lo compara con systemd.

Por qué (OK de Carlos, 1-ene-2027): el 31-dic-2026 le dije dos veces que el vigía de VPS de OVH seguía activo; llevaba
parado desde las 15:10, por decisión suya en otro chat. Lo repetí de mis notas. Sexto «dato viejo dado por bueno»
(errores.md): una regla sola ya había fallado.

Cómo: busca frases que afirmen que un vigía, aviso, alerta o temporizador está en marcha («sigue activo», «sigue
hasta…», «está vigilando»). Las palabras de esa línea se comparan con los nombres de los temporizadores z4-* del usuario
(`systemctl --user`). Si la línea encaja mejor con uno parado que con uno en marcha, devuelve la respuesta UNA vez.
- Parado = no está cargado (parado o deshabilitado), o es un aviso de una fecha que ya pasó.
- `stop_hook_active`: deja terminar siempre; no puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code.
- Si algo falla (también systemctl), deja terminar sin decir nada.
Límites: no ve lo que corre en otros servidores ni un temporizador ya borrado; si la línea no da ninguna palabra del
nombre («el vigía sigue activo», a secas), no puede saber cuál es y calla; no revisa lo que va entre comillas.
Instalador: agent-hz498/scripts/z4-instala-hook-vigias.sh.
"""
import json
import os
import pwd
import re
import subprocess
import sys
import unicodedata

NOMBRE = r"(?:vigias?|vigilantes?|avisos?|alertas?|temporizador(?:es)?|recordatorios?|z4-[a-z0-9-]+)"
MARCHA = (r"(?:(?:sigue|siguen|continua|continuan)\s+(?:\w+\s+){0,2}?(?:activ[oa]s?|en marcha|funcionando|corriendo|mirando|"
          r"vigilando|buscando|avisando|puest[oa]s?|encendid[oa]s?|hasta)|"
          r"(?:esta|estan|queda|quedan)\s+(?:\w+\s+){0,1}?(?:activ[oa]s?|en marcha|funcionando|corriendo|mirando|vigilando|"
          r"buscando|encendid[oa]s?))")
AFIRMA = re.compile(r"\b" + NOMBRE + r"\b[^.;]{0,80}?\b" + MARCHA + r"\b")
NIEGA = re.compile(r"\b(?:parad[oa]s?|par[eo]|desactivad[oa]s?|deshabilitad[oa]s?|apagad[oa]s?|quitad[oa]s?|falso|dije|"
                   r"ya no|no (?:esta|estan|sigue|siguen|queda|quedan)|si (?:sigue|siguen|esta|estan)|"
                   r"si (?:el|la|los|las|un|una|ese|este)\b[^,]{0,60}?\b(?:sigue|siguen|esta|estan))\b")
GENERICAS = {"z4", "vigia", "vigila", "aviso", "hook"}


def llano(t):
    """Minúsculas y sin acentos."""
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))


def lineas(t):
    """La respuesta sin código, citas (>), lo entrecomillado ni negritas; las direcciones de los enlaces, fuera."""
    t = re.sub(r"```.*?(?:```|\Z)", "", t, flags=re.S)
    t = re.sub(r"«[^«»\n]*»|“[^”\n]*”", " ", t)
    t = re.sub(r"\]\([^)\s]*\)", "]", t)
    return [llano(x.replace("*", "").replace("`", "")) for x in t.split("\n") if not x.lstrip().startswith(">")]


def systemctl(*a):
    env = dict(os.environ, XDG_RUNTIME_DIR="/run/user/%d" % os.getuid(), LC_ALL="C")
    return subprocess.run(["/usr/bin/systemctl", "--user", "--no-pager", *a], env=env, capture_output=True, text=True,
                          timeout=4, check=True).stdout


def temporizadores():
    """{nombre: True si está en marcha} de los z4-*.timer del usuario."""
    todos = [x.split()[0][:-6] for x in systemctl("list-unit-files", "--no-legend", "z4-*.timer").splitlines() if x.split()]
    cargados = {x["unit"][:-6]: x.get("next") for x in json.loads(systemctl("list-timers", "--all", "-o", "json", "z4-*"))}
    r = {}
    for n in todos:
        if n.endswith("@"):
            continue
        # Un vigía puede no tener «próxima vez» mientras corre; un aviso con fecha sin próxima vez ya salió.
        r[n] = n in cargados and not (n.startswith("z4-aviso-") and not cargados[n])
    return r


def palabras(nombre):
    return {p for p in nombre.split("-") if p not in GENERICAS and not p.isdigit()}


def revisa(mensaje, estado):
    """[(nombre parado, frase)] de lo que la respuesta da por activo y no lo está."""
    mal = []
    for linea in lineas(mensaje):
        for frase in re.split(r"(?<=[.;])\s+", linea):
            m = AFIRMA.search(frase)
            if not m or NIEGA.search(frase):
                continue
            # «vigía» nunca es un aviso con fecha; «aviso» puede ser cualquiera de los dos.
            solo_vigias = m.group(0).startswith(("vigia", "vigilante"))
            en_linea = set(re.findall(r"[a-z0-9]+", linea))
            puntos = {True: (0, ""), False: (0, "")}
            for n, vivo in estado.items():
                if solo_vigias and n.startswith("z4-aviso-"):
                    continue
                p = len(palabras(n) & en_linea) + (10 if n in linea else 0)
                puntos[vivo] = max(puntos[vivo], (p, n))
            if puntos[False][0] > puntos[True][0] and puntos[False][1] not in [x for x, _ in mal]:
                mal.append((puntos[False][1], frase.strip(" -|#")[:160]))
    return mal


def main():
    try:
        if pwd.getpwuid(os.getuid()).pw_name != "agent":
            return
        datos = json.load(sys.stdin)
        mensaje = datos.get("last_assistant_message") or ""
        if datos.get("stop_hook_active") or not isinstance(mensaje, str):
            return
        if not any(AFIRMA.search(x) for x in lineas(mensaje)):
            return  # lo normal: ni se pregunta a systemd
        mal = revisa(mensaje, temporizadores())
    except Exception:
        return
    if mal:
        print(json.dumps({"decision": "block", "reason": (
            "z4-hook-vigias: das por activo algo que en agent-hz498 está parado o ya salió: "
            + "; ".join("%s (frase: «%s»)" % x for x in mal)
            + ". Míralo (`systemctl --user list-timers --all 'z4-*'`, estado.md y pendientes: puede haberlo parado otro chat) y, "
            "si te has equivocado, corrígelo lo primero (skill z4-error). Si hablabas de otro, dilo con su nombre, sin repetir "
            "la respuesta.")}, ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1:] == ["--estado"]:  # para el instalador y para mirarlo a mano
        for nombre, vivo in sorted(temporizadores().items()):
            print("en-marcha" if vivo else "parado", nombre)
    else:
        main()
