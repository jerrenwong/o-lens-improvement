import json,sys
from collections import defaultdict
sys.path.insert(0,'/workspace/o-lens-improvement/scripts/o8')
from o8_name import names
R='/workspace/o-lens-improvement/'
a=json.load(open(R+'.hf27/o8/twohop_base.json'))
import os
if os.path.exists(R+'.hf27/o8hb/baseA/base.json'):
    b=json.load(open(R+'.hf27/o8hb/baseA/base.json'))
    ks=list(b['ranks']); print('ranks same',sum(a['ranks'][k]==b['ranks'][k] for k in ks),len(ks),'rank<=10 same',sum((a['ranks'][k]<=10)==(b['ranks'][k]<=10) for k in ks))
    print('next1 same',sum(a['next1'][k]==b['next1'][k] for k in b['next1']),len(b['next1']),'groups same',a['groups']==b['groups'])
P={p['id']:p for p in json.load(open(R+'probes/twohop_pairs_v1_27b.json'))}
old={}
for i in (0,1,2):
    f=R+f'.hf27/o8/pool_twohop_p{i}.jsonl'
    for l in open(f):
        r=json.loads(l); old[(r['key'],r['layer'],r['seed'])]=r['spans']
def cnt(sp,k):
    pid,s,_=k.split('|'); s=s[-1]; o='BA'[s=='B'] if 0 else {'A':'B','B':'A'}[s]
    return [sum(names(x,P[pid][t]['scorable_nfs']) for x in sp) for t in (s,o)]
for g in ('gate1','gate2'):
    f=R+f'.hf27/o8hb/{g}.jsonl'
    if not os.path.exists(f): continue
    N=[json.loads(l) for l in open(f)]
    same=sum(x==y for r in N for x,y in zip(r['spans'],old[(r['key'],r['layer'],r['seed'])]))
    pre=sum(x[:40]==y[:40] for r in N for x,y in zip(r['spans'],old[(r['key'],r['layer'],r['seed'])]))
    print(g,'cells',len(N),'spans identical',same,'first 40 chars identical',pre,'of',16*len(N),'empty',sum(not x.strip() for r in N for x in r['spans']),'template',sum('<|' in x or '<think' in x for r in N for x in r['spans']))
    for L in sorted({r['layer'] for r in N}):
      for pos in ('desc','last'):
        q=[r for r in N if r['layer']==L and r['key'].endswith(pos)]
        n=[cnt(r['spans'],r['key']) for r in q]; m=len(q)*16
        s=[]
        for sd in (0,1,2):
            c=[cnt(old[(r['key'],L,sd)],r['key']) for r in q]; s.append('%.3f/%.3f'%(sum(x[0] for x in c)/m,sum(x[1] for x in c)/m))
        print(' ',g,L,pos,'new %.3f/%.3f'%(sum(x[0] for x in n)/m,sum(x[1] for x in n)/m),'old seeds',s)
f=R+'.hf27/o8hb/gate_text.jsonl'
if os.path.exists(f):
    N=[json.loads(l) for l in open(f)]; ot=defaultdict(list)
    for l in open(R+'.hf27/o8/textonly_twohop.jsonl'):
        r=json.loads(l); ot[r['key']]+=r['spans']
    for pos in ('desc','last'):
        q=[r for r in N if r['key'].endswith(pos)]; ks={r['key'] for r in q}
        n=[cnt(r['spans'],r['key']) for r in q]; c=[cnt(ot[k],k) for k in ks]
        print('text',pos,len(ks),'new %.3f/%.3f'%tuple(sum(x[i] for x in n)/len(n)/16 for i in (0,1)),'old %.3f/%.3f'%tuple(sum(x[i] for x in c)/len(c)/48 for i in (0,1)))
