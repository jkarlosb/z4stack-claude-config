#!/usr/bin/env python3
"""z4-hook-fichas.py — una ficha por web: leerla antes de hablar o entrar, y revisarla al acabar.

Por qué (Carlos, 24-dic-2026): «Debe haber un hook para que siempre que se toca una web, antes de finalizar la tarea,
se documente en su sitio y además se revise que esa ficha está actualizada», y otro para que «antes de hablar o actuar
sobre una web, se mire primero, como mínimo, su ficha». Medido en 19 días: 92 pares chat-web, y en 11 se leyó su
documento antes de entrar.

Las fichas: ~/work/fichas/.claude/<dominio>.md. Cada una dice en su cabecera cómo se reconoce, sin lista central:
  <!-- z4-ficha
  nombres: prnoticias.com, PR        (los que van en mayúsculas se buscan tal cual; los demás, sin distinguirlas)
  ssh: pr-prnoticias-hz492           (alias de ~/.ssh/config, sin -web, -root, -admin ni -diag)
  -->

Un solo script para cuatro momentos (hook_event_name):
  UserPromptSubmit      si el mensaje nombra una web, su ficha entra en el contexto, una vez por chat.
  PreToolUse (Bash)     si la orden entra por SSH en una web y su ficha no ha llegado a este chat (o a este subagente),
                        rechaza la orden UNA vez y da la ficha. En una caída no rechaza: la da junto al resultado.
                        Si el servidor no tiene ficha, lo dice una vez.
                        Antes que la ficha, la primera vez de cada chat (o subagente) y tras compactar, rechaza la
                        orden UNA vez y da servidores.md, la tabla de servidores y niveles de acceso, si no se ha
                        leído ya con Read (OK de Carlos, 2-ene-2027: salió del CLAUDE.md de work el 31-dic).
                        En una caída, no.
  Stop                  si la respuesta nombra una web y su ficha no ha llegado a este chat, la devuelve UNA vez con la
                        ficha (Carlos, 30-dic-2026: le pregunté qué era yesosrubio.myz4.com y estaba en su ficha).
                        Si se ha entrado con -web, -root o -admin (o se han subido ficheros) y la ficha no ha cambiado
                        ni la respuesta dice «Ficha: revisada, sin cambios» (o «Ficha: no aplica»), la devuelve UNA vez.
  SessionStart compact  tras compactar, las fichas dejan de contar como leídas.
También apunta (PreToolUse de update_doc) si se ha escrito en algún Google Doc, para recordarlo al acabar.

Nunca dos veces seguidas: no puede dejar un chat bloqueado. Ante cualquier error, sale con 0 y sin decir nada.
Solo para el usuario agent (Zerebro); Zentralita comparte la política de /etc/claude-code y no ve ~/work.
Límites: sabe que la ficha llegó o que cambió, no que sea verdad; no ve un ssh metido dentro de otro script; no sabe
cuándo acaba una tarea, solo una respuesta; y no sirve para lo que el equipo haga sin Claude.
Estado: ~/.cache/z4-fichas/<sesión>.json (sin contenido de mensajes; se borra a los 30 días).
"""
import fcntl
import glob
import hashlib
import json
import os
import pwd
import re
import sys
import time

CASA = os.environ.get("Z4_FICHAS_CASA") or os.path.expanduser("~")  # solo las pruebas la cambian
FICHAS = os.path.join(CASA, "work/fichas/.claude")
ESTADO = os.path.join(CASA, ".cache/z4-fichas")
SERVIDORES = os.path.join(CASA, ".claude/skills/z4-accesos-servidor/servidores.md")
# Dominios de Z4, solo para decir «aún no tiene ficha»: las dos listas juntas, porque ninguna está completa.
LISTAS = [os.path.join(CASA, "claude-config/agent-hz498", x) for x in
          ("telegram/centralita/webs-z4.txt", "scripts/copias-webs.tsv")]
TOPE = 9_500        # Claude Code corta a 10.000 caracteres lo que añade un hook
MAX_FICHA = 1 << 16
SIN_WEB = {"z4st.com", "myz4.com"}  # dominios de pruebas de Z4, no son webs
DOMINIO = re.compile(r"(?:^|\t)([a-z0-9-]+(?:\.[a-z0-9-]+)+)(?=\s|$)", re.M)

