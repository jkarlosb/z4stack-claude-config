#!/usr/bin/env python3
"""Parte ~/work/.claude/pendientes.md en un fichero por tarea y lo vuelve a unir (vuelta atrás).

Tarea «Partir pendientes.md» (~/work/.claude/tarea-partir-pendientes.md; OK de Carlos del 29-dic-2026,
vía libre): cada bloque «## …» pasa tal cual, título incluido, a `.claude/pendientes-<nombre>.md`;
`prioridades.md` es el único índice y sus punteros «pendientes → «título»» pasan a nombrar el fichero
(«pendientes-<nombre>.md → «título»», con lo que vaya detrás); `pendientes.md` queda de buzón (lo que
apunta Zentralita en «Desde Telegram»). Los apartados «Desde Telegram» no se mueven nunca.

  nombres   [--work W] [--nombres F]                 nombre propuesto, tamaño y título de cada bloque; marca
                                                      los repetidos y los que no dicen nada (para F)
  partir    [--work W] [--nombres F] [--solo T]... [--buzon]
                                                      mueve los bloques (todos, o los que empiezan por T) y
                                                      cambia sus punteros en prioridades.md y estado.md.
                                                      --buzon cambia además la entrada de pendientes.md por
                                                      la del buzón (la antigua se guarda para unir).
  unir      [--work W] (--a CARPETA | --en-sitio --guardar CARPETA)
                                                      rehace pendientes.md, prioridades.md y estado.md como
                                                      antes de partir, con lo escrito después. --a lo deja en
                                                      CARPETA y no toca nada; --en-sitio lo escribe en .claude
                                                      y mueve los pendientes-*.md y la lista a --guardar
                                                      (borrar los ficheros, solo con OK de Carlos).
  comprobar [--work W]                               lo de z4_prioridades.py, un solo «## » por fichero y que
                                                      la lista de orden cuadre. Sale con 1 si algo falla.

F: una línea por bloque con nombre a mano, «<nombre><TAB><principio del título>».
W: por defecto ~/work. Para probar, una copia de ~/work/.claude en otra carpeta.

Cuidado con los otros chats: mientras parte, bloquea pendientes.md con flock (el mismo cerrojo que usa
z4-pendientes apuntar), lo relee justo antes de escribir y para si alguien lo ha cambiado; prioridades.md
y estado.md, igual. Antes de escribir comprueba en memoria que unir lo deja idéntico; después, otra vez con
lo escrito, y si no cuadra lo devuelve todo como estaba. La lista que usa unir: .claude/orden-pendientes.md.
"""
import argparse, fcntl, hashlib, os, re, shutil, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import z4_prioridades  # noqa: E402

BUZON = z4_prioridades.BUZON
NOMBRE = z4_prioridades.NOMBRE
ORDEN = 'orden-pendientes.md'
PUNTEROS = ('prioridades.md', 'estado.md')
PUNTERO = re.compile(r'(?<![\w/.-])pendientes( → «)([^»\n]*)»')
INTRO_NUEVA = (
    '# Pendientes — agent-hz498: buzón\n\n'
    f'{BUZON}\n'
    'Desde el 29-dic-2026 cada tarea tiene su fichero, `.claude/pendientes-<nombre>.md`, y el índice es '
    '`.claude/prioridades.md` (orden de Carlos, problema, objetivo y fichero). Una tarea nueva = fichero nuevo y su '
    'punto en prioridades. Para encontrar un bloque por su título: `grep -l \'^## <título>\' .claude/pendientes-*.md`.\n'
    'Aquí solo queda «Desde Telegram» (lo apunta Zentralita con `z4-pendientes apuntar`): Claude lo pasa a su fichero.\n\n')


def fin(msg, rc=1):
    print(f'z4-pendientes-partir: {msg}', file=sys.stderr)
    sys.exit(rc)


