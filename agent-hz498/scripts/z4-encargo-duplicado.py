#!/usr/bin/env python3
"""z4-encargo-duplicado: hook UserPromptSubmit de Claude Code (Carlos, 19-dic-2026).

Con el primer mensaje de una sesión, busca otra sesión con actividad en las últimas 12 h
(sus .jsonl en ~/.claude/projects/*/) que empezara con el mismo mensaje (igual salvo
espacios). Si la hay, avisa a las dos:
  - a esta, en el momento (línea que se añade al mensaje de Carlos);
  - a la otra, con el siguiente mensaje de Carlos en ella: un hook no puede escribir en otra
    sesión, así que deja el aviso en ~/.cache/z4-encargo-duplicado/avisos/<id> y cada sesión
    lo recoge y lo borra en su siguiente UserPromptSubmit.
Por qué: el 18-dic-2026 Carlos lanzó el mismo primer mensaje en dos sesiones (cfeaba85 y
f4c7e8d4, 8 min de diferencia; y otro par, 55e05480 y cd9d9408); cada una propuso su plan,
aprobó los dos y se construyó el que no llevaba el tope de 3 avisos.

El id de sesión es el nombre del .jsonl (el local, el de `claude --resume`): el session_id
que llega al hook puede ser el «cse_…» de la app. Silencioso en las tareas de Telegram
(Z4_TAREA) y con mensajes cortos («sigue», «hola»). Registro en ~/.cache/…/registro.log.
Nunca falla la petición: ante cualquier error, sale con 0 sin decir nada.
"""
import json, os, re, sys, time
from datetime import datetime
from glob import glob
from zoneinfo import ZoneInfo

VENTANA = 12 * 3600          # s: sesiones con actividad en las últimas 12 h (mtime del .jsonl)
MINIMO = 40                  # caracteres: por debajo, no es un encargo («sigue», «hola»)
CABEZA = 2 << 20             # el primer mensaje se busca en los primeros 2 MB del .jsonl
MADRID = ZoneInfo("Europe/Madrid")
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()


def rutas():
    casa = os.path.expanduser("~")
    estado = os.path.join(casa, ".cache", "z4-encargo-duplicado")
    return os.path.join(casa, ".claude", "projects"), estado, os.path.join(estado, "avisos")


def normal(t):
    return re.sub(r"\s+", " ", t or "").strip()


def texto(d):
    """Texto de un mensaje escrito por una persona, o None (herramientas, meta, subagentes, órdenes)."""
    if d.get("type") != "user" or d.get("isMeta") or d.get("isSidechain"):
        return None
    c = (d.get("message") or {}).get("content")
    if isinstance(c, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
            return None
        c = "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
    if not isinstance(c, str) or not c.strip() or c.lstrip().startswith(("<command-", "<local-command")):
        return None
    return c


def mensajes(ruta, cuantos):
    """Hasta `cuantos` mensajes de persona del principio del .jsonl: [(timestamp, cwd, texto)]."""
    res = []
    with open(ruta, "rb") as f:
        for l in f.read(CABEZA).splitlines():
            try:
                d = json.loads(l)
            except ValueError:
                continue
            t = texto(d) if isinstance(d, dict) else None
            if t is not None:
                res.append((d.get("timestamp", ""), d.get("cwd", ""), t))
                if len(res) >= cuantos:
                    break
    return res


def fecha(d):
    return f"{d.day}-{MESES[d.month - 1]} a las {d:%H:%M}"


def hora(ts):
    try:
        return fecha(datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(MADRID))
    except ValueError:
        return "?"


def main():
    if os.environ.get("Z4_TAREA"):
        return
    e = json.load(sys.stdin)
    ruta, prompt = e.get("transcript_path", ""), e.get("prompt", "")
    if not ruta.endswith(".jsonl"):
        return
    yo = os.path.basename(ruta)[:-6]
    proyectos, estado, avisos = rutas()

    # 1) Aviso que dejó otra sesión para esta: se dice una vez y se borra.
    pendiente = os.path.join(avisos, yo)
    if os.path.isfile(pendiente):
        with open(pendiente) as f:
            print(f.read().strip())
        os.remove(pendiente)

    # 2) ¿Es el primer mensaje? (el actual puede estar ya en el transcript o no)
    n = normal(prompt)
    if len(n) < MINIMO:
        return
    previos = mensajes(ruta, 2) if os.path.isfile(ruta) else []
    if previos and not (len(previos) == 1 and normal(previos[0][2]) == n):
        return

    # 3) Otras sesiones de las últimas 12 h con el mismo primer mensaje.
    limite = time.time() - VENTANA
    iguales = []
    for otra in glob(os.path.join(proyectos, "*", "*.jsonl")):
        sid = os.path.basename(otra)[:-6]
        if sid == yo:
            continue
        try:
            if os.path.getmtime(otra) < limite:
                continue
            p = mensajes(otra, 1)
        except OSError:
            continue
        if p and normal(p[0][2]) == n:
            iguales.append((p[0][0], sid, p[0][1]))
    if not iguales:
        return
    iguales.sort()

    lista = "; ".join(f"id local {s} (empezó el {hora(ts)}, carpeta {c or '?'})" for ts, s, c in iguales)
    print(f"[z4-encargo-duplicado] Otra sesión de las últimas 12 h empezó con este mismo primer mensaje: {lista}. "
          "Regla (Carlos, 19-dic-2026): al principio de esta respuesta, avisa a Carlos en una línea, con ese id, "
          "y pregúntale cuál de las dos sigue con el encargo. Hasta que conteste, no propongas planes ni cambies "
          "nada. (18-dic-2026: dos sesiones con el mismo encargo propusieron planes distintos, Carlos aprobó los "
          "dos y se construyó el que no llevaba el tope de 3 avisos.)")
    os.makedirs(avisos, mode=0o700, exist_ok=True)
    ahora = datetime.now(MADRID)
    for _, s, _ in iguales:
        with open(os.path.join(avisos, s), "a") as f:
            f.write(f"[z4-encargo-duplicado] Después de tu último mensaje, otra sesión (id local {yo}, "
                    f"empezada el {fecha(ahora)}) ha empezado con tu mismo primer mensaje. Regla (Carlos, "
                    "19-dic-2026): al principio de esta respuesta, avisa a Carlos en una línea, con ese id, y "
                    "pregúntale cuál de las dos sigue con el encargo; hasta que conteste, no apliques planes ni "
                    "OK que puedan ser de la otra.\n")
    with open(os.path.join(estado, "registro.log"), "a") as f:
        f.write(f"{ahora:%Y-%m-%d %H:%M:%S} {yo} = {' '.join(s for _, s, _ in iguales)}\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
