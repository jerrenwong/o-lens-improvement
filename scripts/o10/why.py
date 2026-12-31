"""Why asked lenses lose on WSB association_hard: counts over all 50 items, sample 0 at each position (what the judge saw)."""
import json,glob,re,collections
import numpy as np
R='/workspace/o-lens-improvement/.hf27/'
key=json.load(open(R+'o9/sj/o10a_key.json')); A={}
for p in glob.glob('runs/o9/sj/o10a/a_*.json'): A.update(json.load(open(p)))
B={i['name']:i for i in json.load(open(R+'wsb/src/workspace-bench-main/evals/association/association_hard/items_v3.json'))['items']}
it=next(iter(B.values())); print('item keys',list(it),'mc',list(it['mc']))
f=lambda s:' '.join(re.sub(r"[^\w\s']",' ',s.lower()).split())
STOP=set('a an the of in on and or to with for from un une le la les de des du el los las der die das ein eine o os as um uma made by at is it its his her their that this into'.split())
TASK=re.compile(r"summar|sentence|translat|json|format|concise|brief|key point|paragraph|word count|instruction|request|prompt|task|output|respon|answer|constraint|bullet|character count|single|resum|résum",re.I)
cw=lambda s:{w for w in f(s).split() if w not in STOP and len(w)>2}
arms=['INV_NEXT','INV_ASKL','RL150_NEXT','RL150_ASKL','RL150_ASKS','RL150_ASKL_kl0.1','REL150']
out=collections.defaultdict(dict)
for q,k in key.items():
    if k['fam']=='association_hard': out[k['id']][k['arm'].replace('o10_','')]=A[q]['answer']
print('arm | right/cannot tell/wrong option | % readouts with task words | gold word somewhere (items) | positions w/ gold word per item | distinct prompt content words covered % | words per item')
for a in arms:
    rd=collections.defaultdict(list)
    for l in open(R+f'wsb/readouts/o10_{a}/association_hard.jsonl'):
        r=json.loads(l); rd[r['id']].append(r['samples'][0])
    c=collections.Counter(); T=[];G=[];P=[];C=[];W=[]
    for i,b in B.items():
        if i not in rd: continue
        g=b['mc']['gold']; ans=out[i][a]; c['right' if f(ans)==f(g) else 'ct' if 'cannot' in ans.lower() else 'wrong']+=1
        gw=cw(g); h=[bool(gw&set(f(s).split())) for s in rd[i]]; G.append(any(h)); P.append(sum(h)); T+=[bool(TASK.search(s)) for s in rd[i]]
        txt=' '.join(str(v) for kk,v in b.items() if kk in('prompt','text','passage')); pw={w for w in cw(txt) if len(w)>4}; allw=set(f(' '.join(rd[i])).split()); C.append(len(pw&allw)/max(1,len(pw))); W.append(sum(len(s.split()) for s in rd[i]))
    print(a.ljust(17),dict(c),round(100*np.mean(T),1),sum(G),round(np.mean(P),2),round(100*np.mean(C),1),round(np.mean(W)))
