#!/usr/bin/env python3
"""Avisa de los bloques de pendientes que no tienen puntero en el índice de prioridades.

Carlos, 20-dic-2026: «todas las pendientes deben estar ahí para poder hacerlas». Lo llama sync.sh
en cada ejecución; solo avisa (nunca para nada) y no hace nada si no existe el índice.

Qué cuenta como puntero: que el principio del título del bloque (hasta el primer «(», «:», « —»,
«…» o « →», como mucho 28 caracteres) aparezca en prioridades.md. En los pendientes de un
servidor basta con que el índice nombre su carpeta (p. ej. «foros-hz470/.claude/pendientes.md»).
Un bloque que se renombra en un sitio y no en el otro sale como aviso: se arregla el puntero.

Uso: z4_prioridades.py [--work <carpeta>]   (por defecto ~/work)
"""
import glob
import os
import re
import sys


def clave(titulo):
    return re.split(r' \(|:| —|…| →', titulo)[0].strip()[:28]


def faltan(work):
    indice = os.path.join(work, '.claude', 'prioridades.md')
    if not os.path.isfile(indice):
        return None, []
    pr = open(indice, encoding='utf-8').read()
    ficheros = [os.path.join(work, '.claude', 'pendientes.md')]
    ficheros += sorted(glob.glob(os.path.join(work, '*', '.claude', 'pendientes.md')))
    total, sin = 0, []
    for f in ficheros:
        if not os.path.isfile(f):
            continue
        carpeta = os.path.relpath(f, work).split(os.sep)[0]
        for bloque in re.split(r'(?m)^## ', open(f, encoding='utf-8').read())[1:]:
            total += 1
            titulo = bloque.split('\n', 1)[0]
            if clave(titulo) in pr:
                continue
            if carpeta != '.claude' and f'{carpeta}/.claude/pendientes.md' in pr:
                continue
            sin.append((os.path.relpath(f, work), titulo[:100]))
    return total, sin


def main():
    work = os.path.expanduser('~/work')
    if len(sys.argv) == 3 and sys.argv[1] == '--work':
        work = sys.argv[2]
    total, sin = faltan(work)
    if total is None or not sin:
        return 0
    print(f'== ⚠ Pendientes sin puntero en .claude/prioridades.md ({len(sin)} de {total} bloques):',
          file=sys.stderr)
    for f, t in sin:
        print(f'   {f} → «{t}»', file=sys.stderr)
    print('   Añádelos al índice (al final de su grupo). El puesto se pregunta a Carlos solo si la tarea '
          'se deja para otro momento; el de la que lleva este chat con él, nunca.', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
