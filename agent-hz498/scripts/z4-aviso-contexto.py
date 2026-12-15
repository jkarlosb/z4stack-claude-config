#!/usr/bin/env python3
"""z4-aviso-contexto: hook UserPromptSubmit de Claude Code (Carlos, 11-dic-2026).

Mide el contexto de la sesión (uso de la última respuesta en el transcript) y,
al pasar de UMBRAL y luego cada PASO más, inyecta una línea para que Claude
avise a Carlos y proponga relevo (CLAUDE.md global, sección P). Claude no ve
su propio contexto: sin esto, la regla depende de que se acuerde.
También avisa al retomar una sesión grande tras más de 1 h parada.
Silencioso en las tareas de Telegram (Z4_TAREA), que ya compactan solas.
Nunca falla la petición: ante cualquier error, sale con 0 sin decir nada.
"""
import json, os, sys
from datetime import datetime, timezone

UMBRAL = int(os.environ.get("Z4_AVISO_UMBRAL", 275_000))  # tokens (Carlos, 15-dic-2026: antes 200k); una vacía arranca con ~93k (11-dic-2026); la variable, solo para pruebas
PASO = 75_000      # se repite cada 75k más (350k, 425k...)
COLA = 4 << 20     # solo se leen los últimos 4 MB del transcript
PAUSA = 3600       # s; tras 1 h parada la caché caduca y el contexto se recarga entero
GRANDE = 150_000   # a partir de aquí, retomar tras PAUSA merece aviso
ESTADO = os.path.expanduser("~/.cache/z4-aviso-contexto")


def contexto(ruta):
    with open(ruta, "rb") as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - COLA))
        lineas = f.read().splitlines()
    for l in reversed(lineas):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if d.get("type") != "assistant" or d.get("isSidechain"):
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
    sid, ruta = e.get("session_id", ""), e.get("transcript_path", "")
    if not sid or not ruta or not os.path.isfile(ruta):
        return
    ctx, parada = contexto(ruta)
    if ctx >= GRANDE and parada > PAUSA:
        print(f"[z4-aviso-contexto] Esta sesión estaba parada desde hace {parada / 3600:.0f} h "
              f"con ~{ctx // 1000}k tokens: este mensaje los recarga enteros en caché. "
              f"Regla «Relevo» (sección P): antes de ponerte con la tarea, avisa a Carlos en una línea "
              f"y recomienda relevo si la tarea es distinta o va a dar varios mensajes.")
    nivel = (ctx - UMBRAL) // PASO if ctx >= UMBRAL else -1
    os.makedirs(ESTADO, exist_ok=True)
    fe = os.path.join(ESTADO, os.path.basename(sid))
    try:
        ultimo = int(open(fe).read())
    except (OSError, ValueError):
        ultimo = -1
    if nivel != ultimo:
        with open(fe, "w") as f:
            f.write(str(nivel))
    if nivel > ultimo:
        print(f"[z4-aviso-contexto] Esta sesión lleva ~{ctx // 1000}k tokens de contexto "
              f"(una vacía arranca con ~93k) y cada mensaje los reenvía enteros. "
              f"Regla «Relevo» (sección P): en esta respuesta, avisa a Carlos en una línea "
              f"con esa cifra y recomienda relevo (estado guardado y primer mensaje listo) "
              f"o, si la tarea sigue y está a medias, compactar en la próxima pausa.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
