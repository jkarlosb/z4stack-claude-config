import pickle, collections, statistics as st, datetime as dt, re
ses = pickle.load(open('ses.pkl','rb'))
CET = dt.timezone(dt.timedelta(hours=1))
med = lambda L: st.median(L) if L else float('nan')
def clase(S):
    U = [u for u in S['usuario'] if not u['resumen']]
    if not U: return 'sin mensaje'
    t = U[0]['tx']; tl = t.lower()
    if any((c or '').startswith('tg-') for c in S['custom']) or '/srv/z4-bandeja' in t[:600] or 'tarea de telegram' in tl[:600]: return 'tg/bandeja'
    if tl.lstrip().startswith(('título:', 'titulo:')) or 'relevo' in tl[:500] or re.search(r'lee (el )?estado', tl[:500]) or 'pendientes.md' in tl[:700]: return 'relevo'
    if S['llamadas'][0]['ep'] == 'cli': return 'terminal'
    return 'otra'
cl = {sid: clase(S) for sid, S in ses.items()}
cnt = collections.Counter(cl.values()); cst = collections.defaultdict(float)
for sid, S in ses.items(): cst[cl[sid]] += sum(x['c'] for x in S['llamadas'])
print('== E. Cómo empieza cada sesión (clasificación por el primer mensaje; aproximada)')
for k, v in cnt.most_common(): print(f'  {k}: {v} sesiones, {cst[k]:.0f} $')
print('  ejemplos de «otra» (90 caracteres del primer mensaje):')
import random; random.seed(3)
otras = [S for sid, S in ses.items() if cl[sid] == 'otra']
for S in random.sample(otras, min(14, len(otras))):
    U = [u for u in S['usuario'] if not u['resumen']]
    print('   -', S['llamadas'][0]['t'].astimezone(CET).strftime('%d-%b %H:%M'), '|', U[0]['ini'][:90])
print('  relevos por día:', dict(sorted(collections.Counter(S['llamadas'][0]['t'].astimezone(CET).strftime('%d-%b') for sid, S in ses.items() if cl[sid] == 'relevo').items())))
# coste del primer turno de los relevos
arr = {a['sid']: a for a in pickle.load(open('arr.pkl','rb'))}
R = [arr[sid] for sid in ses if cl[sid] == 'relevo' and sid in arr and arr[sid]['mod'] == 'claude-opus-5-5']
print(f'  relevos (Opus, n={len(R)}): primer turno mediana {med([a["cturno"] for a in R]):.2f} $, media {st.mean(a["cturno"] for a in R):.2f} $; llamadas en el primer turno mediana {med([a["nll"] for a in R])}; contexto al acabar el primer turno mediana {med([a["ctxfin"] for a in R])/1000:.0f}k; longitud del mensaje de relevo mediana {med([a["n"] for a in R])} caracteres')
# coste del último turno de la sesión anterior cuando acaba en relevo (asistente menciona primer mensaje / sesión nueva)
fin = []
for S in ses.values():
    U = [u for u in S['usuario'] if not u['resumen']]
    if not U or not S['asist_txt']: continue
    ult = S['asist_txt'][-1][1].lower()
    if ('primer mensaje' in ult or 'sesión nueva' in ult or 'sesion nueva' in ult) and ('relevo' in ult or 'copiar' in ult or 'título:' in ult):
        t0 = U[-1]['t']; L = [x for x in S['llamadas'] if x['t'] >= t0 and x['mod'] == 'claude-opus-5-5']
        if L: fin.append((sum(x['c'] for x in L), len(L), L[-1]['ctx']))
print(f'  sesiones cuyo último mensaje entrega un relevo: {len(fin)}; coste de ese último turno: mediana {med([f[0] for f in fin]):.2f} $, media {st.mean(f[0] for f in fin):.2f} $; llamadas mediana {med([f[1] for f in fin])}; contexto final mediana {med([f[2] for f in fin])/1000:.0f}k')

