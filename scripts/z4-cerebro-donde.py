#!/usr/bin/env python3
"""z4-cerebro-donde.py — dónde vive un tema en el Cerebro de Zerebro, en TODAS sus capas a la vez.

Por qué (Carlos, 26-dic-2026, medida del error «mapa incompleto antes de recomendar»): a «¿tienes una skill
de cómo documentar?» contesté mirando solo las skills y el CLAUDE.md global, y me dejé el hook z4-hook-fichas,
que es justo el que obliga a documentar. Antes de decir dónde está algo, cómo se recuerda o si falta una
regla, una skill o un hook: este script, y la respuesta sale de su tabla.

Capas (ninguna se salta; la que no tiene nada sale con 0):
  global      ~/.claude/CLAUDE.md y los estilos de salida (~/.claude/output-styles/*.md)
  proyecto    ~/work/CLAUDE.md y ~/work/*/CLAUDE.md
  skills      ~/.claude/skills/**/*.md
  hooks       /etc/claude-code/managed-settings.json, managed-settings.d/*.json y ~/.claude/settings.json:
              cada hook (evento, matcher) y el script al que llama; cuenta si el tema sale en la orden o
              dentro del script
  scripts     ~/claude-config/scripts, ~/claude-config/<servidor>/scripts y los *.sh de la raíz
  memoria     ~/.claude/projects/*/memory/*.md
  estado      ~/work/.claude/*.md y ~/work/*/.claude/*.md (estado, hechos, pendientes, errores…)
  zentralita  ~/claude-config/agent-hz498/telegram/centralita/*.md (ella no lee el global ni las skills)

Uso:
    z4-cerebro-donde.py <tema> [<tema>…] [--max N] [--capa global,skills,…]
    z4-cerebro-donde.py --autoprueba
<tema> es una expresión regular; varias valen como «una u otra». No distingue mayúsculas ni tildes
(«documentacion» encuentra «Documentación»). --max: líneas que enseña por fichero (5; 0 = todas).

Qué enseña: en las capas de texto (instrucciones y estado), fichero:línea y el principio de la línea.
En hooks y scripts, solo el fichero, cuántas líneas lo nombran y cuáles: nunca el contenido, porque un
script puede llevar una clave (global, sección I). Solo lee; no cambia nada ni habla con ningún servicio.

Aviso fijo (2-ene-2027, OK de Carlos; medida del error «statusLine propuesta sin mirar la política»): si
la política gestionada de /etc/claude-code lleva allowManagedHooksOnly, los hooks, la statusLine y el
fileSuggestion de ~/.claude/settings.json no se ejecutan, y el resumen lo dice en una línea, con las claves
del usuario que están ahora sin efecto. Fuente: https://code.claude.com/docs/en/hooks («Claude Code also
narrows your statusLine and fileSuggestion settings to managed settings»).

Límites: busca palabras, no ideas (prueba con varios sinónimos); no mira Drive, ni los transcripts, ni lo
instalado en otros servidores; un hook cuyo script no se puede leer sale en «No he podido leer».
"""
import argparse
import contextlib
import glob
import io
import json
import os
import re
import sys
import tempfile
import unicodedata

CASA = os.environ.get("Z4_CEREBRO_CASA") or os.path.expanduser("~")  # solo la autoprueba la cambia
ETC = os.environ.get("Z4_CEREBRO_ETC") or "/etc/claude-code"
# Lo ya analizado o decidido (estado), lo primero: con «| head» se perdía justo eso (27-dic-2026).
ORDEN = ["estado", "global", "proyecto", "memoria", "hooks", "scripts", "zentralita", "skills"]
DE_TEXTO = {"global", "proyecto", "skills", "memoria", "estado", "zentralita"}
ANCHO = 170


def plano(s):
    """Minúsculas y sin tildes, para comparar."""
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def ficheros(patrones, recursivo=False):
    vistos = []
    for p in patrones:
        for f in sorted(glob.glob(os.path.join(CASA, p), recursive=recursivo)):
            if os.path.isfile(f) and "__pycache__" not in f and f not in vistos:
                vistos.append(f)
    return vistos


