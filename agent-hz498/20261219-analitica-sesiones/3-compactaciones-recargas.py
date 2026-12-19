import pickle, collections, statistics as st, datetime as dt, re
ses = pickle.load(open('ses.pkl','rb'))
CET = dt.timezone(dt.timedelta(hours=1))
PW = {'claude-opus-5-5': (8, 5, 0.20, 20), 'claude-fable-5-2': (16, 10, 0.20, 40)}
med = lambda L: st.median(L) if L else float('nan')
print('== A. Compactaciones')
comp = []
for S in ses.values():
    L = [x for x in S['llamadas'] if x['mod'] != 'claude-haiku-5-5']
    res = [u for u in S['usuario'] if u['resumen']]
    for c in S['compact']:
        antes = [x for x in L if x['t'] <= c['t']]; desp = [x for x in L if x['t'] > c['t']]
        r = min(res, key=lambda u: abs((u['t'] - c['t']).total_seconds()), default=None)
        comp.append(dict(sid=S['sid'], t=c['t'], trig=c['trigger'], pre=c['pre'], post=(desp[0]['ctx'] if desp else None), c_desp=(desp[0]['c'] if desp else None),
                         w_desp=(desp[0]['w5'] + desp[0]['w1'] if desp else None), mod=(antes[-1]['mod'] if antes else None),
                         ocio=((c['t'] - antes[-1]['t']).total_seconds()/60 if antes else None), dur=c['dur'], nres=(r['n'] if r else None), claves=c['claves']))
print('  total:', len(comp), ' sesiones con alguna:', len({c['sid'] for c in comp}), ' por disparador:', dict(collections.Counter(c['trig'] for c in comp)))
print('  claves de compactMetadata:', sorted({k for c in comp for k in c['claves']}))
idle = sum(1 for S in ses.values() for (_, m) in S['inform'] if 'Compacted while idle' in m)
print('  avisos «Compacted while idle»:', idle)
for trig in sorted({c['trig'] for c in comp}, key=str):
    C = [c for c in comp if c['trig'] == trig]
    print(f'  [{trig}] n={len(C)}  contexto antes: mediana {med([c["pre"] for c in C if c["pre"]])/1000:.0f}k (mín {min(c["pre"] for c in C if c["pre"])/1000:.0f}k, máx {max(c["pre"] for c in C if c["pre"])/1000:.0f}k);  después: mediana {med([c["post"] for c in C if c["post"]])/1000:.0f}k;  minutos parada antes: mediana {med([c["ocio"] for c in C if c["ocio"] is not None]):.0f};  resumen: mediana {med([c["nres"] for c in C if c["nres"]])/1000:.1f}k caracteres;  duración mediana {med([c["dur"] for c in C if c["dur"]])/1000:.0f} s')
# coste estimado de una compactación (Opus): leer pre de caché + salida del resumen + reescribir post
C = [c for c in comp if c['pre'] and c['post'] and c['mod'] in PW]
est = []
for c in C:
    w1, w5, r, o = PW[c['mod']]
    out_tok = (c['nres'] or 30000)/3.2
    caliente = c['pre']*r/1e6 + out_tok*o/1e6
    reescr = c['w_desp']*w1/1e6
    est.append((caliente, reescr, c['c_desp'], c['mod']))
for m in PW:
    E = [e for e in est if e[3] == m]
    if E: print(f'  coste estimado por compactación en {m} (n={len(E)}): resumen con caché caliente mediana {med([e[0] for e in E]):.2f} $ + reescritura del contexto compactado mediana {med([e[1] for e in E]):.2f} $ = {med([e[0]+e[1] for e in E]):.2f} $;  (1.ª llamada tras compactar, medida: mediana {med([e[2] for e in E]):.2f} $)')
ncomp = collections.Counter(c['sid'] for c in comp)
print('  nº de compactaciones por sesión:', dict(sorted(collections.Counter(ncomp.values()).items())))
pickle.dump(comp, open('comp.pkl','wb'))

