#!/usr/bin/python3 -I
# z4-claude-config-vigia-prueba.py — pruebas de z4-claude-config-vigia contra repos de git DE JUGUETE (con su «origin»
# desnudo local) en una carpeta temporal; nunca contra ~/claude-config. El envío a Telegram se sustituye por una función
# falsa (el vigía se carga como módulo en un subproceso) y, por si algo se escapara, hay un «sudo» falso en el PATH que
# solo apunta la llamada. La hora se controla con --ahora. Lo de scripts/ (z4_trozos.py, z4_proyectos.py) se copia del
# repo de verdad, para probar el caso (d) con el código real. Antes y después de CADA pasada se comprueba que el vigía no
# ha tocado el repo de juguete (HEAD, ramas, stash, índice y su fecha, status, .git/, packed-refs, objetos, __pycache__).
# Incluye los casos A a J y M1 de la revisión independiente del 2-ene-2027 (tarea-b-vigia-revision.md).
# Uso: TMPDIR=<carpeta> z4-claude-config-vigia-prueba.py [--deja]   (--deja: no borra la carpeta temporal)
# Salida: 0 si pasan todas; 1 si falla alguna. Con tope de memoria: bash -c 'ulimit -v 1200000; …' (como mucho 2
# procesos del vigía a la vez).
import datetime as D, fcntl, json, os, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
VIGIA = os.path.join(AQUI, 'z4-claude-config-vigia')
SCRIPTS_REALES = os.path.normpath(os.path.join(AQUI, '..', '..', 'scripts'))
T0 = D.datetime(2027, 1, 10, 9, 17)
BASE = tempfile.mkdtemp(prefix='z4-ccv-prueba-')
resultados, pasadas, tocado = [], [0], []

ENVOLTORIO = r'''
import importlib.machinery, importlib.util, os, sys
sys.dont_write_bytecode = True
l = importlib.machinery.SourceFileLoader('vigia', os.environ['PRUEBA_VIGIA'])
s = importlib.util.spec_from_loader('vigia', l); m = importlib.util.module_from_spec(s); l.exec_module(m)
if os.environ.get('PRUEBA_BANDEJA'):
    m.BANDEJA = os.environ['PRUEBA_BANDEJA']      # envia() de verdad, a una bandeja temporal y con un sudo falso
else:
    def envia(texto):
        print('[ENVIADO]\n' + texto + '\n[FIN]')
        return os.environ.get('PRUEBA_ENVIO_FALLA') != '1'
    m.envia = envia
if os.environ.get('PRUEBA_DUMP_FALLA'):
    def dump(*a, **k):
        raise OSError('disco lleno (simulado)')
    m.json.dump = dump
sys.exit(m.principal(sys.argv[1:]))
'''


def ts(dt):
    return dt.timestamp()


def hora(dt):
    return dt.isoformat(' ', 'minutes')


def sh(*args, cwd=None, env=None, ok=True, entrada=None):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})}, input=entrada)
    if ok and p.returncode:
        raise RuntimeError(f'{args}: {p.stderr}')
    return p.stdout


def fecha_git(dt):
    return {'GIT_AUTHOR_DATE': f'{int(ts(dt))} +0000', 'GIT_COMMITTER_DATE': f'{int(ts(dt))} +0000'}


def commit(repo, msg, dt, *ficheros):
    for f, contenido in ficheros:
        os.makedirs(os.path.dirname(os.path.join(repo, f)) or repo, exist_ok=True)
        with open(os.path.join(repo, f), 'w', encoding='utf-8') as g:
            g.write(contenido)
        sh('git', 'add', '--', f, cwd=repo)
    sh('git', 'commit', '-q', '-m', msg, cwd=repo, env=fecha_git(dt))


def escribe(ruta, contenido, dt):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as g:
        g.write(contenido)
    os.utime(ruta, (ts(dt), ts(dt)))


def entorno(j, extra=None, bin_dir='bin'):
    return {**os.environ, 'HOME': j.home, 'PRUEBA_VIGIA': VIGIA, 'PATH': f'{BASE}/{bin_dir}:{os.environ["PATH"]}',
            'PRUEBA_ENVIO_FALLA': '0', **(extra or {})}


