"""Mechanical counts for the items read in fr_examples (bridge/gold cells, rival cells per arm), and decided judgings per arm."""
import json
from fr_load import *
from fr_examples import pick_items, A
res = json.load(open(ROOT + '/.hf27/w27p/fr/items.json'))
items = mmh_items(); fam = 'model_multihop'; R = {a: readouts(a, fam) for a in A}
_, _, rows = verdicts(fam)
def cnt(R, iid, mg, mr):
    b = r = 0
    for k, t in R.items():
        if k[0] != iid: continue
        b += any(mg(x) for x in t); r += any(mr(x) for x in t)
    return b, r
for lab, ids in zip(['A4+P1-', 'P1+A4-'], pick_items(fam, 8)):
    print(lab)
    for i in ids:
        mc = items[i]['mc']; ec = mc.get('exact_case', [])
        mg = matcher(mc['forms'][mc['gold']], ec); ms = [matcher(mc['forms'][o], ec) for o in mc['order'] if o != mc['gold']]
        mr = lambda t: any(m(t) for m in ms)
        roles = {a: [rows[a][j].get(i, {}).get('role') for j in range(len(rows[a]))] for a in A}
        print(' ', i, {a: cnt(R[a], i, mg, mr) for a in A}, roles)
bank, forms = intro_bank(); fam = 'introspection'; R = {a: readouts(a, fam) for a in A}
_, _, rows = verdicts(fam)
for lab, ids in zip(['A4+P1-', 'P1+A4-'], pick_items(fam, 5)):
    print(lab)
    for i in ids:
        mg = matcher(forms.get(bank[i]['gold'], [bank[i]['gold']])); rid = bank[i]['readout_of']
        g = {a: [k[1:] for k, t in R[a].items() if k[0] == rid and any(mg(x) for x in t)] for a in A}
        print(' ', i, g)
for f in ['introspection', 'model_multihop']:
    for a in ['J++', 'A4', 'P1']:
        for j in ARMS[a]:
            d, v = load(j, f); print(f, j, 'decided', len(d), round(v, 3))