print('\n== B. Recargas de caché (escritura >60k sin ser arranque ni tras compactar)')
rec = []
for S in ses.values():
    L = [x for x in S['llamadas'] if x['mod'] != 'claude-haiku-5-5']
    tc = [c['t'] for c in S['compact']]
    for i, x in enumerate(L[1:], 1):
        w = x['w5'] + x['w1']
        if w > 60000 and w > 0.5*x['ctx']:
            if any(0 <= (x['t'] - t).total_seconds() < 900 for t in tc): continue
            rec.append(dict(sid=S['sid'], t=x['t'], w=w, c=x['c_w'], gap=(x['t'] - L[i-1]['t']).total_seconds()/60, mod=x['mod'], mod_antes=L[i-1]['mod']))
print(f'  recargas: {len(rec)}, coste de escritura {sum(r["c"] for r in rec):.0f} $; mediana {med([r["w"] for r in rec])/1000:.0f}k tokens y {med([r["c"] for r in rec]):.2f} $ cada una')
b = collections.Counter('cambio de modelo' if r['mod'] != r['mod_antes'] else ('parada >60 min' if r['gap'] > 60 else ('parada 5-60 min' if r['gap'] > 5 else 'otra (<5 min)')) for r in rec)
cb = collections.defaultdict(float)
for r in rec: cb['cambio de modelo' if r['mod'] != r['mod_antes'] else ('parada >60 min' if r['gap'] > 60 else ('parada 5-60 min' if r['gap'] > 5 else 'otra (<5 min)'))] += r['c']
for k in b: print(f'    {k}: {b[k]} recargas, {cb[k]:.0f} $')
tw5 = sum(x['w5'] for S in ses.values() for x in S['llamadas']); tw1 = sum(x['w1'] for S in ses.values() for x in S['llamadas'])
print(f'  escrituras de caché: {tw1/1e6:.1f} M tokens a 1 h, {tw5/1e6:.1f} M a 5 min')

print('\n== C. Caché compartida al arrancar (tokens leídos de caché en la 1.ª llamada de cada sesión)')
arr = pickle.load(open('arr.pkl','rb'))
bk = collections.Counter('0-20k (nada en caché)' if a['r0'] < 20000 else ('20-70k (solo sistema y herramientas)' if a['r0'] < 70000 else '>70k (también CLAUDE.md y contexto)') for a in arr)
for k, v in sorted(bk.items()): print(f'  {k}: {v} sesiones; coste 1.ª llamada mediana {med([a["c0"] for a in arr if (a["r0"] < 20000) == k.startswith("0-") and ((20000 <= a["r0"] < 70000) == k.startswith("20-"))]):.2f} $')

print('\n== D. Forma de las sesiones (no tg)')
dur, turnos, cmax, coste = [], [], [], []
for S in ses.values():
    L = S['llamadas']; U = [u for u in S['usuario'] if not u['resumen']]
    dur.append((L[-1]['t'] - L[0]['t']).total_seconds()/3600); turnos.append(len(U)); cmax.append(max(x['ctx'] for x in L)); coste.append(sum(x['c'] for x in L))
q = lambda L, p: sorted(L)[int(p*(len(L)-1))]
print(f'  mensajes de Carlos por sesión: mediana {med(turnos)}, p75 {q(turnos,.75)}, p90 {q(turnos,.9)}, máx {max(turnos)}')
print(f'  sesiones con 1-2 mensajes: {sum(1 for t in turnos if t <= 2)}; con 3-10: {sum(1 for t in turnos if 3 <= t <= 10)}; con >10: {sum(1 for t in turnos if t > 10)}')
print(f'  contexto máximo: mediana {med(cmax)/1000:.0f}k, p75 {q(cmax,.75)/1000:.0f}k, p90 {q(cmax,.9)/1000:.0f}k, máx {max(cmax)/1000:.0f}k;  sesiones que pasan de 200k: {sum(1 for c in cmax if c > 200000)}, de 275k: {sum(1 for c in cmax if c > 275000)}')
print(f'  coste por sesión: mediana {med(coste):.2f} $, p75 {q(coste,.75):.2f}, p90 {q(coste,.9):.2f}, máx {max(coste):.2f}')
print(f'  duración (h): mediana {med(dur):.1f}, p90 {q(dur,.9):.1f}')
