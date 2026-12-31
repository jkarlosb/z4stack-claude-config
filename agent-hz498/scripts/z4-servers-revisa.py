#!/usr/bin/env python3
"""Z4 (17-dic-2026; OK de Carlos, qn1 punto 5): compara Z4 Servers → «Servers» con la realidad de
agent-hz498 y lista las diferencias. Solo lee: no cambia la hoja ni nada en los servidores.

Qué mira, por cada fila con «Nombre clave»:
  - Alias en ~/.ssh/config (el nombre clave, y -root, -web, -admin).
  - Certificados ~/.ssh/z4-<nombre>[-root|-web]-cert.pub: hasta cuándo valen (ssh-keygen -L).
  - Si agent entra de verdad por el alias de lectura (BatchMode, «true»), y su SO (lsb_release -ds).
    Solo se conecta a alias que existen: nunca a un servidor sin alias (p. ej. PR, pr-prnoticias-hz492).
    Con --sin-ssh no conecta a nada.
  - Columnas «Acceso de Claude» y «SO» frente a lo anterior; «ID» repetidos.
  - Columna «Bloque SSH» (31-dic-2026): la rellena una sola fórmula desde la cabecera. Un texto fijo en
    cualquier celda de la columna impide que se despliegue: la cabecera pasa a #REF! y la columna entera
    sale vacía (pasó del 22 al 31-dic-2026 sin que nadie lo viera). Mira que la cabecera esté, que la
    fila 1 no tenga errores y que cada fila en uso con IP o hostname tenga su bloque.
  - Alias frente a su bloque (31-dic-2026): si el nombre clave tiene alias en ~/.ssh/config, tiene que
    entrar donde dice su «Bloque SSH» (servidor, puerto y, si el bloque lo trae, usuario). Sin conectar:
    usa `ssh -G` y resuelve los nombres. (30-dic-2026: equipate77 se migró, la hoja se puso al día y el
    alias siguió entrando en el sitio viejo.)

La hoja no se lee desde aquí (no hay credenciales): Claude la trae con el conector de Sheets,
get_values de "Servers!A1:W140", y se pasa con --hoja:
  - un fichero con la respuesta de get_values ({"range":…,"values":[…]}), o
  - el .jsonl de la sesión de Claude (~/.claude/projects/<proyecto>/<id>.jsonl): coge la última
    respuesta de get_values de «Servers!A1:…».
Uso: z4-servers-revisa.py --hoja <fichero> [--sin-ssh] [--pausa 5] [--solo NOMBRE ...]
Nunca conecta con filas que dicen «Ninguno»; una conexión por IP cada --pausa s; si una IP corta, deja de probarla.
Salida: una línea por diferencia (DIF), por aviso (AVISO) y un resumen. Código 0 sin diferencias, 1 con ellas.
"""
import argparse, json, os, re, socket, subprocess, sys, time, datetime

SSH_CONFIG = os.path.expanduser('~/.ssh/config')
SSH_DIR = os.path.expanduser('~/.ssh')
FUERA_DE_BLOQUE = ('Baja', 'Antiguo', 'Obsoleto', 'Sin uso')  # los estados que la fórmula de «Bloque SSH» deja vacíos

def hoja(path):
    if path.endswith('.jsonl'):
        ultimo = None
        for linea in open(path, encoding='utf-8'):
            if '"range' not in linea or 'Servers!A1' not in linea: continue
            try: o = json.loads(linea)
            except ValueError: continue
            for b in (o.get('message') or {}).get('content') or []:
                if not (isinstance(b, dict) and b.get('type') == 'tool_result'): continue
                cs = b.get('content'); ts = [x.get('text', '') for x in cs] if isinstance(cs, list) else [cs or '']
                for t in ts:
                    if t.startswith('{') and '"Servers!A1' in t: ultimo = t
        if not ultimo: sys.exit('No hay ninguna respuesta de get_values de «Servers!A1:…» en ' + path)
        d = json.loads(ultimo)
    else:
        d = json.load(open(path, encoding='utf-8'))
    d = d.get('content', d)
    vals = d['values']; cab = vals[0]
    for c in ('Nombre clave', 'Acceso de Claude', 'SO'):
        if c not in cab: sys.exit(f'Falta la columna «{c}» en la hoja (¿rango sin llegar a la U?)')
    filas = []
    for n, v in enumerate(vals[1:], start=2):
        r = dict(zip(cab, v + [''] * (len(cab) - len(v))))
        if r['Nombre clave'] and not r['Nombre clave'].startswith('Fuentes'): r['_fila'] = n; filas.append(r)
    return filas, cab