class Juguete:
    """Un origin desnudo, un clon (el «claude-config» de juguete), un HOME falso y su carpeta de estado."""
    n = 0

    def __init__(self):
        Juguete.n += 1
        self.d = os.path.join(BASE, f'j{Juguete.n}')
        self.origin, self.repo, self.home = (os.path.join(self.d, x) for x in ('origin.git', 'repo', 'home'))
        self.estado = os.path.join(self.d, 'estado')
        os.makedirs(self.home)
        sh('git', 'init', '-q', '--bare', '-b', 'main', self.origin)
        sh('git', 'clone', '-q', self.origin, self.repo)
        for k, v in (('user.name', 'prueba'), ('user.email', 'prueba@ejemplo.invalid')):
            sh('git', 'config', k, v, cwd=self.repo)
        sh('git', 'checkout', '-q', '-b', 'main', cwd=self.repo)
        for x in ('z4_trozos.py', 'z4_proyectos.py'):
            os.makedirs(os.path.join(self.repo, 'scripts'), exist_ok=True)
            shutil.copy(os.path.join(SCRIPTS_REALES, x), os.path.join(self.repo, 'scripts', x))
            sh('git', 'add', '--', f'scripts/{x}', cwd=self.repo)
        with open(os.path.join(self.repo, '.servidor'), 'w') as g:
            g.write('srv\n')
        viejo = T0 - D.timedelta(days=10)
        commit(self.repo, 'inicio', viejo, ('.gitignore', '.servidor\n*.log\n__pycache__/\n'),
               ('srv/proyectos.txt', f'work {self.home}/work\n'), ('srv/work/claude/pendientes.md', 'uno\n'),
               ('README', 'hola\n'))
        sh('git', 'push', '-q', '-u', 'origin', 'main', cwd=self.repo)
        self.pend = os.path.join(self.home, 'work', '.claude', 'pendientes.md')
        escribe(self.pend, 'uno\n', viejo)

    def otro_clon(self):
        o = os.path.join(self.d, 'otro')
        if not os.path.isdir(o):
            sh('git', 'clone', '-q', self.origin, o)
            for k, v in (('user.name', 'otro'), ('user.email', 'otro@ejemplo.invalid')):
                sh('git', 'config', k, v, cwd=o)
        sh('git', 'pull', '-q', '--ff-only', cwd=o)
        return o

    def huella(self):
        """Lo que el vigía no debe cambiar nunca. El propio guion mira con --no-optional-locks (un «git status»
        normal reescribe el índice). Los objetos solo se comparan si no han cambiado las refs remotas (un fetch con
        algo nuevo trae objetos, y eso sí es del vigía)."""
        g = os.path.join(self.repo, '.git')
        refs = sh('git', 'for-each-ref', '--format=%(refname) %(objectname)', cwd=self.repo).splitlines()
        indice = os.path.join(g, 'index')
        pyc = [r for r, ds, _ in os.walk(self.repo) if '__pycache__' in ds and '/.git' not in r]
        return dict(head=sh('git', 'rev-parse', 'HEAD', cwd=self.repo, ok=False),
                    locales=[x for x in refs if not x.startswith('refs/remotes/')],
                    remotas=[x for x in refs if x.startswith('refs/remotes/')],
                    indice=(os.stat(indice).st_mtime_ns, open(indice, 'rb').read()) if os.path.exists(indice) else None,
                    status=subprocess.run(['git', '--no-optional-locks', 'status', '--porcelain', '-z', '-uall'],
                                          cwd=self.repo, capture_output=True).stdout,     # bytes: hay nombres que no son UTF-8
                    git_dir=sorted(os.listdir(g)),
                    packed=open(os.path.join(g, 'packed-refs'), 'rb').read() if os.path.exists(os.path.join(g, 'packed-refs')) else None,
                    objetos=sh('git', 'count-objects', '-v', cwd=self.repo), pycache=pyc)

    def comprueba(self, antes, despues, que):
        pasadas[0] += 1
        cambia = [k for k in antes if k not in ('objetos', 'remotas') and antes[k] != despues[k]]
        if antes['remotas'] == despues['remotas'] and antes['objetos'] != despues['objetos']:
            cambia.append('objetos')
        if cambia:
            tocado.append(f'{que}: {cambia}')

    def corre(self, dt, *extra, falla_envio=False, estado=True, env=None, bin_dir='bin'):
        args = ['--repo', self.repo, '--ahora', hora(dt)] + (['--estado', self.estado] if estado else []) + list(extra)
        e = entorno(self, {'PRUEBA_ENVIO_FALLA': '1' if falla_envio else '0', **(env or {})}, bin_dir)
        antes = self.huella()
        p = subprocess.run([sys.executable, '-I', '-c', ENVOLTORIO, *args], capture_output=True, text=True, env=e, timeout=600)
        self.comprueba(antes, self.huella(), f'{self.d} {hora(dt)} {extra}')
        return Resultado(p)

    def cli(self, *args):
        """El script de verdad, sin envoltorio (solo --simula o errores de uso)."""
        antes = self.huella()
        p = subprocess.run([VIGIA, *args], capture_output=True, text=True, env=entorno(self))
        self.comprueba(antes, self.huella(), f'{self.d} cli {args}')
        return Resultado(p)

    def lee_estado(self):
        with open(os.path.join(self.estado, 'estado.json'), encoding='utf-8') as f:
            return json.load(f)


class Resultado:
    def __init__(self, p):
        self.rc, self.out, self.err = p.returncode, p.stdout, p.stderr
        self.enviados = [b.split('\n[FIN]')[0] for b in p.stdout.split('[ENVIADO]\n')[1:]]

    def __repr__(self):
        return f'rc={self.rc}\n--- stdout\n{self.out}--- stderr\n{self.err}'


def caso(nombre, bien, r=None):
    resultados.append((nombre, bool(bien)))
    print(f'{"OK   " if bien else "FALLA"} {nombre}')
    if not bien and r is not None:
        print('      ' + str(r).replace('\n', '\n      '))


def mensaje_de(r):
    return r.enviados[0] if r.enviados else ''


def por_dia(j, dias, antes_de_cada=None, hora0=T0):
    envios, rs = [], []
    for d in range(dias):
        t = hora0 + D.timedelta(days=d)
        if antes_de_cada:
            antes_de_cada(d, t)
        r = j.corre(t)
        envios.append(len(r.enviados))
        rs.append(r)
    return envios, rs


