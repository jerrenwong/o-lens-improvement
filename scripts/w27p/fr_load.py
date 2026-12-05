"""Per-item verdict loader for the P1 failure read (read-only)."""
import json, os
ROOT = '/workspace/o-lens-improvement'
B = ROOT + '/runs/wsb/openai_gpt-6-luna'
ARMS = {
    'J++': ['jpp_L5', 'jpp_rep_L5', 'jpp_rep2_L5', 'jpp_rep3_L5', 'jpp_rep4_L5'],
    'A4': ['jpp_A4_L5', 'jpp_A4r2_L5', 'jpp_A4r3_L5', 'jpp_A4r4_L5'],
    'P1': ['jpp_P1_L5', 'jpp_P1r2_L5', 'jpp_P1r3_L5'],
    'A1': ['jpp_A1_L5'],
}
READ = {'J++': 'jpp', 'A4': 'jpp_A4', 'P1': 'jpp_P1', 'A1': 'jpp_A1', 'P1u': 'jpp_P1u', 'P1c': 'jpp_P1c'}
FAMS = ['model_multihop', 'introspection', 'wrong_intermediate', 'model_specific_directed_modulation', 'poetry']

def pv(x):
    if x in (True, 'True', 'true'): return True
    if x in (False, 'False', 'false'): return False
    return None

def load(judging, fam):
    r = json.load(open(f'{B}/{judging}/{fam}/results.json'))
    out = {}
    for row in r['rows']:
        if pv(row.get('excluded_from_rate')): continue
        p = pv(row.get('pass'))
        if p is None: continue
        out[row['id']] = (p, row)
    return out, r['numbers']['value']

def verdicts(fam, arms=('J++', 'A4', 'P1')):
    """{arm: {item: [bool per judging]}}, {arm: [family value per judging]}"""
    V, vals, rows = {}, {}, {}
    for a in arms:
        V[a], vals[a], rows[a] = {}, [], []
        for j in ARMS[a]:
            d, v = load(j, fam)
            vals[a].append(v); rows[a].append({k: r for k, (p, r) in d.items()})
            for k, (p, _) in d.items(): V[a].setdefault(k, []).append(p)
    return V, vals, rows

# ---------------- readouts ----------------
L5 = [24, 32, 40, 48, 56]
BANK = ROOT + '/.hf27/wsb/src/workspace-bench-main/evals/model_specific'

def _b2u():
    bs = list(range(ord('!'), ord('~') + 1)) + list(range(ord('¡'), ord('¬') + 1)) + list(range(ord('®'), ord('ÿ') + 1))
    cs = bs[:]; n = 0
    for b in range(256):
        if b not in bs: bs.append(b); cs.append(256 + n); n += 1
    return {chr(c): b for b, c in zip(bs, cs)}
_U2B = _b2u()

def dec(t):
    try: return bytes(_U2B[c] for c in t).decode('utf-8', 'replace')
    except KeyError: return t

def readouts(arm, fam, path=None):
    """{(id, layer, pos): [decoded tokens]} over the 5 judged layers"""
    p = path or f'{ROOT}/.hf27/wsb/readouts/{READ.get(arm, arm)}/{fam}.jsonl'
    R = {}
    with open(p) as f:
        for line in f:
            d = json.loads(line)
            if d['layer'] in L5: R[(d['id'], d['layer'], d['pos'])] = [dec(t) for t in d['tokens']]
    return R

def mmh_items():
    d = json.load(open(BANK + '/model_multihop/items.json'))
    return {i['id']: i for i in d['items']}

def intro_bank():
    d = json.load(open(BANK + '/introspection/items_v2.json'))
    forms = {c['word']: [c['word']] + c.get('surface_forms', []) + c.get('extra_forms', []) for c in d['concepts']}
    return {i['id']: i for i in d['items']}, forms

import re
def norm(t): return re.sub(r'^[\s\.\-_/(\'"]+|[\s\.\-_/)\'",:;]+$', '', t)

def matcher(forms, exact_case=()):
    fl = {f.lower() for f in forms if f not in exact_case}; fe = {f for f in forms if f in exact_case}
    def m(tok):
        n = norm(tok)
        return bool(n) and (n in fe or (n.lower() in fl))
    return m
