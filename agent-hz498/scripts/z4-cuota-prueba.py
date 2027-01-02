#!/usr/bin/env python3
"""Pruebas de z4-cuota.py: lo ejecuta como subproceso con Z4_CUOTA_ESTADO (y HOME) en un directorio temporal
propio, nunca en la ruta real. Una línea por caso (OK/FALLO); sale con 0 solo si pasan todos.
Casos B1-B6 y C1-C26 de la revisión (tarea-a-revision.md, 2-ene-2027) y D* del diseño corregido.
Uso: python3 z4-cuota-prueba.py
"""
import fcntl
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "z4-cuota.py")
BASE = tempfile.mkdtemp(prefix="z4-cuota-prueba.")
RESULTADOS = []
_n = [0]


def nuevo():
    """Ruta de estado nueva, en un subdirectorio propio que aún no existe."""
    _n[0] += 1
    return os.path.join(BASE, f"c{_n[0]:03d}", "ultimo.json")


def entorno(estado):
    env = dict(os.environ, Z4_CUOTA_ESTADO=estado, HOME=os.path.join(BASE, "home"))
    return env


def correr(args, estado, entrada=None):
    p = subprocess.run([sys.executable, "-I", SCRIPT] + args, input=entrada, capture_output=True, text=True,
                       env=entorno(estado), timeout=30)
    return p.returncode, p.stdout, p.stderr


def lanzar(args, estado, entrada):
    p = subprocess.Popen([sys.executable, "-I", SCRIPT] + args, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True, env=entorno(estado))
    return p, entrada


def poner(estado, datos):
    """Escribe un estado a mano: dict/list -> JSON; str -> tal cual."""
    os.makedirs(os.path.dirname(estado), mode=0o700, exist_ok=True)
    with open(estado, "w") as f:
        f.write(datos if isinstance(datos, str) else json.dumps(datos))


def leer(estado):
    with open(estado) as f:
        return json.load(f)


def vent(pct, resets_at, visto, cambio=None, sesion="s"):
    return {"pct": pct, "resets_at": resets_at, "visto": visto, "cambio": visto if cambio is None else cambio,
            "sesion": sesion}


def est(five=None, seven=None):
    v = {}
    if five is not None:
        v["five_hour"] = five
    if seven is not None:
        v["seven_day"] = seven
    return {"version": 2, "ventanas": v}


def barra_json(five=None, seven=None, sesion="sesion-x", extra=None):
    """JSON de la barra. five/seven = (pct, resets_at) o un valor tal cual para probar basura."""
    rl = {}
    for k, w in (("five_hour", five), ("seven_day", seven)):
        if isinstance(w, tuple):
            rl[k] = {"used_percentage": w[0], "resets_at": w[1]}
        elif w is not None:
            rl[k] = w
    d = {"session_id": sesion, "rate_limits": rl}
    if extra:
        d.update(extra)
    return json.dumps(d)


def caso(nombre, ok, detalle=""):
    RESULTADOS.append(bool(ok))
    print(f"{'OK   ' if ok else 'FALLO'} {nombre}" + ("" if ok else f"  -> {detalle}"))


def consulta_caso(nombre, estado, rc_esperado, args=(), contiene=None):
    rc, out, err = correr(list(args), estado)
    ok = rc == rc_esperado and (contiene is None or contiene in out)
    caso(nombre, ok, f"rc={rc} (esperado {rc_esperado}) out={out.strip()!r} err={err.strip()[:200]!r}")
    return rc, out


def json_caso(nombre, estado, rc_esperado, args=()):
    """Con --json: un único objeto JSON con salida = rc y los campos por ventana."""
    rc, out, err = correr(["--json"] + list(args), estado)
    try:
        d = json.loads(out)
        campos = isinstance(d, dict) and d.get("salida") == rc and "motivo" in d and all(
            {"pct", "resets_at", "edad_visto_min", "edad_cambio_min"} <= set(w) for w in d.get("ventanas", {}).values())
    except ValueError:
        d, campos = None, False
    caso(nombre, rc == rc_esperado and campos and err == "",
         f"rc={rc} (esperado {rc_esperado}) out={out.strip()[:300]!r} err={err.strip()[:200]!r}")
    return d


