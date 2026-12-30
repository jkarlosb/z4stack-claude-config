#!/usr/bin/env python3
"""Quita el «cualquiera con el enlace» a ficheros de agent-claudina@ y comprueba que ya no se abren sin sesión.

  z4-drive-cerrar.py ID [ID...]            cierra y comprueba
  z4-drive-cerrar.py --mirar ID [ID...]    solo dice cómo están; no cambia nada

Antes, cada fichero se comparte como editor (writer) con la cuenta de servicio, con share_file del conector:
  claudina-lector-docs@backups-automaticos-38732.iam.gserviceaccount.com
Vale también si ya está en la papelera. Solo toca ficheros cuyo dueño es agent-claudina@ y solo quita ese
permiso: ni borra, ni comparte, ni cambia el contenido. Una línea por fichero; sale con 1 si alguno no queda
cerrado. Por qué existe: la papelera de Drive no cierra un fichero público (30-dic-2026: 44 abiertos) y el
conector no puede quitar permisos. OK de Carlos al uso de la cuenta: 30-dic-2026."""
import importlib.util, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

DUENO = 'agent-claudina@z4studios.com'
FALTA = ('falta compartirlo antes como writer (share_file del conector) con '
         'claudina-lector-docs@backups-automaticos-38732.iam.gserviceaccount.com')
API = 'https://www.googleapis.com/drive/v3/files/'
PERMISO = 'https://www.googleapis.com/auth/drive'
ENLACES = ('https://drive.google.com/uc?export=view&id=', 'https://drive.google.com/thumbnail?sz=w400&id=')


def token():
    ruta = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'z4-google-leer.py')
    sys.dont_write_bytecode = True  # un __pycache__ aquí bloquea sync.sh
    spec = importlib.util.spec_from_file_location('z4_google_leer', ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.token(PERMISO)


def api(tk, metodo, camino):
    p = urllib.request.Request(API + camino, method=metodo, headers={'Authorization': 'Bearer ' + tk})
    with urllib.request.urlopen(p, timeout=60) as r:
        t = r.read()
    return json.loads(t) if t else {}


def abierto(i):
    """True si alguien sin sesión recibe el fichero; None si no se puede saber."""
    dudas = False
    for base in ENLACES:
        try:
            with urllib.request.urlopen(base + i, timeout=60) as r:
                if urllib.parse.urlsplit(r.geturl()).hostname != 'accounts.google.com':
                    return True
        except urllib.error.HTTPError as e:
            if e.code not in (401, 403, 404):
                dudas = True
        except OSError:
            dudas = True
    return None if dudas else False


def uno(tk, i, mirar):
    campos = 'name,trashed,owners/emailAddress,permissions(id,type)'
    try:
        f = api(tk, 'GET', f'{i}?supportsAllDrives=true&fields={urllib.parse.quote(campos)}')
    except urllib.error.HTTPError as e:
        return False, f'la cuenta de servicio no lo ve (HTTP {e.code}): {FALTA}'
    nombre = f['name']
    if [o['emailAddress'] for o in f.get('owners', [])] != [DUENO]:
        return False, f'{nombre}: no es de {DUENO}; no lo toco'
    if 'permissions' not in f:
        return False, f'{nombre}: {FALTA}'
    publicos = [p['id'] for p in f['permissions'] if p['type'] == 'anyone']
    if mirar:
        return not publicos, f'{nombre}: permiso público {"sí" if publicos else "no"}, se abre sin sesión: {abierto(i)}'
    for p in publicos:
        try:
            api(tk, 'DELETE', f'{i}/permissions/{p}?supportsAllDrives=true')
        except urllib.error.HTTPError as e:
            return False, f'{nombre}: no deja quitar el permiso (HTTP {e.code}): {e.read().decode()[:300]}'
    for espera in (0, 3, 10, 20):  # Google puede tardar unos segundos en aplicarlo
        time.sleep(espera)
        a = abierto(i)
        if a is False:
            return True, f'{nombre}: {"cerrado" if publicos else "ya estaba cerrado"}; sin sesión no se abre'
    return False, f'{nombre}: permiso quitado, pero {"SIGUE ABIERTO" if a else "no he podido comprobarlo"}'


def main(a):
    mirar = a[:1] == ['--mirar']
    ids = a[1:] if mirar else a
    if not ids or any(not re.fullmatch(r'[\w-]{20,60}', i) for i in ids):
        print(__doc__, file=sys.stderr)
        return 2
    tk, mal = token(), 0
    for i in ids:
        bien, texto = uno(tk, i, mirar)
        mal += not bien
        print('OK ' if bien else 'MAL', i, texto, flush=True)
    print(f'{len(ids) - mal} de {len(ids)} cerrados')
    return 1 if mal else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
