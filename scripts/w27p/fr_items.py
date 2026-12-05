"""Item 1: per-item verdicts, majority pass, cross-tabs, stability."""
import json, collections
from fr_load import *
OUT = ROOT + '/.hf27/w27p/fr'

def maj(l): return sum(l) / len(l) > 0.5   # majority pass: strictly more than half of judgings pass

res = {}
for fam in FAMS:
    V, vals, _ = verdicts(fam)
    ids = sorted(set(V['J++']) & set(V['A4']) & set(V['P1']))
    share = {i: {a: sum(V[a][i]) / len(V[a][i]) for a in V} for i in ids}
    nj = {i: {a: len(V[a][i]) for a in V} for i in ids}
    M = {i: {a: maj(V[a][i]) for a in V} for i in ids}
    stable = {a: sum(len(set(V[a][i])) == 1 for i in ids) for a in V}
    ties = {a: sum(sum(V[a][i]) * 2 == len(V[a][i]) for i in ids) for a in V}
    ct = {}
    for x, y in [('J++', 'A4'), ('J++', 'P1'), ('A4', 'P1')]:
        c = collections.Counter((M[i][x], M[i][y]) for i in ids)
        ct[f'{x} x {y}'] = {f'{x}{"+" if a else "-"} {y}{"+" if b else "-"}': c[(a, b)] for a in (True, False) for b in (True, False)}
    mpass = {a: sum(M[i][a] for i in ids) for a in V}
    res[fam] = {'n_items': len(ids), 'family_value_mean': {a: sum(v) / len(v) for a, v in vals.items()},
                'majority_pass': mpass, 'stable': stable, 'ties': ties, 'crosstab': ct,
                'share': share, 'n_judgings_decided': nj}
    print(fam, len(ids), 'mean', {a: round(sum(v) / len(v), 4) for a, v in vals.items()}, 'maj', mpass, 'stable', stable, 'ties', ties)
    for k, v in ct.items(): print('  ', k, v)
json.dump(res, open(OUT + '/items.json', 'w'), indent=1)

# --- extras: stability at equal judging count (first 3 of each arm), majority with ties (share >= 0.5), P1 introspection without the partial judging
ex = {}
for fam in FAMS:
    V, vals, _ = verdicts(fam)
    ids = sorted(set(V['J++']) & set(V['A4']) & set(V['P1']))
    st3 = {a: sum(len(set(V[a][i][:3])) == 1 for i in ids if len(V[a][i]) >= 3) for a in V}
    ge = {a: sum(sum(V[a][i]) / len(V[a][i]) >= .5 for i in ids) for a in V}
    sd = {a: (sum((x - sum(v) / len(v)) ** 2 for x in v) / (len(v) - 1)) ** .5 if len(v) > 1 else None for a, v in vals.items()}
    ex[fam] = {'stable_first3': st3, 'share_ge_half': ge, 'sd_judgings': sd}
    print(fam, ex[fam])
_, v = load('jpp_P1_L5', 'introspection')
ex['P1_intro_without_jpp_P1_L5'] = sum(load(j, 'introspection')[1] for j in ARMS['P1'][1:]) / 2
r = json.load(open(f'{B}/jpp_P1_L5/introspection/results.json'))['numbers']['extras']['summary']
ex['jpp_P1_L5_intro_summary'] = {k: r.get(k) for k in ('n_items_summarized', 'n_items_unsummarized', 'n_items_partial', 'n_parts_unsummarized')}
for j in ['jpp_P1r2_L5', 'jpp_A4_L5', 'jpp_L5']:
    r = json.load(open(f'{B}/{j}/introspection/results.json'))['numbers']['extras']['summary']
    ex[j + '_intro_summary'] = {k: r.get(k) for k in ('n_items_summarized', 'n_items_unsummarized', 'n_items_partial', 'n_parts_unsummarized')}
print({k: v for k, v in ex.items() if 'intro' in k})
json.dump(ex, open(OUT + '/items_extra.json', 'w'), indent=1)
