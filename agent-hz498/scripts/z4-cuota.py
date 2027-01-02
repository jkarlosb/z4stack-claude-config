#!/usr/bin/env python3
"""z4-cuota: cuánto llevamos gastado de los límites del plan de Claude (ventana de 5 h y semana).

Fuente oficial: el JSON que Claude Code pasa a la orden de la barra de estado (`statusLine`), campo
`rate_limits` (https://code.claude.com/docs/en/statusline): `five_hour` y `seven_day`, cada uno con
`used_percentage` y `resets_at` (segundos Unix). Solo sale en planes Pro, Max y Ultra y después de la
primera respuesta de la sesión; cada ventana puede faltar.

Dos modos:
  z4-cuota.py --barra        Orden de `statusLine`: lee el JSON por la entrada, fusiona cada ventana válida con
                             lo guardado en ~/.local/state/z4-cuota/ultimo.json (bajo bloqueo) y escribe una
                             línea corta para la barra. Nunca falla, no tarda y no escribe por la salida de error.
  z4-cuota.py [--tope 80] [--max-edad-min 90] [--json]
                             Consulta. Hacen falta las dos ventanas. Códigos de salida:
                               0 = se puede seguir; 1 = alguna ventana en el tope o por encima;
                               2 = sin dato, dato viejo o no válido; 3 = uso incorrecto o error interno.
                             Si hay una ventana en el tope y otra sin dato, sale con 1 (se para igual).

Estado (versión 2): {"version": 2, "ventanas": {"five_hour": {"pct", "resets_at", "visto", "cambio", "sesion"},
"seven_day": {...}}}. `visto` = última vez que alguna sesión informó de la ventana; `cambio` = última vez que
cambió su `pct` o su `resets_at`; `sesion` = la última sesión que informó. La ruta se cambia con Z4_CUOTA_ESTADO.
"""
import argparse
import fcntl
import json
import math
import os
import sys
import tempfile
import time

ESTADO = os.path.expanduser(os.environ.get("Z4_CUOTA_ESTADO", "~/.local/state/z4-cuota/ultimo.json"))
BLOQUEO = ESTADO + ".lock"
VENTANAS = (("five_hour", "5 h"), ("seven_day", "7 d"))
HOLGURA = 60             # segundos: mismo `resets_at` si difieren menos; `visto` futuro si pasa de esto
ESPERA_BLOQUEO = 2.0     # segundos como mucho esperando el bloqueo en --barra; si no, no se escribe
LEJOS = 8 * 86400        # segundos: un `resets_at` más allá de ahora + 8 días es falso (p. ej. milisegundos)