def prueba_secuencia():
    print('\n== Secuencia: silencio, aviso, silencio, recordatorio, algo nuevo, (c) y (d), encoger, vaciar')
    j = Juguete()
    r = j.corre(T0)
    caso('repo limpio → silencio (rc 0, sin envío)', r.rc == 0 and not r.enviados, r)
    commit(j.repo, 'feat: cambio local sin subir', T0 - D.timedelta(hours=2), ('nuevo.md', 'x\n'))
    r = j.corre(T0)
    caso('commit local de hace 2 h → silencio', r.rc == 0 and not r.enviados, r)
    r = j.corre(T0 + D.timedelta(days=1))
    m = mensaje_de(r)
    caso('el mismo commit a las 26 h → aviso', r.rc == 0 and len(r.enviados) == 1 and '1 commit local que no está en GitHub' in m
         and 'feat: cambio local sin subir' in m and 'Rama separada de GitHub: 1 commit propio y 0 por traer' in m
         and m.startswith('claude-config (el respaldo de Claude en GitHub) tiene cosas sin subir'), r)
    caso('el aviso lleva la orden para verlo entero', 'z4-claude-config-vigia --simula' in m, r)
    r = j.corre(T0 + D.timedelta(days=2))
    caso('nada nuevo al día siguiente → silencio', r.rc == 0 and not r.enviados, r)
    r = j.corre(T0 + D.timedelta(days=3, hours=-1))
    caso('nada nuevo a los 2 días (y 23 h) → silencio', r.rc == 0 and not r.enviados, r)
    r = j.corre(T0 + D.timedelta(days=4))
    caso('a los 3 días del aviso → recordatorio con la lista actual', r.rc == 0 and len(r.enviados) == 1 and
         mensaje_de(r).startswith('Recordatorio (último aviso el 11/01 09:17)') and 'feat: cambio local' in mensaje_de(r), r)
    r = j.corre(T0 + D.timedelta(days=5))
    caso('al día siguiente del recordatorio → silencio', r.rc == 0 and not r.enviados, r)

    t5 = T0 + D.timedelta(days=5, hours=1)
    escribe(os.path.join(j.repo, 'carpeta con espacio', 'ñandú ó.md'), 'a\n', T0 - D.timedelta(days=3))
    escribe(os.path.join(j.repo, 'reciente.txt'), 'b\n', t5 - D.timedelta(hours=1))
    escribe(os.path.join(j.repo, 'viejo.log'), 'c\n', T0 - D.timedelta(days=9))
    r = j.corre(t5)
    m = mensaje_de(r)
    caso('aparece algo nuevo de más de 24 h (fichero sin seguimiento) → aviso, no recordatorio', r.rc == 0 and
         len(r.enviados) == 1 and not m.startswith('Recordatorio') and '1 sin seguimiento' in m, r)
    caso('nombre con espacios y tildes, tal cual', 'carpeta con espacio/ñandú ó.md (sin seguimiento, en el repo)' in m, r)
    caso('fichero sin seguimiento reciente → no sale', 'reciente.txt' not in m, r)
    caso('fichero ignorado (*.log) viejo → no sale', 'viejo.log' not in m, r)
    caso('lo más antiguo primero (el fichero del 07/01 antes que el commit del 10/01)',
         0 <= m.find('ñandú') < m.find('feat: cambio local'), r)
    os.remove(os.path.join(j.repo, 'reciente.txt'))

    t6 = T0 + D.timedelta(days=6)
    escribe(os.path.join(j.repo, 'README'), 'hola cambiado\n', T0 - D.timedelta(days=2))
    escribe(os.path.join(j.repo, 'preparado.txt'), 'p\n', T0 - D.timedelta(days=2))
    sh('git', 'add', '--', 'preparado.txt', cwd=j.repo)
    os.utime(os.path.join(j.repo, 'preparado.txt'), (ts(T0 - D.timedelta(days=2)),) * 2)
    r = j.corre(t6)
    m = mensaje_de(r)
    caso('modificado y preparado viejos → aviso con los dos', len(r.enviados) == 1 and
         'Ficheros del repo sin commit: 1 sin seguimiento, 1 modificado, 1 preparado' in m and 'README (modificado' in m
         and 'preparado.txt (preparado' in m, r)

    escribe(j.pend, 'uno\nlínea nueva de una sesión\n', t6 - D.timedelta(hours=1))
    r = j.corre(t6 + D.timedelta(minutes=5))
    caso('(d) trozo en un fichero del servidor de hace 1 h → silencio', r.rc == 0 and not r.enviados, r)
    r = j.corre(t6 + D.timedelta(days=1))
    m = mensaje_de(r)
    caso('(d) el mismo trozo a las 25 h → aviso con la ruta del servidor', len(r.enviados) == 1 and
         '1 trozo sin subir en 1 fichero del servidor' in m and '~/work/.claude/pendientes.md (1 trozo sin subir)' in m, r)
    caso('el aviso no lleva contenido de ficheros', 'línea nueva de una sesión' not in m and 'hola cambiado' not in m, r)

    sh('git', 'rm', '-q', '--cached', '--', 'preparado.txt', cwd=j.repo)
    os.remove(os.path.join(j.repo, 'preparado.txt'))
    r = j.corre(t6 + D.timedelta(days=1, hours=2))
    caso('encoge (se arregla una parte) → silencio', r.rc == 0 and not r.enviados and
         'fichero:preparado.txt' not in j.lee_estado()['avisado'] and 'fichero:preparado.txt' not in j.lee_estado()['visto'], r)

    os.remove(os.path.join(j.repo, 'carpeta con espacio', 'ñandú ó.md'))
    shutil.copy(j.pend, os.path.join(j.repo, 'srv/work/claude/pendientes.md'))
    sh('git', 'add', '-A', cwd=j.repo)
    sh('git', 'commit', '-q', '-m', 'arreglo', cwd=j.repo, env=fecha_git(t6))
    sh('git', 'push', '-q', cwd=j.repo)
    r = j.corre(t6 + D.timedelta(days=2))
    e = j.lee_estado()
    caso('todo subido → silencio y olvida el último aviso y lo visto', r.rc == 0 and not r.enviados and e['avisado'] == []
         and e['ultimo_envio'] is None and e['visto'] == {}, r)
    escribe(os.path.join(j.repo, 'otro viejo.md'), 'z\n', T0)
    r = j.corre(t6 + D.timedelta(days=2, hours=1))
    caso('vuelve a haber algo tras vaciarse → aviso nuevo (mismo día)', len(r.enviados) == 1 and
         'otro viejo.md' in mensaje_de(r), r)


