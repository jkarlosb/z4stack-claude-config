#!/usr/bin/env python3
"""Tanda SiteGround (15-dic-2026): por cada web, una conexión maestra; pruebas de ~/.ssh, CA y Akeeba.
Uso: python3 -I sg_tanda.py alias:principal[:huella_host_esperada] ..."""
import hashlib, io, os, re, subprocess, sys, tarfile

BASE = os.path.expanduser('~/work/agent-hz498/20261215-sg-llaves')
DISCO = os.path.expanduser('~/claude-config/agent-hz498/scripts/z4-sg-disco.sh')
CA = [os.path.expanduser('~/claude-config/agent-hz498/ca/z4-ca-mac.pub'),
      os.path.expanduser('~/claude-config/agent-hz498/ca/z4-ca-yubikey.pub')]
CP = os.path.expanduser('~/.ssh/cm-%C')


def ssh(alias, cmd, stdin=None):
    return subprocess.run(['ssh', '-o', 'ControlPath=' + CP, alias, cmd], input=stdin,
                          capture_output=True, timeout=900)


def huella_host(alias):
    g = subprocess.run(['ssh', '-G', alias], capture_output=True, text=True).stdout
    h = re.search(r'^hostname (\S+)', g, re.M).group(1)
    p = re.search(r'^port (\S+)', g, re.M).group(1)
    out = subprocess.run(['ssh-keygen', '-F', f'[{h}]:{p}', '-l'], capture_output=True, text=True).stdout
    return [l.split()[2] for l in out.splitlines() if l and not l.startswith('#') and 'ED25519' in l]


def una(alias, principal, esperada):
    d = os.path.join(BASE, alias)
    os.makedirs(os.path.join(d, 'copia'), exist_ok=True)
    os.chmod(d, 0o700)
    r = subprocess.run(['ssh', '-o', 'ControlMaster=yes', '-o', 'ControlPath=' + CP, '-o', 'ControlPersist=20m',
                        '-o', 'StrictHostKeyChecking=' + ('accept-new' if esperada else 'yes'), '-fN', alias],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return f'NO CONECTA (no se reintenta): {r.stderr.strip()[-200:]}'
    try:
        if esperada and esperada not in huella_host(alias):
            return f'HUELLA DEL HOST NO COINCIDE ({huella_host(alias)} != {esperada}): no se ejecuta nada'
        st = ssh(alias, 'date -u "+%F %T UTC"; readlink -f "$HOME"; ls -la --time-style=full-iso "$HOME/.ssh/"; '
                        'echo ---STAT; stat -c "%n | size=%s | mode=%a | mtime=%y | ctime=%z | atime=%x" "$HOME"/.ssh/* 2>&1')
        open(os.path.join(d, 'stat-ssh-antes.raw'), 'wb').write(st.stdout + st.stderr)
        cp = ssh(alias, 'cd "$HOME/.ssh" && f=$(ls -1 authorized_keys authorized_keys2 *.pub 2>/dev/null); '
                        'sha256sum $f 1>&2; tar -cf - $f')
        open(os.path.join(d, 'sha256-remoto.txt'), 'wb').write(cp.stderr)
        t = tarfile.open(fileobj=io.BytesIO(cp.stdout))
        loc = []
        for m in t.getmembers():
            if m.isfile() and '/' not in m.name:
                data = t.extractfile(m).read()
                open(os.path.join(d, 'copia', m.name), 'wb').write(data)
                loc.append(f'{hashlib.sha256(data).hexdigest()}  {m.name}')
        rem = sorted(l.strip() for l in cp.stderr.decode().splitlines() if l.strip())
        ok_hash = sorted(loc) == rem
        llaves = []
        for fn in ('authorized_keys2', 'authorized_keys'):
            p = os.path.join(d, 'copia', fn)
            if not os.path.exists(p):
                continue
            for l in open(p).read().splitlines():
                m = re.search(r'((?:ssh|ecdsa|sk)-[A-Za-z0-9@.-]+) (AAAA[0-9A-Za-z+/=]+)( .*)?$', l)
                if not m:
                    continue
                fp = subprocess.run(['ssh-keygen', '-lf', '-'], input=f'{m.group(1)} {m.group(2)}',
                                    capture_output=True, text=True).stdout.split()
                llaves.append(f'{fn}: {m.group(1)} {fp[1] if len(fp) > 1 else "?"} | opciones: '
                              f'{l[:m.start()].strip() or "-"} | comentario: {(m.group(3) or "").strip()}')
        open(os.path.join(d, 'llaves.txt'), 'w').write('\n'.join(llaves) + '\n')
        privs = [l for l in st.stdout.decode().splitlines() if l.endswith('.priv') and not l.startswith('/')]
        # CA
        o = f'cert-authority,principals="{principal},web-sg-todas",from="54.38.78.60,141.227.152.85"'
        nuevo = ''.join(f'{o} {open(c).read().strip()}\n' for c in CA)
        open(os.path.join(d, 'authorized_keys.nuevo'), 'w').write(nuevo)
        ca = ssh(alias, 'set -eu; umask 077; cd "$HOME/.ssh"; [ ! -e authorized_keys ] || { echo "YA EXISTE: no se toca"; exit 3; }; '
                        'cat > authorized_keys; chmod 600 authorized_keys; sha256sum authorized_keys', nuevo.encode())
        ca_ok = ca.returncode == 0 and hashlib.sha256(nuevo.encode()).hexdigest() in ca.stdout.decode()
        # Akeeba
        ak = ssh(alias, 'bash -s -- arreglar --si 30', open(DISCO, 'rb').read())
        open(os.path.join(d, 'disco-arreglar.raw'), 'wb').write(ak.stdout + ak.stderr)
        txt = ak.stdout.decode(errors='replace')
        webs = re.findall(r'^--- \S+/www/([^/]+)/', txt, re.M)
        borr = re.findall(r'ARREGLO borrados (\d+) logs de Akeeba \((\d+) MB\)', txt)
        cloud = re.findall(r'disco del Cloud[^\n]*', txt)
        grandes = [l for l in txt.splitlines() if re.match(r'^\d+\.\d GB ', l)]
        estados = []
        for w in webs:
            c = subprocess.run(['curl', '-4', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-m', '20', f'https://{w}/'],
                               capture_output=True, text=True).stdout
            estados.append(f'{w}={c}')
        return (f'hash copia {"OK" if ok_hash else "NO CUADRA"}; llaves autorizadas: {len(llaves)}; .priv en ~/.ssh: {len(privs)}\n    '
                + '\n    '.join(llaves) + f'\n    CA: {"puesta" if ca_ok else "NO: " + (ca.stdout + ca.stderr).decode()[-150:]}'
                + f'\n    Akeeba: exit {ak.returncode}; borrados {sum(int(b[0]) for b in borr)} logs, {sum(int(b[1]) for b in borr)} MB; '
                + ' / '.join(cloud[-1:]) + '\n    grandes: ' + (' ; '.join(grandes) or '-')
                + '\n    webs: ' + ' '.join(estados))
    finally:
        subprocess.run(['ssh', '-O', 'exit', '-o', 'ControlPath=' + CP, alias], capture_output=True)


for arg in sys.argv[1:]:
    partes = arg.split(':', 2)
    alias, principal = partes[0], partes[1]
    esperada = partes[2] if len(partes) > 2 else ''
    print(f'== {alias}')
    try:
        print('   ', una(alias, principal, esperada))
    except Exception as e:
        print('    ERROR:', repr(e)[:300])