def alias():
    out = set()
    for l in open(SSH_CONFIG, encoding='utf-8'):
        m = re.match(r'\s*Host\s+(.+)', l)
        if m: out.update(m.group(1).split())
    return out

def caducidad(cert):
    if not os.path.exists(cert): return None
    o = subprocess.run(['ssh-keygen', '-Lf', cert], capture_output=True, text=True).stdout
    m = re.search(r'Valid: from \S+ to (\S+)', o)
    return m.group(1) if m else 'forever' if 'Valid: forever' in o else '?'

def destino(a):
    """IP (o nombre) y puerto reales del alias, sin conectar (ssh -G)."""
    o = subprocess.run(['ssh', '-G', a], capture_output=True, text=True).stdout
    h = re.search(r'^hostname (\S+)', o, re.M); p = re.search(r'^port (\d+)', o, re.M)
    host = h.group(1) if h else a
    try: host = socket.gethostbyname(host)
    except OSError: pass
    return f'{host}:{p.group(1) if p else 22}'

def resuelve(h):
    try: return socket.gethostbyname(h)
    except OSError: return h.lower()

def apunta(a):
    """Servidor (resuelto), puerto y usuario reales del alias, sin conectar (ssh -G)."""
    o = subprocess.run(['ssh', '-G', a], capture_output=True, text=True).stdout
    g = lambda k, d: (re.search(rf'^{k} (\S+)', o, re.M) or [None, d])[1]
    return resuelve(g('hostname', a)), g('port', '22'), g('user', '')

def bloque(b):
    """HostName, Port y User de un «Bloque SSH» de la hoja."""
    g = lambda k, d: (re.search(rf'^\s*{k}\s+(\S+)', b, re.M) or [None, d])[1]
    return g('HostName', ''), g('Port', '22'), g('User', '')

