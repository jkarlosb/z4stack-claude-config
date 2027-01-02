#!/usr/bin/env python3
"""z4-aviso-contexto: hook UserPromptSubmit de Claude Code (Carlos, 11-dic-2026; rehecho el 19-dic-2026).

Forma de trabajar desde el 19-dic-2026: un chat por tarea, que se compacta solo
al llegar a su ventana. Ya no se propone relevo por tamaño. Al recibir cada
mensaje, este hook mide el contexto del chat (uso de la última respuesta en el
transcript; Claude no ve su propio contexto) y:

  1. Con UMBRAL tokens o más, pide a Claude que la última línea de su respuesta
     recuerde a Carlos compactar antes de una pausa larga. Un chat servido por la
     app no se compacta solo en reposo (medido el 19-dic-2026: 0 de 163), y volver
     tras más de 1 h recarga todo el contexto en caché (Carlos: «nos aseguramos
     que los autocompacts sean antes de estar 1h sin estar delante»).
  2. Al retomar un chat grande tras más de 1 h parado, pide decírselo en una línea
     (CLAUDE.md global, sección P) y, si lo que pide es otra tarea, un chat nuevo.

Si después de la última respuesta hay una compactación, esa cifra es de antes de
compactar: no se dice nada (el 19-dic-2026 dijo 427k con el chat recién compactado).
  3. Coste (Carlos, 20-dic-2026): cuando el coste de la sesión, a precio de API
     (hilo y subagentes), cruza 20 $, 50 $ y luego cada 50 $, pide a Claude que
     lo diga en la última línea. Cruzar = antes del último turno estaba por
     debajo y ahora no; así avisa una vez por escalón sin guardar estado.
     Zentralita (telegram_agent) no lo lleva (Carlos, 20-dic-2026: «No»).
  4. Un chat, una tarea (2-ene-2027, segunda vez en `errores.md`, «tareas mezcladas
     en un chat»): en cada mensaje recuerda de qué tarea es el chat, según su
     `~/work/.claude/tarea-*.md`, y si dos ficheros de tarea llevan este chat como
     propio, manda abrir el de la otra. Propio = el primer id local de su línea
     «Chat» es el de este chat (citarlo como origen detrás de otro id no cuenta).

No guarda estado. Silencioso en las tareas de Telegram (Z4_TAREA).
Nunca falla la petición: ante cualquier error, sale con 0 sin decir nada.
"""
import glob, json, os, pwd, re, sys
from datetime import datetime, timezone

UMBRAL = int(os.environ.get("Z4_AVISO_UMBRAL", 200_000))  # tokens; la variable, solo para pruebas
COLA = 4 << 20     # solo se leen los últimos 4 MB del transcript
PAUSA = 3600       # s; tras 1 h parado la caché caduca y el contexto se recarga entero
GRANDE = 150_000   # a partir de aquí, retomar tras PAUSA merece aviso
BUFER = 33_000     # Claude Code compacta al llegar a la ventana menos este búfer
VENTANA = 400_000  # si no se encuentra la del chat
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
CABECERA = 2_000   # caracteres de un tarea-*.md donde se busca la línea «Chat», como en z4-tarea-fichero

# USD por millón de tokens. Copia de ~/claude-config/scripts/z4-coste-claude.py (Fable: skill claude-api,
# 19-dic-2026): este hook lo ejecuta una copia de root y no puede importar código que Claude puede cambiar.
PRECIOS = {
    "claude-fable-5-2": dict(i=8, o=40, w5=10, w1=16, r=0.20),
    "claude-fable-5-1": dict(i=10, o=50, w5=12.5, w1=20, r=0.25),
    "claude-opus-5-5": dict(i=4, o=20, w5=5, w1=8, r=0.20),
    "claude-sonnet-5-5": dict(i=2, o=10, w5=2.5, w1=4, r=0.10),
    "claude-haiku-5-5": dict(i=0.10, o=0.50, w5=0.125, w1=0.20, r=0.01),
}
ESCALONES = [20, 50] + list(range(100, 5001, 50))  # $