def capas_de_ficheros():
    return {
        "global": ficheros([".claude/CLAUDE.md", ".claude/output-styles/*.md"]),
        "proyecto": ficheros(["work/CLAUDE.md", "work/*/CLAUDE.md"]),
        "skills": ficheros([".claude/skills/**/*.md"], recursivo=True),
        "scripts": ficheros(["claude-config/scripts/*", "claude-config/*/scripts/**", "claude-config/*.sh"],
                            recursivo=True),
        "memoria": ficheros([".claude/projects/*/memory/*.md"]),
        "estado": ficheros(["work/.claude/*.md", "work/*/.claude/*.md"]),
        "zentralita": ficheros(["claude-config/agent-hz498/telegram/centralita/*.md"]),
    }


def lineas_con(f, rx, sin_leer):
    """Lista de (nº de línea, texto) de las líneas de f que casan con rx."""
    try:
        with open(f, encoding="utf-8", errors="replace") as h:
            return [(n, l.rstrip("\n")) for n, l in enumerate(h, 1) if rx.search(plano(l))]
    except OSError as e:
        sin_leer.append("%s (%s)" % (f, e.strerror))
        return []


def hooks_instalados(sin_leer):
    """[(fichero de ajustes, evento, matcher, orden, [scripts a los que llama])]"""
    ajustes = [os.path.join(ETC, "managed-settings.json")]
    ajustes += sorted(glob.glob(os.path.join(ETC, "managed-settings.d", "*.json")))
    ajustes.append(os.path.join(CASA, ".claude/settings.json"))
    salida = []
    for a in ajustes:
        if not os.path.isfile(a):
            continue
        try:
            with open(a, encoding="utf-8") as h:
                datos = json.load(h)
        except (OSError, ValueError) as e:
            sin_leer.append("%s (%s)" % (a, e))
            continue
        for evento, grupos in (datos.get("hooks") or {}).items():
            for g in grupos or []:
                for hk in g.get("hooks") or []:
                    orden = hk.get("command") or hk.get("prompt") or hk.get("type") or ""
                    scripts = [t for t in re.findall(r"(?<![\w.-])/[\w./-]+", orden)
                               if not t.startswith(("/usr/bin/", "/bin/"))]
                    salida.append((a, evento, g.get("matcher") or "-", orden, scripts))
    return salida


def solo_politica(sin_leer):
    """Si la política gestionada lleva allowManagedHooksOnly: (fichero que lo activa, claves de
    ~/.claude/settings.json que quedan sin efecto). Si no, None."""
    activa = None
    for a in [os.path.join(ETC, "managed-settings.json")] + sorted(
            glob.glob(os.path.join(ETC, "managed-settings.d", "*.json"))):
        if not os.path.isfile(a):
            continue
        try:
            with open(a, encoding="utf-8") as h:
                datos = json.load(h)
        except (OSError, ValueError) as e:
            sin_leer.append("%s (%s)" % (a, e))
            continue
        if isinstance(datos, dict) and datos.get("allowManagedHooksOnly") is True:
            activa = a
    if not activa:
        return None
    sin_efecto = []
    try:
        with open(os.path.join(CASA, ".claude/settings.json"), encoding="utf-8") as h:
            usuario = json.load(h)
        sin_efecto = [k for k in ("hooks", "statusLine", "fileSuggestion")
                      if isinstance(usuario, dict) and usuario.get(k)]
    except (OSError, ValueError):
        pass  # sin ajustes de usuario (o rotos: ya lo dice la capa de hooks): el aviso sale igual
    return activa, sin_efecto


def corto(f):
    return f.replace(CASA + os.sep, "~/")


