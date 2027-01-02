#!/usr/bin/env python3
"""z4-vigias-lista.py — saca del servidor la lista de vigías (temporizadores z4-* de systemd --user) y de hooks de
Claude Code que de verdad corren en agent-hz498, con su estado y si lo instalado es igual que el repo.

Por qué (Carlos, 2-ene-2027): la hoja «Vigías y hooks» de Drive (una pestaña por tipo) es el control de todo lo
automático de Claude. Las listas escritas a mano ya fallaron (una daba por activo un vigía parado; dos hooks instalados
eran más viejos que el repo), así que las filas salen de aquí, nunca de memoria.

Solo lectura: no cambia nada, no toca systemd (solo consulta: list-unit-files, list-timers, is-active, is-enabled,
show) y no habla con ningún servicio externo. De cada script solo lee la cabecera (docstring o comentarios iniciales)
para «Qué vigila / Qué hace»; el resto del fichero solo se lee para su sha256 y nunca se imprime. De los ajustes de
Claude Code solo imprime evento, matcher y la ruta del script, nunca la orden entera. No abre ~/.config/z4*, ~/.ssh*
ni *.jsonl.

Vigías: temporizadores de usuario que empiezan por z4-, también los parados o deshabilitados con fichero de unidad.
Se excluyen los avisos de una sola fecha (z4-aviso-* de z4-aviso-programado y z4-borra-*, si todos sus OnCalendar son
una fecha fija): solo se cuentan. «Dónde avisa y a quién» y «Documentado en» salen de z4-vigias-notas.tsv (al lado de
este script; tabulador: nombre, dónde avisa, documentado en; las líneas con # son comentarios con la fuente de cada
dato): no se pueden sacar con seguridad del código.
Hooks: /etc/claude-code/managed-settings.json y managed-settings.d/*.json (y su statusLine, si la hay). Los de
~/.claude/settings.json y settings.local.json salen con Estado «sin efecto» si la política lleva allowManagedHooksOnly.
«Script en el repo»: fichero con seguimiento en git de ~/claude-config (git ls-files) con el mismo nombre (o con .py/.sh);
si hay varios, manda el que tenga el mismo sha256.

Uso: python3 -I z4-vigias-lista.py [--json]
  sin opciones: las dos listas legibles y un resumen;  --json: {"generado", "vigias", "hooks", "resumen"} (celdas texto).
Salida: 0 si ha podido mirar todo; 2 si algo no se pudo leer (lo dice en el resumen, «no_leido»); 1 error inesperado.
Pruebas: z4-vigias-lista-prueba.py (sin systemd ni /etc reales). Variables solo para pruebas: Z4_VIGIAS_CASA (home),
Z4_VIGIAS_REPO, Z4_VIGIAS_ETC, Z4_VIGIAS_SYSTEMCTL (orden, p. ej. «python3 /tmp/falso --user»), Z4_VIGIAS_NOTAS,
Z4_VIGIAS_SERVIDOR (fichero .servidor).
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
from datetime import datetime

CASA = os.environ.get("Z4_VIGIAS_CASA") or os.path.expanduser("~")
REPO = os.environ.get("Z4_VIGIAS_REPO") or os.path.join(CASA, "claude-config")
ETC = os.environ.get("Z4_VIGIAS_ETC") or "/etc/claude-code"
SYSTEMCTL = shlex.split(os.environ.get("Z4_VIGIAS_SYSTEMCTL") or "systemctl --user")
NOTAS = os.environ.get("Z4_VIGIAS_NOTAS") or os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                         "z4-vigias-notas.tsv")
SERVIDOR = os.environ.get("Z4_VIGIAS_SERVIDOR") or os.path.join(REPO, ".servidor")

POR_RELLENAR = "por rellenar"
CAB_VIGIAS = ["Vigía", "Qué vigila", "Cada cuánto", "Dónde avisa y a quién", "Estado", "Vuelve solo tras reiniciar",
              "Última pasada", "Próxima pasada", "Servidor", "Script en el repo", "Instalado igual que el repo",
              "Cómo se para", "Documentado en", "Comprobado el"]
CAB_HOOKS = ["Hook (script)", "Evento", "Matcher", "Qué hace", "Fichero de la política", "Instalado en",
             "Script en el repo", "Instalado igual que el repo", "Instalador", "Estado", "Comprobado el"]
INTERPRETES = re.compile(r"^(python[0-9.]*|bash|sh|dash|env|node|perl)$")
FECHA_FIJA = re.compile(r"^\d{4}-\d{2}-\d{2}( \d{1,2}:\d{2}(:\d{2})?)?( \S+)?$")
ABREV = ("p. ej.", "ej.", "etc.", "núm.", "aprox.", "vs.", "i.e.", "e.g.", "Sr.", "Sra.", "pág.")
DIAS = {"mon": "lunes", "tue": "martes", "wed": "miércoles", "thu": "jueves", "fri": "viernes", "sat": "sábado",
        "sun": "domingo"}

no_leido = []  # qué no se ha podido mirar (salida 2)


def falla(que):
    if que not in no_leido:
        no_leido.append(que)


# ---------- ficheros ----------

def protegida(ruta):
    r = os.path.realpath(ruta)
    casa = os.path.realpath(CASA)
    return (r.startswith(os.path.join(casa, ".config", "z4")) or r.startswith(os.path.join(casa, ".ssh"))
            or r.endswith(".jsonl"))


_sha = {}


def sha256(ruta):
    """(hash, error)"""
    if ruta in _sha:
        return _sha[ruta]
    if protegida(ruta):
        res = (None, "ruta protegida, no se lee")
    else:
        try:
            h = hashlib.sha256()
            with open(ruta, "rb") as f:
                for trozo in iter(lambda: f.read(65536), b""):
                    h.update(trozo)
            res = (h.hexdigest(), None)
        except OSError as e:
            res = (None, e.strerror or str(e))
    _sha[ruta] = res
    return res


def primera_frase(texto):
    """Hasta el primer punto que cierra frase (fuera de paréntesis y comillas, sin contar abreviaturas)."""
    prof = 0
    for i, c in enumerate(texto):
        if c in "(«[":
            prof += 1
        elif c in ")»]":
            prof = max(0, prof - 1)
        elif c == "." and prof == 0 and (i + 1 == len(texto) or texto[i + 1].isspace()):
            if any(texto[:i + 1].endswith(a) for a in ABREV):
                continue
            return texto[:i + 1]
    return texto


def recorta(texto, maximo=320):
    if len(texto) <= maximo:
        return texto
    corte = texto.rfind(" ", 0, maximo)
    return texto[:corte if corte > 0 else maximo].rstrip(" ,;:") + "…"


def cabecera(ruta):
    """(primera frase útil de la cabecera o None, error o None). Solo lee los primeros 16 KB."""
    if protegida(ruta):
        return None, "ruta protegida, no se lee"
    try:
        with open(ruta, "rb") as f:
            lineas = f.read(16384).decode("utf-8", "replace").splitlines()
    except OSError as e:
        return None, e.strerror or str(e)
    i = 1 if lineas and lineas[0].startswith("#!") else 0
    while i < len(lineas) and (not lineas[i].strip() or re.match(r"\s*#\s*(-\*-|vim?:|shellcheck|.*coding[:=])",
                                                                  lineas[i])):
        i += 1
    if i >= len(lineas):
        return None, None
    s = lineas[i].lstrip()
    m = re.match(r"[rRuUbB]?(\"\"\"|''')", s)
    partes = []
    if m:
        q, resto = m.group(1), s[m.end():]
        if q in resto:
            partes = [resto.split(q)[0]]
        else:
            partes = [resto]
            i += 1
            while i < len(lineas) and q not in lineas[i]:
                partes.append(lineas[i])
                i += 1
            if i < len(lineas):
                partes.append(lineas[i].split(q)[0])
    elif s.startswith("#"):
        while i < len(lineas) and lineas[i].lstrip().startswith("#"):
            partes.append(re.sub(r"^\s*#+ ?", "", lineas[i]))
            i += 1
    else:
        return None, None
    parrafos, actual = [], []
    for p in partes:
        if p.strip():
            actual.append(p.strip())
        elif actual:
            parrafos.append(" ".join(actual))
            actual = []
    if actual:
        parrafos.append(" ".join(actual))
    if not parrafos:
        return None, None
    base = re.sub(r"\.(py|sh)$", "", os.path.basename(ruta))
    frase = re.sub(r"^%s(\.py|\.sh)?\s*(—|–|-|:)\s*" % re.escape(base), "", primera_frase(parrafos[0]),
                   flags=re.I).strip()
    # «hook Stop (fecha).» solo dice el tipo: se añade la primera frase del párrafo siguiente.
    if re.match(r"(?i)hook\b", frase) and ":" not in frase and len(parrafos) > 1:
        frase += " " + primera_frase(parrafos[1])
    if not frase:
        return None, None
    return recorta(frase[0].upper() + frase[1:]), None


# ---------- repo ----------

_indice = None


def indice_repo():
    """{nombre de fichero: [rutas relativas]} de lo que tiene seguimiento en git (o de todo, si no es un repo git)."""
    global _indice
    if _indice is not None:
        return _indice
    _indice = {}
    rutas = None
    try:
        r = subprocess.run(["git", "-C", REPO, "--no-optional-locks", "ls-files", "-z"], capture_output=True,
                           timeout=60)
        if r.returncode == 0:
            rutas = [p.decode("utf-8", "replace") for p in r.stdout.split(b"\0") if p]
    except (OSError, subprocess.SubprocessError):
        pass
    if rutas is None:
        if not os.path.isdir(REPO):
            falla("repo %s (no existe)" % REPO)
            return _indice
        rutas = []
        for raiz, dirs, fichs in os.walk(REPO):
            dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
            rutas += [os.path.relpath(os.path.join(raiz, f), REPO) for f in fichs]
    for p in sorted(rutas, key=lambda x: (not x.startswith("agent-hz498/"), x)):
        if "__pycache__" not in p:
            _indice.setdefault(os.path.basename(p), []).append(p)
    return _indice


def en_repo(instalado):
    """(script en el repo, igual que el repo)."""
    ind = indice_repo()
    nombre = os.path.basename(instalado)
    tallo = re.sub(r"\.(py|sh)$", "", nombre)
    cands = []
    for n in (nombre, tallo, tallo + ".py", tallo + ".sh"):
        for p in ind.get(n, []):
            if p not in cands:
                cands.append(p)
    if not cands:
        return "-", "no está en el repo"
    h, err = sha256(instalado)
    if h is None:
        falla("%s (%s)" % (instalado, err))
        return ", ".join(cands), "no se pudo leer lo instalado: %s" % err
    for p in cands:
        hr, _ = sha256(os.path.join(REPO, p))
        if hr == h:
            return p, "sí"
    return ", ".join(cands), "NO"


_instaladores = None


def instaladores(instalado):
    global _instaladores
    if _instaladores is None:
        _instaladores = {}
        for nombre, rutas in indice_repo().items():
            if re.match(r"^(z4-instala-.*\.sh|z4-tg-instalar|instalar\.sh)$", nombre):
                for p in rutas:
                    if "/pruebas/" in "/" + p:
                        continue
                    try:
                        with open(os.path.join(REPO, p), encoding="utf-8", errors="replace") as f:
                            _instaladores[p] = f.read()
                    except OSError as e:
                        falla("%s (%s)" % (p, e.strerror))
    tallo = re.sub(r"\.(py|sh)$", "", os.path.basename(instalado))
    rx = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(tallo))
    hay = [p for p, t in sorted(_instaladores.items()) if rx.search(t)]
    return ", ".join(hay) if hay else "no encontrado"


# ---------- systemd ----------

def sctl(*args):
    """(salida, código) de systemctl; código None si no se pudo ejecutar."""
    try:
        r = subprocess.run(SYSTEMCTL + list(args), capture_output=True, text=True, timeout=30)
        return r.stdout, r.returncode
    except (OSError, subprocess.SubprocessError) as e:
        return str(e), None


def leer_unidad(ruta):
    """{clave: [valores]} de un fichero de unidad (solo claves, sin imprimir nada)."""
    claves = {}
    if not ruta or protegida(ruta):
        return None
    try:
        with open(ruta, encoding="utf-8", errors="replace") as f:
            for l in f:
                m = re.match(r"\s*([A-Za-z]+)\s*=\s*(.*?)\s*$", l)
                if m:
                    claves.setdefault(m.group(1), []).append(m.group(2))
    except OSError as e:
        falla("%s (%s)" % (ruta, e.strerror))
        return None
    return claves


_rutas_unidad = None


def fichero_unidad(unidad):
    """Ruta del fichero de la unidad: FragmentPath; para una plantilla sin instancia, se busca en UnitPath."""
    global _rutas_unidad
    if unidad.endswith(("@.timer", "@.service")):
        if _rutas_unidad is None:
            sal, cod = sctl("show", "-p", "UnitPath")
            _rutas_unidad = sal.strip().split("=", 1)[1].split() if cod == 0 and "=" in sal else []
        for d in _rutas_unidad:
            if os.path.isfile(os.path.join(d, unidad)):
                return os.path.join(d, unidad)
        return None
    sal, cod = sctl("show", "-p", "FragmentPath", unidad)
    m = re.search(r"^FragmentPath=(.*)$", sal or "", re.M)
    return m.group(1).strip() if cod == 0 and m and m.group(1).strip() else None


def ejecutable(exec_start, instancia=""):
    """Ruta del ejecutable de ExecStart (salta prefijos y el intérprete)."""
    try:
        t = shlex.split(exec_start)
    except ValueError:
        t = exec_start.split()
    t = [x.replace("%h", CASA).replace("%i", instancia).replace("%I", instancia) for x in t]
    while t:
        x = t.pop(0).lstrip("@-:+!")
        if not x:
            continue
        if INTERPRETES.match(os.path.basename(x)):
            while t and (t[0].startswith("-") or re.match(r"^\w+=", t[0])):
                t.pop(0)
            continue
        return x
    return None


def duracion(v):
    m = re.match(r"^(\d+)\s*(s|sec|m|min|h|hr|d|day|w|week)$", v.strip())
    if not m:
        return v
    n, u = int(m.group(1)), m.group(2)
    nombres = {"s": ("segundo", "segundos"), "sec": ("segundo", "segundos"), "m": ("minuto", "minutos"),
               "min": ("minuto", "minutos"), "h": ("hora", "horas"), "hr": ("hora", "horas"),
               "d": ("día", "días"), "day": ("día", "días"), "w": ("semana", "semanas"),
               "week": ("semana", "semanas")}[u]
    return "%d %s" % (n, nombres[0] if n == 1 else nombres[1])


def calendario(v):
    """OnCalendar en claro; None si no se sabe traducir con seguridad."""
    fijos = {"minutely": "cada minuto", "hourly": "cada hora", "daily": "cada día a las 00:00",
             "weekly": "lunes a las 00:00", "monthly": "el día 1 de cada mes a las 00:00"}
    if v.strip().lower() in fijos:
        return fijos[v.strip().lower()]
    t = v.split()
    tz = ""
    if len(t) > 1 and re.match(r"^[A-Za-z][A-Za-z_+-]*(/[A-Za-z_+-]+)*$", t[-1]):
        tz = " (%s)" % t.pop()
    dia = None
    if t and re.match(r"^[A-Za-z]{3}$", t[0]):
        dia = DIAS.get(t.pop(0).lower())
        if dia is None:
            return None
    if len(t) == 2:
        if t[0] != "*-*-*":
            return None
        t.pop(0)
    if len(t) != 1:
        return None
    campos = t[0].split(":")
    if len(campos) not in (2, 3):
        return None
    h, m = campos[0], campos[1]
    if len(campos) == 3 and not re.match(r"^(\d{1,2}|\*)$", campos[2]):
        return None
    txt = None
    paso = re.match(r"^(\d+|\*)/(\d+)$", m)
    if h == "*" and m == "*":
        txt = "cada minuto"
    elif h == "*" and paso:
        ini, n = paso.group(1), int(paso.group(2))
        txt = "cada %d minutos" % n + ("" if ini in ("*", "0", "00") else " (desde el minuto %d)" % int(ini))
    elif h == "*" and m.isdigit():
        txt = "cada hora, en el minuto %02d" % int(m)
    elif h.isdigit() and m.isdigit():
        txt = "a las %02d:%02d" % (int(h), int(m))
        if not dia:
            txt = "cada día " + txt
    elif re.match(r"^\d+\.\.\d+$", h) and paso and paso.group(1) != "*":
        a, b = (int(x) for x in h.split(".."))
        ini, n = int(paso.group(1)), int(paso.group(2))
        txt = "cada %d minutos de %02d:%02d a %02d:%02d" % (n, a, ini, b, ini + n * ((59 - ini) // n))
    if txt is None:
        return None
    if dia:
        if not txt.startswith("a las"):
            return None
        txt = "%s %s" % (dia, txt)
    return txt + tz


def cada_cuanto(timer):
    partes = []
    for v in timer.get("OnCalendar", []):
        partes.append(calendario(v) or "OnCalendar=" + v)
    for clave, texto in (("OnUnitActiveSec", "cada %s tras la pasada anterior"),
                         ("OnUnitInactiveSec", "%s después de terminar la anterior"),
                         ("OnBootSec", "la primera, %s tras arrancar"),
                         ("OnStartupSec", "la primera, %s tras arrancar la sesión"),
                         ("OnActiveSec", "%s tras activarse")):
        for v in timer.get(clave, []):
            d = duracion(v)
            partes.append(texto % d if d != v else "%s=%s" % (clave, v))
    return " y ".join(partes) if partes else POR_RELLENAR


def hora(usec):
    try:
        usec = int(usec or 0)
    except (TypeError, ValueError):
        return None
    if usec <= 0:
        return None
    return datetime.fromtimestamp(usec / 1e6).strftime("%Y-%m-%d %H:%M")


def leer_notas():
    notas = {}
    try:
        with open(NOTAS, encoding="utf-8") as f:
            for n, l in enumerate(f, 1):
                l = l.rstrip("\n")
                if not l.strip() or l.lstrip().startswith("#"):
                    continue
                c = l.split("\t")
                if len(c) != 3:
                    falla("%s, línea %d (se esperaban 3 columnas con tabulador, hay %d)" % (NOTAS, n, len(c)))
                    continue
                notas[c[0].strip()] = [x.strip() or POR_RELLENAR for x in c[1:]]
    except OSError as e:
        falla("%s (%s)" % (NOTAS, e.strerror))
    return notas


def vigias(ahora):
    filas, excluidos, nombres = [], {"z4-aviso": 0, "z4-borra": 0}, []
    try:
        with open(SERVIDOR, encoding="utf-8") as f:
            servidor = f.read().strip() or POR_RELLENAR
    except OSError as e:
        falla("%s (%s)" % (SERVIDOR, e.strerror))
        servidor = "no se pudo leer"
    notas = leer_notas()
    sal, cod = sctl("list-unit-files", "--type=timer", "-o", "json", "--no-pager", "z4-*")
    try:
        unidades = [u["unit_file"] for u in json.loads(sal)] if cod == 0 else None
    except (ValueError, KeyError, TypeError):
        unidades = None
    if unidades is None:
        falla("systemctl list-unit-files (código %s)" % cod)
        unidades = []
    sal, cod = sctl("list-timers", "--all", "-o", "json", "--no-pager")
    try:
        cuando = {t["unit"]: t for t in json.loads(sal)} if cod == 0 else None
    except (ValueError, KeyError, TypeError):
        cuando = None
    if cuando is None:
        falla("systemctl list-timers (código %s)" % cod)
        cuando = {}
    instancias = sorted(u for u in cuando if u.startswith("z4-") and re.search(r"@.+\.timer$", u))
    for unidad in sorted(set(unidades) | set(instancias)):
        if not unidad.endswith(".timer"):
            continue
        nombre = unidad[:-len(".timer")]
        plantilla = nombre.endswith("@")
        instancia = nombre.split("@", 1)[1] if "@" in nombre and not plantilla else ""
        ruta_t = fichero_unidad(unidad)
        timer = leer_unidad(ruta_t) if ruta_t else None
        if timer is None:
            falla("fichero de %s" % unidad)
            timer = {}
        pref = next((p for p in excluidos if nombre.startswith(p + "-")), None)
        cal = timer.get("OnCalendar", [])
        if pref and cal and all(FECHA_FIJA.match(v.strip()) for v in cal) and not any(
                k in timer for k in ("OnUnitActiveSec", "OnBootSec", "OnActiveSec", "OnStartupSec")):
            excluidos[pref] += 1
            continue
        nombres.append(nombre)
        servicio = (timer.get("Unit") or [nombre + ".service"])[-1]
        ruta_s = fichero_unidad(servicio)
        svc = leer_unidad(ruta_s) if ruta_s else None
        if svc is None:
            falla("fichero de %s" % servicio)
        exe = ejecutable(svc["ExecStart"][-1], instancia) if svc and svc.get("ExecStart") else None
        if exe is None:
            que, repo, igual = "no se pudo leer el servicio", "-", "no se pudo leer el servicio"
        elif not os.path.exists(exe):
            que, repo, igual = "script no encontrado: %s" % exe, "-", "script no encontrado"
        else:
            repo, igual = en_repo(exe)
            que, err = cabecera(exe)
            if err:
                falla("%s (%s)" % (exe, err))
                que = "no se pudo leer: %s" % err
            elif not que:
                que = POR_RELLENAR
        if plantilla:
            vivas = [i for i in instancias if i.startswith(nombre)]
            estado = "plantilla: %d instancias" % len(vivas)
            reinicio = "no aplica (plantilla: se habilita cada instancia)"
            ultima = proxima = "-"
            parar = "systemctl --user disable --now %s<nombre>.timer" % nombre
        else:
            sal, cod = sctl("is-active", unidad)
            estado = {"active": "en marcha"}.get(sal.strip(), "parado") if cod is not None else "no se pudo leer"
            sal2, cod2 = sctl("is-enabled", unidad)
            reinicio = ("sí" if sal2.strip() in ("enabled", "enabled-runtime") else "no") if cod2 is not None \
                else "no se pudo leer"
            if cod is None or cod2 is None:
                falla("systemctl is-active/is-enabled %s" % unidad)
            t = cuando.get(unidad, {})
            ultima = hora(t.get("last")) or "sin dato en systemd"
            proxima = hora(t.get("next")) or ("sin programar" if estado == "en marcha" else "ninguna (parado)")
            parar = "systemctl --user disable --now %s" % unidad
        nota = notas.get(nombre) or (notas.get(nombre.split("@")[0] + "@") if "@" in nombre else None) \
            or [POR_RELLENAR, POR_RELLENAR]
        filas.append([nombre, que, cada_cuanto(timer), nota[0], estado, reinicio, ultima, proxima, servidor, repo,
                      igual, parar, nota[1], ahora])
    sobran = sorted(n for n in notas if n not in nombres)
    return filas, excluidos, sobran


# ---------- hooks ----------

def script_de(orden):
    try:
        t = shlex.split(orden)
    except ValueError:
        t = orden.split()
    while t:
        x = t.pop(0)
        if re.match(r"^\w+=", x):
            continue
        if INTERPRETES.match(os.path.basename(x)):
            while t and t[0].startswith("-"):
                t.pop(0)
            continue
        x = re.sub(r"^(\$\{HOME\}|\$HOME|~)(?=/)", CASA.replace("\\", "\\\\"), x)
        return x
    return None


def hooks(ahora):
    politica = [os.path.join(ETC, "managed-settings.json")]
    if os.path.isdir(os.path.join(ETC, "managed-settings.d")):
        politica += sorted(glob.glob(os.path.join(ETC, "managed-settings.d", "*.json")))
    elif os.path.exists(os.path.join(ETC, "managed-settings.d")):
        falla("%s (no es una carpeta)" % os.path.join(ETC, "managed-settings.d"))
    usuario = [os.path.join(CASA, ".claude", n) for n in ("settings.json", "settings.local.json")]
    leidos, solo_politica = [], False
    for a in politica + usuario:
        if not os.path.exists(a):
            continue
        try:
            with open(a, encoding="utf-8") as f:
                datos = json.load(f)
            if not isinstance(datos, dict):
                raise ValueError("no es un objeto JSON")
            leidos.append((a, datos, None))
            if a in politica and datos.get("allowManagedHooksOnly") is True:
                solo_politica = True
        except (OSError, ValueError) as e:
            leidos.append((a, None, getattr(e, "strerror", None) or str(e)))
    filas = []
    for a, datos, err in leidos:
        de_usuario = a in usuario
        if err:
            falla("%s (%s)" % (a, err))
            filas.append(["(no se pudo leer)", "-", "-", "no se pudo leer: %s" % recorta(err, 160), a, "-", "-",
                          "-", "-", "fichero no legible", ahora])
            continue
        entradas = []
        h = datos.get("hooks")
        if isinstance(h, dict):
            for evento, grupos in h.items():
                for g in grupos if isinstance(grupos, list) else []:
                    if not isinstance(g, dict):
                        continue
                    for hk in g.get("hooks") if isinstance(g.get("hooks"), list) else []:
                        if isinstance(hk, dict):
                            entradas.append((evento, g.get("matcher") or "-", hk))
        elif h is not None:
            falla("%s (hooks no es un objeto)" % a)
        if isinstance(datos.get("statusLine"), dict):
            entradas.append(("statusLine", "-", datos["statusLine"]))
        for evento, matcher, hk in entradas:
            tipo = hk.get("type") or "command"
            script = script_de(hk.get("command") or "") if tipo == "command" else None
            if script is None:
                nombre = "(tipo %s)" % tipo if tipo != "command" else "(orden sin script)"
                filas.append([nombre, evento, matcher, "-", a, "-", "-", "-", "-",
                              "sin efecto" if de_usuario and solo_politica else "activo", ahora])
                continue
            if not script.startswith("/"):
                que, repo, igual, inst = "ruta relativa o con variable: no se puede comprobar", "-", "-", "-"
                estado = "sin efecto" if de_usuario and solo_politica else "script no encontrado"
            elif not os.path.exists(script):
                que, repo, igual, inst = "-", "-", "script no encontrado", instaladores(script)
                estado = "sin efecto" if de_usuario and solo_politica else "script no encontrado"
            else:
                repo, igual = en_repo(script)
                que, e2 = cabecera(script)
                if e2:
                    falla("%s (%s)" % (script, e2))
                    que = "no se pudo leer: %s" % e2
                elif not que:
                    que = POR_RELLENAR
                inst = instaladores(script)
                estado = "sin efecto" if de_usuario and solo_politica else (
                    "script no legible" if e2 else "activo")
            filas.append([os.path.basename(script), evento, matcher, que, a, script, repo, igual, inst, estado,
                          ahora])
    return filas, solo_politica


# ---------- salida ----------

def main():
    ap = argparse.ArgumentParser(description="Lista de vigías y hooks de Claude en este servidor (solo lectura).")
    ap.add_argument("--json", action="store_true", help="salida JSON para pegar en la hoja")
    args = ap.parse_args()
    ahora = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M")
    fv, excluidos, sobran = vigias(ahora)
    fh, solo_politica = hooks(ahora)
    todas = fv + fh
    resumen = {
        "vigias": str(len(fv)),
        "vigias_en_marcha": str(sum(1 for f in fv if f[4] == "en marcha")),
        "vigias_parados": str(sum(1 for f in fv if f[4] == "parado")),
        "vigias_plantilla": str(sum(1 for f in fv if f[4].startswith("plantilla"))),
        "hooks_filas": str(len(fh)),
        "hooks_activos": str(sum(1 for f in fh if f[9] == "activo")),
        "hooks_sin_efecto": str(sum(1 for f in fh if f[9] == "sin efecto")),
        "hooks_script_no_encontrado": str(sum(1 for f in fh if f[9] == "script no encontrado")),
        "no_igual_al_repo": str(sum(1 for f in fv if f[10] == "NO") + sum(1 for f in fh if f[7] == "NO")),
        "no_esta_en_el_repo": str(sum(1 for f in fv if f[10] == "no está en el repo")
                                  + sum(1 for f in fh if f[7] == "no está en el repo")),
        "celdas_por_rellenar": str(sum(c == POR_RELLENAR for f in todas for c in f)),
        "avisos_con_fecha_excluidos": str(sum(excluidos.values())),
        "avisos_con_fecha_detalle": "z4-aviso-*: %d, z4-borra-*: %d" % (excluidos["z4-aviso"],
                                                                        excluidos["z4-borra"]),
        "politica_solo_hooks_gestionados": "sí" if solo_politica else "no",
        "notas_sin_vigia": ", ".join(sobran) or "-",
        "no_leido": "; ".join(no_leido) or "-",
    }
    if args.json:
        print(json.dumps({"generado": ahora, "vigias": [CAB_VIGIAS] + fv, "hooks": [CAB_HOOKS] + fh,
                          "resumen": resumen}, ensure_ascii=False, indent=1))
    else:
        for titulo, cab, filas in (("VIGÍAS", CAB_VIGIAS, fv), ("HOOKS", CAB_HOOKS, fh)):
            print("=" * 20, titulo, "(%d)" % len(filas), "=" * 20)
            for f in filas:
                print("\n%s  [%s]" % (f[0], " | ".join(f[i] for i in ((4, 5) if cab is CAB_VIGIAS else (1, 9)))))
                for c, v in zip(cab[1:], f[1:]):
                    print("   %-28s %s" % (c + ":", v))
            print()
        print("=" * 20, "RESUMEN", "=" * 20)
        for k, v in resumen.items():
            print("   %-32s %s" % (k + ":", v))
    return 2 if no_leido else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001 - salida 1 con el tipo de error, sin volcar datos
        print("z4-vigias-lista: error inesperado: %s: %s" % (type(e).__name__, str(e)[:200]), file=sys.stderr)
        sys.exit(1)