def ventana():
    """La ventana de compactación del chat: la variable manda sobre el ajuste (así van las tg-*)."""
    try:
        v = int(os.environ.get("CLAUDE_CODE_AUTO_COMPACT_WINDOW", "") or 0)
        if not v:
            with open(os.path.expanduser("~/.claude/settings.json"), encoding="utf-8") as f:
                v = int(json.load(f).get("autoCompactWindow") or 0)
        return v if v > BUFER else VENTANA
    except (OSError, ValueError, TypeError, AttributeError):
        return VENTANA


def contexto(ruta):
    """(tokens, segundos desde la última respuesta); (0, 0) si no se sabe o se acaba de compactar."""
    with open(ruta, "rb") as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - COLA))
        lineas = f.read().splitlines()
    for l in reversed(lineas):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if not isinstance(d, dict) or d.get("isSidechain"):
            continue
        if d.get("subtype") == "compact_boundary" or d.get("isCompactSummary"):
            return 0, 0   # compactado después de la última respuesta: la cifra de antes ya no vale
        if d.get("type") != "assistant":
            continue
        u = (d.get("message") or {}).get("usage") or {}
        t = sum(u.get(k, 0) or 0 for k in
                ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        if t:
            ts = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
            return t, (datetime.now(timezone.utc) - ts).total_seconds()
    return 0, 0


def coste_mensaje(m):
    p = PRECIOS.get(m.get("model") or "")
    u = m.get("usage") or {}
    if not p or not u:
        return 0.0
    cc = u.get("cache_creation") or {}
    w1 = cc.get("ephemeral_1h_input_tokens", 0) or 0
    w5 = cc.get("ephemeral_5m_input_tokens", (u.get("cache_creation_input_tokens", 0) or 0) - w1) or 0
    return ((u.get("input_tokens", 0) or 0) * p["i"] + (u.get("output_tokens", 0) or 0) * p["o"]
            + w5 * p["w5"] + w1 * p["w1"] + (u.get("cache_read_input_tokens", 0) or 0) * p["r"]) / 1e6


def coste(ruta):
    """(coste ahora, coste al empezar el último turno) de la sesión en $, hilo y subagentes.

    Cada petición se cuenta una vez (el transcript repite el uso en cada bloque de una respuesta).
    El «antes» es lo gastado hasta el último mensaje de Carlos que ya tiene respuesta (el que se está
    enviando puede estar ya escrito en el transcript o no: los dos casos dan el mismo resultado).
    """
    vistos, total, antes = set(), 0.0, 0.0
    sub = ruta[:-len(".jsonl")] if ruta.endswith(".jsonl") else ruta
    ficheros = [ruta] + sorted(glob.glob(os.path.join(sub, "subagents", "*.jsonl")))
    eventos = []   # (marca de tiempo, coste) de todo, y las marcas de los mensajes de Carlos
    usuarios = []
    for i, f in enumerate(ficheros):
        with open(f, "rb") as fh:
            for l in fh:
                if b'"usage"' not in l and (i or b'"user"' not in l):
                    continue
                try:
                    d = json.loads(l)
                except ValueError:
                    continue
                if not isinstance(d, dict):
                    continue
                ts = d.get("timestamp") or ""
                if i == 0 and d.get("type") == "user" and not d.get("isSidechain") and not d.get("isMeta"):
                    c = (d.get("message") or {}).get("content")
                    if isinstance(c, str) or (isinstance(c, list) and any(
                            isinstance(x, dict) and x.get("type") == "text" for x in c)):
                        usuarios.append(ts)
                    continue
                if d.get("type") != "assistant":
                    continue
                m = d.get("message") or {}
                rid = d.get("requestId") or m.get("id")
                if not rid or rid in vistos:
                    continue
                vistos.add(rid)
                eventos.append((ts, coste_mensaje(m)))
    fin = max((ts for ts, _ in eventos), default="")
    ult_usuario = max((t for t in usuarios if t < fin), default="")
    for ts, c in eventos:
        total += c
        if ts < ult_usuario:
            antes += c
    return total, antes


def tareas(sid):
    """[(fichero, título)] de los tarea-*.md de ~/work/.claude que llevan este chat como propio."""
    res = []
    for f in sorted(glob.glob(os.path.expanduser("~/work/.claude/tarea-*.md"))):
        try:
            if os.path.islink(f) or os.lstat(f).st_uid != os.getuid():
                continue
            with open(f, encoding="utf-8", errors="replace") as h:
                lineas = h.read(CABECERA).splitlines()
        except OSError:
            continue
        chat = next((x for x in lineas if re.match(r"[-*\s]*Chat\b", x)), "")
        m = UUID.search(chat)
        if m and m.group() == sid:
            titulo = next((x.lstrip("# ").strip() for x in lineas if x.startswith("# ")), "")
            res.append((os.path.basename(f), titulo[:120]))
    return res


def una_tarea(sid):
    """Lo que se le dice a Claude sobre la tarea de este chat; vacío si el chat no tiene fichero de tarea."""
    t = tareas(sid) if UUID.fullmatch(sid) else []
    if not t:
        return ""
    if len(t) == 1:
        return (f"[z4-aviso-contexto] Este chat es de una sola tarea: «{t[0][1]}» ({t[0][0]}). Si lo que pide Carlos "
                f"ahora es otra, no la hagas aquí: créale su fichero, ábrele su chat con z4-abre-chat.sh y dale el "
                f"enlace (skill z4-relevo).")
    return (f"[z4-aviso-contexto] TAREAS MEZCLADAS: {len(t)} ficheros de tarea llevan este chat como propio: "
            + "; ".join(f"{f} («{x}»)" for f, x in t)
            + ". Antes de seguir con ninguna, deja aquí solo una: pon al día el fichero de la otra, ábrele su chat con "
              "z4-abre-chat.sh, escribe el id nuevo en su línea «Chat» y dale el enlace a Carlos (skill z4-relevo).")


def main():
    if os.environ.get("Z4_TAREA"):
        return
    e = json.load(sys.stdin)
    ruta = e.get("transcript_path", "")
    if not ruta or not os.path.isfile(ruta):
        return
    try:
        aviso = una_tarea(os.path.splitext(os.path.basename(ruta))[0])
        if aviso:
            print(aviso)
    except Exception:
        pass
    try:
        if pwd.getpwuid(os.getuid()).pw_name == "telegram_agent":
            raise LookupError("Zentralita: sin aviso de coste")
        ahora, antes = coste(ruta)
        cruzado = [t for t in ESCALONES if antes < t <= ahora]
        if cruzado:
            print(f"[z4-aviso-contexto] Esta sesión ha pasado de {cruzado[-1]} $ a precio de API (hilo y subagentes): "
                  f"lleva ~{ahora:.0f} $. Termina tu respuesta con esta línea (o añádela a la de contexto, si "
                  f"también la tienes que poner): «Coste de esta sesión: ~{ahora:.0f} $ a precio de API.»")
    except Exception:
        pass
    ctx, parado = contexto(ruta)
    k = ctx // 1000
    if ctx >= GRANDE and parado > PAUSA:
        print(f"[z4-aviso-contexto] Este chat llevaba {parado / 3600:.0f} h parado con ~{k}k tokens: este mensaje "
              f"los recarga enteros en caché. Díselo a Carlos en una línea antes de ponerte con la tarea y, si lo "
              f"que pide ahora es otra tarea, recomiéndale un chat nuevo (un chat por tarea).")
    if ctx >= UMBRAL:
        print(f"[z4-aviso-contexto] Este chat lleva ~{k}k tokens de contexto y se compacta solo hacia "
              f"~{(ventana() - BUFER) // 1000}k. No propongas relevo por tamaño (forma de trabajar del 19-dic-2026). "
              f"Termina tu respuesta con esta línea, la última de todas: «Contexto: ~{k}k. Si vas a tardar más de "
              f"1 h en volver, envía /compact antes de irte.»")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
