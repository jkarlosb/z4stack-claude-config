#!/usr/bin/python3 -I
# z4-soporte-vigia-prueba.py — prueba del vigía de soporte@ con todas las órdenes externas simuladas (20-dic-2026).
# No lee Gmail, no llama a claude -p, no envía nada a Telegram ni abre tareas: tmux, z4-tarea, z4-telegram-enviar,
# systemd-run y el clasificador son falsos, y la bandeja y el estado van a una carpeta temporal que se borra al final.
# Uso: python3 -I z4-soporte-vigia-prueba.py [ruta del vigía]   (por defecto, el de esta misma carpeta). Sale 0 si todo pasa.
import base64, datetime as _dt, email.message, importlib.machinery, importlib.util, json, os, shutil, sys, tempfile, types

AQUI = os.path.dirname(os.path.abspath(__file__))
VIGIA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'z4-soporte-vigia')
TMP = tempfile.mkdtemp(prefix='z4-soporte-prueba-')
os.environ['Z4_SOPORTE_CONF'] = os.path.join(TMP, 'conf'); os.environ['Z4_SOPORTE_ESTADO'] = os.path.join(TMP, 'estado')
os.environ.pop('INVOCATION_ID', None)
for d in ('conf', 'estado', 'bandeja'): os.makedirs(os.path.join(TMP, d))
with open(os.path.join(TMP, 'conf', 'clientes.txt'), 'w') as f: f.write('@prnoticias\\.com$\tPR\tvip\n')

cargador = importlib.machinery.SourceFileLoader('vigia', VIGIA)
v = importlib.util.module_from_spec(importlib.util.spec_from_loader('vigia', cargador)); cargador.exec_module(v)
v.BANDEJA = os.path.join(TMP, 'bandeja')
B = v.BANDEJA

# --- Reloj controlado: cada tarea nueva lleva un minuto distinto ---------------------------------------------------
class Reloj(_dt.datetime):
    ahora = _dt.datetime(2026, 12, 21, 10, 0)
    @classmethod
    def now(cls, tz=None): return cls.ahora
v.datetime = types.SimpleNamespace(datetime=Reloj, timedelta=_dt.timedelta, time=_dt.time)
def minuto(m): Reloj.ahora = _dt.datetime(2026, 12, 21, 10, m)

# --- Órdenes externas falsas ---------------------------------------------------------------------------------------
VIVAS, LLAMADAS, REGISTRO = set(), [], []
class R:
    def __init__(self, rc=0, out='', err=''): self.returncode, self.stdout, self.stderr = rc, out, err
def run(cmd, **kw):
    LLAMADAS.append(list(cmd))
    c = cmd[cmd.index('/usr/local/bin/z4-tarea'):] if '/usr/local/bin/z4-tarea' in cmd else cmd
    if c[0] == 'tmux': return R(0 if c[-1][4:] in VIVAS else 1)                    # has-session -t =tg-<tarea>
    if c[0] == '/usr/local/bin/z4-tarea':
        orden, t = c[1], c[2]
        if orden == 'nueva': VIVAS.add(t); return R(0, f'Abierta: tg-{t}')
        if orden == 'mensaje':
            if t in VIVAS: return R(0, f'Avisada: tg-{t}')
            if os.path.exists(f'{B}/{t}.pausa') and not os.path.exists(f'{B}/{t}-cierre.md'):
                os.remove(f'{B}/{t}.pausa'); VIVAS.add(t); return R(0, f'Reabierta: tg-{t}')
            return R(4, '', f'z4-tarea: tg-{t} no está abierta; usa nueva')
    if 'z4-telegram-enviar' in ' '.join(cmd): return R(0)
    raise AssertionError(f'orden inesperada: {cmd}')
v.subprocess = types.SimpleNamespace(run=run)
v.apunta = lambda t: REGISTRO.append(t)
CLAS = {}
def clasifica(c, cliente, vip):
    u, p = CLAS.get(c['asunto'], (True, True))
    return {'urgente': u, 'muy_grave': False, 'pide_respuesta': p, 'motivo': 'prueba', 'resumen': 'resumen de prueba',
            'respuesta': 'respuesta de prueba' if u else ''}
v.clasifica = clasifica

fallos = []
def comprueba(cond, que):
    print(('  ok   ' if cond else '  FALLO ') + que)
    if not cond: fallos.append(que)
def correo(de, asunto, msgid='<x@y>'):
    return {'de': de, 'de_nombre': de.split('@')[0], 'asunto': asunto, 'fecha': '', 'texto': 'texto', 'automatico': False,
            'msgid': msgid, 'para': 'soporte@z4studios.com', 'refs': '', 'soporte': True, 'recibido': 1797843600.0}