def lee(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def sha(t):
    return hashlib.sha256(t.encode()).hexdigest()


def trocea(t):
    """(entrada, [bloques]); cada bloque empieza por «## » y unidos dan t."""
    b = re.split(r'(?m)^(?=## )', t)
    return b[0], b[1:]


def titulo(bloque):
    return bloque.split('\n', 1)[0][3:].rstrip()


def es_telegram(bloque):
    return titulo(bloque).startswith('Desde Telegram')


def slug(tit):
    x = re.split(r' \(|:| —|…', tit)[0]
    x = ''.join(c for c in unicodedata.normalize('NFD', x.lower()) if unicodedata.category(c) != 'Mn')
    n = ''
    for w in re.sub(r'[^a-z0-9]+', ' ', x).split():   # hasta 45 caracteres, sin cortar una palabra
        if n and len(n) + 1 + len(w) > 45:
            break
        n = f'{n}-{w}' if n else w[:45]
    return n


def nombres_a_mano(f):
    out = []
    if f:
        for n, linea in enumerate(lee(f).splitlines(), 1):
            if not linea.strip() or linea.startswith('#'):
                continue
            nombre, sep, ini = linea.partition('\t')
            if not sep or not ini.strip():
                fin(f'{f}:{n}: va «<nombre><TAB><principio del título>»')
            out.append((nombre.strip(), ini.strip()))
    return out


def nombre_de(tit, mano):
    m = [n for n, ini in mano if tit.startswith(ini)]
    if len(m) > 1:
        fin(f'dos nombres a mano valen para «{tit[:80]}»: {", ".join(m)}')
    n = m[0] if m else slug(tit)
    n = n if n.startswith('pendientes-') else f'pendientes-{n}'
    return n if n.endswith('.md') else f'{n}.md'


# --- lista de orden ------------------------------------------------------------------------------
# Una línea por bloque, en el orden de pendientes.md antes de partir: «F pendientes-x.md» (movido) o
# «B <título>» (sigue en el buzón). La entrada antigua, si --buzon la cambió, entre las marcas.

def lee_orden(cl):
    p = cl / ORDEN
    if not p.is_file():
        return [], None
    t = lee(p)
    intro = None
    m = re.search(r'(?s)\n<!-- entrada antigua -->\n(.*)\n<!-- fin de la entrada antigua -->\n', t)
    if m:
        intro = m.group(1)
        t = t[:m.start()] + '\n'
    lista = []
    for linea in t.splitlines():
        if linea.startswith('F ') or linea.startswith('B '):
            lista.append((linea[0], linea[2:]))
    return lista, intro


def texto_orden(lista, intro):
    t = ('# Orden de pendientes.md antes de partirlo\n\n'
         'Lo escribe y lo lee `z4-pendientes-partir.py` (unir, la vuelta atrás). No se edita a mano.\n'
         '«F» = bloque que está en su fichero; «B» = bloque que sigue en el buzón (pendientes.md).\n\n')
    t += ''.join(f'{k} {v}\n' for k, v in lista)
    if intro is not None:
        t += f'\n<!-- entrada antigua -->\n{intro}\n<!-- fin de la entrada antigua -->\n'
    return t


# --- unir en memoria -----------------------------------------------------------------------------

def une(estado):
    """Lo que dejaría unir: {nombre de fichero: texto} con pendientes.md y los de PUNTEROS."""
    intro, bl = trocea(estado['pendientes.md'])
    lista, vieja = estado['orden']
    if vieja is not None:
        intro = vieja
    ficheros = dict(estado['ficheros'])
    usados, partes = set(), []
    for k, v in lista:
        if k == 'F':
            if v in ficheros:
                partes.append(ficheros.pop(v))
        else:
            for i, b in enumerate(bl):
                if i not in usados and titulo(b) == v:
                    usados.add(i)
                    partes.append(b)
                    break
    partes += [b for i, b in enumerate(bl) if i not in usados]
    partes += [ficheros[n] for n in sorted(ficheros)]
    out = {'pendientes.md': intro + ''.join(partes)}
    for p in PUNTEROS:
        if estado.get(p) is not None:
            out[p] = re.sub(r'(?<![\w/.-])' + NOMBRE.pattern + r'(?= → «)', 'pendientes', estado[p])
    return out


def orden_actual(estado):
    """La secuencia que usa une(): [('F', fichero) o ('B', índice del bloque en el buzón)]."""
    intro, bl = trocea(estado['pendientes.md'])
    lista, _ = estado['orden']
    ficheros = set(estado['ficheros'])
    usados, sec = set(), []
    for k, v in lista:
        if k == 'F':
            if v in ficheros:
                ficheros.discard(v)
                sec.append(('F', v))
        else:
            for i, b in enumerate(bl):
                if i not in usados and titulo(b) == v:
                    usados.add(i)
                    sec.append(('B', i))
                    break
    sec += [('B', i) for i in range(len(bl)) if i not in usados]
    sec += [('F', n) for n in sorted(ficheros)]
    return sec


def lee_estado(cl):
    est = {'pendientes.md': lee(cl / 'pendientes.md'), 'orden': lee_orden(cl),
           'ficheros': {p.name: lee(p) for p in sorted(cl.glob('pendientes-*.md')) if p.is_file() and not p.is_symlink()}}
    for p in PUNTEROS:
        est[p] = lee(cl / p) if (cl / p).is_file() else None
    return est


# --- partir --------------------------------------------------------------------------------------

def punteros(texto, movidos, avisos, donde):
    """Cambia «pendientes → «título»» por el fichero del bloque movido al que apunta (si es uno solo)."""
    def cambia(m):
        p = m.group(2).rstrip().rstrip('…').rstrip()
        if not p:
            return m.group(0)
        cand = [n for t, n in movidos if t.startswith(p)]
        if not cand:
            cand = [n for t, n in movidos if z4_prioridades.clave(t) == z4_prioridades.clave(p)]
        if len(set(cand)) == 1:
            return f'{cand[0]}{m.group(1)}{m.group(2)}»'
        if len(set(cand)) > 1:
            avisos.append(f'{donde}: puntero ambiguo, no lo cambio: «{m.group(2)[:70]}» ({", ".join(sorted(set(cand)))})')
        return m.group(0)
    return PUNTERO.sub(cambia, texto) if texto is not None else None


def planea(est, mano, solo, buzon):
    """Estado nuevo (sin escribir) y avisos. Para con fin() si algo no cuadra."""
    intro, bl = trocea(est['pendientes.md'])
    sec = orden_actual(est)
    elegidos = []
    for i, b in enumerate(bl):
        if es_telegram(b):
            continue
        if solo and not any(titulo(b).startswith(s) for s in solo):
            continue
        elegidos.append(i)
    for s in solo:
        n = sum(1 for i, b in enumerate(bl) if titulo(b).startswith(s))
        if n != 1:
            fin(f'--solo «{s}» vale para {n} bloques; tiene que valer para uno')
        if any(titulo(b).startswith(s) and es_telegram(b) for b in bl):
            fin('los apartados «Desde Telegram» no se mueven')
    nombres = {i: nombre_de(titulo(bl[i]), mano) for i in elegidos}
    malos = [n for n in nombres.values() if not NOMBRE.fullmatch(n)]
    if malos:
        fin(f'nombres que no valen (minúsculas, cifras y guiones): {", ".join(malos)}')
    rep = sorted({n for n in nombres.values() if list(nombres.values()).count(n) > 1})
    if rep:
        fin(f'nombres repetidos, ponlos a mano con --nombres: {", ".join(rep)}')
    ya = sorted(n for n in nombres.values() if n in est['ficheros'])
    if ya:
        fin(f'ya existen: {", ".join(ya)}')
    nuevo_bl = [b for i, b in enumerate(bl) if i not in nombres]
    lista = []
    for k, v in sec:
        if k == 'F':
            lista.append(('F', v))
        elif v in nombres:
            lista.append(('F', nombres[v]))
        else:
            lista.append(('B', titulo(bl[v])))
    _, vieja = est['orden']
    if buzon and vieja is None:
        vieja = intro
    movidos = [(titulo(bl[i]), nombres[i]) for i in elegidos]
    avisos = []
    nuevo = {'pendientes.md': (INTRO_NUEVA if buzon else intro) + ''.join(nuevo_bl),
             'orden': (lista, vieja),
             'ficheros': {**est['ficheros'], **{nombres[i]: bl[i] for i in elegidos}}}
    for p in PUNTEROS:
        nuevo[p] = punteros(est[p], movidos, avisos, p)
    pr = nuevo['prioridades.md'] or ''
    for t, n in movidos:
        if n not in pr:
            avisos.append(f'sin punto en prioridades.md (añádelo a mano al final de su grupo o en «Salido de la lista»): '
                          f'{n} «{t[:70]}»')
    return nuevo, movidos, avisos


def escribe_en_sitio(f, texto):
    """Sobrescribe sin cambiar de inodo (el cerrojo de z4-pendientes y los permisos siguen valiendo)."""
    f.seek(0)
    f.write(texto)
    f.truncate()
    f.flush()
    os.fsync(f.fileno())


def partir(cl, mano, solo, buzon):
    with open(cl / 'pendientes.md', 'r+', encoding='utf-8', newline='') as fp:
        fcntl.flock(fp, fcntl.LOCK_EX)
        est = lee_estado(cl)
        antes = une(est)
        nuevo, movidos, avisos = planea(est, mano, solo, buzon)
        if une(nuevo) != antes:
            fin('al unir lo planeado no sale lo mismo que ahora: no escribo nada')
        if not movidos:
            fin('no hay bloques que mover')
        # Justo antes de escribir: nadie ha tocado nada desde que lo leí.
        if lee_estado(cl) != est:
            fin('alguien ha escrito mientras planeaba: no escribo nada; vuelve a lanzarlo', 3)
        creados, tocados = [], {}
        try:
            for t, n in movidos:
                with open(cl / n, 'x', encoding='utf-8', newline='') as f:
                    f.write(nuevo['ficheros'][n])
                creados.append(n)
            orden_antes = lee(cl / ORDEN) if (cl / ORDEN).is_file() else None
            (cl / f'{ORDEN}.tmp').write_text(texto_orden(*nuevo['orden']), encoding='utf-8')
            os.replace(cl / f'{ORDEN}.tmp', cl / ORDEN)
            tocados[ORDEN] = orden_antes
            for p in PUNTEROS:
                if est[p] is not None and nuevo[p] != est[p]:
                    with open(cl / p, 'r+', encoding='utf-8', newline='') as f:
                        escribe_en_sitio(f, nuevo[p])
                    tocados[p] = est[p]
            escribe_en_sitio(fp, nuevo['pendientes.md'])
            tocados['pendientes.md'] = est['pendientes.md']
            escrito = lee_estado(cl)
            if une(escrito) != antes or escrito['pendientes.md'] != nuevo['pendientes.md']:
                raise RuntimeError('lo escrito no se une igual que el original')
        except Exception as e:
            for n in creados:
                (cl / n).unlink(missing_ok=True)
            for p, t in tocados.items():
                if p == 'pendientes.md':
                    escribe_en_sitio(fp, t)
                elif t is None:
                    (cl / p).unlink(missing_ok=True)
                else:
                    with open(cl / p, 'r+', encoding='utf-8', newline='') as f:
                        escribe_en_sitio(f, t)
            fin(f'{e}: lo he devuelto todo como estaba')
    for t, n in movidos:
        print(f'movido: {n} ← «{t[:80]}»')
    for a in avisos:
        print(f'aviso: {a}')
    print(f'Hecho: {len(movidos)} bloques; unir da lo mismo que antes (sha256 {sha(antes["pendientes.md"])[:12]}).')


# --- unir de verdad, comprobar y nombres ---------------------------------------------------------

def unir(cl, a, en_sitio, guardar):
    est = lee_estado(cl)
    out = une(est)
    if a:
        a = Path(a)
        a.mkdir(parents=True, exist_ok=True)
        for n, t in out.items():
            with open(a / n, 'x', encoding='utf-8', newline='') as f:
                f.write(t)
        print(f'Unido en {a}: ' + ', '.join(f'{n} (sha256 {sha(t)[:12]})' for n, t in out.items()))
        return
    g = Path(guardar)
    g.mkdir(parents=True, exist_ok=False)
    with open(cl / 'pendientes.md', 'r+', encoding='utf-8', newline='') as fp:
        fcntl.flock(fp, fcntl.LOCK_EX)
        if lee_estado(cl) != est:
            fin('alguien ha escrito mientras unía: vuelve a lanzarlo', 3)
        for n in list(est['ficheros']) + [ORDEN]:
            if (cl / n).exists():
                shutil.copy2(cl / n, g / n)
        for p in PUNTEROS:
            if est[p] is not None:
                shutil.copy2(cl / p, g / p)
        shutil.copy2(cl / 'pendientes.md', g / 'pendientes.md')
        for p in PUNTEROS:
            if est[p] is not None and out[p] != est[p]:
                with open(cl / p, 'r+', encoding='utf-8', newline='') as f:
                    escribe_en_sitio(f, out[p])
        escribe_en_sitio(fp, out['pendientes.md'])
        for n in list(est['ficheros']) + [ORDEN]:
            (cl / n).unlink(missing_ok=True)
    print(f'Unido en {cl}; lo de antes de unir, copiado en {g}.')


def comprobar(work, cl):
    total, sin, avisos = z4_prioridades.faltan(work)
    malos = list(avisos) + [f'sin puntero: {f} «{t}»' for f, t in (sin or [])]
    est = lee_estado(cl)
    for n, t in est['ficheros'].items():
        k = len(re.findall(r'(?m)^## ', t))
        if k != 1 or not t.startswith('## '):
            malos.append(f'{n}: tiene que empezar por su «## título» y tener solo ese ({k})')
    lista, _ = est['orden']
    for k, v in lista:
        if k == 'F' and v not in est['ficheros']:
            malos.append(f'{ORDEN} nombra {v}, que no existe (¿se cerró la tarea? quítalo de la lista con OK)')
    une(est)
    for m in malos:
        print(f'MAL  {m}')
    print(f'{len(est["ficheros"])} ficheros por tarea, {total} bloques; {len(malos)} cosas por arreglar.')
    return 1 if malos else 0


def nombres(cl, mano):
    _, bl = trocea(lee(cl / 'pendientes.md'))
    vistos = {}
    filas = []
    for b in bl:
        if es_telegram(b):
            continue
        n = nombre_de(titulo(b), mano)
        vistos[n] = vistos.get(n, 0) + 1
        filas.append((n, len(b.encode()), titulo(b)))
    for n, tam, t in filas:
        marca = 'REPETIDO ' if vistos[n] > 1 else ('CORTO    ' if len(n) < len('pendientes-') + 12 else '         ')
        print(f'{marca}{n}\t{tam}\t{t[:100]}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('orden', choices=['nombres', 'partir', 'unir', 'comprobar'])
    ap.add_argument('--work', default=os.path.expanduser('~/work'))
    ap.add_argument('--nombres')
    ap.add_argument('--solo', action='append', default=[])
    ap.add_argument('--buzon', action='store_true')
    ap.add_argument('--a')
    ap.add_argument('--en-sitio', action='store_true')
    ap.add_argument('--guardar')
    o = ap.parse_args()
    cl = Path(o.work) / '.claude'
    if not (cl / 'pendientes.md').is_file() or (cl / 'pendientes.md').is_symlink():
        fin(f'no encuentro {cl}/pendientes.md')
    if o.orden == 'nombres':
        nombres(cl, nombres_a_mano(o.nombres))
    elif o.orden == 'partir':
        partir(cl, nombres_a_mano(o.nombres), o.solo, o.buzon)
    elif o.orden == 'unir':
        if bool(o.a) == bool(o.en_sitio) or (o.en_sitio and not o.guardar):
            fin('unir va con --a CARPETA, o con --en-sitio --guardar CARPETA', 2)
        unir(cl, o.a, o.en_sitio, o.guardar)
    else:
        return comprobar(o.work, cl)
    return 0


if __name__ == '__main__':
    sys.exit(main())
