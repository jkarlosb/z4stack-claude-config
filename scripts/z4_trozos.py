#!/usr/bin/env python3
"""Sube a claude-config solo los trozos de cambio elegidos (lo llama sync.sh --trozos).

  z4_trozos.py                                  lista los trozos sin subir, con su hash
  z4_trozos.py --si MENSAJE [--trozos a,b] [--commits c,d]   sube solo esos
  --trozos a:1+3                                sube solo las líneas 1 y 3 del trozo, contadas entre sus
                                                líneas «+» (para no subir la línea de otra sesión pegada a
                                                las tuyas; Carlos, 18-dic-2026). Si el trozo también quita
                                                líneas, cada «+» se empareja por parecido con la «-» a la
                                                que sustituye: la elegida la cambia; la no elegida deja la
                                                vieja. Una «+» elegida sin pareja en un trozo con «-» sin
                                                pareja se rechaza (no se sabe si sustituye a una).
  --solo-pendientes                             (sync.sh --pendientes) se niega si algún trozo no es de un
                                                <servidor>/<proyecto>/claude/pendientes.md o pendientes-<nombre>.md
                                                (uno por tarea desde el 29-dic-2026), si borra uno de esos ficheros
                                                (borrar va con OK de Carlos) o si hay --commits:
                                                esos se suben sin OK de Carlos (Carlos, 18-dic-2026)
                                                y se para si una línea añadida lleva una hora de hoy posterior a
                                                ahora (un hecho nunca la lleva; 19-dic-2026: «04:1x» a las 03:53).
  --hora-futura-ok                              con --solo-pendientes, sube aunque haya hora futura (un plazo de hoy)

Un trozo es un grupo de líneas cambiadas de un fichero respaldado. Su hash sale del contenido, no de
la posición: si otra sesión escribe en otro sitio no cambia; si alguien toca esas líneas, sí, y no se
sube nada. El commit se monta en un índice temporal encima de lo que hay en GitHub: no toca los
ficheros del servidor ni los del repo. (Carlos, 15 y 17-dic-2026: cada sesión, lo suyo.)
"""
import argparse, difflib, fcntl, hashlib, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

R = Path(__file__).resolve().parent.parent
CASA = Path(os.environ["HOME"])
BASE = R / ".git" / "z4-base"


def fin(texto):
    print(f"ALTO: {texto}\nNo se ha subido nada.", file=sys.stderr)
    sys.exit(1)


def git(*a, entrada=None, env=None, ok=(0,)):
    p = subprocess.run(["git", "-C", str(R), *a], input=entrada, capture_output=True,
                       env={**os.environ, **(env or {})})
    if p.returncode not in ok:
        fin(f"git {a[0]}: {p.stderr.decode(errors='replace').strip()}")
    return p.stdout


def texto(*a, **k):
    return git(*a, **k).decode().strip()


def blob(rev, ruta):
    p = subprocess.run(["git", "-C", str(R), "show", f"{rev}:{ruta}"], capture_output=True)
    return p.stdout if p.returncode == 0 else None


def en_remoto(rev, carpeta):
    return [x for x in git("ls-tree", "-r", "-z", "--name-only", rev, "--", carpeta).decode().split("\0") if x]


def respaldados(rev):
    """{ruta en el repo: fichero del servidor}, lo mismo que respalda sync.sh."""
    pares, avisos = {}, []

    def carpeta(repo, local, vale):
        aqui = {p.relative_to(local).as_posix() for p in local.rglob("*")
                if p.is_file() and vale(p.relative_to(local).as_posix())} if local.is_dir() else set()
        alli = {x[len(repo) + 1:] for x in en_remoto(rev, repo)}
        if alli and not aqui:
            avisos.append(f"{local} está vacía aquí y no en GitHub: no se toca (usa sync.sh, que la restaura)")
            return
        for n in aqui | alli:
            pares[f"{repo}/{n}"] = local / n

    def suelto(repo, local):
        if local.is_file():
            pares[repo] = local
        elif blob(rev, repo) is not None:
            avisos.append(f"falta {local}: no se toca (usa sync.sh, que lo restaura)")

    for f in ("CLAUDE.md", "settings.json"):
        suelto(f"global/{f}", CASA / ".claude" / f)
    carpeta("global/skills", CASA / ".claude/skills", lambda n: n.startswith("z4-"))
    carpeta("global/output-styles", CASA / ".claude/output-styles", lambda n: n.startswith("z4-"))
    s = (R / ".servidor").read_text().strip()
    # La misma lista que sync.sh (scripts/z4_proyectos.py; Carlos, 20-dic-2026).
    salida = subprocess.run([sys.executable, "-I", str(R / "scripts/z4_proyectos.py"), str(R)],
                            check=True, capture_output=True, text=True).stdout
    for linea in salida.splitlines():
        nombre, ruta = linea.split(None, 1)
        ruta = ruta.strip()
        suelto(f"{s}/{nombre}/CLAUDE.md", Path(ruta) / "CLAUDE.md")
        memoria = CASA / ".claude/projects" / re.sub(r"[^a-zA-Z0-9]", "-", ruta) / "memory"
        carpeta(f"{s}/{nombre}/memory", memoria, lambda n: True)
        carpeta(f"{s}/{nombre}/claude", Path(ruta) / ".claude", lambda n: "/" not in n and n.endswith(".md"))
    return pares, avisos