CABECERA = re.compile(r"<!--\s*z4-ficha\b[^\n]*\n(.*?)-->", re.S)
NIVEL = r"(-web|-root|-admin|-diag)?"
CLIENTE = re.compile(r"(?<![\w./-])(ssh|scp|sftp|rsync|sshfs)(?![\w.-])")
SUBIDA = re.compile(r"(?<![\w./-])(scp|sftp|rsync|sshfs)(?![\w.-])")
HEREDOC = re.compile(r"(<<-?\s*(['\"]?)(\w+)\2[^\n]*\n).*?^\s*\3\s*$", re.S | re.M)
CAIDA = re.compile(r"\bca[ií]d[ao]s?\b|\bse ha ca[ií]do\b|\best[áa] ca[ií]d|\bno (?:carga|abre|responde)\b|\bdown\b", re.I)
REVISADA = re.compile(r"\bficha\b[^\n]{0,120}\b(?:revisada, sin cambios|no aplica)\b", re.I)


# ---------- fichas ----------
def fichas():
    """{dominio: {nombres, ssh, ruta, texto, sha}} de todas las fichas con cabecera."""
    salida = {}
    for ruta in sorted(glob.glob(os.path.join(FICHAS, "*.md"))):
        try:
            if os.path.islink(ruta) or os.path.getsize(ruta) > MAX_FICHA:
                continue
            with open(ruta, encoding="utf-8", errors="replace") as f:
                t = f.read()
        except OSError:
            continue
        m = CABECERA.search(t)
        if not m:
            continue
        campos = {}
        for linea in m.group(1).splitlines():
            k, _, v = linea.partition(":")
            campos[k.strip().lower()] = [x.strip() for x in v.split(",") if x.strip()]
        web = os.path.basename(ruta)[:-3]
        salida[web] = {"nombres": campos.get("nombres", []) or [web], "ssh": campos.get("ssh", []), "ruta": ruta,
                       "texto": t, "sha": hashlib.sha256(t.encode()).hexdigest()}
    return salida


def nombra(texto, nombre):
    flags = 0 if nombre.isupper() else re.I
    return re.search(r"(?<![\w@-])" + re.escape(nombre) + r"(?![\w-])", texto, flags) is not None


def webs_nombradas(texto, fs):
    return [w for w, f in fs.items() if any(nombra(texto, n) for n in f["nombres"] + f["ssh"])]


def dominios_sin_ficha(texto, fs):
    dominios = set()
    for ruta in LISTAS:
        try:
            with open(ruta, encoding="utf-8") as f:
                dominios.update(DOMINIO.findall("".join(x for x in f if not x.startswith("#"))))
        except OSError:
            pass
    return sorted(d for d in dominios - SIN_WEB - set(fs) if nombra(texto, d))


def servidores():
    """Alias base de servidores de Z4 (…-hzNNN) de ~/.ssh/config."""
    try:
        with open(os.path.join(CASA, ".ssh/config"), encoding="utf-8", errors="replace") as f:
            hosts = re.findall(r"^\s*Host\s+(.+)$", f.read(), re.M)
    except OSError:
        return set()
    base = {re.sub(r"(-web|-root|-admin|-diag)$", "", h) for linea in hosts for h in linea.split()}
    return {b for b in base if re.search(r"-hz\d+$", b)}


def entradas(orden, alias):
    """[(alias base, con cambios)] de los servidores en los que entra la orden."""
    orden = HEREDOC.sub(r"\1", orden)
    if not CLIENTE.search(orden):
        return []
    sube = SUBIDA.search(orden) is not None
    salida = []
    for a in sorted(alias):
        niveles = re.findall(r"(?<![\w./-])" + re.escape(a) + NIVEL + r"(?![\w-])(:?)", orden)
        if niveles:
            salida.append((a, any(n in ("-web", "-root", "-admin") or (sube and dp) for n, dp in niveles)))
    return salida


# ---------- estado del chat ----------
class Estado:
    def __init__(self, sesion):
        os.makedirs(ESTADO, mode=0o700, exist_ok=True)
        nombre = re.sub(r"[^\w.-]", "_", sesion or "sin-sesion")[:120]
        self.ruta = os.path.join(ESTADO, nombre + ".json")
        nuevo = not os.path.exists(self.ruta)
        self.f = open(self.ruta, "a+", encoding="utf-8")
        fcntl.flock(self.f, fcntl.LOCK_EX)  # dos órdenes a la vez en el mismo chat
        self.f.seek(0)
        try:
            self.d = json.loads(self.f.read() or "{}")
        except ValueError:
            self.d = {}
        if nuevo:
            self.limpia()

    @staticmethod
    def limpia():
        for r in glob.glob(os.path.join(ESTADO, "*.json")):
            try:
                if time.time() - os.path.getmtime(r) > 30 * 86400:
                    os.remove(r)
            except OSError:
                pass

    def dadas(self, agente):
        return self.d.setdefault("dadas", {}).setdefault(agente, {})

    def guarda(self):
        self.f.seek(0)
        self.f.truncate()
        json.dump(self.d, self.f, ensure_ascii=False)
        self.f.close()


