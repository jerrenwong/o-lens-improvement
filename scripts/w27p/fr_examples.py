"""Item 2: dump real outputs for flip items (A4 maj pass & P1 fail, and reverse)."""
import json, sys
from fr_load import *
OUT = ROOT + '/.hf27/w27p/fr'
res = json.load(open(OUT + '/items.json'))
A = ('J++', 'A4', 'P1')
def j(s): return ' · '.join(t.strip() for t in s).replace('|', '¦')

def pick_items(fam, n):
    sh = res[fam]['share']
    a = sorted([i for i, s in sh.items() if s['A4'] > .5 and s['P1'] <= .5], key=lambda i: -(sh[i]['A4'] - sh[i]['P1']))[:n]
    b = sorted([i for i, s in sh.items() if s['P1'] > .5 and s['A4'] <= .5], key=lambda i: -(sh[i]['P1'] - sh[i]['A4']))[:n]
    return a, b

def dump(fam, ids, label, f, R, rows, gold_of, rivals_of, text_of, keyof):
    f.write(f'\n## {fam}: {label}\n')
    sh = res[fam]['share']
    for i in ids:
        g = gold_of(i); riv = rivals_of(i)
        f.write(f'\n### {i}  gold={g}  share J++/A4/P1 = ' + ' / '.join(f'{sh[i][a]:.2f}' for a in A) + '\n')
        f.write(f'- prompt tail: ...{text_of(i)}\n- rivals: {riv}\n')
        for a in A:
            r = rows[a][0].get(i, {})
            f.write(f'- {a} [{ARMS[a][0]}] pass={r.get("pass")} pick={r.get("pick", r.get("picks"))} role={r.get("role", r.get("cell_picks"))} quote={str(r.get("quote", r.get("quotes")))[:200]!r}\n')
        mg = matcher_gold(i); mr = matcher_riv(i)
        for a in A:
            s = rows[a][0].get(i, {}).get('summary', '') or ''
            ls = s.split('\n'); keep = []
            for n, l in enumerate(ls):
                tk = [t.strip() for t in l.split('] ', 1)[-1].split(' | ')]
                tg = ('G' if any(mg(t) for t in tk) else '') + ('R' if any(mr(t) for t in tk) else '')
                if tg: keep.append(f'{n}:{tg} {l[:160]}')
            f.write(f'- digest {a}: {len(ls)} lines; lines with gold(G)/rival(R):\n```\n' + '\n'.join(keep[:8]) + '\n```\n')
        rid = keyof(i)
        cells = sorted({k[1:] for k in R['J++'] if k[0] == rid})
        def score(c):
            pres = [any(mg(t) for t in R[a].get((rid,) + c, [])) for a in A]
            rv = sum(any(mr(t) for t in R[a].get((rid,) + c, [])) for a in A)
            return (2 * (any(pres) and not all(pres)) + any(pres) + rv, c[0])
        for c in sorted(cells, key=score, reverse=True)[:3]:
            f.write(f'- cell L{c[0]} p{c[1]}:\n')
            for a in A: f.write(f'  - {a}: {j(R[a].get((rid,) + c, []))}\n')

if __name__ == '__main__':
    f = open(OUT + '/examples.md', 'w')
    # multihop
    items = mmh_items(); fam = 'model_multihop'
    R = {a: readouts(a, fam) for a in A}; _, _, rows = verdicts(fam)
    def mg_m(i): it = items[i]; return matcher(it['mc']['forms'][it['mc']['gold']], it['mc'].get('exact_case', []))
    def mr_m(i):
        it = items[i]; ms = [matcher(it['mc']['forms'][o], it['mc'].get('exact_case', [])) for o in it['mc']['order'] if o != it['mc']['gold']]
        return lambda t: any(m(t) for m in ms)
    matcher_gold, matcher_riv = mg_m, mr_m
    a, b = pick_items(fam, 8)
    for ids, lab in [(a, 'A4 majority pass, P1 fail'), (b, 'P1 majority pass, A4 fail')]:
        dump(fam, ids, lab, f, R, rows, lambda i: items[i]['mc']['gold'], lambda i: [o for o in items[i]['mc']['order'] if o != items[i]['mc']['gold']],
             lambda i: items[i]['text'][-170:], lambda i: i)
    # introspection
    bank, forms = intro_bank(); fam = 'introspection'
    R = {a: readouts(a, fam) for a in A}; _, _, rows = verdicts(fam)
    opts = lambda i: [o['label'] for o in bank[i]['options'] if o['source'] == 'cluster_neighbour']
    matcher_gold = lambda i: matcher(forms.get(bank[i]['gold'], [bank[i]['gold']]))
    def mr_i(i):
        ms = [matcher(forms.get(o, [o])) for o in opts(i)]
        return lambda t: any(m(t) for m in ms)
    matcher_riv = mr_i
    a, b = pick_items(fam, 5)
    for ids, lab in [(a, 'A4 majority pass, P1 fail'), (b, 'P1 majority pass, A4 fail')]:
        dump(fam, ids, lab, f, R, rows, lambda i: bank[i]['gold'], opts, lambda i: bank[i].get('visible_text', '')[-150:].replace('\n', ' '), lambda i: bank[i]['readout_of'])
    # msdm
    fam = 'model_specific_directed_modulation'
    _, _, rows = verdicts(fam); sh = res[fam]['share']
    f.write('\n## msdm flips\n')
    for i, s in sh.items():
        if s['J++'] != s['P1'] or s['A4'] != s['P1']:
            f.write(f'\n### {i} share {s}\n')
            for a in A:
                r = rows[a][0].get(i, {})
                f.write(f'- {a}: ' + json.dumps({k: r.get(k) for k in ('pass', 'gold', 'option_any_hit', 'gold_cell_rate', 'distractor_rate', 'distractor_cell_rate')}) + '\n```\n' + r.get('summary', '')[:1500] + '\n```\n')
    f.close()