def numero(x):
    """Número finito y no negativo (no vale bool)."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x >= 0


def entero_positivo(x):
    return isinstance(x, int) and not isinstance(x, bool) and x > 0


def ventana_entrante(w):
    """Ventana de la barra válida -> (pct, resets_at); si no, None. Un `resets_at` como 1798920580.0 vale;
    uno demasiado lejano no: por la regla «posterior sustituye» dejaría la ventana atascada."""
    if not isinstance(w, dict) or not numero(w.get("used_percentage")):
        return None
    r = w.get("resets_at")
    if isinstance(r, float) and r.is_integer():
        r = int(r)
    if entero_positivo(r) and r <= time.time() + LEJOS:
        return float(w["used_percentage"]), r
    return None


def ventana_guardada(w):
    """Ventana del estado con todos sus campos válidos; si no, None."""
    if (isinstance(w, dict) and numero(w.get("pct")) and entero_positivo(w.get("resets_at"))
            and numero(w.get("visto")) and numero(w.get("cambio"))):
        return w
    return None


def leer_estado():
    """Ventanas guardadas y válidas. Sin fichero, o con uno corrupto o de otra versión: {} (se rehace).
    Otros errores de lectura (permisos...) se propagan y la barra no escribe."""
    try:
        with open(ESTADO) as f:
            e = json.load(f)
    except (FileNotFoundError, ValueError):
        return {}
    if not isinstance(e, dict) or e.get("version") != 2 or not isinstance(e.get("ventanas"), dict):
        return {}
    return {v: e["ventanas"][v] for v, _ in VENTANAS if ventana_guardada(e["ventanas"].get(v))}


def escribir_estado(ventanas):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ESTADO), prefix=".ultimo.")   # se crea con permisos 600
    try:
        with os.fdopen(fd, "w") as f:
            json.dump({"version": 2, "ventanas": ventanas}, f, allow_nan=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, ESTADO)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def fusionar(guardadas, entrantes, sesion, ahora):
    """Reglas de fusión por ventana. Una ventana que no llega se queda como estaba."""
    res = dict(guardadas)
    for v, (pct, resets) in entrantes.items():
        g = guardadas.get(v)
        if g is None or resets > g["resets_at"] + HOLGURA:          # ventana nueva: sustituye
            res[v] = {"pct": pct, "resets_at": resets, "visto": ahora, "cambio": ahora, "sesion": sesion}
        elif abs(resets - g["resets_at"]) <= HOLGURA:                # misma ventana: el pct más alto
            n = dict(g, visto=ahora, sesion=sesion)
            if pct > g["pct"]:
                n["pct"], n["cambio"] = pct, ahora
            res[v] = n
        # `resets_at` anterior al guardado: dato viejo de otra sesión, se ignora
    return res


def barra():
    try:
        datos = json.load(sys.stdin)
        limites = datos.get("rate_limits") if isinstance(datos, dict) else None
        if not isinstance(limites, dict):
            return 0
        entrantes = {v: w for v, w in ((v, ventana_entrante(limites.get(v))) for v, _ in VENTANAS) if w}
        if not entrantes:
            return 0
        sesion = datos.get("session_id") if isinstance(datos.get("session_id"), str) else None
    except Exception:
        return 0
    try:
        print("Cuota " + " · ".join(f"{n}: {entrantes[v][0]:.0f} %" for v, n in VENTANAS if v in entrantes),
              flush=True)
    except Exception:
        pass
    try:
        os.makedirs(os.path.dirname(ESTADO), mode=0o700, exist_ok=True)
        fd = os.open(BLOQUEO, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            limite = time.monotonic() + ESPERA_BLOQUEO
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() > limite:
                        return 0                                     # antes no escribir que tardar
                    time.sleep(0.005)
            escribir_estado(fusionar(leer_estado(), entrantes, sesion, int(time.time())))
        finally:
            os.close(fd)                                             # suelta el bloqueo
    except Exception:
        pass
    return 0


def evaluar(w, ahora, tope, max_edad_s):
    """Situación de una ventana guardada válida (o None): (situacion, pct, edad_visto_min, edad_cambio_min)."""
    if w is None:
        return "sin dato", None, None, None
    ev = round((ahora - w["visto"]) / 60, 1)
    ec = round((ahora - w["cambio"]) / 60, 1)
    if w["resets_at"] <= ahora:
        if ahora - w["resets_at"] < max_edad_s:
            return "reiniciada", 0.0, ev, ec
        return "reiniciada hace demasiado, sin dato", None, ev, ec
    if ahora - w["visto"] > max_edad_s:
        return "dato viejo", w["pct"], ev, ec
    if w["visto"] - ahora > HOLGURA:
        return "visto en el futuro (reloj)", w["pct"], ev, ec
    return ("tope" if w["pct"] >= tope else "ok"), w["pct"], ev, ec


def consulta(tope, max_edad_min):
    """Devuelve (salida, motivo, ventanas) sin imprimir nada."""
    ahora = time.time()
    try:
        with open(ESTADO) as f:
            e = json.load(f)
    except FileNotFoundError:
        return 2, f"sin dato: no existe {ESTADO} (¿hay statusLine activa y alguna sesión interactiva?)", {}
    except (OSError, ValueError) as ex:
        return 2, f"sin dato: no se lee {ESTADO} ({type(ex).__name__})", {}
    if not isinstance(e, dict) or e.get("version") != 2 or not isinstance(e.get("ventanas"), dict):
        return 2, "dato no válido: el estado no es de la versión 2", {}
    res, en_tope, sin_dato = {}, [], []
    for v, n in VENTANAS:
        bruto = e["ventanas"].get(v)
        w = ventana_guardada(bruto)
        sit, pct, ev, ec = evaluar(w, ahora, tope, max_edad_min * 60)
        if bruto is not None and w is None:
            sit = "dato no válido"
        res[v] = {"nombre": n, "situacion": sit, "pct": pct,
                  "resets_at": w["resets_at"] if w else None, "edad_visto_min": ev, "edad_cambio_min": ec}
        if sit == "tope":
            en_tope.append(f"{n} al {pct:.0f} % (tope {tope:g} %)")
        elif sit not in ("ok", "reiniciada"):
            sin_dato.append(f"{n}: {sit}")
    if en_tope:
        return 1, "tope alcanzado: " + "; ".join(en_tope) + ". Parar lo que no sea urgente", res
    if sin_dato:
        return 2, "sin dato: " + "; ".join(sin_dato), res
    return 0, f"se puede seguir (tope {tope:g} %)", res


class ErrorDeUso(Exception):
    pass


class Analizador(argparse.ArgumentParser):
    def error(self, message):            # argparse saldría con 2, que aquí es «sin dato»
        raise ErrorDeUso(message)


def texto_ventana(n, r):
    if r["pct"] is None:
        return f"{n}: {r['situacion']}"
    t = f"{n}: {r['pct']:.0f} %"
    if r["situacion"] not in ("ok", "tope"):
        t += f", {r['situacion']}"
    return t + f" (visto hace {r['edad_visto_min']:.0f} min, cambió hace {r['edad_cambio_min']:.0f} min)"


def main():
    como_json = "--json" in sys.argv[1:]
    salida, motivo, ventanas, tope, max_edad = 3, "error interno", {}, None, None
    try:
        p = Analizador(description="Límites del plan de Claude: 5 h y semana.")
        p.add_argument("--barra", action="store_true")
        p.add_argument("--tope", type=float, default=80)
        p.add_argument("--max-edad-min", type=float, default=90)
        p.add_argument("--json", action="store_true")
        a = p.parse_args()
        if a.barra:
            return barra()
        tope, max_edad = a.tope, a.max_edad_min
        if not (math.isfinite(tope) and 0 < tope <= 100):
            raise ErrorDeUso("--tope debe ser mayor que 0 y como mucho 100")
        if not (math.isfinite(max_edad) and max_edad > 0):
            raise ErrorDeUso("--max-edad-min debe ser mayor que 0")
        salida, motivo, ventanas = consulta(tope, max_edad)
    except ErrorDeUso as ex:
        salida, motivo, tope, max_edad = 3, f"uso incorrecto: {ex}", None, None
    except SystemExit as ex:                                          # --help de argparse
        if ex.code in (0, None):
            return 0
        salida, motivo = 3, "uso incorrecto"
    except Exception as ex:
        salida, motivo = 3, f"error interno: {type(ex).__name__}: {ex}"
    try:
        if como_json:
            print(json.dumps({"salida": salida, "motivo": motivo, "tope": tope, "max_edad_min": max_edad,
                              "estado": ESTADO, "ventanas": ventanas}, ensure_ascii=False, allow_nan=False))
        else:
            if ventanas:
                print(" · ".join(texto_ventana(n, ventanas[v]) for v, n in VENTANAS if v in ventanas))
            print(motivo[0].upper() + motivo[1:] + ".")
    except Exception:
        if como_json:
            print('{"salida": 3, "motivo": "error interno al escribir la salida"}')
        return 3
    return salida


if __name__ == "__main__":
    sys.exit(main())
