import json,glob,os,collections,sys
base='/home/akuario/.claude/projects/-home-docker/'
def cat(name):
    if name.startswith('mcp__claude_ai_Google_Docs'): return 'gdocs'
    if name.startswith('mcp__claude_ai_Google_Drive'): return 'gdrive'
    if name in ('Bash','Read','Edit','Write','Grep','Glob'): return 'local'
    return 'otros'
def rlen(c):
    if isinstance(c,str): return len(c)
    if isinstance(c,list): return sum(len(x.get('text','')) if isinstance(x,dict) else len(str(x)) for x in c)
    return len(str(c))
tot=collections.defaultdict(lambda: collections.Counter())
sess_rows=[]
ratios=collections.defaultdict(list)
for f in sorted(glob.glob(base+'*.jsonl')+glob.glob(base+'*/subagents/*.jsonl')):
    ev=[]
    for l in open(f,encoding='utf-8'):
        try: d=json.loads(l)
        except: continue
        ev.append(d)
    calls=[]  # (idx, msgid, usage)
    seen=set(); tooluse={}; results=[]
    order=0
    for d in ev:
        t=d.get('type')
        if t=='system' and d.get('subtype')=='compact_boundary':
            calls.append(('COMPACT',None,None)); continue
        if t=='assistant':
            m=d.get('message',{}); mid=m.get('id')
            for c in m.get('content',[]) or []:
                if isinstance(c,dict) and c.get('type')=='tool_use':
                    tooluse[c['id']]=(c['name'],len(calls), len(json.dumps(c.get('input',{}),ensure_ascii=False)))
            if mid and mid not in seen:
                seen.add(mid); calls.append(('CALL',mid,m.get('usage',{})))
        if t=='user':
            m=d.get('message',{})
            cs=m.get('content')
            if isinstance(cs,list):
                for c in cs:
                    if isinstance(c,dict) and c.get('type')=='tool_result':
                        tu=tooluse.get(c.get('tool_use_id'))
                        if tu: results.append((tu[0],len(calls),rlen(c.get('content')),bool(c.get('is_error')),tu[2]))
    # tokens
    real=[c for c in calls if c[0]=='CALL']
    def inp(u): return u.get('input_tokens',0)+u.get('cache_creation_input_tokens',0)+u.get('cache_read_input_tokens',0)
    S=collections.Counter()
    S['calls']=len(real)
    S['in_tokens']=sum(inp(c[2]) for c in real)
    S['cache_create']=sum(c[2].get('cache_creation_input_tokens',0) for c in real)
    S['out']=sum(c[2].get('output_tokens',0) for c in real)
    first=inp(real[0][2]) if real else 0
    # carried: for each result at position p, count later CALLs before COMPACT
    for name,p,n,err,inlen in results:
        k=cat(name); later=0
        for c in calls[p:]:
            if c[0]=='COMPACT': break
            later+=1
        S[k+'_n']+=1; S[k+'_chars']+=n; S[k+'_err']+=err; S[k+'_carried_chars']+=n*later; S[k+'_inchars']+=inlen
        # empirical ratio: tokens delta between call p-1 and p
        if n>4000 and 0<p<len(calls) and calls[p-1][0]=='CALL' and calls[p][0]=='CALL':
            dt=inp(calls[p][2])-inp(calls[p-1][2])-calls[p-1][2].get('output_tokens',0)
            if dt>0: ratios[k].append(n/dt)
    sess_rows.append((os.path.basename(f)[:8],'sub' if 'subagents' in f else 'main',first,S))
    for k,v in S.items(): tot[k][0]+=v
import statistics
print('sesion tipo primer_prompt llamadas in_tokens(M) gdocs_n gdocs_err gdocs_chars local_n local_chars')
for s,ty,first,S in sess_rows:
    print(s,ty,first,S['calls'],round(S['in_tokens']/1e6,2),S['gdocs_n'],S['gdocs_err'],S['gdocs_chars'],S['local_n'],S['local_chars'])
print()
T={k:v[0] for k,v in tot.items()}
for k in ('gdocs','gdrive','local','otros'):
    print(k,'n=',T.get(k+'_n',0),'err=',T.get(k+'_err',0),'chars_result=',T.get(k+'_chars',0),'chars_input=',T.get(k+'_inchars',0),'carried=',T.get(k+'_carried_chars',0))
print('TOTAL calls',T['calls'],'in_tokens',T['in_tokens'],'cache_create',T['cache_create'],'out',T['out'])
for k,v in ratios.items(): print('ratio chars/token',k,len(v),round(statistics.median(v),2))
