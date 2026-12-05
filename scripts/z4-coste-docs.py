import json,glob,re,collections,random
base='/home/akuario/.claude/projects/-home-docker/'
P={'read':0.20,'w1h':8.0,'w5m':5.0,'in':4.0,'out':20.0}
pat=re.compile(r'Google_Docs-read_doc|Google_Drive-blob|documentTab|startIndex|endIndex|utf-?16|insertText|updateTextStyle|namedStyleType|read_doc|update_doc',re.I)
agg=collections.defaultdict(lambda: collections.Counter())
samples=[]
for f in glob.glob(base+'*.jsonl'):
    msgs={}
    for l in open(f,encoding='utf-8'):
        d=json.loads(l)
        if d.get('type')!='assistant': continue
        m=d['message']; e=msgs.setdefault(m.get('id'),{'u':m.get('usage',{}),'k':set()})
        for c in m.get('content') or []:
            if isinstance(c,dict) and c.get('type')=='tool_use':
                n=c['name']
                if 'Google_Docs' in n or 'Google_Drive' in n: e['k'].add('docs')
                elif n=='Bash' and pat.search(c['input'].get('command','')):
                    e['k'].add('docs'); samples.append(c['input'].get('command','')[:150].replace('\n',' '))
    for mid,e in msgs.items():
        u=e['u']; k='docs' if 'docs' in e['k'] else 'resto'
        cc=u.get('cache_creation',{}) or {}
        w1=cc.get('ephemeral_1h_input_tokens'); w5=cc.get('ephemeral_5m_input_tokens')
        if w1 is None: w1=u.get('cache_creation_input_tokens',0); w5=0
        cost=(u.get('cache_read_input_tokens',0)*P['read']+w1*P['w1h']+(w5 or 0)*P['w5m']+u.get('input_tokens',0)*P['in']+u.get('output_tokens',0)*P['out'])/1e6
        A=agg[k]; A['calls']+=1; A['usd']+=cost; A['read']+=u.get('cache_read_input_tokens',0); A['w']+=w1+(w5 or 0); A['out']+=u.get('output_tokens',0); A['w5']+=(w5 or 0)
for k,A in agg.items(): print(k,dict(calls=A['calls'],usd=round(A['usd'],2),read_M=round(A['read']/1e6,1),write_M=round(A['w']/1e6,2),w5m=A['w5'],out_k=round(A['out']/1e3)))
tot=sum(A['usd'] for A in agg.values()); print('total usd',round(tot,2),'docs %',round(100*agg['docs']['usd']/tot,1))
random.seed(1)
for s in random.sample(samples,12): print('  >',s)