# ---------- textos ----------
def junta(webs, fs, encabezado):
    """El encabezado y las fichas enteras que quepan; las demás, con su ruta. Devuelve (texto, enteras)."""
    partes, enteras, fuera = [encabezado], [], []
    largo = len(encabezado) + 400
    for w in webs:
        bloque = f"\n\n===== {fs[w]['ruta']} =====\n{fs[w]['texto'].strip()}"
        if largo + len(bloque) <= TOPE:
            partes.append(bloque)
            enteras.append(w)
            largo += len(bloque)
        else:
            fuera.append(fs[w]["ruta"])
    if fuera:
        partes.append("\n\nNo caben aquí: léelas enteras con Read antes de seguir: " + ", ".join(fuera)[:300])
    return "".join(partes), enteras


def al_hablar(e, est, fs):
    texto = e.get("prompt") or ""
    if not isinstance(texto, str):
        return None
    est.d["caida"] = bool(CAIDA.search(texto))
    dadas = est.dadas("")
    webs = [w for w in webs_nombradas(texto, fs) if w not in dadas]
    avisadas = est.d.setdefault("sin_ficha", [])
    sin = [d for d in dominios_sin_ficha(texto, fs) if d not in avisadas][:5]
    avisadas.extend(sin)
    salida = ""
    if webs:
        salida, enteras = junta(webs, fs, "[z4-ficha] El mensaje nombra " + ", ".join(webs) + ". Esta es su ficha, tal "
                                "como está en disco. Contesta con ella delante; si algo no cuadra con lo que veas, "
                                "manda el sistema real y la ficha se corrige.")
        for w in enteras:
            dadas[w] = time.time()
    if sin:
        salida += ("\n\n" if salida else "") + ("[z4-ficha] Sin ficha todavía: " + ", ".join(sin) + ". Mira su "
                   "documentación de Drive antes de afirmar nada y, si vas a trabajar en ella, créala en " + FICHAS + ".")
    if salida:
        return {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": salida}}
    return None


def tabla_servidores():
    """El texto del rechazo con servidores.md; None si el fichero no está (entonces no se rechaza nada)."""
    try:
        with open(SERVIDORES, encoding="utf-8", errors="replace") as f:
            t = f.read(MAX_FICHA).strip()
    except OSError:
        return None
    inicio = ("[z4-servidores] Orden NO ejecutada (solo esta vez): es la primera entrada por SSH de este chat, o la primera "
              "tras compactar. Comprueba el alias y que entras con el nivel más bajo que baste, y repite la orden. ")
    if not t:
        return None
    if len(inicio) + len(t) + 100 > TOPE:
        return inicio + "Lee antes entero, con Read, " + SERVIDORES + "."
    return inicio + "Esto es " + SERVIDORES + ":\n\n" + t


def al_entrar(e, est, fs):
    herramienta = e.get("tool_name") or ""
    if herramienta == "Read":
        if str((e.get("tool_input") or {}).get("file_path") or "").endswith("z4-accesos-servidor/servidores.md"):
            est.dadas(e.get("agent_id") or "")["@servidores"] = time.time()
        return None
    if herramienta.endswith("Google_Docs__update_doc"):
        est.d["doc"] = time.time()
        return None
    if herramienta != "Bash":
        return None
    orden = (e.get("tool_input") or {}).get("command") or ""
    de = {a: w for w, f in fs.items() for a in f["ssh"]}
    dadas = est.dadas(e.get("agent_id") or "")
    ahora = time.time()
    faltan, sin = [], []
    entra = entradas(orden, servidores() | set(de))
    for a, cambia in entra:
        w = de.get(a)
        clave = w or a
        # Dos órdenes lanzadas a la vez: la segunda también espera a que la ficha se haya leído.
        if clave not in dadas or (dadas[clave] < 0 and ahora + dadas[clave] < 2):
            if clave not in faltan and clave not in sin:
                (faltan if w else sin).append(clave)
    caida = est.d.get("caida") or "caida" in os.environ.get("Z4_TAREA", "").lower()
    if entra and not caida and "@servidores" not in dadas:
        tabla = tabla_servidores()
        if tabla:
            dadas["@servidores"] = ahora
            return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                           "permissionDecisionReason": tabla}}
    rechaza = bool(faltan or sin) and not caida
    if not rechaza:  # una orden rechazada no llega a tocar nada
        for a, cambia in entra:
            if cambia:
                w = de.get(a)
                est.d.setdefault("tocadas", {}).setdefault(w or a, fs[w]["sha"] if w else "")
    if not faltan and not sin:
        return None
    for clave in faltan + sin:
        dadas[clave] = ahora if caida else -ahora  # negativo: la dio un rechazo
    texto = ""
    if faltan:
        inicio = ("[z4-ficha] Caída: la orden sigue. " if caida else "[z4-ficha] Orden NO ejecutada: entra en "
                  + ", ".join(faltan) + " y su ficha no había llegado a este chat. Léela y repite la orden si sigue "
                  "teniendo sentido. ")
        texto, _ = junta(faltan, fs, inicio + "Si vas a cambiar algo, mira antes las últimas entradas de su historial "
                         "(enlace en la ficha).")
    if sin:
        texto += ("\n\n" if texto else "") + ("[z4-ficha] " + ("" if caida or faltan else "Orden NO ejecutada (solo esta "
                  "vez). ") + "Sin ficha: " + ", ".join(sin) + ". Si es el servidor de una web, créala antes en " + FICHAS
                  + "/<dominio>.md, con el formato de las que hay y los datos de su documentación de Drive. Si no es de "
                  "una web, o es una urgencia, repite la orden.")
    if caida:
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": texto}}
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                   "permissionDecisionReason": texto}}