def prueba_rama():
    print('\n== Rama separada')
    j = Juguete()
    t = T0 - D.timedelta(days=3)
    commit(j.repo, 'commit original', t, ('a.md', 'igual\n'))
    o = j.otro_clon()
    commit(o, 'el mismo cambio rehecho (otro hash)', t + D.timedelta(minutes=1), ('a.md', 'igual\n'))
    sh('git', 'push', '-q', cwd=o)
    r = j.corre(T0)
    m = mensaje_de(r)
    caso('commit ya subido con otro hash (el caso del 18 al 29-dic) → rama separada 1/1, sin «commit que no está»',
         len(r.enviados) == 1 and 'Rama separada de GitHub: 1 commit propio y 1 por traer' in m and
         'no está en GitHub' not in m, r)
    j2 = Juguete()
    o2 = j2.otro_clon()
    commit(o2, 'subido desde otro sitio, reciente', T0 - D.timedelta(hours=3), ('b.md', 'b\n'))
    sh('git', 'push', '-q', cwd=o2)
    envios, rs = por_dia(j2, 3)
    caso(f'solo por traer: cuenta desde que se ve → avisos por día {envios} (esperado [0, 0, 1])', envios == [0, 0, 1], rs[-1])
    caso('cabecera sin «sin subir» cuando solo hay «por traer» (B3)', mensaje_de(rs[2]).startswith(
        'claude-config (el respaldo de Claude en GitHub) lleva más de 24 h sin traer lo último de GitHub.') and
         'sin subir' not in mensaje_de(rs[2]) and '0 commits propios y 1 por traer' in mensaje_de(rs[2]), rs[2])


