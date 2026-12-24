#!/usr/bin/env python3
"""Saca TODAS las líneas y TODOS los enlaces de un Google Doc exportado, sin filtrar nada.

Para qué: inventariar un documento índice (el Índice General de Z4) sin dejarse nada. El 24-dic-2026
un inventario de protocolos hecho con un filtro de palabras clave miró 216 de las 732 líneas del
Índice y se dio por completo (CLAUDE.md global, sección C: «Los enlaces son parte del documento:
sácalos con un script, no a ojo» y «cuadra los recuentos»).

Entrada: el JSON que devuelve Drive `read_file_content` (con la clave "fileContent"), o un fichero
de texto con ese mismo contenido. No abre ningún enlace ni habla con ningún servicio.

Salida (stdout): un TSV con una fila por línea con texto del cuerpo:
    n_linea  apartado  texto  n_enlaces  enlaces
- apartado: los títulos (#, ##, ###…) bajo los que cuelga la línea, unidos con « > ».
- texto: la línea sin las URL (se conserva el texto de cada enlace).
- enlaces: «tipo|id|url» de cada enlace de la línea, separados por « ; ».
Por stderr, los recuentos para cuadrar: líneas con texto, líneas con y sin enlace, enlaces y
destinos distintos por tipo.

Uso:
    z4-indice-enlaces.py EXPORT.json [--desde-titulo "Organigramas de la empresa"] > indice.tsv
--desde-titulo se salta el índice automático del principio: empieza en la SEGUNDA vez que aparece
ese título (la primera es su entrada en el índice automático) o en la primera si solo sale una vez.
"""
import argparse
import collections
import json
import re
import sys

ENLACE = re.compile(r'\[((?:[^\[\]]|\\\[|\\\])*)\]\((https?://[^)\s]+)\)')
SUELTA = re.compile(r'<(https?://[^>\s]+)>')
TITULO = re.compile(r'^\s*(?:-\s+)?(#{1,6})\s+(.*)$')


def tipo_e_id(url):
    """Devuelve (tipo, id) de una URL; el id sirve para saber si dos enlaces van al mismo sitio."""
    m = re.search(r'docs\.google\.com/(document|spreadsheets|presentation|forms)/(?:u/\d+/)?d/([A-Za-z0-9_-]+)', url)
    if m:
        nombres = {'document': 'doc', 'spreadsheets': 'hoja', 'presentation': 'presentacion', 'forms': 'formulario'}
        return nombres[m.group(1)], m.group(2)
    m = re.search(r'drive\.google\.com/.*?folders/([A-Za-z0-9_-]+)', url)
    if m:
        return 'carpeta', m.group(1)
    m = re.search(r'google\.com/.*?[?&]id=([A-Za-z0-9_-]+)', url) or re.search(r'drive\.google\.com/file/d/([A-Za-z0-9_-]+)', url)
    if m:
        return 'drive', m.group(1)
    return 'externo', url.split('#')[0]


def leer(ruta):
    crudo = open(ruta, encoding='utf-8').read()
    try:
        dato = json.loads(crudo)
    except ValueError:
        return crudo
    if isinstance(dato, dict) and 'fileContent' in dato:
        return dato['fileContent']
    sys.exit(f'{ruta}: es JSON pero no tiene la clave "fileContent"')


def limpia(texto):
    return re.sub(r'\s+', ' ', texto.replace('\\[', '[').replace('\\]', ']').replace('**', '')).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('export')
    ap.add_argument('--desde-titulo', default=None)
    a = ap.parse_args()

    lineas = leer(a.export).split('\n')
    inicio = 0
    if a.desde_titulo:
        donde = [i for i, l in enumerate(lineas)
                 if (m := TITULO.match(l)) and limpia(ENLACE.sub(r'\1', m.group(2))) == a.desde_titulo]
        if not donde:
            sys.exit(f'--desde-titulo: no hay ningún título «{a.desde_titulo}»')
        inicio = donde[0]

    pila = []            # [(nivel, texto)]
    n_texto = n_con = n_sin = n_enlaces = 0
    destinos = collections.OrderedDict()   # id -> tipo
    print('n_linea\tapartado\ttexto\tn_enlaces\tenlaces')
    for i in range(inicio, len(lineas)):
        linea = lineas[i]
        if not linea.strip() or set(linea.strip()) <= set('-'):
            continue
        n_texto += 1
        enlaces = [(t, u) for t, u in ENLACE.findall(linea)] + [('', u) for u in SUELTA.findall(linea)]
        m = TITULO.match(linea)
        cuerpo = m.group(2) if m else linea
        texto = limpia(SUELTA.sub(r'\1', ENLACE.sub(r'\1', cuerpo)))
        if m:
            nivel = len(m.group(1))
            while pila and pila[-1][0] >= nivel:
                pila.pop()
            apartado = ' > '.join(t for _, t in pila)
            pila.append((nivel, texto))
            texto = '#' * nivel + ' ' + texto
        else:
            apartado = ' > '.join(t for _, t in pila)
        celdas = []
        for _, url in enlaces:
            tipo, ident = tipo_e_id(url)
            destinos.setdefault(ident, tipo)
            celdas.append(f'{tipo}|{ident}|{url}')
        n_enlaces += len(enlaces)
        if enlaces:
            n_con += 1
        else:
            n_sin += 1
        fila = [str(i), apartado, texto, str(len(enlaces)), ' ; '.join(celdas)]
        print('\t'.join(c.replace('\t', ' ') for c in fila))

    por_tipo = collections.Counter(destinos.values())
    print(f'Líneas con texto: {n_texto} (con enlace {n_con}, sin enlace {n_sin})', file=sys.stderr)
    print(f'Enlaces: {n_enlaces} · destinos distintos: {len(destinos)} '
          + '(' + ', '.join(f'{t} {n}' for t, n in por_tipo.most_common()) + ')', file=sys.stderr)


if __name__ == '__main__':
    main()