def ordenes(o): return [c for c in LLAMADAS if '/usr/local/bin/z4-tarea' in c and o in c]
def cuantos(): return len([f for f in os.listdir(B) if f.endswith('.md') and '-aviso-' not in f and not f.endswith('-cierre.md')])

print('1. asunto_base y clave_asunto')
for a, e in [('RV: Protección de datos', 'proteccion de datos'), ('RE: RV:  Fwd: Protección de  datos!!', 'proteccion de datos'),
             ('Re[2]: Caída web', 'caida web'), ('(sin asunto)', ''), ('RE:', ''), ('Fw: hola', 'hola'), ('Fw: ok', ''),
             ('ENC: Factura 12', 'factura 12'), ('TR: Réponse urgente', 'reponse urgente'), ('Respuesta', 'respuesta')]:
    comprueba(v.asunto_base(a) == e, f'asunto_base({a!r}) = {v.asunto_base(a)!r} (esperado {e!r})')
comprueba(v.clave_asunto('RE: x web caida', 'Juli@PRnoticias.com') == 'x web caida|prnoticias.com', 'clave por dominio')
comprueba(v.clave_asunto('RE: x web caida', 'ana@gmail.com') != v.clave_asunto('x web caida', 'eva@gmail.com'),
          'correo gratuito: dos personas, dos claves')

vistos = {}
print('2. «RV:» urgente de PR abre tarea')
minuto(1); v.procesa('m1', 'h1', correo('laura@prnoticias.com', 'RV: Protección de datos'), vistos)
t1 = '20261221-1001-correo-pr'
comprueba(t1 in VIVAS and len(ordenes('nueva')) == 1, 'abre tg-' + t1)
comprueba(vistos['_asuntos'].get('proteccion de datos|prnoticias.com') == t1, '_asuntos apunta a la tarea')
comprueba('sin «RE:», «RV:» o «FW:»: «proteccion de datos»' in open(f'{B}/{t1}.md').read(), 'la ficha lleva el asunto base')

print('3. «RE:» del mismo asunto, otro hilo y otra persona de PR: va a la misma tarea')
minuto(2); v.procesa('m2', 'h2', correo('juli@prnoticias.com', 'RE: Protección de datos'), vistos)
comprueba(len(ordenes('nueva')) == 1 and len(ordenes('mensaje')) == 1, 'no abre otra; z4-tarea mensaje a la misma')
comprueba('del mismo asunto, de juli@prnoticias.com' in open(f'{B}/{t1}.md').read(), 'línea en «Mensajes» de la ficha')
comprueba(os.path.exists(f'{B}/{t1}-aviso-2.md') and 'Es del mismo asunto' in open(f'{B}/{t1}-aviso-2.md').read(),
          'aviso-2 en la misma tarea, «Es del mismo asunto»')
comprueba(vistos['_hilos'].get('h2') == t1, 'el hilo nuevo queda apuntado a la tarea')

print('4. Mismo asunto desde otra organización: tarea aparte')
minuto(3); v.procesa('m3', 'h3', correo('ana@otra.es', 'RE: Protección de datos'), vistos)
t2 = '20261221-1003-correo-otra-es'
comprueba(t2 in VIVAS and len(ordenes('nueva')) == 2, 'abre tg-' + t2)

print('5. Tarea en pausa: el siguiente correo del asunto la reabre (mensaje), no abre otra')
VIVAS.discard(t1); open(f'{B}/{t1}.pausa', 'w').write('---\nsesion_id: x\n---\n')
minuto(4); v.procesa('m4', 'h4', correo('nico@prnoticias.com', 'Fwd: protección de datos'), vistos)
comprueba(len(ordenes('nueva')) == 2 and t1 in VIVAS and not os.path.exists(f'{B}/{t1}.pausa'), 'reabierta con mensaje')

print('6. Tarea cerrada: el asunto abre una tarea nueva')
VIVAS.discard(t1); open(f'{B}/{t1}-cierre.md', 'w').write('cerrada\n')
minuto(5); v.procesa('m5', 'h5', correo('laura@prnoticias.com', 'RE: Protección de datos'), vistos)
t3 = '20261221-1005-correo-pr'
comprueba(t3 in VIVAS and len(ordenes('nueva')) == 3 and vistos['_asuntos']['proteccion de datos|prnoticias.com'] == t3,
          'abre tg-' + t3 + ' y el asunto pasa a ella')

print('7. Sin asunto: solo cuenta el hilo')
minuto(6); v.procesa('m6', 'h6', correo('a@b.com', '(sin asunto)'), vistos)
minuto(7); v.procesa('m7', 'h7', correo('a@b.com', '(sin asunto)'), vistos)
comprueba(len(ordenes('nueva')) == 5, 'dos correos sin asunto en hilos distintos: dos tareas')