def main():
    ahora = int(time.time())
    R5 = ahora + 3 * 3600          # reinicio de la ventana de 5 h dentro de 3 h
    R7 = ahora + 4 * 86400         # reinicio semanal dentro de 4 días
    real = os.path.expanduser("~/.local/state/z4-cuota")
    real_existia = os.path.exists(real)

    # ---------- Barra: básicos (T1, T4, T5) ----------
    e = nuevo()
    rc, out, err = correr(["--barra"], e, barra_json((23.5, R5), (41.2, R7)))
    caso("T1 barra: texto de la barra", rc == 0 and out == "Cuota 5 h: 24 % · 7 d: 41 %\n" and err == "",
         f"rc={rc} out={out!r} err={err!r}")
    d = leer(e)
    caso("T1 barra: estado versión 2 con las dos ventanas",
         d.get("version") == 2 and d["ventanas"]["five_hour"]["pct"] == 23.5
         and d["ventanas"]["seven_day"]["resets_at"] == R7 and d["ventanas"]["five_hour"]["sesion"] == "sesion-x"
         and {"visto", "cambio"} <= set(d["ventanas"]["five_hour"]), d)
    modo_dir = stat.S_IMODE(os.stat(os.path.dirname(e)).st_mode)
    modo_fich = stat.S_IMODE(os.stat(e).st_mode)
    modo_lock = stat.S_IMODE(os.stat(e + ".lock").st_mode)
    caso("T1 barra: directorio 700, estado 600, bloqueo 600", (modo_dir, modo_fich, modo_lock) == (0o700, 0o600, 0o600),
         f"{oct(modo_dir)} {oct(modo_fich)} {oct(modo_lock)}")
    consulta_caso("T2 consulta normal", e, 0, contiene="Se puede seguir")
    json_caso("T2 consulta normal --json", e, 0)
    consulta_caso("T3 --tope 40", e, 1, ["--tope", "40"], contiene="Tope alcanzado")

    antes = open(e).read()
    rc, out, err = correr(["--barra"], e, json.dumps({"session_id": "x"}))
    caso("T4 barra sin rate_limits: sin salida y estado intacto", rc == 0 and out == "" and err == "" and open(e).read() == antes,
         f"rc={rc} out={out!r}")
    for nombre, entrada in (("vacía", ""), ("basura", "no es json {"), ("lista", "[1,2]"), ("rate_limits lista", '{"rate_limits": [1]}')):
        rc, out, err = correr(["--barra"], e, entrada)
        caso(f"T5 barra con entrada {nombre}: rc 0, sin salida, estado intacto",
             rc == 0 and out == "" and err == "" and open(e).read() == antes, f"rc={rc} out={out!r} err={err!r}")

    # ---------- B1: la sesión B con dato viejo más bajo no pisa a la A ----------
    e = nuevo()
    correr(["--barra"], e, barra_json((85, R5), (30, R7), sesion="A"))
    correr(["--barra"], e, barra_json((40, R5), (30, R7), sesion="B"))
    caso("B1 estado: se queda el 85 % (mismo resets_at)", leer(e)["ventanas"]["five_hour"]["pct"] == 85, leer(e))
    consulta_caso("B1 consulta -> tope", e, 1)

    # ---------- B2: una actualización solo con 5 h no borra la de 7 d ----------
    e = nuevo()
    correr(["--barra"], e, barra_json((20, R5), (95, R7)))
    correr(["--barra"], e, barra_json((25, R5), None))
    d = leer(e)["ventanas"]
    caso("B2 estado: 7 d sigue al 95 % tras llegar solo 5 h", d.get("seven_day", {}).get("pct") == 95 and d["five_hour"]["pct"] == 25, d)
    consulta_caso("B2 consulta -> tope", e, 1)

    # ---------- B3: porcentaje como texto no se guarda ----------
    e = nuevo()
    rc, out, err = correr(["--barra"], e, barra_json(("95", R5), ("41", R7)))
    caso("B3 barra pct texto: sin salida y sin estado", rc == 0 and out == "" and not os.path.exists(e), f"rc={rc} out={out!r}")

    # ---------- B4: ventanas null o {} ----------
    for nombre, w in (("null", None), ("{}", {})):
        e = nuevo()
        entrada = json.dumps({"session_id": "x", "rate_limits": {"five_hour": w, "seven_day": w}})
        rc, out, err = correr(["--barra"], e, entrada)
        caso(f"B4 barra ventanas {nombre}: sin «Cuota » vacío y sin estado", rc == 0 and out == "" and not os.path.exists(e),
             f"rc={rc} out={out!r}")
        consulta_caso(f"B4 consulta tras ventanas {nombre} -> sin dato", e, 2)

    # ---------- B5: tiempo de la barra ----------
    e = nuevo()
    t0 = time.monotonic()
    for i in range(10):
        correr(["--barra"], e, barra_json((10 + i, R5), (20, R7)))
    media = (time.monotonic() - t0) / 10 * 1000
    caso(f"B5 barra: media de 10 ejecuciones {media:.0f} ms (< 300 ms)", media < 300, f"{media:.0f} ms")

    # ---------- B6: escritura concurrente ----------
    e = nuevo()
    correr(["--barra"], e, barra_json((1, R5), (1, R7)))
    N = 120
    procs = []
    for i in range(N):
        if i % 2 == 0:
            procs.append(lanzar(["--barra"], e, barra_json((float(i % 97), R5), None, sesion=f"P{i}")))
        else:
            procs.append(lanzar(["--barra"], e, barra_json(None, (float(i % 89), R7), sesion=f"P{i}")))
    time.sleep(1.5)                      # todos arrancados y esperando en la entrada estándar
    for p, entrada in procs:             # se sueltan los escritores casi a la vez (communicate uno a uno serializaría)
        p.stdin.write(entrada)
    for p, _ in procs:
        p.stdin.close()
    lectores = [lanzar(["--json"], e, "") for _ in range(60)]     # consultas mientras escriben
    for p, _ in lectores:
        p.stdin.close()
    salidas = []
    for p, _ in procs + lectores:
        o, er = p.stdout.read(), p.stderr.read()
        p.wait(timeout=60)
        salidas.append((p.returncode, o, er))
    esc, lec = salidas[:N], salidas[N:]
    max5 = max(float(i % 97) for i in range(0, N, 2))
    max7 = max(float(i % 89) for i in range(1, N, 2))
    d = leer(e)["ventanas"]
    caso(f"B6 {N} escritores: todos rc 0 y sin salida de error", all(r == 0 and er == "" for r, _, er in esc),
         [x for x in esc if x[0] != 0 or x[2]][:3])
    caso(f"B6 {N} escritores: se queda el máximo de cada ventana (5 h {max5:.0f}, 7 d {max7:.0f})",
         d["five_hour"]["pct"] == max5 and d["seven_day"]["pct"] == max7, d)

    def lector_ok(r, o):
        try:
            return r in (0, 1) and json.loads(o)["salida"] == r
        except ValueError:
            return False
    caso("B6 60 lectores a la vez: todos con JSON válido y rc 0 o 1", all(lector_ok(r, o) for r, o, _ in lec),
         [x for x in lec if not lector_ok(x[0], x[1])][:3])
    sobrantes = [f for f in os.listdir(os.path.dirname(e)) if f.startswith(".ultimo.")]
    caso("B6 sin temporales sobrantes", not sobrantes, sobrantes)

    # ---------- C: consulta con estados escritos a mano ----------
    def c(nombre, estado_o_texto, rc_esperado, args=(), contiene=None):
        e = nuevo()
        poner(e, estado_o_texto)
        return consulta_caso(nombre, e, rc_esperado, args, contiene)

    c("C1 solo 5 h -> sin dato", est(five=vent(50, R5, ahora)), 2, contiene="7 d: sin dato")
    c("C2 solo 7 d -> sin dato", est(seven=vent(10, R7, ahora)), 2, contiene="5 h: sin dato")
    c("C3 7 d 95 % con resets_at pasado hace mucho, sin 5 h -> sin dato",
      est(seven=vent(95, ahora - 3 * 3600, ahora - 4 * 3600)), 2)
    c("C4 5 h 99 % reiniciada hace 1 min, 7 d 79 %, dato de 80 min -> seguir",
      est(vent(99, ahora - 60, ahora - 80 * 60), vent(79, R7, ahora - 80 * 60)), 0)
    c("C5 las dos NaN -> dato no válido", '{"version": 2, "ventanas": {"five_hour": {"pct": NaN, "resets_at": %d, "visto": %d, "cambio": %d}, '
      '"seven_day": {"pct": NaN, "resets_at": %d, "visto": %d, "cambio": %d}}}' % (R5, ahora, ahora, R7, ahora, ahora), 2,
      contiene="dato no válido")
    c("C6 5 h NaN y 7 d 90 -> tope (la otra no cuenta como «seguir»)",
      '{"version": 2, "ventanas": {"five_hour": {"pct": NaN, "resets_at": %d, "visto": %d, "cambio": %d}, '
      '"seven_day": {"pct": 90, "resets_at": %d, "visto": %d, "cambio": %d}}}' % (R5, ahora, ahora, R7, ahora, ahora), 1)
    c("C6b 5 h 90 y 7 d NaN -> tope",
      '{"version": 2, "ventanas": {"five_hour": {"pct": 90, "resets_at": %d, "visto": %d, "cambio": %d}, '
      '"seven_day": {"pct": NaN, "resets_at": %d, "visto": %d, "cambio": %d}}}' % (R5, ahora, ahora, R7, ahora, ahora), 1)
    c("C6c 5 h NaN y 7 d 10 -> dato no válido (nunca 0)",
      '{"version": 2, "ventanas": {"five_hour": {"pct": NaN, "resets_at": %d, "visto": %d, "cambio": %d}, '
      '"seven_day": {"pct": 10, "resets_at": %d, "visto": %d, "cambio": %d}}}' % (R5, ahora, ahora, R7, ahora, ahora), 2)
    c("C7 porcentajes como texto numérico -> dato no válido", est(vent("95", R5, ahora), vent("95", R7, ahora)), 2)
    c("C8 porcentaje «mucho» -> dato no válido", est(vent("mucho", R5, ahora), vent(10, R7, ahora)), 2)
    c("C9 resets_at como texto -> dato no válido", est(vent(10, "mañana", ahora), vent(10, R7, ahora)), 2)
    c("C10 sin resets_at -> dato no válido", est({"pct": 10, "visto": ahora, "cambio": ahora}, vent(10, R7, ahora)), 2)
    c("C11 resets_at en milisegundos, 85 % -> tope (conservador)", est(vent(85, R5 * 1000, ahora), vent(10, R7, ahora)), 1)
    c("C12 visto +1 día -> sin dato", est(vent(10, R5, ahora + 86400), vent(10, R7, ahora + 86400)), 2, contiene="futuro")
    c("C13 sin visto -> dato no válido", est({"pct": 10, "resets_at": R5, "cambio": ahora}, vent(10, R7, ahora)), 2)
    c("C14 visto como texto -> dato no válido", est(vent(10, R5, "ayer"), vent(10, R7, ahora)), 2)
    c("C15 fichero vacío -> sin dato", "", 2)
    c("C16 fichero truncado -> sin dato", json.dumps(est(vent(10, R5, ahora), vent(10, R7, ahora)))[:40], 2)
    c("C17 el JSON es una lista -> dato no válido", [1, 2], 2)
    c("C18 ventanas es una lista -> dato no válido", {"version": 2, "ventanas": [1, 2]}, 2)
    c("C18b rate_limits de la versión 1 (lista) -> dato no válido", {"visto": ahora, "rate_limits": [1]}, 2)
    c("C19 porcentaje -50 -> dato no válido", est(vent(-50, R5, ahora), vent(10, R7, ahora)), 2)
    c("C20 true / false -> dato no válido", est(vent(True, R5, ahora), vent(False, R7, ahora)), 2)
    c("C21 Infinity -> dato no válido",
      '{"version": 2, "ventanas": {"five_hour": {"pct": Infinity, "resets_at": %d, "visto": %d, "cambio": %d}, '
      '"seven_day": {"pct": 10, "resets_at": %d, "visto": %d, "cambio": %d}}}' % (R5, ahora, ahora, R7, ahora, ahora), 2)

    e = nuevo()
    poner(e, est(vent(10, R5, ahora - 200 * 60), vent(10, R7, ahora - 200 * 60)))
    json_caso("C22 --json con dato viejo: solo un objeto JSON, salida 2", e, 2)
    json_caso("C23 --json sin fichero: solo un objeto JSON, salida 2", nuevo(), 2)
    d = json_caso("C23b --json con fichero vacío: solo JSON, salida 2", (lambda x: (poner(x, ""), x)[1])(nuevo()), 2)

    e = nuevo()
    poner(e, est(vent(10, R5, ahora), vent(10, R7, ahora)))
    consulta_caso("C24 --tope abc -> uso incorrecto (3)", e, 3, ["--tope", "abc"], contiene="Uso incorrecto")
    json_caso("C24 --tope abc --json -> JSON con salida 3", e, 3, ["--tope", "abc"])
    consulta_caso("C24b opción desconocida -> 3", e, 3, ["--nada"])
    for v in ("0", "-1", "200", "100.1", "nan", "inf"):
        consulta_caso(f"C25 --tope {v} -> 3", e, 3, ["--tope", v])
    for v in ("-1", "0", "nan"):
        consulta_caso(f"C25 --max-edad-min {v} -> 3", e, 3, ["--max-edad-min", v])
    consulta_caso("C25 --tope 100 (límite válido) -> seguir", e, 0, ["--tope", "100"])

    e = nuevo()
    poner(e, est(vent(10, R5, ahora), vent(10, R7, ahora)))
    os.chmod(e, 0)
    consulta_caso("C26 fichero sin permiso de lectura -> sin dato", e, 2)
    rc, out, err = correr(["--barra"], e, barra_json((50, R5), (50, R7)))
    os.chmod(e, 0o600)
    caso("C26b barra con estado sin permiso: pinta, rc 0 y no lo toca",
         rc == 0 and out.startswith("Cuota 5 h: 50 %") and leer(e)["ventanas"]["five_hour"]["pct"] == 10, f"rc={rc} out={out!r}")

    # ---------- D: diseño ----------
    # Fusión
    e = nuevo()
    correr(["--barra"], e, barra_json((70, R5), (30, R7)))
    correr(["--barra"], e, barra_json((5, R5 + 5 * 3600), None))
    caso("D1 resets_at posterior (>60 s): sustituye aunque el pct baje",
         leer(e)["ventanas"]["five_hour"]["pct"] == 5 and leer(e)["ventanas"]["five_hour"]["resets_at"] == R5 + 5 * 3600, leer(e))
    correr(["--barra"], e, barra_json((90, R5), None))
    caso("D2 resets_at anterior: se ignora", leer(e)["ventanas"]["five_hour"]["pct"] == 5, leer(e))
    correr(["--barra"], e, barra_json((8, R5 + 5 * 3600 + 30), None))
    caso("D3 resets_at ±60 s: misma ventana, se queda el pct más alto (8)",
         leer(e)["ventanas"]["five_hour"]["pct"] == 8 and leer(e)["ventanas"]["five_hour"]["resets_at"] == R5 + 5 * 3600, leer(e))
    correr(["--barra"], e, barra_json((6, R5 + 5 * 3600 - 30), None))
    caso("D3b resets_at −30 s con pct más bajo: no baja", leer(e)["ventanas"]["five_hour"]["pct"] == 8, leer(e))

    # visto y cambio
    e = nuevo()
    viejo = ahora - 3600
    poner(e, est(vent(40, R5, viejo, viejo, "vieja"), vent(30, R7, viejo, viejo, "vieja")))
    correr(["--barra"], e, barra_json((40, R5), None, sesion="nueva"))
    w = leer(e)["ventanas"]
    caso("D4 mismo pct: avanza visto, no cambio; guarda la sesión que informó",
         w["five_hour"]["visto"] >= ahora and w["five_hour"]["cambio"] == viejo and w["five_hour"]["sesion"] == "nueva"
         and w["seven_day"]["visto"] == viejo, w)
    correr(["--barra"], e, barra_json((45, R5), None))
    w = leer(e)["ventanas"]
    caso("D5 pct sube: avanza cambio", w["five_hour"]["cambio"] >= ahora and w["five_hour"]["pct"] == 45, w)
    d = json_caso("D6 --json informa de las dos edades", e, 0, ["--max-edad-min", "120"])
    caso("D6 edad_cambio 0 y edad_visto de 7 d ≈ 60 min",
         d is not None and d["ventanas"]["seven_day"]["edad_visto_min"] >= 59 and d["ventanas"]["five_hour"]["edad_cambio_min"] < 2, d)

    # Datos no válidos en la barra
    for nombre, w in (("NaN", float("nan")), ("infinito", float("inf")), ("negativo", -1), ("bool", True)):
        e = nuevo()
        entrada = json.dumps({"session_id": "x", "rate_limits": {"five_hour": {"used_percentage": w, "resets_at": R5}}})
        rc, out, err = correr(["--barra"], e, entrada)
        caso(f"D7 barra pct {nombre}: no se guarda", rc == 0 and out == "" and not os.path.exists(e), f"rc={rc} out={out!r}")
    for nombre, r in (("texto", "x"), ("cero", 0), ("negativo", -5), ("decimal", R5 + 0.5), ("bool", True)):
        e = nuevo()
        entrada = json.dumps({"session_id": "x", "rate_limits": {"five_hour": {"used_percentage": 10, "resets_at": r}}})
        rc, out, err = correr(["--barra"], e, entrada)
        caso(f"D8 barra resets_at {nombre}: no se guarda", rc == 0 and out == "" and not os.path.exists(e), f"rc={rc} out={out!r}")
    e = nuevo()
    rc, out, err = correr(["--barra"], e, barra_json((10, float(R5))))
    caso("D8b barra resets_at decimal pero entero (…0.0): se guarda como entero",
         rc == 0 and os.path.exists(e) and leer(e)["ventanas"]["five_hour"]["resets_at"] == R5, f"rc={rc} out={out!r}")
    e = nuevo()
    rc, out, err = correr(["--barra"], e, barra_json((10, R5 * 1000)))
    caso("D8c barra resets_at en milisegundos (muy lejano): no se guarda", rc == 0 and out == "" and not os.path.exists(e),
         f"rc={rc} out={out!r}")
    correr(["--barra"], e, barra_json((20, R5), (30, R7)))
    correr(["--barra"], e, barra_json((99, R5 * 1000)))
    w = leer(e)["ventanas"]
    rc, out, err = correr([], e)
    caso("D8d un resets_at falso después de uno bueno no atasca la ventana",
         w["five_hour"]["pct"] == 20 and w["five_hour"]["resets_at"] == R5 and rc == 0, f"rc={rc} {w}")
    e = nuevo()
    rc, out, err = correr(["--barra"], e, barra_json((10, R5), ("x", R7)))
    w = leer(e)["ventanas"]
    caso("D9 barra con una ventana válida y otra no: guarda y pinta solo la válida",
         out == "Cuota 5 h: 10 %\n" and set(w) == {"five_hour"}, f"out={out!r} {w}")

    # Consulta: reinicio, edad, futuro, tope exacto
    c("D10 5 h reiniciada hace 30 min (< max edad) y 7 d bien -> seguir",
      est(vent(95, ahora - 1800, ahora - 40 * 60), vent(10, R7, ahora)), 0, contiene="reiniciada")
    c("D11 5 h reiniciada hace 100 min (> 90) -> sin dato", est(vent(10, ahora - 6000, ahora - 7000), vent(10, R7, ahora)), 2)
    c("D12 visto hace 91 min -> sin dato", est(vent(10, R5, ahora - 91 * 60), vent(10, R7, ahora)), 2, contiene="viejo")
    c("D13 visto hace 91 min con --max-edad-min 120 -> seguir", est(vent(10, R5, ahora - 91 * 60), vent(10, R7, ahora)), 0,
      ["--max-edad-min", "120"])
    c("D14 visto 30 s en el futuro (holgura) -> seguir", est(vent(10, R5, ahora + 30), vent(10, R7, ahora)), 0)
    c("D15 visto 5 min en el futuro -> sin dato", est(vent(10, R5, ahora + 300), vent(10, R7, ahora)), 2)
    c("D16 pct igual al tope (80) -> tope", est(vent(80, R5, ahora), vent(10, R7, ahora)), 1)
    c("D17 pct 79.9 -> seguir", est(vent(79.9, R5, ahora), vent(10, R7, ahora)), 0)
    c("D18 una en el tope y la otra sin dato -> tope (1)", est(seven=vent(95, R7, ahora)), 1)
    c("D19 estado de la versión 1 (script anterior) -> dato no válido",
      {"visto": ahora, "sesion": "x", "rate_limits": {"five_hour": {"used_percentage": 10, "resets_at": R5},
                                                     "seven_day": {"used_percentage": 10, "resets_at": R7}}}, 2,
      contiene="versión 2")
    c("D20 cambio ausente -> dato no válido", est({"pct": 10, "resets_at": R5, "visto": ahora}, vent(10, R7, ahora)), 2)

    # Error interno -> 3 (nunca 0), también con --json
    enorme = "1" + "0" * 400
    texto = ('{"version": 2, "ventanas": {"five_hour": {"pct": 10, "resets_at": %d, "visto": %s, "cambio": %d}, '
             '"seven_day": {"pct": 10, "resets_at": %d, "visto": %d, "cambio": %d}}}' % (R5, enorme, ahora, R7, ahora, ahora))
    c("D21 error no previsto (visto entero de 401 cifras: OverflowError) -> 3", texto, 3, contiene="Error interno")
    e = nuevo()
    poner(e, texto)
    json_caso("D21 error no previsto con --json -> JSON con salida 3", e, 3)

    # Barra ante errores: estado corrupto se rehace; v1 se sustituye; directorio sin escritura; bloqueo ocupado
    e = nuevo()
    poner(e, "{roto")
    correr(["--barra"], e, barra_json((12, R5), (13, R7)))
    caso("D22 barra con estado corrupto: lo rehace en versión 2", leer(e).get("version") == 2, open(e).read()[:100])
    e = nuevo()
    poner(e, {"visto": ahora, "rate_limits": {"five_hour": {"used_percentage": 99, "resets_at": R5}}})
    correr(["--barra"], e, barra_json((12, R5), (13, R7)))
    caso("D23 barra con estado de la versión 1: lo sustituye", leer(e)["ventanas"]["five_hour"]["pct"] == 12, leer(e))
    e = nuevo()
    poner(e, est(vent(10, R5, ahora), vent(10, R7, ahora)))
    os.chmod(os.path.dirname(e), 0o500)
    antes = open(e).read()
    rc, out, err = correr(["--barra"], e, barra_json((50, R5), (50, R7)))
    os.chmod(os.path.dirname(e), 0o700)
    caso("D24 barra sin poder escribir en el directorio: pinta, rc 0, sin stderr y estado intacto",
         rc == 0 and out == "Cuota 5 h: 50 % · 7 d: 50 %\n" and err == "" and open(e).read() == antes, f"rc={rc} out={out!r} err={err!r}")
    e = nuevo()
    poner(e, est(vent(10, R5, ahora), vent(10, R7, ahora)))
    antes = open(e).read()
    fd = os.open(e + ".lock", os.O_RDWR | os.O_CREAT, 0o600)
    fcntl.flock(fd, fcntl.LOCK_EX)
    t0 = time.monotonic()
    rc, out, err = correr(["--barra"], e, barra_json((50, R5), (50, R7)))
    dur = time.monotonic() - t0
    os.close(fd)
    caso(f"D25 barra con el bloqueo ocupado: sale en {dur:.1f} s (< 3 s), rc 0, pinta y no escribe",
         rc == 0 and dur < 3 and out.startswith("Cuota") and open(e).read() == antes, f"rc={rc} dur={dur:.2f} out={out!r}")

    # Otros
    rc, out, err = correr(["--help"], nuevo())
    caso("D26 --help -> 0", rc == 0 and "--tope" in out, f"rc={rc}")
    caso("D27 no se ha creado ni tocado la ruta real ~/.local/state/z4-cuota",
         os.path.exists(real) == real_existia and not os.path.exists(os.path.join(BASE, "home", ".local")), real)

    total, bien = len(RESULTADOS), sum(RESULTADOS)
    print(f"\n{bien}/{total} casos OK" + ("" if bien == total else f", {total - bien} FALLO"))
    if bien == total:
        shutil.rmtree(BASE)
    else:
        print(f"(se deja el directorio de prueba para mirarlo: {BASE})")
    return 0 if bien == total else 1


if __name__ == "__main__":
    sys.exit(main())
