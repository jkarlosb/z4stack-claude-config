#!/usr/bin/env python3
"""z4-cuota: cuánto llevamos gastado de los límites del plan de Claude (ventana de 5 h y semana).

Fuente oficial: el JSON que Claude Code pasa a la orden de la barra de estado (`statusLine`), campo
`rate_limits` (https://code.claude.com/docs/en/statusline): `five_hour` y `seven_day`, cada uno con
`used_percentage` y `resets_at` (segundos Unix). Solo sale en planes Pro, Max y Ultra y después de la
primera respuesta de la sesión; cada ventana puede faltar.

Dos modos:
  z4-cuota.py --barra        Orden de `statusLine`: lee el JSON por la entrada, guarda `rate_limits` en
                             ~/.local/state/z4-cuota/ultimo.json y escribe una línea corta para la barra.
                             Nunca falla ni escribe por la salida de error (no debe estorbar a la sesión).
  z4-cuota.py [--tope 80] [--max-edad-min 90] [--json]
                             Consulta. Sale con 0 si las dos ventanas están por debajo del tope, con 1 si
                             alguna lo alcanza y con 2 si no hay dato o es viejo: sin dato no se supone nada.
"""
import argparse
import json
import os
import sys
import tempfile
import time

ESTADO = os.path.expanduser(os.environ.get("Z4_CUOTA_ESTADO", "~/.local/state/z4-cuota/ultimo.json"))
VENTANAS = (("five_hour", "5 h"), ("seven_day", "7 d"))


def barra():
    try:
        datos = json.load(sys.stdin)
        limites = datos.get("rate_limits")
        if isinstance(limites, dict) and any(isinstance(limites.get(v), dict) for v, _ in VENTANAS):
            os.makedirs(os.path.dirname(ESTADO), mode=0o700, exist_ok=True)
            fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ESTADO), prefix=".ultimo.")
            with os.fdopen(fd, "w") as f:
                json.dump({"visto": int(time.time()), "sesion": datos.get("session_id"), "rate_limits": limites}, f)
            os.replace(tmp, ESTADO)
            trozos = [f"{n}: {limites[v]['used_percentage']:.0f} %" for v, n in VENTANAS
                      if isinstance(limites.get(v), dict) and limites[v].get("used_percentage") is not None]
            print("Cuota " + " · ".join(trozos))
    except Exception:
        pass
    return 0


def consulta(tope, max_edad_min, como_json):
    ahora = time.time()
    try:
        with open(ESTADO) as f:
            e = json.load(f)
    except (OSError, ValueError):
        print(f"SIN DATO: no existe o no se lee {ESTADO}. ¿Está puesta la línea statusLine y hay alguna sesión interactiva abierta?")
        return 2
    edad = (ahora - e.get("visto", 0)) / 60
    res, peor = {}, None
    for v, n in VENTANAS:
        w = (e.get("rate_limits") or {}).get(v)
        if not isinstance(w, dict) or w.get("used_percentage") is None:
            res[n] = None
            continue
        if w.get("resets_at") and w["resets_at"] <= ahora:
            res[n] = 0.0          # la ventana ya se reinició después de la última lectura
            continue
        res[n] = float(w["used_percentage"])
        peor = res[n] if peor is None else max(peor, res[n])
    if como_json:
        print(json.dumps({"edad_min": round(edad, 1), "tope": tope, "ventanas": res}))
    else:
        print(" · ".join(f"{n}: {'sin dato' if p is None else f'{p:.0f} %'}" for n, p in res.items())
              + f" (leído hace {edad:.0f} min; tope {tope} %)")
    if edad > max_edad_min or all(p is None for p in res.values()):
        print(f"DATO VIEJO O INCOMPLETO: tiene {edad:.0f} min (máximo {max_edad_min}).")
        return 2
    if peor is not None and peor >= tope:
        print(f"TOPE ALCANZADO: {peor:.0f} % ≥ {tope} %. Parar lo que no sea urgente.")
        return 1
    return 0


def main():
    p = argparse.ArgumentParser(description="Límites del plan de Claude: 5 h y semana.")
    p.add_argument("--barra", action="store_true")
    p.add_argument("--tope", type=float, default=80)
    p.add_argument("--max-edad-min", type=float, default=90)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    return barra() if a.barra else consulta(a.tope, a.max_edad_min, a.json)


if __name__ == "__main__":
    sys.exit(main())
