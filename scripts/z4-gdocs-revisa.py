#!/usr/bin/env python3
"""Revisa un Google Doc recién creado o cambiado: título, índice y enlaces a sus propios apartados. Solo lectura.

  z4-gdocs-revisa.py <fichero JSON que devuelve read_doc>

Falla (sale con 1) si: no tiene título con estilo «Título», no tiene índice, al índice le faltan o le sobran
títulos, un enlace interno va a un título que no existe, o va a un marcador (al crear un documento desde HTML,
Google convierte los «#id» en marcadores que no existen: 30-dic-2026, 57 enlaces rotos en el protocolo de
migraciones). Los enlaces a otros documentos solo los cuenta: que su ancla exista se mira en ese documento."""
import json, sys


def main():
    d = json.load(open(sys.argv[1]))
    d = d.get('content', d)
    d = json.loads(d) if isinstance(d, str) else d
    mal, fuera, dentro, titulos, indice, titulo = [], 0, 0, {}, None, ''
    enlaces = []

    def parrafos(cont, en_indice=False):
        nonlocal indice
        for e in cont:
            if 'tableOfContents' in e:
                indice = indice or []
                yield from parrafos(e['tableOfContents']['content'], True)
            for f in e.get('table', {}).get('tableRows', []):
                for c in f['tableCells']:
                    yield from parrafos(c['content'], en_indice)
            if 'paragraph' in e:
                yield e['paragraph'], en_indice

    for tab in d['tabs']:
        for p, en_indice in parrafos(tab['documentTab']['body']['content']):
            est = p['paragraphStyle']
            t = ''.join(r.get('textRun', {}).get('content', '') for r in p['elements']).strip()
            if est.get('namedStyleType') == 'TITLE' and t:
                titulo = titulo or t
            if est.get('namedStyleType', '').startswith('HEADING') and est.get('headingId'):
                titulos[est['headingId']] = t
                if not t:
                    mal.append('título vacío (sale en el índice)')
            for r in p['elements']:
                tr = r.get('textRun', {})
                link = tr.get('textStyle', {}).get('link')
                if link and tr['content'].strip():
                    (indice if en_indice else enlaces).append((tr['content'].strip(), link))

    def ancla(link):
        return link.get('headingId') or link.get('heading', {}).get('id')

    if not titulo:
        mal.append('sin título con el estilo «Título»')
    if indice is None:
        mal.append('sin índice: pedir a Carlos Insertar → Índice (la API no puede)')
    else:
        en = {ancla(x[1]): x[0] for x in indice}
        falta = [t for h, t in titulos.items() if t and h not in en]
        viejo = [t for h, t in en.items() if h not in titulos or titulos[h] != t]
        if falta or viejo:
            mal.append(f'índice sin actualizar: faltan {falta}, no cuadran {viejo}')
    for t, link in enlaces:
        if ancla(link):
            dentro += 1
            if ancla(link) not in titulos:
                mal.append(f'enlace a un título que no existe: «{t}»')
        elif 'bookmark' in link or 'bookmarkId' in link:
            dentro += 1
            mal.append(f'enlace a un marcador, no a un título: «{t}»')
        else:
            fuera += 1
    print(f"«{titulo or d.get('title')}» · {d.get('suggestionsViewMode')} · {len(titulos)} títulos · "
          f'{dentro} enlaces internos · {fuera} externos (sin comprobar)')
    print('\n'.join('MAL: ' + m for m in mal) or 'OK')
    return 1 if mal else 0


if __name__ == '__main__':
    sys.exit(main())