def trozos(rev):
    """Lista de (hash, ruta, opcodes) y los datos para reconstruir cada fichero."""
    pares, avisos = respaldados(rev)
    lista, datos = [], {}
    for repo, local in sorted(pares.items()):
        viejo, nuevo = blob(rev, repo), local.read_bytes() if local.is_file() else None
        if viejo == nuevo:
            continue
        if repo.startswith("global/"):
            base = BASE / repo[len("global/"):]
            if viejo is not None and (not base.is_file() or base.read_bytes() != viejo):
                avisos.append(f"{repo} ha cambiado en otro servidor: hay que fusionar antes con sync.sh")
                continue
        a, b = ((x or b"").splitlines(keepends=True) for x in (viejo, nuevo))
        ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
        if viejo is None or nuevo is None:      # fichero nuevo o borrado: un solo trozo
            ops = [("replace", 0, len(a), 0, len(b))]
        marcas, vistos = [], {}
        for op, i1, i2, j1, j2 in ops:
            if op == "equal":
                marcas.append(None)
                continue
            clave = repr((repo, viejo is None, nuevo is None, a[i1:i2], b[j1:j2]))
            vistos[clave] = vistos.get(clave, 0) + 1
            h = hashlib.sha256(f"{clave}{vistos[clave]}".encode()).hexdigest()[:8]
            marcas.append(h)
            lista.append((h, repo, a[i1:i2], b[j1:j2]))
        datos[repo] = (a, b, ops, marcas, nuevo is None, local)
    return lista, datos, avisos


UMBRAL = 0.5    # parecido mínimo (por palabras) para tomar una «+» como sustituta de una «-»


