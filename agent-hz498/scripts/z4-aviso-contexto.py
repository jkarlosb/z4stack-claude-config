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
No guarda estado. Silencioso en las tareas de Telegram (Z4_TAREA).
Nunca falla la petición: ante cualquier error, sale con 0 sin decir nada.
"""
import json, os, sys
from datetime import datetime, timezone

UMBRAL = int(os.environ.get("Z4_AVISO_UMBRAL", 200_000))  # tokens; la variable, solo para pruebas
COLA = 4 << 20     # solo se leen los últimos 4 MB del transcript
PAUSA = 3600       # s; tras 1 h parado la caché caduca y el contexto se recarga entero
GRANDE = 150_000   # a partir de aquí, retomar tras PAUSA merece aviso
BUFER = 33_000     # Claude Code compacta al llegar a la ventana menos este búfer
VENTANA = 400_000  # si no se encuentra la del chat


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


def main():
    if os.environ.get("Z4_TAREA"):
        return
    e = json.load(sys.stdin)
    ruta = e.get("transcript_path", "")
    if not ruta or not os.path.isfile(ruta):
        return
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