def por_bloques(f, hits, maximo):
    """Agrupa las líneas por su título «## »: primero los bloques que más hablan del tema."""
    with open(f, encoding="utf-8", errors="replace") as h:
        titulos = [(n, l.strip("# \n")) for n, l in enumerate(h, 1) if re.match(r"##? ", l)]
    bloques = {}
    for n, _ in hits:
        previos = [t for t in titulos if t[0] <= n]
        bloques.setdefault(previos[-1] if previos else (1, "(sin título)"), []).append(n)
    orden = sorted(bloques.items(), key=lambda b: (-len(b[1]), b[0][0]))
    ver = orden if not maximo else orden[:maximo * 2]
    for (_, titulo), nums in ver:
        print("    «%s» (%d): líneas %s" % (titulo[:ANCHO], len(nums),
                                           ", ".join(map(str, nums[:12])) + (" …" if len(nums) > 12 else "")))
    if len(orden) > len(ver):
        print("    … y %d bloques más (--max 0 para verlos)" % (len(orden) - len(ver)))
    print("    Ábrelos antes de decir que algo no está analizado o decidido.")


def buscar(temas, maximo, solo):
    rx = re.compile("|".join("(?:%s)" % plano(t) for t in temas))
    sin_leer, resumen = [], {}
    por_capa = capas_de_ficheros()
    detalle = io.StringIO()  # el resumen va delante del detalle: así no se pierde si se corta la salida
    with contextlib.redirect_stdout(detalle):
        for capa in ORDEN:
            if solo and capa not in solo:
                continue
            print("\n== %s" % capa.upper())
            n_fich = n_lin = 0
            if capa == "hooks":
                hooks = hooks_instalados(sin_leer)
                for a, evento, matcher, orden, scripts in hooks:
                    en_orden = bool(rx.search(plano(orden + " " + matcher)))
                    dentro = []
                    for s in scripts:
                        if os.path.isfile(s):
                            dentro += [n for n, _ in lineas_con(s, rx, sin_leer)]
                        else:
                            sin_leer.append("%s (script del hook %s de %s: no existe o no se ve)"
                                            % (s, evento, os.path.basename(a)))
                    if en_orden or dentro:
                        n_fich += 1
                        n_lin += len(dentro)
                        nombre = os.path.basename(scripts[-1]) if scripts else orden[:60]
                        print("  %s · %s [%s] · %s · %d líneas del script lo nombran%s"
                              % (os.path.basename(a), evento, matcher[:50], nombre, len(dentro),
                                 " · sale en la orden" if en_orden else ""))
                print("  (%d hooks instalados en total; %d tocan el tema)" % (len(hooks), n_fich))
            else:
                for f in por_capa[capa]:
                    hits = lineas_con(f, rx, sin_leer)
                    if not hits:
                        continue
                    n_fich += 1
                    n_lin += len(hits)
                    if capa in DE_TEXTO:
                        print("  %s (%d)" % (corto(f), len(hits)))
                        if capa == "estado" and maximo and len(hits) > maximo:
                            por_bloques(f, hits, maximo)
                            continue
                        for n, l in (hits if not maximo else hits[:maximo]):
                            print("    %d: %s" % (n, l.strip()[:ANCHO]))
                        if maximo and len(hits) > maximo:
                            print("    … y %d más (--max 0 para verlas)" % (len(hits) - maximo))
                    else:
                        nums = ", ".join(str(n) for n, _ in hits[:12]) + (" …" if len(hits) > 12 else "")
                        print("  %s (%d): líneas %s" % (corto(f), len(hits), nums))
                print("  (%d ficheros mirados; %d con el tema)" % (len(por_capa[capa]), n_fich))
            resumen[capa] = (n_fich, n_lin)
    print("\n== RESUMEN: «%s»" % "» o «".join(temas))
    for capa in ORDEN:
        if capa in resumen:
            print("  %-11s %3d %s, %4d líneas" % (capa, resumen[capa][0],
                                                 "hooks" if capa == "hooks" else "ficheros", resumen[capa][1]))
    politica = solo_politica(sin_leer)
    if politica:
        print("  AVISO: %s lleva allowManagedHooksOnly: los hooks, la statusLine y el fileSuggestion de "
              "~/.claude/settings.json NO se ejecutan; solo valen los de %s. Sin efecto ahora en el del usuario: %s."
              % (os.path.basename(politica[0]), ETC, ", ".join(politica[1]) or "nada"))
    print(detalle.getvalue(), end="")
    if sin_leer:
        print("\n== NO HE PODIDO LEER (el mapa no los cubre)")
        for s in sorted(set(sin_leer)):
            print("  " + s)
    print("\nNo mira: Drive, transcripts ni lo instalado en otros servidores. Busca palabras: prueba sinónimos.")
    return resumen, sin_leer


