#!/usr/bin/env python3
# Analítica de las sesiones de Claude Code (solo recuentos y títulos; no imprime contenido de mensajes salvo los 90 primeros caracteres del primer mensaje).
import json, glob, os, sys, collections, datetime as dt, re, statistics as st, pickle

RAIZ = os.path.expanduser('~/.claude/projects/-home-agent-work')
# USD por millón: entrada, salida, escritura caché 5 min (1,25x), escritura 1 h (2x), lectura
P = {
 'claude-opus-5-5':  dict(i=4,  o=20, w5=5,    w1=8,   r=0.20),
 'claude-fable-5-2': dict(i=8,  o=40, w5=10,   w1=16,  r=0.20),
 'claude-fable-5-1': dict(i=10, o=50, w5=12.5, w1=20,  r=0.25),
 'claude-haiku-5-5': dict(i=0.10, o=0.50, w5=0.125, w1=0.20, r=0.01),
}
def ts(s): return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))

def texto_usuario(o):
    m = o.get('message') or {}
    c = m.get('content')
    if isinstance(c, str): return c
    if isinstance(c, list):
        if any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in c): return None
        return ' '.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
    return None

ses = {}
for f in sorted(glob.glob(RAIZ + '/*.jsonl')):
    sid = os.path.basename(f)[:-6]
    S = dict(sid=sid, llamadas=[], compact=[], ai=[], custom=[], usuario=[], bash=[], asist_txt=[], inform=[])
    vistos = set()
    for l in open(f, errors='ignore'):
        try: o = json.loads(l)
        except Exception: continue
        t = o.get('type')
        if t == 'ai-title': S['ai'].append(o.get('aiTitle'))
        elif t == 'custom-title': S['custom'].append(o.get('customTitle'))
        elif t == 'system':
            if o.get('subtype') == 'compact_boundary':
                md = o.get('compactMetadata') or {}
                S['compact'].append(dict(t=ts(o['timestamp']), trigger=md.get('trigger'), pre=md.get('preTokens'), post=md.get('postTokens'), dur=md.get('durationMs'), claves=sorted(md.keys())))
            elif o.get('subtype') == 'informational':
                S['inform'].append((o.get('timestamp'), (o.get('content') or '')[:80]))
        elif t == 'user' and not o.get('isSidechain'):
            if o.get('isMeta'): continue
            tx = texto_usuario(o)
            if tx is None: continue
            S['usuario'].append(dict(t=ts(o['timestamp']), n=len(tx), ini=tx[:90].replace('\n', ' '), resumen=bool(o.get('isCompactSummary')), tx=tx if len(tx) < 4000 else tx[:4000]))
        elif t == 'assistant' and not o.get('isSidechain'):
            m = o.get('message') or {}
            for b in (m.get('content') or []):
                if isinstance(b, dict):
                    if b.get('type') == 'tool_use' and b.get('name') == 'Bash':
                        S['bash'].append((o.get('timestamp'), (b.get('input') or {}).get('command', '')))
                    elif b.get('type') == 'text':
                        S['asist_txt'].append((o.get('timestamp'), b.get('text', '')))
            u = m.get('usage')
            if not u: continue
            k = (m.get('id'), o.get('requestId'))
            if k in vistos: continue
            vistos.add(k)
            cc = u.get('cache_creation') or {}
            w1 = cc.get('ephemeral_1h_input_tokens') or 0
            w5 = cc.get('ephemeral_5m_input_tokens')
            if w5 is None: w5 = (u.get('cache_creation_input_tokens') or 0) - w1
            p = P.get(m.get('model'))
            i, o_, r = u.get('input_tokens') or 0, u.get('output_tokens') or 0, u.get('cache_read_input_tokens') or 0
            c = (i*p['i'] + o_*p['o'] + w5*p['w5'] + w1*p['w1'] + r*p['r'])/1e6 if p else 0.0
            S['llamadas'].append(dict(t=ts(o['timestamp']), mod=m.get('model'), i=i, o=o_, w5=w5, w1=w1, r=r, ctx=i+w5+w1+r, c=c,
                                      c_r=(r*p['r']/1e6 if p else 0), c_w=((w5*p['w5']+w1*p['w1'])/1e6 if p else 0), c_o=(o_*p['o']/1e6 if p else 0), ep=o.get('entrypoint')))
    if S['llamadas']:
        S['llamadas'].sort(key=lambda x: x['t'])
        ses[sid] = S
pickle.dump(ses, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ses.pkl'), 'wb'))
print('sesiones con llamadas:', len(ses))
tot = sum(x['c'] for S in ses.values() for x in S['llamadas'])
print(f'coste total equivalente API (sin subagentes): {tot:.0f} $')
