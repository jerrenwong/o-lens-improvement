"""Item 3: mechanical statistics from readout files only (no model, no judge)."""
import sys, json, collections
from fr_load import *

def mmh_stats(R, J, items, layers=None):
    """R, J: {(id,L,p): tokens}. returns dict of stats over cells with layer in layers."""
    layers = layers or L5
    keep = []; per = collections.defaultdict(lambda: {'bcells': 0, 'best': 99, 'riv': set(), 'rcells': 0, 'sup': collections.Counter()})
    for k, toks in R.items():
        iid, L, p = k
        if L not in layers or iid not in items: continue
        if k in J: keep.append(len(set(toks) & set(J[k])) / 10)
        it = items[iid]; mc = it['mc']; ec = mc.get('exact_case', [])
        s = per[iid]
        for opt in mc['order']:
            m = matcher(mc['forms'][opt], ec)
            ranks = [i for i, t in enumerate(toks) if m(t)]
            if not ranks: continue
            s['sup'][opt] += 1
            if opt == mc['gold']:
                s['bcells'] += 1; s['best'] = min(s['best'], ranks[0])
            else:
                s['riv'].add(opt)
        if any(matcher(mc['forms'][o], ec)(t) for o in mc['order'] if o != mc['gold'] for t in toks): s['rcells'] += 1
    n = len(per)
    hit = [s for s in per.values() if s['bcells']]
    def bsup(iid, s):
        g = items[iid]['mc']['gold']; b = s['sup'][g]; r = max([v for o, v in s['sup'].items() if o != g] or [0])
        return b > r
    return {
        'kept': sum(keep) / len(keep) if keep else float('nan'),
        'n_items': n,
        'bridge_any': len(hit) / n,
        'bridge_cells': sum(s['bcells'] for s in per.values()) / n,
        'best_rank': sum(s['best'] for s in hit) / len(hit) if hit else float('nan'),
        'rivals_distinct': sum(len(s['riv']) for s in per.values()) / n,
        'rival_cells': sum(s['rcells'] for s in per.values()) / n,
        'bridge_beats_rival': sum(bsup(i, s) for i, s in per.items()) / n,
    }

def intro_stats(R, J, bank, forms, ids, layers=None):
    layers = layers or L5
    keep = []; gold = collections.Counter(); seen = set()
    for k, toks in R.items():
        iid, L, p = k
        if L not in layers or iid not in ids: continue
        seen.add(iid)
        if k in J: keep.append(len(set(toks) & set(J[k])) / 10)
        g = bank[iid].get('gold')
        if g and any(matcher(forms.get(g, [g]))(t) for t in toks): gold[iid] += 1
    return {'kept': sum(keep) / len(keep), 'n_items': len(seen), 'gold_any': len(gold) / len(seen), 'gold_cells': sum(gold.values()) / len(seen)}

def run(extra=None):
    """extra: {name: {fam: path}} for counterfactual readouts."""
    items = mmh_items(); items = {k: v for k, v in items.items() if v['cat'] == 'invented'}
    bank, forms = intro_bank(); ids = {k for k, v in bank.items() if v.get('kind') == 'inject' and v.get('headline')}
    arms = ['J++', 'A4', 'P1', 'A1', 'P1u', 'P1c']
    out = {}
    for fam in ['model_multihop', 'introspection']:
        J = readouts('J++', fam)
        srcs = {a: (a, None) for a in arms}
        for n, d in (extra or {}).items(): srcs[n] = (n, d[fam])
        for name, (a, p) in srcs.items():
            R = J if a == 'J++' else readouts(a, fam, p)
            for lay in [None] + L5:
                key = (fam, name, 'pooled' if lay is None else lay)
                out[key] = mmh_stats(R, J, items, [lay] if lay else None) if fam == 'model_multihop' else intro_stats(R, J, bank, forms, ids, [lay] if lay else None)
            print(fam, name, out[(fam, name, 'pooled')], flush=True)
    return out

if __name__ == '__main__':
    extra = json.loads(sys.argv[2]) if len(sys.argv) > 2 else None
    out = run(extra)
    json.dump({'|'.join(map(str, k)): v for k, v in out.items()}, open(sys.argv[1], 'w'), indent=1)
