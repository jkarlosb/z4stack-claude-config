#!/usr/bin/env python3
# Coste equivalente a precio de API del uso de Claude Code en esta máquina, en dos ventanas.
# Solo lee ~/.claude/projects/**/*.jsonl y suma recuentos de tokens; no imprime contenido.
# Uso: python3 -I z4-coste-claude.py <inicio_semana_UTC> <inicio_sesion_UTC>
#   p. ej.: python3 -I z4-coste-claude.py 2026-12-01T01:00 2026-12-02T15:20
import datetime as dt
import glob
import json
import os
import sys

# USD por millón de tokens (platform.claude.com/docs/en/about-claude/pricing, 2-dic-2026;
# Fable, de la skill claude-api 2.1.332 → shared/models.md, 19-dic-2026: faltaba y su gasto no se sumaba)
P = {
    'claude-fable-5-2': dict(i=8, o=40, w5=10, w1=16, r=0.20),
    'claude-fable-5-1': dict(i=10, o=50, w5=12.5, w1=20, r=0.25),
    'claude-opus-5-5': dict(i=4, o=20, w5=5, w1=8, r=0.20),
    'claude-haiku-5-5': dict(i=0.10, o=0.50, w5=0.125, w1=0.20, r=0.01),
    'claude-sonnet-5-5': dict(i=2, o=10, w5=2.5, w1=4, r=0.10),
}

def utc(s):
    return dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc)

semana, sesion = utc(sys.argv[1]), utc(sys.argv[2])
tot = {'semana': 0.0, 'sesion': 0.0}
desconocidos, vistos, ultimo = set(), set(), None
for f in glob.glob(os.path.expanduser('~/.claude/projects/**/*.jsonl'), recursive=True):
    for linea in open(f, errors='ignore'):
        try:
            d = json.loads(linea)
        except ValueError:
            continue
        m = d.get('message') if d.get('type') == 'assistant' else None
        u = (m or {}).get('usage')
        if not u:
            continue
        clave = (m.get('id'), d.get('requestId'))
        if clave in vistos:
            continue
        vistos.add(clave)
        t = dt.datetime.fromisoformat(d['timestamp'].replace('Z', '+00:00'))
        if t < semana:
            continue
        p = P.get(m.get('model'))
        if not p:
            desconocidos.add(m.get('model'))
            continue
        cc = u.get('cache_creation') or {}
        w1 = cc.get('ephemeral_1h_input_tokens') or 0
        w5 = cc.get('ephemeral_5m_input_tokens')
        if w5 is None:
            w5 = u.get('cache_creation_input_tokens', 0) - w1
        c = (u.get('input_tokens', 0) * p['i'] + u.get('output_tokens', 0) * p['o']
             + w5 * p['w5'] + w1 * p['w1'] + u.get('cache_read_input_tokens', 0) * p['r']) / 1e6
        tot['semana'] += c
        if t >= sesion:
            tot['sesion'] += c
        ultimo = max(ultimo or t, t)
print(f"semana desde {semana:%d-%b %H:%M} UTC: {tot['semana']:.2f} $")
print(f"sesion desde {sesion:%d-%b %H:%M} UTC: {tot['sesion']:.2f} $")
print(f"ultima peticion: {ultimo:%d-%b %H:%M} UTC" if ultimo else "sin peticiones")
if desconocidos:
    print("modelos sin precio (no sumados):", ', '.join(map(str, desconocidos)))