def empareja(quita, pone):
    """Empareja en orden cada línea quitada con la añadida que la sustituye, por parecido de palabras
    (la mejor suma de parecidos sin cruzarse). Devuelve los pasos ("par", i, j), ("quita", i), ("pone", j)."""
    n, m = len(quita), len(pone)
    pq, pp = ([re.findall(rb"\S+", x) for x in ls] for ls in (quita, pone))
    sim = [[0.0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            sm = difflib.SequenceMatcher(None, pq[i], pp[j], autojunk=False)
            if sm.real_quick_ratio() >= UMBRAL and sm.quick_ratio() >= UMBRAL and sm.ratio() >= UMBRAL:
                sim[i][j] = sm.ratio()
    d = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            d[i][j] = max(d[i + 1][j], d[i][j + 1], sim[i][j] + d[i + 1][j + 1] if sim[i][j] else 0.0)
    pasos, i, j = [], 0, 0
    while i < n or j < m:
        if i < n and j < m and sim[i][j] and d[i][j] == sim[i][j] + d[i + 1][j + 1]:
            pasos.append(("par", i, j)); i += 1; j += 1
        elif i < n and (j == m or d[i][j] == d[i + 1][j]):
            pasos.append(("quita", i)); i += 1
        else:
            pasos.append(("pone", j)); j += 1
    return pasos


def sin_subir(rev):
    # Solo los que no tienen equivalente en GitHub (git cherry, por patch-id): sync.sh sube cada
    # commit como uno nuevo (commit-tree) y el original se queda en la rama local, que no se
    # rebasa. Antes salían aquí como «sin subir» para siempre (20-dic-2026: 29 commits ya subidos
    # parecían solo en agent-hz498, y volver a subir dos dejó commits vacíos en GitHub).
    nuevos = {x[2:].strip() for x in texto("cherry", rev, "HEAD").splitlines() if x.startswith("+")}
    return [x.split(" ", 1) for x in texto("log", "--reverse", "--no-merges", "--format=%H %s", f"{rev}..HEAD").splitlines()
            if x.split(" ", 1)[0] in nuevos]


def fechas(lineas):
    p = subprocess.run([sys.executable, "-I", str(R / "scripts/z4_fechas.py"), "--horas"], capture_output=True,
                       input=b"".join(b"+" + x.rstrip(b"\n") + b"\n" for x in lineas))
    if p.returncode == 0 and p.stdout.strip():
        print("== ⚠ Fecha u hora futura en líneas añadidas (¿plazo o error? Un hecho nunca lleva fecha ni hora futura):")
        print(p.stdout.decode(errors="replace").rstrip())


def lista(rev):
    ts, _, avisos = trozos(rev)
    for x in avisos:
        print(f"== Aviso: {x}")
    for h, repo, quita, pone in ts:
        print(f"\n== Trozo {h} · {repo} (+{len(pone)} -{len(quita)})")
        for signo, ls in (("-", quita), ("+", pone)):
            for x in ls:
                print(signo + x.decode(errors="replace").rstrip("\n"))
        if quita and pone and len(quita) + len(pone) > 2 and len(quita) * len(pone) <= 400:
            pasos = empareja(quita, pone)
            pares = [f"+{p[2] + 1}↔-{p[1] + 1}" for p in pasos if p[0] == "par"]
            solas = [f"+{p[1] + 1}" for p in pasos if p[0] == "pone"]
            print(f"   (para :N: sustituyen a una «-» {' '.join(pares) or 'ninguna'}; nuevas {' '.join(solas) or 'ninguna'})")
    if ts:
        print()
        fechas([x for t in ts for x in t[3]])
    cs = sin_subir(rev)
    for c, m in cs:
        print(f"== Commit sin subir {c[:7]} · {m}")
    rama = texto("rev-parse", "--abbrev-ref", "HEAD@{upstream}")
    a, _ = separada(rama)
    if a > len(cs):       # commits ya subidos que siguen aquí: la rama no avanza
        print(aviso_separada(rama, "Se arregla sola en la próxima subida; si este aviso sigue después, no."))
    print(f"\n{len(ts)} trozos y {len(cs)} commits sin subir. Enséñale a Carlos solo los tuyos; con su OK:\n"
          '  sync.sh --si "tipo: mensaje" --trozos <hash,hash> [--commits <hash,hash>]')


PENDIENTES = re.compile(r"[^/]+/[^/]+/claude/pendientes(-[a-z0-9]+(-[a-z0-9]+)*)?\.md")


def rehaz(c, punta):
    """El commit c puesto encima de punta, sin tocar los ficheros. ValueError si choca."""
    if texto("rev-parse", f"{c}^") == punta:
        return c
    arbol = git("merge-tree", "--write-tree", f"--merge-base={c}^", punta, c, ok=(0, 1))
    if subprocess.run(["git", "-C", str(R), "cat-file", "-e", arbol.decode().splitlines()[0]]).returncode or \
       b"CONFLICT" in arbol:
        raise ValueError(c)
    n, e, d = texto("log", "-1", "--format=%an%n%ae%n%aI", c).splitlines()
    return texto("commit-tree", arbol.decode().splitlines()[0], "-p", punta, "-F", "-",
                 entrada=git("log", "-1", "--format=%B", c),
                 env={"GIT_AUTHOR_NAME": n, "GIT_AUTHOR_EMAIL": e, "GIT_AUTHOR_DATE": d})


def monta(rev, mensaje, elegidos, commits, solo_pendientes=False, hora_ok=False):
    """Devuelve (commit nuevo, {ruta global: contenido subido})."""
    punta = rev
    pend = [c for c, _ in sin_subir(rev)]
    sel = []
    for c in commits:
        m = [x for x in pend if x.startswith(c)]
        if len(m) != 1:
            fin(f"el commit {c} no está entre los que faltan por subir")
        sel.append(m[0])
    for c in sorted(sel, key=pend.index):
        try:
            punta = rehaz(c, punta)
        except ValueError:
            fin(f"el commit {c[:7]} choca con lo que hay en GitHub o depende de otro sin subir")
    subidos = {}
    if elegidos:
        lineas = {}                     # hash → None (el trozo entero) o las líneas elegidas
        for e in elegidos:
            h, _, ls = e.partition(":")
            if ls and not re.fullmatch(r"[1-9][0-9]*(\+[1-9][0-9]*)*", ls):
                fin(f"líneas raras en {e}: se escriben así, {h}:1+3")
            lineas[h] = sorted({int(x) for x in ls.split("+")}) if ls else None
        elegidos = set(lineas)
        ts, datos, _ = trozos(rev)
        faltan = set(elegidos) - {t[0] for t in ts}
        if faltan:
            fin(f"estos trozos han cambiado desde que los viste o ya están subidos: {', '.join(sorted(faltan))}.\n"
                "Vuelve a ejecutar sync.sh --trozos, enséñale a Carlos los tuyos y pide su OK.")
        if solo_pendientes:
            otros = sorted(repo for repo, d in datos.items()
                           if set(d[3]) & elegidos and not PENDIENTES.fullmatch(repo))
            if otros:
                fin(f"--pendientes solo sube trozos de un .claude/pendientes.md de proyecto; estos no lo son: "
                    f"{', '.join(otros)}.\nEsos se enseñan a Carlos y, con su OK, van con --si.")
            borrados = sorted(repo for repo, d in datos.items() if set(d[3]) & elegidos and d[4])
            if borrados:
                fin(f"--pendientes no sube el borrado de un fichero: {', '.join(borrados)}.\n"
                    "Borrar necesita el OK de Carlos; con él, va con --si.")
            nuevas = []
            for h, _, _, pone in ts:
                if h in elegidos:
                    nuevas += pone if lineas[h] is None else [pone[i - 1] for i in lineas[h] if i <= len(pone)]
            p = subprocess.run([sys.executable, "-I", str(R / "scripts/z4_fechas.py"), "--solo-horas"],
                               capture_output=True, input=b"".join(x.rstrip(b"\n") + b"\n" for x in nuevas))
            if p.stdout.strip() and not hora_ok:
                fin("hora de hoy posterior a ahora en lo que vas a subir (un hecho nunca la lleva; la hora, de `date`):\n"
                    f"{p.stdout.decode(errors='replace').rstrip()}\n"
                    "Corrígela y repite. Si es un plazo de hoy, añade --hora-futura-ok.")
        with tempfile.TemporaryDirectory() as tmp:
            indice = {"GIT_INDEX_FILE": f"{tmp}/indice"}
            git("read-tree", punta, env=indice)
            for repo, (a, b, ops, marcas, borrado, local) in datos.items():
                if not set(marcas) & set(elegidos):
                    continue
                if blob(punta, repo) != blob(rev, repo):
                    fin(f"un commit elegido también cambia {repo}")
                if borrado:
                    git("update-index", "--force-remove", "--", repo, env=indice)
                    subidos[repo] = None
                    continue
                partes = []
                for (op, i1, i2, j1, j2), h in zip(ops, marcas):
                    if h not in elegidos:
                        partes += a[i1:i2]
                    elif lineas[h] is None:
                        partes += b[j1:j2]
                    else:
                        if lineas[h][-1] > j2 - j1:
                            fin(f"el trozo {h} solo tiene {j2 - j1} líneas")
                        quita, pone, elegidas = a[i1:i2], b[j1:j2], set(lineas[h])
                        pasos = empareja(quita, pone)
                        sueltas = any(p[0] == "quita" for p in pasos)
                        for p in pasos:
                            if p[0] == "par":
                                partes.append(pone[p[2]] if p[2] + 1 in elegidas else quita[p[1]])
                            elif p[0] == "quita":
                                partes.append(quita[p[1]])      # una «-» sin pareja solo sale con el trozo entero
                            elif p[1] + 1 in elegidas:
                                if sueltas:
                                    fin(f"la línea {p[1] + 1} del trozo {h} no se parece a ninguna de las que quita, y el "
                                        "trozo quita otras sin pareja: no se sabe si sustituye a una. Sube el trozo "
                                        "entero (con OK de Carlos) o espera a que la otra sesión suba lo suyo.")
                                partes.append(pone[p[1]])
                cont = b"".join(partes)
                oid = texto("hash-object", "-w", "--stdin", entrada=cont)
                modo = "100755" if os.access(local, os.X_OK) else "100644"
                git("update-index", "--add", "--cacheinfo", f"{modo},{oid},{repo}", env=indice)
                subidos[repo] = cont
            arbol = texto("write-tree", env=indice)
        punta = texto("commit-tree", arbol, "-p", punta, "-F", "-", entrada=mensaje.encode())
    return punta, subidos


def separada(rama):
    """(commits de aquí que no están en la rama de GitHub, los que faltan por traer)."""
    return tuple(int(x) for x in texto("rev-list", "--left-right", "--count", f"HEAD...{rama}").split())


def aviso_separada(rama, motivo):
    a, b = separada(rama)
    return (f"== ⚠ RAMA SEPARADA DE GITHUB: {R} tiene {a} commits propios y le faltan {b}. {motivo}\n"
            "   No lo dejes pasar: díselo a Carlos en esta respuesta y arréglalo (hace falta para restaurar).")


def al_dia(rama):
    """Deja la rama local encima de GitHub, con los commits aún sin subir detrás. Devuelve None o por qué no ha podido.

    Los commits se suben rehechos (commit-tree) y el original se quedaba en la rama local, así que un
    «merge --ff-only» no podía avanzar y fallaba callado: del 18 al 29-dic-2026 la rama llegó a 119 commits
    propios y más de 770 por traer sin que nadie lo dijera (Carlos: «es importante que esté todo siempre
    sincronizado»). «reset --keep» no pisa cambios sin commit de otra sesión: si los hay en un fichero que
    cambia, se niega. Los commits sin subir se rehacen sin tocar los ficheros (merge-tree)."""
    with open(R / ".git" / "z4-al-dia.lock", "w") as cerrojo:
        fcntl.flock(cerrojo, fcntl.LOCK_EX)
        antes, punta = texto("rev-parse", "HEAD"), texto("rev-parse", rama)
        if antes == punta:
            return None
        if texto("rev-list", "--merges", f"{rama}..HEAD"):
            return "Hay un merge local: hay que mirarlo a mano."
        for c, m in sin_subir(rama):
            try:
                punta = rehaz(c, punta)
            except ValueError:
                return f"El commit sin subir {c[:7]} ({m}) choca con GitHub."
        if antes == punta:
            return None
        if texto("rev-parse", "HEAD") != antes:
            return "Otra sesión ha hecho un commit a la vez; se arregla en la próxima subida."
        p = subprocess.run(["git", "-C", str(R), "reset", "-q", "--keep", punta], capture_output=True, text=True)
        if p.returncode:
            return f"git no ha querido avanzar: {p.stderr.strip()}"
        previo = texto("rev-parse", "HEAD@{1}")
        if previo != antes:             # un commit ha entrado justo en medio: se vuelve a él
            git("reset", "-q", "--keep", previo)
            return "Otra sesión ha hecho un commit a la vez; se arregla en la próxima subida."
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--si", metavar="MENSAJE")
    p.add_argument("--trozos", default="")
    p.add_argument("--commits", default="")
    p.add_argument("--solo-pendientes", action="store_true")
    p.add_argument("--hora-futura-ok", action="store_true")
    o = p.parse_args()
    el, co = ([x for x in v.split(",") if x] for v in (o.trozos, o.commits))
    if o.solo_pendientes and (co or not el or o.si is None):
        fin("--pendientes sube solo trozos de pendientes: sin --commits y con --trozos a,b")
    rama = texto("rev-parse", "--abbrev-ref", "HEAD@{upstream}")
    remoto, nombre = rama.split("/", 1)
    git("fetch", "-q", remoto)
    if o.si is None:
        lista(texto("rev-parse", rama))
        return
    if not (el or co):
        fin("di qué subir con --trozos o --commits")
    for intento in range(3):    # si otra sesión sube a la vez, se rehace encima de lo suyo
        rev = texto("rev-parse", rama)
        nuevo, subidos = monta(rev, o.si, el, co, o.solo_pendientes, o.hora_futura_ok)
        if subprocess.run(["git", "-C", str(R), "push", "-q", remoto, f"{nuevo}:refs/heads/{nombre}"]).returncode == 0:
            break
        git("fetch", "-q", remoto)
        if texto("rev-parse", rama) == rev:
            fin("GitHub ha rechazado la subida (mira el error de arriba)")
    else:
        fin("tres intentos y siempre se ha adelantado otra sesión; repite la orden")
    git("fetch", "-q", remoto)
    if subprocess.run(["git", "-C", str(R), "merge-base", "--is-ancestor", nuevo, rama]).returncode:
        print("ERROR: el push no ha quedado confirmado en GitHub", file=sys.stderr)
        sys.exit(1)
    for repo, cont in subidos.items():     # base de la fusión de global/, igual que hace sync.sh
        if repo.startswith("global/"):
            f = BASE / repo[len("global/"):]
            if cont is None:
                f.unlink(missing_ok=True)
            else:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(cont)
    problema = al_dia(rama)
    if problema:
        print(aviso_separada(rama, problema))
    quedan = len(trozos(texto("rev-parse", rama))[0])
    print(f"Quedan {quedan} trozos de otras sesiones sin subir (siguen en el servidor)." if quedan else "No queda nada sin subir.")
    print(f"Hecho y subido: {texto('log', '-1', '--format=%h %s', nuevo)}")


if __name__ == "__main__":
    main()