print('\n== F. Títulos')
nai = [len(set(S['ai'])) for S in ses.values()]; ncu = [len(set(S['custom'])) for S in ses.values()]
print(f'  títulos automáticos distintos por sesión: mediana {med(nai)}, máx {max(nai)};  sesiones con >1 título automático distinto: {sum(1 for n in nai if n > 1)} de {len(nai)}')
print(f'  sesiones con título puesto a mano/por regla (custom-title): {sum(1 for n in ncu if n >= 1)}; con más de uno distinto: {sum(1 for n in ncu if n > 1)}; máx {max(ncu)}')
tot = [len(set(S['ai'])) + len(set(S['custom'])) for S in ses.values()]
print(f'  títulos distintos en total por sesión (auto + puestos): mediana {med(tot)}, p90 {sorted(tot)[int(.9*(len(tot)-1))]}, máx {max(tot)}')
ej = max(ses.values(), key=lambda S: len(set(S['ai'])) + len(set(S['custom'])))
print('  ejemplo, la sesión con más títulos:', ej['sid'][:8])
seq = []
for a in ej['ai']:
    if not seq or seq[-1] != ('auto', a): seq.append(('auto', a))
print('   automáticos, en orden:', ' → '.join(a for _, a in seq[:12]))
print('   puestos:', ' → '.join(dict.fromkeys(ej['custom'])))
# ¿el título automático sigue cambiando después de poner uno a mano? (no se puede saber el orden entre tipos con este volcado; se mira el nº de ai distintos en sesiones con custom)
con = [len(set(S['ai'])) for S in ses.values() if S['custom']]
print(f'  en las {len(con)} sesiones con título puesto, títulos automáticos distintos: mediana {med(con)}, máx {max(con) if con else 0}')

print('\n== G. Subidas del respaldo (sync.sh) ejecutadas')
pat = {'--si': r'sync\.sh[^\n|;&]*--si\b', '--pendientes': r'sync\.sh[^\n|;&]*--pendientes\b', '--trozos (solo listar)': r'sync\.sh\s+--trozos\b', 'git commit': r'\bgit\b[^\n|;&]*\bcommit\b'}
c = collections.Counter(); dias = collections.defaultdict(collections.Counter)
for S in ses.values():
    for (t, cmd) in S['bash']:
        for k, p in pat.items():
            if re.search(p, cmd): c[k] += 1; dias[k][t[:10]] += 1
for k, v in c.items(): print(f'  {k}: {v} veces')
print('  --si por día:', dict(sorted(dias['--si'].items())))

print('\n== H. Bloques «Qué necesito de ti» y qué se pregunta')
ORG = re.compile(r'sync\.sh|--si\b|subir|subo|súb|commit|push|respaldo|claude-config|document|sugerencia|historial|pendientes|estado del claude|claude\.md|memoria|skill|relevo|apunt', re.I)
nb = 0; pts = 0; org = 0; porses = []
for S in ses.values():
    k = 0
    for (t, tx) in S['asist_txt']:
        m = re.search(r'qu[eé] necesito de ti', tx, re.I)
        if not m: continue
        nb += 1; k += 1
        cola = tx[m.end():]
        items = re.findall(r'(?m)^\s*(\d+)[.)]\s+(.+(?:\n(?!\s*\d+[.)]\s).+)*)', cola)
        pts += len(items); org += sum(1 for _, it in items if ORG.search(it))
    porses.append(k)
print(f'  mensajes con ese bloque: {nb} (en {sum(1 for k in porses if k)} sesiones); puntos numerados: {pts} (media {pts/max(nb,1):.1f} por bloque)')
print(f'  puntos que hablan de organización (subir, commit, documentar, pendientes, Estado, memoria, skill, relevo…): {org} ({100*org/max(pts,1):.0f} %)  [clasificación por palabras: orientativa]')
# respuestas de Carlos: ¿cuántas veces dice que no?
neg = re.compile(r'^\s*(no\b|no,|mejor no|espera|para\b|todavía no|aún no)', re.I); ok = re.compile(r'^\s*(ok|vale|sí|si\b|adelante|hazlo|dale|perfecto|de acuerdo)', re.I)
nu = no = si = 0
for S in ses.values():
    for u in S['usuario']:
        if u['resumen']: continue
        nu += 1
        if neg.search(u['tx']): no += 1
        elif ok.search(u['tx']): si += 1
print(f'  mensajes de Carlos: {nu}; empiezan por un sí/ok/adelante: {si}; empiezan por un no/espera/para: {no}  [solo el arranque del mensaje: orientativo]')
