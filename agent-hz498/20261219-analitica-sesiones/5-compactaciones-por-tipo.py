#!/usr/bin/env python3
"""Compactaciones por tipo de sesión: tareas tg-* frente a chats abiertos en la app,
y en qué fase estaba el chat (servido por la app, entrypoint sdk-cli, o en terminal, cli).
Lee los transcripts directamente; no necesita ses.pkl.
Uso: python3 -I 5-compactaciones-por-tipo.py"""
import collections, glob, json, os, statistics as st

P = os.path.expanduser('~/.claude/projects/-home-agent-work/')
filas, max_app = [], []
for p in sorted(glob.glob(P + '*.jsonl')):
    tg = None; ep = None; ctx = 0; mx = 0
    with open(p) as f:
        for l in f:
            try: d = json.loads(l)
            except ValueError: continue
            if d.get('isSidechain'): continue
            if d.get('entrypoint'): ep = d['entrypoint']
            if d.get('type') == 'user' and tg is None:
                c = d.get('message', {}).get('content')
                if isinstance(c, list): c = ' '.join(b.get('text', '') for b in c if isinstance(b, dict))
                tg = 'Tarea del equipo que llega por Telegram' in (c or '')[:400]
            if d.get('type') == 'assistant':
                u = d.get('message', {}).get('usage') or {}
                n = u.get('input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('cache_creation_input_tokens', 0)
                if n: ctx = n
                if ep == 'sdk-cli': mx = max(mx, n)
            if d.get('subtype') == 'compact_boundary':
                m = d.get('compactMetadata', {})
                filas.append(dict(tg=bool(tg), ep=ep, trig=m.get('trigger'), pre=m.get('preTokens') or ctx))
    if not tg and mx: max_app.append(mx)

k = lambda L: f'{st.median(L)/1000:.0f}k (mín {min(L)/1000:.0f}k, máx {max(L)/1000:.0f}k)' if L else '-'
print(f'Compactaciones: {len(filas)}')
for nombre, sel in (('tareas tg-*', lambda r: r['tg']), ('chats abiertos en la app', lambda r: not r['tg'])):
    C = [r for r in filas if sel(r)]
    print(f'  {nombre}: {len(C)}')
    for (trig, ep), n in sorted(collections.Counter((r["trig"], r["ep"]) for r in C).items(), key=str):
        L = [r['pre'] for r in C if (r['trig'], r['ep']) == (trig, ep)]
        print(f'    {trig}, fase {ep}: {n}; contexto antes {k(L)}')
print(f'Chats servidos por la app (sdk-cli): {len(max_app)}; pasaron de 300k: {sum(1 for x in max_app if x >= 300000)}; '
      f'de 367k: {sum(1 for x in max_app if x >= 367000)}; máximo {max(max_app)/1000:.0f}k')
print('Automáticas mientras los servía la app:', sum(1 for r in filas if not r['tg'] and r['trig'] == 'auto' and r['ep'] == 'sdk-cli'))
