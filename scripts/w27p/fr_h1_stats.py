"""H1 tables from .hf27/w27p/cf (stats_<fam>.jsonl + re-decoded readouts)."""
import json, collections
from fr_load import *
CF = ROOT + '/.hf27/w27p/cf'
items = {k: v for k, v in mmh_items().items() if v['cat'] == 'invented'}
def q(xs):
    xs = sorted(xs); n = len(xs); return [round(xs[int(p * (n - 1))], 3) for p in (.25, .5, .75)]
out = {}
for fam in ['model_multihop', 'introspection']:
    S = {}
    for l in open(f'{CF}/stats_{fam}.jsonl'):
        d = json.loads(l); S[(d['id'], d['layer'], d['pos'])] = d
    Rv = {v: readouts(None, fam, f'{CF}/{v}/{fam}.jsonl') for v in ['jpp', 'A4', 'P1']}
    # check against stored readouts
    chk = {}
    for v, a in [('jpp', 'J++'), ('A4', 'A4'), ('P1', 'P1')]:
        st = readouts(a, fam); ks = [k for k in Rv[v] if k in st]
        chk[v] = (sum(Rv[v][k] == st[k] for k in ks), sum(set(Rv[v][k]) == set(st[k]) for k in ks), len(ks))
    J = Rv['jpp']
    kept = lambda R, k: len(set(R[k]) & set(J[k])) / 10
    res = {'check_identical_list/same_set/n': chk}
    for L in L5 + ['pooled']:
        ks = [k for k in S if L == 'pooled' or k[1] == L]
        res[str(L)] = {'n': len(ks), 'rA4_q': q([S[k]['r_A4'] for k in ks]), 'rP1_q': q([S[k]['r_P1'] for k in ks]),
                       'cos_q': q([S[k]['cos_A4_P1'] for k in ks]),
                       'keptA4_q': q([kept(Rv['A4'], k) for k in ks]), 'keptP1_q': q([kept(Rv['P1'], k) for k in ks])}
    # binned: A4 term size vs kept vs bridge kept (multihop)
    bins = [0, .1, .2, .3, .4, .5, 10]; tab = collections.defaultdict(lambda: collections.Counter())
    for k, s in S.items():
        r = s['r_A4']; b = next(i for i in range(6) if bins[i] <= r < bins[i + 1])
        t = tab[b]; t['n'] += 1; t['keptA4'] += kept(Rv['A4'], k); t['keptP1'] += kept(Rv['P1'], k)
        if fam == 'model_multihop' and k[0] in items:
            mc = items[k[0]]['mc']; m = matcher(mc['forms'][mc['gold']], mc.get('exact_case', []))
            if any(m(x) for x in J[k]):
                t['bJ'] += 1; t['bA4'] += any(m(x) for x in Rv['A4'][k]); t['bP1'] += any(m(x) for x in Rv['P1'][k])
    res['bins_rA4'] = {f'{bins[b]}-{bins[b+1]}': {'n': t['n'], 'keptA4': round(t['keptA4'] / t['n'], 3), 'keptP1': round(t['keptP1'] / t['n'], 3),
                       **({'bridge_cells_J': t['bJ'], 'bridge_kept_A4': round(t['bA4'] / max(t['bJ'], 1), 3), 'bridge_kept_P1': round(t['bP1'] / max(t['bJ'], 1), 3)} if fam == 'model_multihop' else {})}
                       for b, t in sorted(tab.items())}
    out[fam] = res; print(fam, json.dumps(res, indent=0)[:3000])
json.dump(out, open(ROOT + '/.hf27/w27p/fr/h1.json', 'w'), indent=1)
