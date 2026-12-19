import pickle, collections, statistics as st, datetime as dt, re
ses = pickle.load(open('ses.pkl','rb'))
CET = dt.timezone(dt.timedelta(hours=1))
def es_tg(S):
    return any((c or '').startswith('tg-') for c in S['custom'])
print('== 1. Volumen')
tg = [S for S in ses.values() if es_tg(S)]; app = [S for S in ses.values() if not es_tg(S)]
for nom, L in (('tg-*', tg), ('resto (app/terminal)', app)):
    c = sum(x['c'] for S in L for x in S['llamadas']); n = sum(len(S['llamadas']) for S in L)
    print(f'{nom}: {len(L)} sesiones, {n} llamadas, {c:.0f} $')
ini = min(S['llamadas'][0]['t'] for S in ses.values()); fin = max(S['llamadas'][-1]['t'] for S in ses.values())
print('periodo:', ini.astimezone(CET).strftime('%d-%b %H:%M'), '->', fin.astimezone(CET).strftime('%d-%b %H:%M'))
pm = collections.defaultdict(float); nm = collections.Counter()
for S in ses.values():
    for x in S['llamadas']: pm[x['mod']] += x['c']; nm[x['mod']] += 1
print('por modelo:', {k: (nm[k], round(v)) for k, v in pm.items()})
print('\n== 2. Reparto del coste (todas las sesiones)')
T = collections.defaultdict(float)
for S in ses.values():
    for x in S['llamadas']:
        T['lectura caché'] += x['c_r']; T['escritura caché'] += x['c_w']; T['salida'] += x['c_o']; T['entrada sin caché'] += x['c'] - x['c_r'] - x['c_w'] - x['c_o']
tt = sum(T.values())
for k, v in sorted(T.items(), key=lambda z: -z[1]): print(f'  {k}: {v:.0f} $ ({100*v/tt:.0f} %)')
print('\n== 3. Coste por día (CET) y sesiones nuevas ese día (no tg / tg)')
dia = collections.defaultdict(float); nuevas = collections.defaultdict(lambda: [0, 0])
for S in ses.values():
    nuevas[S['llamadas'][0]['t'].astimezone(CET).date()][1 if es_tg(S) else 0] += 1
    for x in S['llamadas']: dia[x['t'].astimezone(CET).date()] += x['c']
for d in sorted(dia): print(f'  {d:%d-%b %a}: {dia[d]:6.0f} $   nuevas: {nuevas[d][0]:2d} app, {nuevas[d][1]:2d} tg')
print('\n== 4. Tamaño de contexto: llamadas y coste por tramo (todas)')
tr = [(0,120),(120,200),(200,300),(300,400),(400,2000)]
for a, b in tr:
    L = [x for S in ses.values() for x in S['llamadas'] if a*1000 <= x['ctx'] < b*1000 and x['mod'] != 'claude-haiku-5-5']
    if not L: continue
    print(f'  {a}-{b}k: {len(L):6d} llamadas, {sum(x["c"] for x in L):5.0f} $, media {sum(x["c"] for x in L)/len(L):.3f} $/llamada, lectura media {sum(x["c_r"] for x in L)/len(L):.3f} $')
print('\n== 5. Arranque de sesión: contexto de la 1.ª llamada y coste del primer turno (sesiones no tg, modelo principal)')
arr = []
for S in app:
    L = [x for x in S['llamadas'] if x['mod'] != 'claude-haiku-5-5']
    U = [u for u in S['usuario'] if not u['resumen']]
    if not L or not U: continue
    t2 = U[1]['t'] if len(U) > 1 else None
    primer = [x for x in L if t2 is None or x['t'] < t2]
    if not primer: continue
    arr.append(dict(sid=S['sid'], t=L[0]['t'], mod=L[0]['mod'], ctx0=L[0]['ctx'], w0=L[0]['w5']+L[0]['w1'], r0=L[0]['r'], c0=L[0]['c'], cturno=sum(x['c'] for x in primer), nll=len(primer), ctxfin=primer[-1]['ctx'], ini=U[0]['ini'], n=U[0]['n']))
arr.sort(key=lambda a: a['t'])
for m in ('claude-opus-5-5', 'claude-fable-5-2'):
    A = [a for a in arr if a['mod'] == m]
    if not A: continue
    print(f'  {m}: {len(A)} sesiones; contexto 1.ª llamada mediana {st.median(a["ctx0"] for a in A)/1000:.0f}k; coste 1.ª llamada mediana {st.median(a["c0"] for a in A):.2f} $; coste del primer turno mediana {st.median(a["cturno"] for a in A):.2f} $ (media {st.mean(a["cturno"] for a in A):.2f}); contexto al final del primer turno mediana {st.median(a["ctxfin"] for a in A)/1000:.0f}k')
print('  evolución del contexto de la 1.ª llamada (fecha, k tokens, de ellos escritos en caché, leídos):')
for a in arr[::max(1, len(arr)//18)]: print(f'    {a["t"].astimezone(CET):%d-%b %H:%M} {a["mod"][7:]:10s} ctx0={a["ctx0"]/1000:5.0f}k  escritos={a["w0"]/1000:5.0f}k leídos={a["r0"]/1000:5.0f}k  1.ª={a["c0"]:.2f} $')
pickle.dump(arr, open('arr.pkl','wb'))