def prueba_fallo_fetch():
    print('\n== fetch que falla (origin inexistente), HEAD suelto y z4_trozos que falla')
    j = Juguete()
    sh('git', 'remote', 'set-url', 'origin', os.path.join(j.d, 'no-existe.git'), cwd=j.repo)
    r = j.corre(T0)
    caso('falla el fetch (0 h) → rc 1, línea en stderr, sin envío', r.rc == 1 and 'no he podido mirar' in r.err
         and not r.enviados, r)
    r = j.corre(T0 + D.timedelta(days=1))
    caso('sigue fallando a las 24 h → rc 1, sin envío', r.rc == 1 and not r.enviados, r)
    r = j.corre(T0 + D.timedelta(days=2, seconds=-30))
    caso('tercera pasada diaria (48 h menos 30 s) → aviso de fallo', r.rc == 1 and len(r.enviados) == 1 and
         mensaje_de(r).startswith('No puedo mirar claude-config') and 'desde el 10/01 09:17' in mensaje_de(r), r)
    r = j.corre(T0 + D.timedelta(days=2, hours=3))
    caso('mismo día → no repite el aviso de fallo', r.rc == 1 and not r.enviados, r)
    r = j.corre(T0 + D.timedelta(days=3))
    caso('al día siguiente → otro aviso de fallo', r.rc == 1 and len(r.enviados) == 1, r)
    sh('git', 'remote', 'set-url', 'origin', j.origin, cwd=j.repo)
    r = j.corre(T0 + D.timedelta(days=3, hours=1))
    e = j.lee_estado()
    caso('vuelve a poder mirar → rc 0, olvida el fallo', r.rc == 0 and not r.enviados and 'fallo_desde' not in e
         and 'fallo_avisado' not in e, r)
    sh('git', 'remote', 'set-url', 'origin', os.path.join(j.d, 'no-existe.git'), cwd=j.repo)
    r = j.corre(T0 + D.timedelta(days=4))
    caso('falla otra vez → cuenta desde cero, sin aviso', r.rc == 1 and not r.enviados, r)
    j2 = Juguete()
    sh('git', 'checkout', '-q', '--detach', cwd=j2.repo)
    r = j2.corre(T0)
    caso('sin rama de seguimiento (HEAD suelto, sin rebase) → rc 1, no calla', r.rc == 1 and 'no he podido mirar' in r.err, r)
    j3 = Juguete()
    os.remove(os.path.join(j3.repo, 'scripts', 'z4_trozos.py'))
    escribe(os.path.join(j3.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
    r = j3.corre(T0)
    m = mensaje_de(r)
    caso('sin z4_trozos.py → rc 1, no se pierden (a)-(c): avisa del fichero y dice que no ha mirado los trozos (B5)',
         r.rc == 1 and 'no he podido mirar los trozos' in r.err and 'no encuentro' in r.err and len(r.enviados) == 1 and
         'viejo.md (sin seguimiento' in m and 'No he podido mirar:\n• los trozos de sync.sh' in m, r)
    j4 = Juguete()       # sin z4_trozos.py y con el árbol limpio (borrado con commit subido): solo falla (d)
    sh('git', 'rm', '-q', '--', 'scripts/z4_trozos.py', cwd=j4.repo)
    sh('git', 'commit', '-q', '-m', 'quita z4_trozos', cwd=j4.repo, env=fecha_git(T0 - D.timedelta(days=5)))
    sh('git', 'push', '-q', cwd=j4.repo)
    envios, rs = por_dia(j4, 3)
    caso(f'solo falla z4_trozos (nada más) → lo avisa como cosa a las 48 h: avisos por día {envios} (esperado [0, 0, 1])',
         envios == [0, 0, 1] and all(r.rc == 1 for r in rs) and 'No he podido mirar:' in mensaje_de(rs[2]), rs[2])


def prueba_estado():
    print('\n== Estado ausente, corrupto o de otro tipo; envío que falla')
    for nombre, contenido in (('corrupto', '{no es json'), ('de otro tipo', '[1, 2]'),
                              ('con fecha rara', '{"avisado": [], "ultimo_envio": "ayer"}'),
                              ('con «visto» raro', '{"avisado": [], "visto": {"x": "ayer"}}')):
        j = Juguete()
        escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
        os.makedirs(j.estado)
        with open(os.path.join(j.estado, 'estado.json'), 'w') as f:
            f.write(contenido)
        r = j.corre(T0)
        caso(f'estado {nombre} → lo dice, avisa y lo rehace', r.rc == 0 and 'estado ilegible' in r.err and
             len(r.enviados) == 1 and j.lee_estado()['avisado'] == ['fichero:viejo.md'], r)
    j = Juguete()
    escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
    r = j.corre(T0)
    caso('estado ausente → avisa y lo crea', r.rc == 0 and len(r.enviados) == 1 and
         os.path.isfile(os.path.join(j.estado, 'estado.json')), r)
    caso('no quedan ficheros temporales del estado', sorted(os.listdir(j.estado)) == ['cerrojo', 'estado.json'])
    j = Juguete()
    escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
    r = j.corre(T0, falla_envio=True)
    caso('envío que falla → rc 1 y no lo da por avisado', r.rc == 1 and j.lee_estado().get('avisado') == [], r)
    r = j.corre(T0 + D.timedelta(hours=1))
    caso('la pasada siguiente lo vuelve a enviar', r.rc == 0 and len(r.enviados) == 1, r)


def prueba_concurrencia():
    print('\n== Dos ejecuciones a la vez')
    j = Juguete()
    escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
    os.makedirs(j.estado)
    with open(os.path.join(j.estado, 'cerrojo'), 'w') as c:
        fcntl.flock(c, fcntl.LOCK_EX)
        r = j.corre(T0)
    caso('con otra en marcha (cerrojo tomado) → rc 3, no hace nada', r.rc == 3 and 'otra ejecución' in r.err and
         not r.enviados and not os.path.exists(os.path.join(j.estado, 'estado.json')), r)
    args = ['--repo', j.repo, '--ahora', hora(T0), '--estado', j.estado]
    ps = [subprocess.Popen([sys.executable, '-I', '-c', ENVOLTORIO, *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           text=True, env=entorno(j)) for _ in range(2)]
    salidas = [(p.wait(timeout=600), p.stdout.read(), p.stderr.read()) for p in ps]
    envios = sum(o.count('[ENVIADO]') for _, o, _ in salidas)
    caso(f'dos lanzadas a la vez → un solo aviso (rc {[s[0] for s in salidas]})', envios == 1 and
         all(s[0] in (0, 3) for s in salidas), salidas)


def prueba_lista_larga():
    print('\n== Más de 10 cosas')
    j = Juguete()
    for i in range(12):
        escribe(os.path.join(j.repo, f'f{i:02d}.md'), 'x\n', T0 - D.timedelta(days=2 + i))
    r = j.corre(T0)
    m = mensaje_de(r)
    lineas = [x for x in m.splitlines() if x.startswith('• f')]
    caso('12 ficheros → 10 en la lista, del más antiguo al más nuevo, y «… y 2 más»', len(lineas) == 10 and
         lineas[0].startswith('• f11.md') and lineas[-1].startswith('• f02.md') and '• … y 2 más' in m
         and '13 días' in lineas[0], r)
    caso('mensaje por debajo de 4000 caracteres', len(m) < 4000, r)


def prueba_cli():
    print('\n== Línea de órdenes (el script de verdad, sin envoltorio)')
    j = Juguete()
    escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
    r = j.cli('--simula', '--repo', j.repo, '--ahora', hora(T0))
    caso('--simula → dice qué enviaría y el detalle, rc 0', r.rc == 0 and 'Hoy enviaría un aviso' in r.out and
         'detalle completo (1 cosas' in r.out, r)
    caso('--simula no crea estado', not os.path.exists(os.path.join(j.home, '.local')))
    for args in (['--repo', j.repo], ['--ahora', hora(T0)], ['--nada'], ['--repo']):
        r = j.cli(*args)
        caso(f'uso incorrecto {[a.replace(BASE, "<tmp>") for a in args]} → rc 2', r.rc == 2 and 'Uso:' in r.err, r)
    r = j.cli('--simula', '--repo', j.repo, '--ahora', 'mañana')
    caso('--ahora ilegible → rc 2', r.rc == 2, r)


# ---- Casos de la revisión independiente (tarea-b-vigia-revision.md) ----

def prueba_a_trozo_en_fichero_activo():
    print('\n== A (G1). Trozo viejo en un fichero que otra sesión toca cada día')
    j = Juguete()
    escribe(j.pend, 'uno\nTROZO HUERFANO\n', T0 - D.timedelta(days=6))
    envios, rs = por_dia(j, 7, lambda d, t: os.utime(j.pend, (ts(t - D.timedelta(hours=1)),) * 2))
    caso(f'A: fichero editado cada mañana → avisos por día {envios} (esperado [0, 1, 0, 0, 1, 0, 0]: aviso y recordatorio)',
         envios == [0, 1, 0, 0, 1, 0, 0] and 'pendientes.md (1 trozo sin subir)' in mensaje_de(rs[1]), rs[1])


def prueba_b_parpadeo():
    print('\n== B (M3). Fichero viejo que se edita a días alternos')
    j = Juguete()
    f = os.path.join(j.repo, 'borrador.md')
    escribe(f, 'x\n', T0 - D.timedelta(days=5))
    envios, _ = por_dia(j, 8, lambda d, t: d % 2 == 1 and os.utime(f, (ts(t - D.timedelta(hours=10)),) * 2))
    caso(f'B: un solo problema, editado a días alternos → avisos por día {envios} (esperado [1, 0, 0, 1, 0, 0, 1, 0])',
         envios == [1, 0, 0, 1, 0, 0, 1, 0])


def prueba_c_global_saltado():
    print('\n== C (G2). Cambio local en un fichero global/ que trozos() no lista como trozo')
    for nombre, base, esperado in (('sin .git/z4-base', None, [0, 1]), ('base igual a GitHub', 'igual', [1, 0]),
                                   ('base distinta (otro servidor cambió)', 'otra', [0, 1])):
        j = Juguete()
        commit(j.repo, 'global', T0 - D.timedelta(days=9), ('global/CLAUDE.md', 'regla\n'))
        sh('git', 'push', '-q', cwd=j.repo)
        escribe(os.path.join(j.home, '.claude', 'CLAUDE.md'), 'regla\nregla nueva sin subir\n', T0 - D.timedelta(days=3))
        if base:
            escribe(os.path.join(j.repo, '.git', 'z4-base', 'CLAUDE.md'), 'regla\n' if base == 'igual' else 'antes\n', T0)
        r1, r2 = j.corre(T0), j.corre(T0 + D.timedelta(days=2))
        envios = [len(r1.enviados), len(r2.enviados)]
        m = mensaje_de(r2) or mensaje_de(r1)
        bien = envios == esperado and (('global/CLAUDE.md ha cambiado en otro servidor' in m) if base != 'igual'
                                       else '~/.claude/CLAUDE.md (1 trozo sin subir)' in m)
        caso(f'C ({nombre}): avisos a las 0 h y a las 48 h {envios} (esperado {esperado})', bien, r2 if base != 'igual' else r1)


def prueba_d_nombre_no_utf8():
    print('\n== D (M2). Fichero sin seguimiento con nombre que no es UTF-8')
    j = Juguete()
    ruta = os.path.join(os.fsencode(j.repo), b'mal\xff.md')
    with open(ruta, 'wb') as g:
        g.write(b'x\n')
    os.utime(ruta, (ts(T0 - D.timedelta(days=2)),) * 2)
    rs = [j.corre(T0 + D.timedelta(days=d)) for d in range(3)]
    caso(f'D: 3 pasadas diarias → rc {[r.rc for r in rs]}, envíos {[len(r.enviados) for r in rs]} '
         f'(esperado [0, 0, 0] y [1, 0, 0])', [r.rc for r in rs] == [0, 0, 0] and [len(r.enviados) for r in rs] == [1, 0, 0]
         and 'mal\ufffd.md (sin seguimiento' in mensaje_de(rs[0]), rs[0])
    caso(f'D: sin .tmp en la carpeta de estado ({sorted(os.listdir(j.estado))})',
         sorted(os.listdir(j.estado)) == ['cerrojo', 'estado.json'])
    antes = open(os.path.join(j.estado, 'estado.json'), 'rb').read()
    r = j.corre(T0 + D.timedelta(days=3), env={'PRUEBA_DUMP_FALLA': '1'})
    caso(f'M2: si falla el guardado → rc {r.rc}, sin .tmp y el estado anterior intacto',
         r.rc != 0 and 'disco lleno' in r.err and sorted(os.listdir(j.estado)) == ['cerrojo', 'estado.json'] and
         open(os.path.join(j.estado, 'estado.json'), 'rb').read() == antes, r)


def prueba_e_m1_mantenimiento():
    print('\n== E / M1. ¿El fetch lanza mantenimiento o gc automático?')
    def prepara():
        j = Juguete()
        for k, v in (('gc.auto', '50'), ('gc.autoDetach', 'false'), ('maintenance.autoDetach', 'false')):
            sh('git', 'config', k, v, cwd=j.repo)
        d = os.path.join(j.d, 'blobs')
        os.makedirs(d)
        rutas = []
        for i in range(3000):
            p = os.path.join(d, str(i))
            with open(p, 'w') as g:
                g.write(f'{i}\n')
            rutas.append(p)
        sh('git', 'hash-object', '-w', '--stdin-paths', cwd=j.repo, entrada='\n'.join(rutas))
        return j
    # Órdenes que lanzaría el mantenimiento (no vale buscar «maintenance» a secas: sale en «--no-auto-maintenance»).
    palabras = ('maintenance run', 'git gc', 'pack-refs', 'repack')
    j = prepara()
    antes = sh('git', 'count-objects', cwd=j.repo).strip()
    traza = os.path.join(j.d, 'traza.txt')
    r = j.corre(T0, env={'GIT_TRACE': traza})
    despues = sh('git', 'count-objects', cwd=j.repo).strip()
    lineas = [x for x in open(traza, errors='replace').read().splitlines() if any(p in x for p in palabras)]
    caso(f'M1: el fetch del vigía no lanza mantenimiento (GIT_TRACE: {len(lineas)} líneas) ni empaqueta '
         f'(objetos «{antes}» → «{despues}»)', r.rc == 0 and not lineas and antes == despues, '\n'.join(lineas[:5]) or r)
    c = prepara()
    traza = os.path.join(c.d, 'traza.txt')
    antes = sh('git', 'count-objects', cwd=c.repo).strip()
    sh('git', 'fetch', '--quiet', '--no-write-fetch-head', 'origin', cwd=c.repo, env={'GIT_TRACE': traza})
    despues = sh('git', 'count-objects', cwd=c.repo).strip()
    lineas = [x for x in open(traza, errors='replace').read().splitlines() if any(p in x for p in palabras)]
    caso(f'M1 (control, fetch sin --no-auto-maintenance): sí lanza mantenimiento ({len(lineas)} líneas; objetos '
         f'«{antes}» → «{despues}»)', bool(lineas) and antes != despues)


def prueba_f_envio_real():
    print('\n== F. envia() de verdad, con bandeja temporal y sudo falso propio')
    os.makedirs(f'{BASE}/bin-f')
    with open(f'{BASE}/bin-f/sudo', 'w') as f:
        f.write(f'#!/bin/sh\necho "$*" >> {BASE}/sudo-f.log\nexit ${{FALSO_RC:-99}}\n')
    os.chmod(f'{BASE}/bin-f/sudo', 0o755)
    j = Juguete()
    escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=2))
    band = os.path.join(j.d, 'bandeja')
    os.makedirs(band)
    r = j.corre(T0, env={'PRUEBA_BANDEJA': band, 'FALSO_RC': '5'}, bin_dir='bin-f')
    caso(f'F1: z4-telegram-enviar sale con 5 («no sé si ha llegado») → rc {r.rc}, no lo da por avisado',
         r.rc == 1 and not j.lee_estado().get('avisado') and 'salida 5' in r.err, r)
    r = j.corre(T0 + D.timedelta(hours=1), env={'PRUEBA_BANDEJA': band, 'FALSO_RC': '0'}, bin_dir='bin-f')
    caso(f'F2: luego sale con 0 → rc {r.rc}, avisado', r.rc == 0 and j.lee_estado().get('avisado') == ['fichero:viejo.md'], r)
    llamadas = open(f'{BASE}/sudo-f.log').read().replace(band, '<bandeja>').strip().splitlines()
    ficha = open(os.path.join(band, '20270102-1815-claude-config-vigia.md')).read()
    modos = {oct(os.stat(os.path.join(band, x)).st_mode & 0o777) for x in os.listdir(band)}
    caso(f'F3: argumentos de sudo, ficha al General y modos 664 ({llamadas[0][:100]}…)', len(llamadas) == 2 and
         all(x.startswith('-n -u tg_puerta /usr/local/bin/z4-telegram-enviar 20270102-1815-claude-config-vigia <bandeja>/')
             for x in llamadas) and 'chat_id: -1005910514077\n' in ficha and 'thread_id' not in ficha and modos == {'0o664'})


def prueba_g_por_traer_viejo():
    print('\n== G (B2). Otro sitio sube un commit con fecha de hace 3 días')
    j = Juguete()
    o = j.otro_clon()
    commit(o, 'commit viejo subido ahora', T0 - D.timedelta(days=3), ('g.md', 'g\n'))
    sh('git', 'push', '-q', cwd=o)
    envios, _ = por_dia(j, 3)
    caso(f'G: recién traído no cuenta como viejo → avisos por día {envios} (esperado [0, 0, 1])', envios == [0, 0, 1])


def prueba_h_renombrado_arbol():
    print('\n== H (B1). Renombrado en el árbol (intent-to-add) con status -z')
    j = Juguete()
    commit(j.repo, 'fichero largo', T0 - D.timedelta(days=5), ('nombre-viejo-largo.md', 'contenido igual\n' * 5))
    sh('git', 'push', '-q', cwd=j.repo)
    os.rename(os.path.join(j.repo, 'nombre-viejo-largo.md'), os.path.join(j.repo, 'nuevo.md'))
    sh('git', 'add', '-N', 'nuevo.md', cwd=j.repo)
    os.utime(os.path.join(j.repo, 'nuevo.md'), (ts(T0 - D.timedelta(days=2)),) * 2)
    st = sh('git', '--no-optional-locks', 'status', '--porcelain', '-z', '-uall', cwd=j.repo)
    r = j.corre(T0, '--simula')
    filas = [x for x in r.out.splitlines() if 'en el repo' in x and x.startswith('• ')]
    caso(f'H: status {st!r} → una sola cosa, «nuevo.md», sin rutas inventadas', st.startswith(' R nuevo.md\0') and
         filas == ['• nuevo.md (modificado, en el repo): 2 días'], r)


def prueba_i_stash():
    print('\n== I (G3). Cambios que se quedan en el stash')
    j = Juguete()
    escribe(os.path.join(j.repo, 'README'), 'cambio sin subir\n', T0 - D.timedelta(days=3))
    sh('git', 'stash', '-q', cwd=j.repo, env=fecha_git(T0 - D.timedelta(days=3)))
    r = j.corre(T0)
    m = mensaje_de(r)
    caso('I: stash de hace 3 días con el árbol limpio → aviso', len(r.enviados) == 1 and
         '1 cambio guardado en el stash' in m and 'stash «' in m and '(stash@{0}): 3 días' in m, r)


def prueba_j_reloj_atras():
    print('\n== J. Reloj que salta hacia atrás tras un aviso')
    j = Juguete()
    escribe(os.path.join(j.repo, 'viejo.md'), 'v\n', T0 - D.timedelta(days=9))
    rs = [j.corre(T0), j.corre(T0 - D.timedelta(days=2)), j.corre(T0 + D.timedelta(days=3))]
    envios = [len(r.enviados) for r in rs]
    caso(f'J: aviso, reloj 2 días atrás, +3 días → avisos {envios} (esperado [1, 0, 1])', envios == [1, 0, 1])


def prueba_a_medias():
    print('\n== G3. Rebase y merge a medias')
    for que, orden, marca, rc in (('rebase', ('rebase', 'origin/main'), 'rebase-merge', 1),
                                  ('merge', ('merge', '-q', '--no-edit', 'origin/main'), 'MERGE_HEAD', 0)):
        j = Juguete()
        commit(j.repo, 'cambio local', T0 - D.timedelta(days=3), ('README', 'local\n'))
        o = j.otro_clon()
        commit(o, 'cambio remoto', T0 - D.timedelta(days=3), ('README', 'remoto\n'))
        sh('git', 'push', '-q', cwd=o)
        sh('git', 'fetch', '-q', cwd=j.repo)
        sh('git', *orden, cwd=j.repo, ok=False, env=fecha_git(T0 - D.timedelta(days=2)))
        p = os.path.join(j.repo, '.git', marca)
        os.utime(p, (ts(T0 - D.timedelta(days=2)),) * 2)
        r = j.corre(T0)
        m = mensaje_de(r)
        extra = ('No he podido mirar:\n• commits, rama y trozos' in m) if que == 'rebase' else ('Rama separada' in m)
        caso(f'{que} a medias de hace 2 días → rc {r.rc} (esperado {rc}), aviso «{que} a medias ({marca})»',
             os.path.exists(p) and r.rc == rc and len(r.enviados) == 1 and f'Hay un {que} a medias ({marca}) en el repo' in m
             and extra, r)


def main():
    os.makedirs(f'{BASE}/bin')
    with open(f'{BASE}/bin/sudo', 'w') as f:
        f.write(f'#!/bin/sh\necho "SUDO FALSO: $*" >> {BASE}/sudo.log\nexit 99\n')
    os.chmod(f'{BASE}/bin/sudo', 0o755)
    print(f'Carpeta de prueba: {BASE}')
    try:
        for p in (prueba_secuencia, prueba_rama, prueba_fallo_fetch, prueba_estado, prueba_concurrencia,
                  prueba_lista_larga, prueba_cli, prueba_a_trozo_en_fichero_activo, prueba_b_parpadeo,
                  prueba_c_global_saltado, prueba_d_nombre_no_utf8, prueba_e_m1_mantenimiento, prueba_f_envio_real,
                  prueba_g_por_traer_viejo, prueba_h_renombrado_arbol, prueba_i_stash, prueba_j_reloj_atras,
                  prueba_a_medias):
            try:
                p()
            except Exception as x:
                caso(f'{p.__name__}: EXCEPCIÓN {type(x).__name__}: {x}', False)
        caso('nadie ha intentado enviar de verdad (sudo falso general sin llamadas)', not os.path.exists(f'{BASE}/sudo.log'))
        caso(f'el vigía no ha tocado el repo en ninguna de las {pasadas[0]} pasadas', not tocado, '\n'.join(tocado))
    finally:
        if '--deja' not in sys.argv:
            shutil.rmtree(BASE, ignore_errors=True)
    mal = [n for n, b in resultados if not b]
    print(f'\n{len(resultados) - len(mal)} de {len(resultados)} pruebas bien' + (f'; fallan: {mal}' if mal else ''))
    return 1 if mal else 0


if __name__ == '__main__':
    sys.exit(main())