print('8. «Sin respuesta»: a la tarea del asunto o del hilo; lo demás, a una tarea nueva')
CLAS.update({'RE: Presupuesto': (False, True), 'Duda factura': (False, True), 'RE: RV: Protección de datos': (False, True)})
minuto(8)
vistos['_pendientes'] = {}   # los urgentes de arriba también piden respuesta: aquí solo cuentan estas tres
v.procesa('p1', 'h3', correo('ana@otra.es', 'RE: Presupuesto'), vistos)                 # hilo de t2 (abierta)
v.procesa('p2', 'h9', correo('giselle@prnoticias.com', 'RE: RV: Protección de datos'), vistos)  # asunto de t3
v.procesa('p3', 'h10', correo('pepe@cliente.es', 'Duda factura'), vistos)              # sin tarea
for p in vistos['_pendientes'].values(): p['vence'] = 0
antes_nueva, antes_msg, fichas = len(ordenes('nueva')), len(ordenes('mensaje')), cuantos()
minuto(30); v.revisa_pendientes(vistos)
comprueba(vistos['_pendientes'] == {}, 'las tres peticiones salen de pendientes')
comprueba(len(ordenes('nueva')) == antes_nueva, 'el aviso de «sin respuesta» no abre sesiones (igual que antes)')
comprueba(len(ordenes('mensaje')) == antes_msg + 2, 'z4-tarea mensaje a t2 y a t3')
comprueba('Presupuesto' in open(f'{B}/{t2}.md').read() and 'sin respuesta desde soporte@' in open(f'{B}/{t2}.md').read(),
          't2 recibe su «sin respuesta» en la ficha')
comprueba(any(f.startswith(t3 + '-aviso-') and 'del mismo asunto que esta tarea' in open(f'{B}/{f}').read()
              for f in os.listdir(B)), 't3 recibe el aviso por el asunto')
nueva_sr = '20261221-1030-soporte-sin-respuesta'
comprueba(cuantos() == fichas + 1 and 'Duda factura' in open(f'{B}/{nueva_sr}-aviso-1.md').read()
          and 'Protección' not in open(f'{B}/{nueva_sr}-aviso-1.md').read(), 'solo la petición sin tarea va a una tarea nueva')

print('9. Bajo systemd, mensaje y nueva van en un scope propio')
os.environ['INVOCATION_ID'] = 'prueba'; LLAMADAS.clear()
minuto(31); v.procesa('m8', 'h8', correo('carleth@prnoticias.com', 'RE: Protección de datos'), vistos)
comprueba(LLAMADAS and any(c[:2] == ['systemd-run', '--user'] and 'mensaje' in c for c in LLAMADAS), 'mensaje con systemd-run --scope')
os.environ.pop('INVOCATION_ID')

print('10. Modo --seco: dice adónde iría y no toca nada')
v.SECO = True; LLAMADAS.clear(); n_fich = len(os.listdir(B))
vistos['_pendientes'] = {'p9': {'hilo': 'hz', 'msgid': '', 't': 1797843600.0, 'vence': 0, 'de': 'lucas@prnoticias.com',
                                'de_nombre': 'Lucas', 'asunto': 'RE: Protección de datos', 'cliente': 'PR', 'vip': True, 'resumen': ''}}
v.revisa_pendientes(vistos)
comprueba(len(os.listdir(B)) == n_fich and not ordenes('mensaje'), 'sin ficheros ni órdenes nuevas')
v.SECO = False

print('11. Pasada completa (main) con Gmail falso: guarda _asuntos y olvida los de tareas de hace más de 7 días')
open(os.path.join(TMP, 'conf', 'cliente.json'), 'w').write('{}'); open(os.path.join(TMP, 'conf', 'oauth.json'), 'w').write('{}')
vf = os.path.join(TMP, 'estado', 'vistos.json')
viejos = {'_hilos': {'hv': '20261201-0900-correo-viejo'}, '_asuntos': {'algo viejo|x.es': '20261201-0900-correo-viejo',
          'proteccion de datos|prnoticias.com': t3}, '_pendientes': {}, '_salientes': {}}
json.dump(viejos, open(vf, 'w'))
m = email.message.EmailMessage(); m['From'] = 'Laura <laura@prnoticias.com>'; m['To'] = 'soporte@z4studios.com'
m['Subject'] = 'RV: RE: Protección de datos'; m['Message-ID'] = '<z@prnoticias.com>'; m.set_content('hola')
crudo = base64.urlsafe_b64encode(bytes(m)).decode()
v.token = lambda: 'tk'
v.pide = lambda url, datos=None, token=None: ({'messages': [{'id': 'g1', 'threadId': 'hg'}]} if '/messages?' in url
                                              else {'raw': crudo, 'internalDate': str(int(v.time.time() * 1000))})   # ahora: con hora fija vencía
