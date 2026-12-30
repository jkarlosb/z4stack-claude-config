#!/usr/bin/env python3
"""Lee un Google Doc que read_doc no puede abrir por tamaño («operation timed out», «service is currently
unavailable»), con la cuenta de servicio de Z4 y pidiendo a la API solo los campos necesarios. Solo lectura.

  z4-gdocs-gigante.py ID              texto entero, con # en los títulos y marcas {+sugerido+} {-borrado sugerido-}
  z4-gdocs-gigante.py ID --titulos    TSV: id_doc, documento, nivel, titulo, sugerencia, enlace directo

El documento tiene que estar compartido, él solo, como Comentador con
claudina-lector-docs@backups-automaticos-38732.iam.gserviceaccount.com: lo comparte Carlos, documento a
documento (18-dic-2026). Si no lo está, el script lo dice y sale con 2: se le pide a Carlos.
Por stderr, el modo de lectura y los recuentos. Por qué existe: el 24-dic-2026 se dio por bueno un apaño
(la exportación de Drive) en vez de usar esta vía. Reutiliza leer_api de z4-gdocs-vaciar.py."""
import argparse, importlib.util, os, sys, urllib.error

CLAVE = os.path.expanduser('~/.config/z4/google-lector-docs.json')
CUENTA = 'claudina-lector-docs@backups-automaticos-38732.iam.gserviceaccount.com'
TEXTO = 'textRun(content,suggestedInsertionIds,suggestedDeletionIds)'
PARRAFO = (f'paragraph(paragraphStyle(namedStyleType,headingId),bullet/nestingLevel,elements({TEXTO},richLink/richLinkProperties,'
           'dateElement/dateElementProperties(displayText,timestamp),person/personProperties(name,email)))')
CAMPOS = ('documentId,title,suggestionsViewMode,tabs(tabProperties(tabId,title),childTabs/tabProperties/tabId,'
          f'documentTab/body/content({PARRAFO},table/tableRows/tableCells/content/{PARRAFO}))')


def texto(p, marcas):
    s = ''
    for e in p.get('elements', []):
        t, r = e.get('textRun'), e.get('richLink')
        if t:
            c = t.get('content', '').rstrip('\n')
            if t.get('suggestedDeletionIds'):
                c = '{-' + c + '-}' if marcas and c else ''
            elif t.get('suggestedInsertionIds') and marcas and c.strip():
                c = '{+' + c + '+}'
            s += c
        elif r:
            s += r['richLinkProperties'].get('title') or r['richLinkProperties'].get('uri', '')
        elif 'dateElement' in e:  # chips de fecha: sin esto, un título «27 jul 2026 (Maka)» salía «(Maka)» (30-dic-2026)
            f = e['dateElement'].get('dateElementProperties', {})
            s += f.get('timestamp', '')[:10] or f.get('displayText', '')
        elif 'person' in e:
            f = e['person'].get('personProperties', {})
            s += '@' + (f.get('name') or f.get('email', ''))
    return s


def parrafos(contenido):
    for b in contenido:
        if 'paragraph' in b:
            yield b['paragraph']
        for f in b.get('table', {}).get('tableRows', []):
            for c in f.get('tableCells', []):
                yield from parrafos(c.get('content', []))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('id'); a.add_argument('--titulos', action='store_true')
    a = a.parse_args()
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'z4-gdocs-vaciar.py')
    spec = importlib.util.spec_from_file_location('vaciar', ruta)
    v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
    v.CAMPOS = CAMPOS
    try:
        d = v.leer_api(a.id, CLAVE)
    except urllib.error.HTTPError as e:
        if e.code in (403, 404):
            print(f'Sin acceso ({e.code}): pide a Carlos que comparta ESE documento con {CUENTA} como Comentador.', file=sys.stderr)
            return 2
        raise
    if d.get('suggestionsViewMode') != 'SUGGESTIONS_INLINE':
        print('⚠ Leído SIN sugerencias: la cuenta de servicio no es Comentadora. Puede faltar lo último.', file=sys.stderr)
    n = tit = 0
    if a.titulos:
        print('id_doc\tdocumento\tnivel\ttitulo\tsugerencia\tenlace')
    for tab in d.get('tabs', []):
        tid = tab['tabProperties']['tabId']
        if tab.get('childTabs'):
            print('⚠ Hay pestañas dentro de otras: no se leen.', file=sys.stderr)
        for p in parrafos(tab.get('documentTab', {}).get('body', {}).get('content', [])):
            est = p.get('paragraphStyle', {}); nivel = est.get('namedStyleType', '')
            nivel = int(nivel[-1]) if nivel.startswith('HEADING_') else 0
            t = texto(p, not a.titulos)
            if not t.strip():
                continue
            n += 1; tit += bool(nivel)
            if not a.titulos:
                print('#' * nivel + ' ' * bool(nivel) + ('- ' if 'bullet' in p and not nivel else '') + t)
            elif nivel:
                sug = any(e.get('textRun', {}).get('suggestedInsertionIds') for e in p['elements'])
                h = est.get('headingId')
                print('\t'.join([d['documentId'], d.get('title', '').strip(), str(nivel), ' '.join(t.split()), 'sí' if sug else '',
                                 f"https://docs.google.com/document/d/{d['documentId']}/edit?tab={tid}" + (f'#heading={h}' if h else '')]))
    print(f"{d.get('title')} · {d.get('suggestionsViewMode')} · {n} párrafos con texto · {tit} títulos", file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
