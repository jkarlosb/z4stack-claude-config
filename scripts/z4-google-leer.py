#!/usr/bin/env python3
"""Lee Google Ads, Analytics (GA4) y Search Console con la cuenta de servicio de Z4. Solo lectura.

  z4-google-leer.py ads-cuentas
  z4-google-leer.py ads <id de cliente> "SELECT campaign.name, metrics.clicks FROM campaign WHERE ..."
  z4-google-leer.py ga4 <id de propiedad> '{"dimensions":[{"name":"date"}],"metrics":[{"name":"sessions"}],"dateRanges":[...]}'
  z4-google-leer.py gsc <sc-domain:dominio> '{"startDate":"...","endDate":"...","dimensions":["page"]}'

Salida: JSON, una fila por línea. La clave está en ~/.config/z4/google-lector-docs.json (600) y nunca
sale de ahí: el script no la enseña ni la copia, y se niega a usarla si la puede leer alguien más.
Solo llama a las tres direcciones de consulta de abajo: no hay forma de cambiar nada en Google con él.
"""
import json, os, re, stat, sys, time, urllib.error, urllib.parse, urllib.request

CLAVE = os.path.expanduser('~/.config/z4/google-lector-docs.json')
GESTORA = '2620234082'  # Z4 MCC
TOKEN = 'https://oauth2.googleapis.com/token'


def salir(texto):
    print(texto, file=sys.stderr)
    raise SystemExit(1)


def token(permiso):
    import jwt
    s = os.stat(CLAVE)
    if s.st_uid != os.getuid() or stat.S_IMODE(s.st_mode) & 0o077:
        salir(f'{CLAVE}: la puede leer alguien más que su dueño. No la uso: chmod 600 y avisa a Carlos.')
    with open(CLAVE) as f:
        k = json.load(f)
    ahora = int(time.time())
    firma = jwt.encode({'iss': k['client_email'], 'scope': permiso, 'aud': TOKEN, 'iat': ahora, 'exp': ahora + 600},
                       k['private_key'], algorithm='RS256', headers={'kid': k['private_key_id']})
    datos = urllib.parse.urlencode({'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer', 'assertion': firma})
    try:
        with urllib.request.urlopen(TOKEN, datos.encode(), timeout=30) as r:
            return json.load(r)['access_token']
    except urllib.error.HTTPError as e:
        salir(f'Google no da acceso (HTTP {e.code}).')


def pedir(url, permiso, cuerpo, extra=None):
    cab = {'Authorization': 'Bearer ' + token(permiso), 'Content-Type': 'application/json', **(extra or {})}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, json.dumps(cuerpo).encode(), cab), timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        salir(f'HTTP {e.code}: {e.read().decode()[:900]}')


def ads(cliente, consulta):
    cliente = cliente.replace('-', '')
    if not re.fullmatch(r'\d{10}', cliente):
        salir('El id de cliente de Google Ads son 10 cifras.')
    r = pedir(f'https://googleads.googleapis.com/v25/customers/{cliente}/googleAds:searchStream',
              'https://www.googleapis.com/auth/adwords', {'query': consulta}, {'login-customer-id': GESTORA})
    return [x for bloque in r for x in bloque.get('results', [])]


def ga4(propiedad, cuerpo):
    if not re.fullmatch(r'\d+', propiedad):
        salir('El id de propiedad de Analytics son solo cifras (no el G-XXXX).')
    r = pedir(f'https://analyticsdata.googleapis.com/v1beta/properties/{propiedad}:runReport',
              'https://www.googleapis.com/auth/analytics.readonly', cuerpo)
    return [[v['value'] for v in x.get('dimensionValues', []) + x.get('metricValues', [])] for x in r.get('rows', [])]


def gsc(sitio, cuerpo):
    sitio = urllib.parse.quote(sitio, safe='')
    return pedir(f'https://searchconsole.googleapis.com/webmasters/v3/sites/{sitio}/searchAnalytics/query',
                 'https://www.googleapis.com/auth/webmasters.readonly', cuerpo).get('rows', [])


def main(a):
    if a == ['ads-cuentas']:
        filas = ads(GESTORA, 'SELECT customer_client.id, customer_client.descriptive_name, customer_client.status '
                             'FROM customer_client WHERE customer_client.manager = false')
    elif len(a) == 3 and a[0] == 'ads':
        filas = ads(a[1], a[2])
    elif len(a) == 3 and a[0] in ('ga4', 'gsc'):
        try:
            cuerpo = json.loads(a[2])
        except ValueError as e:
            salir(f'El tercer argumento no es JSON: {e}')
        filas = (ga4 if a[0] == 'ga4' else gsc)(a[1], cuerpo)
    else:
        salir(__doc__)
    for f in filas:
        print(json.dumps(f, ensure_ascii=False))


if __name__ == '__main__':
    main(sys.argv[1:])
