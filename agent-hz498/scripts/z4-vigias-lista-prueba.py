#!/usr/bin/env python3
"""z4-vigias-lista-prueba.py — pruebas de z4-vigias-lista.py sin systemd ni /etc reales.

Monta en un temporal un home, un repo, una política de Claude Code y un systemctl falso (que responde a
list-unit-files, list-timers, is-active, is-enabled y show desde un JSON) y comprueba las filas y la salida.
Uso: python3 -I z4-vigias-lista-prueba.py    (salida 0 si todo bien; 1 y la lista de fallos si no)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(AQUI, "z4-vigias-lista.py")
CLAVE = "CLAVE_SECRETA=zzz-no-debe-salir-7731"

FALSO = r'''#!/usr/bin/env python3
import json, os, sys
e = json.load(open(os.environ["Z4_FALSO_ESTADO"]))
a = [x for x in sys.argv[1:] if x != "--user"]
verbo = a[0]
if verbo == "list-unit-files":
    print(json.dumps([{"unit_file": u, "state": "x", "preset": "x"} for u in e["unit_files"]]))
elif verbo == "list-timers":
    print(json.dumps(e["timers"]))
elif verbo == "is-active":
    s = e["active"].get(a[1], "inactive"); print(s); sys.exit(0 if s == "active" else 3)
elif verbo == "is-enabled":
    s = e["enabled"].get(a[1], "disabled"); print(s); sys.exit(0 if s == "enabled" else 1)
elif verbo == "show":
    if a[1:] == ["-p", "UnitPath"]:
        print("UnitPath=" + " ".join(e["unitpath"]))
    else:
        u = a[-1]
        print("FragmentPath=" + e["fragments"].get(u, ""))
else:
    sys.exit(5)
'''

fallos = []


def ok(cond, que):
    if not cond:
        fallos.append(que)


def escribe(ruta, texto, modo=0o644):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)
    os.chmod(ruta, modo)


def montar(t, roto=True, notas=True, git=False):
    casa, repo, etc = (os.path.join(t, x) for x in ("casa", "repo", "etc"))
    ud = os.path.join(casa, ".config/systemd/user")
    bin_ = os.path.join(casa, ".local/bin")
    rs = os.path.join(repo, "agent-hz498/scripts")
    escribe(os.path.join(repo, ".servidor"), "servidor-prueba\n")
    cuerpo = "set -e\n%s\necho hola\n" % CLAVE
    # a: en marcha, igual que el repo (con una «clave» en el cuerpo)
    a = "#!/bin/bash\n# z4-a-vigia — vigila la cosa A y avisa. Segunda frase que no sale.\n# Más cabecera.\n" + cuerpo
    escribe(os.path.join(bin_, "z4-a-vigia"), a, 0o755)
    escribe(os.path.join(rs, "z4-a-vigia"), a, 0o755)
    # b: parado (habilitado), distinto del repo
    escribe(os.path.join(bin_, "z4-b-vigia"), "#!/bin/bash\n# z4-b-vigia: vigila B (p. ej. una web).\n" + cuerpo,
            0o755)
    escribe(os.path.join(rs, "z4-b-vigia"), "#!/bin/bash\n# z4-b-vigia: versión vieja.\n", 0o755)
    # c: deshabilitado y no está en el repo; cabecera python
    escribe(os.path.join(bin_, "z4-c-vigia"), '#!/usr/bin/env python3\n"""Vigila C cada lunes."""\nX = 1\n', 0o755)
    # raro: z4-aviso-* pero periódico (debe salir como vigía); protegido: ExecStart en ~/.config/z4x
    escribe(os.path.join(casa, ".config/z4x/z4-p-vigia"), "#!/bin/bash\n# no se debe leer\n", 0o755)
    unidades = {
        "z4-a-vigia": ("OnCalendar=*:*:20\n", "%h/.local/bin/z4-a-vigia"),
        "z4-b-vigia": ("OnCalendar=Mon *-*-* 08:47:00 Europe/Madrid\nPersistent=true\n", "%h/.local/bin/z4-b-vigia"),
        "z4-c-vigia": ("OnBootSec=2min\nOnUnitActiveSec=15min\n", "/usr/bin/python3 -I %h/.local/bin/z4-c-vigia --x"),
        "z4-aviso-fecha-20270110": ("OnCalendar=2027-01-10 10:13:00\nPersistent=true\n", "/bin/true"),
        "z4-borra-algo-20270105": ("OnCalendar=2027-01-05 10:23:00\n", "/bin/true"),
        "z4-aviso-raro": ("OnCalendar=*-*-* 08..23:0/10:30\n", "%h/.local/bin/z4-a-vigia"),
        "z4-p-vigia": ("OnCalendar=*:0/2:40\n", "%h/.config/z4x/z4-p-vigia"),
    }
    frag = {}
    for n, (tim, ex) in unidades.items():
        escribe(os.path.join(ud, n + ".timer"), "[Unit]\nDescription=x\n[Timer]\n%s[Install]\nWantedBy=timers.target\n"
                % tim)
        escribe(os.path.join(ud, n + ".service"), "[Service]\nType=oneshot\nExecStart=%s\n" % ex)
        frag[n + ".timer"] = os.path.join(ud, n + ".timer")
        frag[n + ".service"] = os.path.join(ud, n + ".service")
    estado = {
        "unit_files": sorted(frag),
        "timers": [{"unit": "z4-a-vigia.timer", "next": 1798920230000000, "last": 1798919631590815},
                   {"unit": "z4-aviso-raro.timer", "next": 1798920230000000, "last": 0}],
        "active": {"z4-a-vigia.timer": "active", "z4-aviso-raro.timer": "active"},
        "enabled": {"z4-a-vigia.timer": "enabled", "z4-b-vigia.timer": "enabled", "z4-aviso-raro.timer": "enabled"},
        "fragments": frag, "unitpath": [ud],
    }
    escribe(os.path.join(t, "estado.json"), json.dumps(estado))
    escribe(os.path.join(t, "falso-systemctl"), FALSO, 0o755)
    # hooks
    hk = '#!/usr/bin/env python3\n"""z4-hook-a.py — hook Stop: hace A. Segunda frase."""\n' + "S = '%s'\n" % CLAVE
    escribe(os.path.join(t, "lib/z4-hook-a.py"), hk, 0o755)
    escribe(os.path.join(repo, "scripts/z4-hook-a.py"), hk, 0o755)
    escribe(os.path.join(rs, "z4-instala-hook-a.sh"), "#!/bin/bash\ninstall z4-hook-a.py /usr/local/lib/\n", 0o755)
    escribe(os.path.join(t, "lib/z4-cuota.py"), '"""z4-cuota: barra de estado."""\n', 0o755)
    escribe(os.path.join(etc, "managed-settings.json"), json.dumps({"allowManagedHooksOnly": True}))
    escribe(os.path.join(etc, "managed-settings.d/a.json"), json.dumps({"hooks": {"Stop": [{"hooks": [
        {"type": "command", "command": "/usr/bin/python3 %s --token=%s" % (os.path.join(t, "lib/z4-hook-a.py"),
                                                                           "tok-no-debe-salir")}]}]}}))
    escribe(os.path.join(etc, "managed-settings.d/b.json"), json.dumps({"hooks": {"PreToolUse": [
        {"matcher": "Bash", "hooks": [{"type": "command", "command": os.path.join(t, "lib/no-existe")}]}]}}))
    if roto:
        escribe(os.path.join(etc, "managed-settings.d/roto.json"), '{"hooks": {')
    escribe(os.path.join(casa, ".claude/settings.json"), json.dumps({
        "hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command", "command": os.path.join(t, "lib/z4-hook-a.py")}]}]},
        "statusLine": {"type": "command", "command": "python3 %s" % os.path.join(t, "lib/z4-cuota.py")}}))
    if notas:
        escribe(os.path.join(t, "notas.tsv"), "# comentario\nz4-a-vigia\tTelegram: General\tDoc A\n"
                "z4-b-vigia\tpor rellenar\tDoc B\nz4-fantasma\tx\ty\n")
    if git:
        escribe(os.path.join(repo, "agent-hz498/scripts/z4-c-vigia"), "sin seguimiento\n")
        for orden in (["init", "-q"], ["add", "-A", "--", ".", ":!agent-hz498/scripts/z4-c-vigia"]):
            subprocess.run(["git", "-C", repo] + orden, check=True, capture_output=True)
    return {"Z4_VIGIAS_CASA": casa, "Z4_VIGIAS_REPO": repo, "Z4_VIGIAS_ETC": etc,
            "Z4_VIGIAS_SYSTEMCTL": "%s %s --user" % (sys.executable, os.path.join(t, "falso-systemctl")),
            "Z4_VIGIAS_NOTAS": os.path.join(t, "notas.tsv"), "Z4_FALSO_ESTADO": os.path.join(t, "estado.json")}


def correr(env, *args):
    e = dict(os.environ, **env)
    r = subprocess.run([sys.executable, "-I", SCRIPT] + list(args), capture_output=True, text=True, env=e,
                       timeout=120)
    return r.returncode, r.stdout, r.stderr


def fila(tabla, nombre, evento=None):
    for f in tabla[1:]:
        if f[0] == nombre and (evento is None or f[1] == evento):
            return f
    return None


def caso_principal(t):
    env = montar(t)
    cod, sal, err = correr(env, "--json")
    ok(cod == 2, "con un JSON de política roto, la salida es 2 (es %s; stderr: %s)" % (cod, err[:200]))
    try:
        d = json.loads(sal)
    except ValueError:
        fallos.append("--json no es JSON válido")
        return
    ok(set(d) == {"generado", "vigias", "hooks", "resumen"}, "claves del JSON")
    for nom, tabla, n in (("vigias", d["vigias"], 14), ("hooks", d["hooks"], 11)):
        ok(all(len(f) == n for f in tabla), "%s: todas las filas con %d columnas" % (nom, n))
        ok(all(isinstance(c, str) for f in tabla for c in f), "%s: todas las celdas son texto" % nom)
    ok(all(isinstance(v, str) for v in d["resumen"].values()), "resumen: todo texto")
    v = d["vigias"]
    a, b, c = fila(v, "z4-a-vigia"), fila(v, "z4-b-vigia"), fila(v, "z4-c-vigia")
    ok(a and a[4] == "en marcha" and a[5] == "sí", "a: en marcha y vuelve tras reiniciar")
    ok(a and a[1] == "Vigila la cosa A y avisa.", "a: qué vigila de la cabecera (%r)" % (a and a[1]))
    ok(a and a[2] == "cada minuto", "a: cada minuto (%r)" % (a and a[2]))
    ok(a and a[3] == "Telegram: General" and a[12] == "Doc A", "a: notas")
    ok(a and a[9] == "agent-hz498/scripts/z4-a-vigia" and a[10] == "sí", "a: igual que el repo")
    ok(a and a[8] == "servidor-prueba", "a: servidor")
    ok(a and a[11] == "systemctl --user disable --now z4-a-vigia.timer", "a: cómo se para")
    ok(a and a[6] != "sin dato en systemd" and a[7] not in ("sin programar", "ninguna (parado)"), "a: pasadas")
    ok(b and b[4] == "parado" and b[5] == "sí", "b: parado pero habilitado")
    ok(b and b[10] == "NO", "b: distinto del repo")
    ok(b and b[2] == "lunes a las 08:47 (Europe/Madrid)", "b: lunes (%r)" % (b and b[2]))
    ok(b and b[3] == "por rellenar" and b[12] == "Doc B", "b: nota «por rellenar» tal cual")
    ok(b and b[1] == "Vigila B (p. ej. una web).", "b: frase con abreviatura (%r)" % (b and b[1]))
    ok(b and b[7] == "ninguna (parado)", "b: próxima pasada")
    ok(c and c[4] == "parado" and c[5] == "no", "c: deshabilitado")
    ok(c and c[10] == "no está en el repo" and c[9] == "-", "c: no está en el repo")
    ok(c and c[3] == "por rellenar" and c[12] == "por rellenar", "c: sin nota, por rellenar")
    ok(c and c[1] == "Vigila C cada lunes.", "c: docstring tras intérprete en ExecStart (%r)" % (c and c[1]))
    ok(c and c[2] == "cada 15 minutos tras la pasada anterior y la primera, 2 minutos tras arrancar",
       "c: monotónico (%r)" % (c and c[2]))
    raro = fila(v, "z4-aviso-raro")
    ok(raro is not None, "un z4-aviso-* periódico sale como vigía")
    ok(raro and raro[2] == "cada 10 minutos de 08:00 a 23:50", "rango de horas (%r)" % (raro and raro[2]))
    ok(raro and raro[6] == "sin dato en systemd", "última pasada sin dato")
    ok(fila(v, "z4-aviso-fecha-20270110") is None and fila(v, "z4-borra-algo-20270105") is None,
       "avisos de una fecha excluidos")
    ok(d["resumen"]["avisos_con_fecha_excluidos"] == "2", "avisos con fecha contados (2)")
    p = fila(v, "z4-p-vigia")
    ok(p and "protegida" in p[1], "ruta protegida: no se lee (%r)" % (p and p[1]))
    ok(d["resumen"]["notas_sin_vigia"] == "z4-fantasma", "nota sin vigía en el resumen")
    h = d["hooks"]
    ha = fila(h, "z4-hook-a.py", "Stop")
    ok(ha and ha[9] == "activo" and ha[7] == "sí" and ha[6] == "scripts/z4-hook-a.py", "hook activo e igual")
    ok(ha and ha[3] == "Hook Stop: hace A.", "hook: qué hace (%r)" % (ha and ha[3]))
    ok(ha and ha[8] == "agent-hz498/scripts/z4-instala-hook-a.sh", "hook: instalador (%r)" % (ha and ha[8]))
    hn = fila(h, "no-existe")
    ok(hn and hn[9] == "script no encontrado" and hn[2] == "Bash", "hook con script que no existe")
    hu = fila(h, "z4-hook-a.py", "UserPromptSubmit")
    ok(hu and hu[9] == "sin efecto" and hu[4].endswith(".claude/settings.json"), "hook solo del usuario: sin efecto")
    sl = fila(h, "z4-cuota.py", "statusLine")
    ok(sl and sl[9] == "sin efecto", "statusLine del usuario: sin efecto")
    hr = [f for f in h[1:] if f[4].endswith("roto.json")]
    ok(hr and hr[0][9] == "fichero no legible", "JSON roto: fila que lo dice")
    ok("roto.json" in d["resumen"]["no_leido"], "JSON roto: en no_leido")
    ok(CLAVE not in sal and "zzz-no-debe-salir" not in sal and "tok-no-debe-salir" not in sal,
       "la salida JSON no lleva la clave del cuerpo ni la orden entera")
    cod2, sal2, _ = correr(env)
    ok(cod2 == 2 and "RESUMEN" in sal2 and "z4-a-vigia" in sal2, "salida de texto")
    ok(CLAVE not in sal2 and "zzz-no-debe-salir" not in sal2 and "tok-no-debe-salir" not in sal2,
       "la salida de texto no lleva la clave")


def caso_limpio(t):
    env = montar(t, roto=False)
    cod, sal, err = correr(env, "--json")
    d = json.loads(sal)
    ok(cod == 2 and "protegida" in d["resumen"]["no_leido"], "solo lo protegido queda sin leer (%s)" % cod)
    os.remove(os.path.join(t, "casa/.config/systemd/user/z4-p-vigia.timer"))
    e = json.load(open(env["Z4_FALSO_ESTADO"]))
    e["unit_files"] = [u for u in e["unit_files"] if not u.startswith("z4-p-vigia")]
    json.dump(e, open(env["Z4_FALSO_ESTADO"], "w"))
    cod, sal, err = correr(env, "--json")
    ok(cod == 0, "sin nada roto, salida 0 (es %s: %s)" % (cod, json.loads(sal)["resumen"]["no_leido"]
                                                          if sal else err[:200]))


def caso_sin_notas(t):
    env = montar(t, roto=False, notas=False)
    cod, sal, _ = correr(env, "--json")
    d = json.loads(sal)
    a = fila(d["vigias"], "z4-a-vigia")
    ok(cod == 2 and "notas.tsv" in d["resumen"]["no_leido"], "sin fichero de notas: salida 2 y lo dice")
    ok(a and a[3] == "por rellenar" and a[12] == "por rellenar", "sin notas: por rellenar")


def caso_git(t):
    env = montar(t, roto=False, git=True)
    cod, sal, _ = correr(env, "--json")
    c = fila(json.loads(sal)["vigias"], "z4-c-vigia")
    ok(c and c[10] == "no está en el repo", "con git, un fichero sin seguimiento no cuenta como del repo (%r)"
       % (c and c[10]))


def main():
    for caso in (caso_principal, caso_limpio, caso_sin_notas, caso_git):
        t = tempfile.mkdtemp(prefix="z4-vigias-prueba-")
        try:
            antes = len(fallos)
            caso(t)
            print("%-16s %s" % (caso.__name__, "bien" if len(fallos) == antes else "FALLA"))
        except Exception as e:  # noqa: BLE001
            fallos.append("%s: excepción %s: %s" % (caso.__name__, type(e).__name__, e))
            print("%-16s FALLA (excepción)" % caso.__name__)
        finally:
            shutil.rmtree(t, ignore_errors=True)
    if fallos:
        print("\nFALLOS (%d):" % len(fallos))
        for f in fallos:
            print("  -", f)
        return 1
    print("\nTodas las pruebas bien.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