def entra(a):
    try:
        p = subprocess.run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=10', a,
                            'true && { lsb_release -ds 2>/dev/null || (. /etc/os-release && echo "$PRETTY_NAME"); }'],
                           capture_output=True, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        return False, 'tiempo agotado'
    if p.returncode == 0: return True, p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ''
    err = [l for l in p.stderr.splitlines() if 'post-quantum' not in l and 'store now' not in l and 'pq.html' not in l]
    return False, (err[-1] if err else f'código {p.returncode}')[:120]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--hoja', required=True); ap.add_argument('--sin-ssh', action='store_true')
    ap.add_argument('--solo', nargs='*')
    ap.add_argument('--pausa', type=float, default=5, help='segundos entre conexiones a la misma IP (5)')
    a = ap.parse_args()
    (filas, cab), al, ahora = hoja(a.hoja), alias(), datetime.datetime.now()
    todas = filas
    ultima, cortadas = {}, set()
    try: yo = open(os.path.expanduser('~/claude-config/.servidor')).read().strip()
    except OSError: yo = ''
    filas = [r for r in filas if r['Nombre clave'] != yo]  # el propio servidor de Claude no lleva alias
    difs = avisos = 0
    def dif(r, txt):
        nonlocal difs; difs += 1; print(f"DIF   fila {r['_fila']:>3} {r['Nombre clave']}: {txt}")
    def aviso(r, txt):
        nonlocal avisos; avisos += 1; print(f"AVISO fila {r['_fila']:>3} {r['Nombre clave']}: {txt}")
    # ID repetidos (sin contar las bajas marcadas -old)
    ids = {}
    for r in filas:
        i = r.get('ID', '').strip()
        if i and not r['Nombre clave'].endswith('-old'): ids.setdefault(i, []).append(r)
    for i, rs in ids.items():
        if len(rs) > 1: aviso(rs[0], f"ID {i} repetido en: " + ', '.join(f"{x['Nombre clave']} (fila {x['_fila']})" for x in rs))
    # «Bloque SSH»: en todas las filas, también la de este servidor y aunque se use --solo.
    cabecera = {'_fila': 1, 'Nombre clave': '(cabecera)'}
    errores = [c for c in cab if c.startswith('#')]
    if errores:
        dif(cabecera, f"error de fórmula en la fila 1 ({', '.join(errores)}): ¿texto fijo dentro de una columna que rellena una fórmula?")
    if 'Bloque SSH' not in cab:
        dif(cabecera, 'no está la columna «Bloque SSH»: su fórmula no se despliega. Busca la celda con texto fijo en esa columna y vacíala')
    else:
        for r in todas:
            n = r['Nombre clave']
            if ' ' in n or r.get('Estado', '').strip() in FUERA_DE_BLOQUE: continue
            ip = r.get('IPv4 / IPv6', '').strip()
            if not (re.match(r'\d+\.\d+\.\d+\.\d+', ip) or r.get('Hostname', '').strip()): continue
            b = r['Bloque SSH']
            if not b.strip(): dif(r, 'fila en uso con IP o hostname y «Bloque SSH» vacío')
            elif b.split('\n')[0].split()[:2] != ['Host', n]: dif(r, f'«Bloque SSH» no es el de esta fila (empieza por «{b[:40]}»)')
            elif n in al:
                bh, bp, bu = bloque(b); ah, ap_, au = apunta(n)
                validos = {resuelve(x) for x in (bh, r.get('Hostname', '').strip().split(' ')[0]) if x}
                donde = []
                if ah not in validos: donde.append(f'servidor {ah} (la hoja: {bh})')
                if ap_ != bp: donde.append(f'puerto {ap_} (la hoja: {bp})')
                if bu and au != bu: donde.append(f'usuario {au} (la hoja: {bu})')
                if donde: dif(r, 'el alias de ~/.ssh/config no entra donde dice su «Bloque SSH»: ' + '; '.join(donde))
    for r in filas:
        n = r['Nombre clave']
        if a.solo and n not in a.solo: continue
        acc = r['Acceso de Claude'].strip(); acc_l = acc.lower()
        dice_ninguno = acc_l.startswith('ninguno') or acc == ''
        tiene = [s for s in ('', '-root', '-web', '-admin') if n + s in al]
        for s in ('', '-root', '-web'):
            c = caducidad(f'{SSH_DIR}/z4-{n}{s}-cert.pub')
            if c and c not in ('forever', '?'):
                try:
                    if datetime.datetime.fromisoformat(c) < ahora and s == '':
                        aviso(r, f'certificado de lectura caducado ({c})')
                except ValueError: pass
        if '-admin' in tiene: aviso(r, 'queda el alias -admin (root por docker como akuario): ¿se borró ya su certificado?')
        if not tiene:
            if not dice_ninguno and r.get('Estado', '').lower().startswith('activ'):
                dif(r, f'la hoja dice acceso («{acc[:60]}…») pero no hay alias en ~/.ssh/config')
            continue
        if '' not in tiene: continue
        # Nunca se conecta si la hoja dice «Ninguno»: en un hosting compartido, los intentos
        # fallidos bloquean la IP de agent-hz498 (SiteGround, 17-dic-2026: 37 conexiones en 13 s).
        if a.sin_ssh or dice_ninguno:
            if dice_ninguno: aviso(r, 'alias de lectura preparado, pero la hoja dice «Ninguno» o está vacía (no se prueba)')
            continue
        ip = destino(n)
        if ip in cortadas:
            aviso(r, f'no probado: {ip} ya cortó una conexión en esta pasada'); continue
        espera = ultima.get(ip, 0) + a.pausa - time.time()
        if espera > 0: time.sleep(espera)
        ok, info = entra(n); ultima[ip] = time.time()
        if not ok and re.search(r'reset|closed|refused|tiempo agotado|timed out', info, re.I):
            cortadas.add(ip)
            aviso(r, f'{ip} corta la conexión ({info}); dejo de probar esa IP. ¿Límite de intentos del proveedor?')
            continue
        if ok and dice_ninguno: dif(r, f'agent entra ({info}) pero la hoja dice «{acc[:40] or "(vacía)"}»')
        if not ok and not dice_ninguno: dif(r, f'la hoja dice acceso pero agent no entra: {info}')
        if ok:
            for nivel, suf in (('agent-web', '-web'), ('agent-root', '-root')):
                if suf in tiene and nivel not in acc: dif(r, f'hay alias {n}{suf} pero «Acceso de Claude» no nombra {nivel}')
            so = r['SO'].strip()
            ver = re.search(r'\d{2}\.\d{2}', info); ver_h = re.search(r'\d{2}\.\d{2}', so)
            if ver and ver_h and ver.group() != ver_h.group():
                dif(r, f'SO real «{info}» y en la hoja «{so}»')
            elif ver and not so:
                aviso(r, f'columna SO vacía; el real es «{info}»')
    print(f'\nResumen: {len(filas)} filas, {difs} diferencias, {avisos} avisos.')
    sys.exit(1 if difs else 0)

if __name__ == '__main__':
    main()