LLAMADAS.clear(); sys.argv = ['z4-soporte-vigia']; minuto(40); v.main()
g = json.load(open(vf))
comprueba('algo viejo|x.es' not in g['_asuntos'] and 'hv' not in g['_hilos'], 'olvida hilo y asunto de una tarea del 1-dic')
comprueba(g['_hilos'].get('hg') == t3 and len(ordenes('mensaje')) == 1 and not ordenes('nueva'), 'el correo nuevo va a ' + t3)

print('12. Contesta a un correo que envió Carlos desde soporte@: solo se menciona a Carlos')
SOLO, TRES = '@carlosbernardez\n', '@aydoka7 @ndiaz @carlosbernardez\n'
def aviso_de(t, n=1): return open(f'{B}/{t}-aviso-{n}.md').read()
def sale(mid, hilo, sobre, t, msgid):
    v.saliente(mid, hilo, dict(correo('soporte@z4studios.com', 'x', msgid), sobre=sobre, recibido=t), w)
w = {}; T = 1797843600.0; CLAS.clear(); VIVAS.clear()
sale('s1', 'c1', 'carlos.b@z4studios.com', T - 900, '<s1@z4>'); sale('s2', 'c2', 'nuria.d@z4studios.com', T - 900, '<s2@z4>')
minuto(41); v.procesa('r1', 'c1', correo('soporte@prov.com', 'RE: caida uno'), w)
a = aviso_de('20261221-1041-correo-prov-com')
comprueba(a.startswith(SOLO) and 'enviaste tú' in a, 'mismo hilo que uno de Carlos: solo a Carlos')
comprueba('menciona solo a @carlosbernardez' in open(f'{B}/20261221-1041-correo-prov-com.md').read(), 'la ficha se lo dice a la sesión')
minuto(42); v.procesa('r2', 'c2', correo('ana@cliente.es', 'RE: caida dos'), w)
comprueba(aviso_de('20261221-1042-correo-cliente-es').startswith(TRES), 'contesta a uno de Nuria: a los tres')
minuto(43); v.procesa('r3', 'c3', correo('ana@nuevo.es', 'caida tres'), w)
comprueba(aviso_de('20261221-1043-correo-nuevo-es').startswith(TRES), 'correo nuevo: a los tres')
minuto(44); v.procesa('r4', 'c4', dict(correo('luis@otro.es', 'RE: caida cuatro'), refs='<s1@z4>'), w)
comprueba(aviso_de('20261221-1044-correo-otro-es').startswith(SOLO), 'otro hilo que cita el de Carlos: solo a Carlos')
sale('s3', 'c5', 'carlos.b@z4studios.com', T - 900, '<s3@z4>'); sale('s4', 'c5', 'aida.s@z4studios.com', T - 60, '<s4@z4>')
minuto(45); v.procesa('r5', 'c5', correo('eva@cinco.es', 'RE: caida cinco'), w)
comprueba(aviso_de('20261221-1045-correo-cinco-es').startswith(TRES), 'el último del hilo es de Aida: a los tres')
w['_salientes']['s0'] = {'hilo': 'c6', 'refs': '', 't': T - 900}     # estado de antes del cambio, sin «por» ni «msgid»
minuto(46); v.procesa('r6', 'c6', correo('eva@seis.es', 'RE: caida seis'), w)
comprueba(aviso_de('20261221-1046-correo-seis-es').startswith(TRES), 'saliente del estado antiguo: a los tres, sin fallar')
P = {'a': dict(w['_pendientes']['r1'], a_carlos=True), 'b': dict(w['_pendientes']['r3'])}; P['c'] = {k: x for k, x in P['b'].items() if k != 'a_carlos'}
comprueba(v.texto_sin_respuesta(P, ['a'], T + 3600).startswith(SOLO), '«sin respuesta» solo con lo de Carlos: solo a Carlos')
comprueba(v.texto_sin_respuesta(P, ['a', 'b'], T + 3600).startswith(TRES), '«sin respuesta» mezclado: a los tres')
comprueba(v.texto_sin_respuesta(P, ['c'], T + 3600).startswith(TRES), 'pendiente del estado antiguo: a los tres')
m = email.message.EmailMessage(); m['Return-Path'] = '<Carlos.B@z4studios.com>'; m['From'] = 'soporte@z4studios.com'; m.set_content('x')
comprueba(v.lee_correo(bytes(m))['sobre'] == 'carlos.b@z4studios.com', 'lee_correo saca la cuenta del Return-Path')

shutil.rmtree(TMP)
print(f'\n{"TODO BIEN" if not fallos else str(len(fallos)) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