def autoprueba():
    """Árbol falso con un caso por capa; comprueba los recuentos y que no sale contenido de scripts."""
    global CASA, ETC
    import contextlib
    import io
    with tempfile.TemporaryDirectory() as t:
        CASA, ETC = os.path.join(t, "casa"), os.path.join(t, "etc")
        arbol = {
            ".claude/CLAUDE.md": "Regla: DOCUMENTACIÓN siempre\notra línea\n",
            "work/CLAUDE.md": "nada\n",
            "work/srv/CLAUDE.md": "aquí se documenta\n",
            ".claude/skills/z4-x/SKILL.md": "documentar\ndocumentar otra vez\n",
            ".claude/skills/z4-x/extra.md": "nada\n",
            "claude-config/scripts/z4-a.py": "CLAVE='secreto-que-no-debe-salir' # documentar\n",
            "claude-config/scripts/__pycache__/z4-a.pyc": "documentar\n",
            "claude-config/agent-hz498/scripts/sub/z4-b.sh": "echo nada\n",
            ".claude/projects/p/memory/m.md": "documentar\n",
            "work/.claude/pendientes.md": "x\ndocumentar\n",
            "claude-config/agent-hz498/telegram/centralita/CLAUDE.md": "nada\n",
            "hook-a.py": "# documentar al acabar\n# documentar\n",
            "hook-b.py": "# otra cosa\n",
        }
        for ruta, texto in arbol.items():
            f = os.path.join(CASA, ruta)
            os.makedirs(os.path.dirname(f), exist_ok=True)
            with open(f, "w", encoding="utf-8") as h:
                h.write(texto)
        os.makedirs(os.path.join(ETC, "managed-settings.d"))
        ajustes = {"hooks": {
            "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I %s/hook-a.py" % CASA}]}],
            "PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": CASA + "/hook-b.py"}]},
                           {"matcher": "Edit", "hooks": [{"type": "command", "command": "/no/existe/hook-c"}]}]}}
        with open(os.path.join(ETC, "managed-settings.d", "z.json"), "w", encoding="utf-8") as h:
            json.dump(ajustes, h)
        with open(os.path.join(ETC, "managed-settings.json"), "w", encoding="utf-8") as h:
            h.write("{roto")
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            resumen, sin_leer = buscar(["documenta"], 1, None)
        texto = salida.getvalue()
        esperado = {"global": (1, 1), "proyecto": (1, 1), "skills": (1, 2), "hooks": (1, 2), "scripts": (1, 1),
                    "memoria": (1, 1), "estado": (1, 1), "zentralita": (0, 0)}
        fallos = ["%s: esperaba %s y sale %s" % (c, esperado[c], resumen.get(c)) for c in ORDEN
                  if resumen.get(c) != esperado[c]]
        if "secreto-que-no-debe-salir" in texto:
            fallos.append("ha salido el contenido de un script")
        if "… y 1 más" not in texto:
            fallos.append("no avisa de las líneas que no enseña con --max")
        if not any("hook-c" in s for s in sin_leer):
            fallos.append("no avisa del script de hook que no existe")
        if not any("managed-settings.json" in s for s in sin_leer):
            fallos.append("no avisa del fichero de ajustes roto")
        if "3 hooks instalados en total; 1 tocan el tema" not in texto:
            fallos.append("recuento de hooks instalados")
        if "allowManagedHooksOnly" in texto:
            fallos.append("avisa de allowManagedHooksOnly sin que la política lo lleve")
        with contextlib.redirect_stdout(io.StringIO()):
            solo, _ = buscar(["DOCUMENTACION"], 5, {"global"})
        if solo != {"global": (1, 1)}:
            fallos.append("--capa o tildes y mayúsculas: %s" % solo)
    with tempfile.TemporaryDirectory() as t:  # lo decidido sale lo primero y por bloques, el que más habla delante
        CASA, ETC = os.path.join(t, "casa"), os.path.join(t, "etc")
        f = os.path.join(CASA, "work/.claude/pendientes.md")
        os.makedirs(os.path.dirname(f))
        with open(f, "w", encoding="utf-8") as h:
            h.write("## Poco\ntema\n## Mucho\n" + "tema\n" * 6)
        s = io.StringIO()
        with contextlib.redirect_stdout(s):
            buscar(["tema"], 5, None)
        s = s.getvalue()
        if not -1 < s.find("== RESUMEN") < s.find("== ESTADO") < s.find("«Mucho» (6)") < s.find("«Poco» (1)") < s.find("== GLOBAL"):
            fallos.append("el resumen y los bloques del estado no salen los primeros")
    for donde, usuario, espera in (  # la política solo-gestionada avisa, esté en el fichero o en un .d
            ("managed-settings.json", {"statusLine": {"type": "command", "command": "x"}, "hooks": {}},
             "Sin efecto ahora en el del usuario: statusLine."),
            ("managed-settings.d/a.json", {"hooks": {"Stop": [{"hooks": []}]}, "fileSuggestion": {"command": "x"}},
             "Sin efecto ahora en el del usuario: hooks, fileSuggestion."),
            ("managed-settings.json", None, "Sin efecto ahora en el del usuario: nada.")):
        with tempfile.TemporaryDirectory() as t:
            CASA, ETC = os.path.join(t, "casa"), os.path.join(t, "etc")
            os.makedirs(os.path.join(CASA, ".claude"))
            os.makedirs(os.path.join(ETC, "managed-settings.d"))
            with open(os.path.join(ETC, donde), "w", encoding="utf-8") as h:
                json.dump({"allowManagedHooksOnly": True}, h)
            with open(os.path.join(ETC, "managed-settings.d", "otro.json"), "w", encoding="utf-8") as h:
                json.dump({"allowManagedHooksOnly": "no", "permissions": {}}, h)
            if usuario is not None:
                with open(os.path.join(CASA, ".claude/settings.json"), "w", encoding="utf-8") as h:
                    json.dump(usuario, h)
            s = io.StringIO()
            with contextlib.redirect_stdout(s):
                buscar(["tema"], 5, {"global"})
            s = s.getvalue()
            if "AVISO: %s lleva allowManagedHooksOnly" % os.path.basename(donde) not in s or espera not in s:
                fallos.append("aviso de la política solo-gestionada (%s, %s)" % (donde, espera))
            if not s.find("== RESUMEN") < s.find("AVISO:") < s.find("== GLOBAL"):
                fallos.append("el aviso de la política no sale dentro del resumen")
    if fallos:
        print("AUTOPRUEBA: FALLA\n  " + "\n  ".join(fallos))
        return 1
    print("AUTOPRUEBA: bien (8 capas, tildes y mayúsculas, --max, --capa, sin contenido de scripts, avisos de lo no leído, aviso de la política solo-gestionada)")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Dónde vive un tema en el Cerebro de Zerebro (todas las capas).")
    ap.add_argument("temas", nargs="*", help="expresión regular; varias = una u otra")
    ap.add_argument("--max", type=int, default=5, help="líneas por fichero (0 = todas)")
    ap.add_argument("--capa", help="solo estas capas, separadas por comas: " + ",".join(ORDEN))
    ap.add_argument("--autoprueba", action="store_true")
    a = ap.parse_args()
    if a.autoprueba:
        return autoprueba()
    if not a.temas:
        ap.error("falta el tema")
    solo = set(a.capa.split(",")) if a.capa else None
    if solo and not solo <= set(ORDEN):
        ap.error("capa desconocida: " + ", ".join(sorted(solo - set(ORDEN))))
    try:
        buscar(a.temas, a.max, solo)
    except re.error as e:
        ap.error("expresión regular no válida: %s" % e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