def al_nombrar(e, est, fs):
    """La web la nombra la respuesta, no Carlos: su ficha, si no ha llegado a este chat."""
    mensaje = e.get("last_assistant_message") or ""
    if e.get("stop_hook_active") or est.d.get("caida") or not isinstance(mensaje, str):
        return None
    mensaje = re.sub(r"```.*?(?:```|\Z)|`[^`\n]*`|https?://[^\s)>]+", " ", mensaje, flags=re.S)
    dadas = est.dadas("")
    webs = [w for w, f in fs.items() if w not in dadas and any(nombra(mensaje, n) for n in f["nombres"])]
    if not webs:
        return None
    texto, _ = junta(webs, fs, "[z4-ficha] Tu respuesta nombra " + ", ".join(webs) + " y su ficha no había llegado a este "
                     "chat. Compárala: si algo de lo que dices o preguntas no cuadra o ya está en ella, corrígelo ahora; "
                     "si todo cuadra, termina sin repetir la respuesta.")
    for w in webs:
        dadas[w] = time.time()
    return {"decision": "block", "reason": texto}


def al_acabar(e, est, fs):
    tocadas = est.d.get("tocadas") or {}
    if not tocadas:
        return None
    mensaje = e.get("last_assistant_message") or ""
    de = {a: w for w, f in fs.items() for a in f["ssh"]}
    if isinstance(mensaje, str) and REVISADA.search(re.sub(r"[*_`]", "", mensaje)):
        quedan = []
    else:  # la ficha tiene que haber cambiado, o existir si no la había
        quedan = [k for k, sha in tocadas.items() if (fs.get(k) or fs.get(de.get(k, "")) or {}).get("sha", "") == sha]
    if quedan and not e.get("stop_hook_active"):
        doc = est.d.get("doc")
        return {"decision": "block", "reason": (
            "[z4-ficha] Has entrado con permiso para cambiar cosas en " + ", ".join(quedan) + " y su ficha no ha cambiado. "
            "Antes de acabar: (1) documenta lo hecho en su sitio (historial del cliente o documento del servidor; global, O)"
            + ("" if doc else "; en este chat no has escrito aún en ningún Google Doc") + "; (2) relee la ficha en "
            + FICHAS + " y corrige lo que ya no sea verdad, con su fecha, y «Últimos cambios»; si no existe, créala. "
            "Si no hay nada que cambiar, escribe «Ficha: revisada, sin cambios» (o «Ficha: no aplica» si no es una web). "
            "Si la tarea sigue a medias, basta con esa línea y lo que falte. No repitas la respuesta entera.")}
    est.d["tocadas"] = {}
    est.d.pop("doc", None)
    return None


def main():
    if pwd.getpwuid(os.getuid()).pw_name != "agent":
        return
    e = json.load(sys.stdin)
    est = Estado(e.get("session_id"))
    suceso, r = e.get("hook_event_name"), None
    if suceso == "SessionStart":
        if e.get("source") == "compact":
            est.d["dadas"], est.d["sin_ficha"] = {}, []
    else:
        paso = {"UserPromptSubmit": al_hablar, "PreToolUse": al_entrar, "Stop": al_acabar}.get(suceso)
        fs = fichas()
        r = paso(e, est, fs) if paso else None
        if suceso == "Stop" and not r:
            r = al_nombrar(e, est, fs)
    est.guarda()
    if r:
        print(json.dumps(r, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
