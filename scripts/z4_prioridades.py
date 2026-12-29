#!/usr/bin/env python3
"""Avisa de los pendientes que no tienen puntero en el índice de prioridades.

Carlos, 20-dic-2026: «todas las pendientes deben estar ahí para poder hacerlas». Lo llama sync.sh
en cada ejecución; solo avisa (nunca para nada) y no hace nada si no existe el índice.

Qué cuenta como puntero: que el principio del título del bloque (hasta el primer «(», «:», « —»,
«…» o « →», como mucho 28 caracteres) aparezca en prioridades.md. En los pendientes de un
servidor basta con que el índice nombre su carpeta (p. ej. «foros-hz470/.claude/pendientes.md»).
Un bloque que se renombra en un sitio y no en el otro sale como aviso: se arregla el puntero.

Un fichero por tarea (29-dic-2026, tarea-partir-pendientes.md): cada `.claude/pendientes-<nombre>.md`
tiene que estar nombrado en prioridades.md (el único índice), y cada fichero que nombra el índice
tiene que existir. Cuando pendientes.md es ya solo el buzón (lleva la marca BUZON, que pone
z4-pendientes-partir.py), avisa de cualquier bloque suyo que no sea «Desde Telegram»: va a su fichero.

Uso: z4_prioridades.py [--work <carpeta>]   (por defecto ~/work)
"""
import glob
import os
import re
import sys

BUZON = '<!-- z4: buzón -->'
NOMBRE = re.compile(r'pendientes-[a-z0-9]+(?:-[a-z0-9]+)*\.md')
NOMBRADO = re.compile(r'(?:([\w.-]+)/\.claude/)?(' + NOMBRE.pattern + r')')


def clave(titulo):
    return re.split(r' \(|:| —|…| →', titulo)[0].strip()[:28]


def bloques(texto):
    return re.split(r'(?m)^## ', texto)[1:]


def faltan(work):
    """(total de bloques, sin puntero, avisos de los ficheros por tarea); (None, [], []) sin índice."""
    indice = os.path.join(work, '.claude', 'prioridades.md')
    if not os.path.isfile(indice):
        return None, [], []
    pr = open(indice, encoding='utf-8').read()
    general = os.path.join(work, '.claude', 'pendientes.md')
    ficheros = [general] + sorted(glob.glob(os.path.join(work, '*', '.claude', 'pendientes.md')))
    total, sin, avisos = 0, [], []
    for f in ficheros:
        if not os.path.isfile(f):
            continue
        texto = open(f, encoding='utf-8').read()
        buzon = f == general and BUZON in texto
        carpeta = os.path.relpath(f, work).split(os.sep)[0]
        for bloque in bloques(texto):
            titulo = bloque.split('\n', 1)[0]
            if buzon:
                if not titulo.startswith('Desde Telegram'):
                    avisos.append(f'bloque en el buzón (pendientes.md), pásalo a su fichero: «{titulo[:100]}»')
                continue
            total += 1
            if clave(titulo) in pr:
                continue
            if carpeta != '.claude' and f'{carpeta}/.claude/pendientes.md' in pr:
                continue
            sin.append((os.path.relpath(f, work), titulo[:100]))
    nombrados = {(c or '', n) for c, n in NOMBRADO.findall(pr)}
    for f in sorted(glob.glob(os.path.join(work, '.claude', 'pendientes-*.md'))):
        n = os.path.basename(f)
        if not NOMBRE.fullmatch(n):
            avisos.append(f'nombre raro (solo minúsculas, cifras y guiones): .claude/{n}')
            continue
        total += max(1, len(bloques(open(f, encoding='utf-8').read())))
        if ('', n) not in nombrados:
            sin.append((f'.claude/{n}', 'fichero sin nombrar en el índice'))
    for c, n in sorted(nombrados):
        if not os.path.isfile(os.path.join(work, c, '.claude', n)):
            avisos.append(f'el índice nombra {c + "/" if c else ""}.claude/{n}, que no existe')
    return total, sin, avisos


def main():
    work = os.path.expanduser('~/work')
    if len(sys.argv) == 3 and sys.argv[1] == '--work':
        work = sys.argv[2]
    total, sin, avisos = faltan(work)
    if total is None:
        return 0
    if sin:
        print(f'== ⚠ Pendientes sin puntero en .claude/prioridades.md ({len(sin)} de {total} bloques):',
              file=sys.stderr)
        for f, t in sin:
            print(f'   {f} → «{t}»', file=sys.stderr)
        print('   Añádelos al índice (al final de su grupo). El puesto se pregunta a Carlos solo si la tarea '
              'se deja para otro momento; el de la que lleva este chat con él, nunca.', file=sys.stderr)
    if avisos:
        print(f'== ⚠ Pendientes por tarea ({len(avisos)}):', file=sys.stderr)
        for a in avisos:
            print(f'   {a}', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
