"""th1 / experiment 4 (two-hop): item set from the PUBLIC TwoHopFact dataset (Yang et al. 2024, "Do Large Language
Models Latently Perform Multi-Hop Reasoning?", HF soheeyang/TwoHopFact, CC-BY-4.0, rev 59a84cd; 45,595 rows),
downloaded to .hf27/twohop/TwoHopFact.csv. No prompt is written by us: every prompt is a dataset column.

Per row (e1 --r1--> e2 = BRIDGE --r2--> e3 = answer):
  twohop    r2(r1(e1)).prompt              "The author of the novel Animal Farm was born in the city of"
  desc      r2(r1(e1)).subject_cut.prompt  "The author of the novel Animal Farm"  (descriptor; its last token is read)
  onehop    r1(e1).prompt                  "The author of the novel Animal Farm is"  (does the model know the bridge?)
  ctl_a     r2(r1(e1')).prompt             same relation template, different e1 -> different bridge (control a)
  ctl_b     cot.r1(e1).prompt              bridge named explicitly before the two-hop query (control b, upper bound)
  ctl_d     r2(r1'(e1)).prompt             same e1, different first relation (extra surface control, dataset-given)
  (control c = shuffled bridge labels is done at analysis time, scripts/th1/hop_analyze.py)
Filters (tokenizer only; the model-dependent ones -- not the next token, correctness -- are applied at run time):
  F1 bridge token: " " + e2 is ONE token (primary set) | else its first token is "informative" (normal form >= 4
     letters, not a stop word; secondary set, scored by the first token)
  F2 bridge absent from the two-hop prompt: no alias of e2, and not the bridge token's normal form as a word
  F3 bridge != answer: the bridge's normal form is not the answer's first-token normal form, e2 is not an alias of
     e3, and the bridge's normal form is not a word of any answer alias ("Mongolia" -> "national anthem of Mongolia")
  F4 the descriptor's tokens are a prefix of the two-hop prompt's tokens (so its last token can be located)
  F5 duplicates of the two-hop prompt dropped; caps: <= 3 items per (category, bridge), <= 400 per category and set (seed 0)
  ctl_a kept only when e1' is itself a row of the dataset with a bridge whose normal form differs from this bridge.
Output .hf27/twohop/items_<tag>.json (list of dicts) + printed counts after each filter.
Usage: python hop_data.py <hf model | tiny dir> [--cap_cat 300] [--cap_bridge 3]
"""
import argparse
import ast
import csv
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/../ph1")
from ph1_common import R, tag_of  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--cap_cat", type=int, default=400)
ap.add_argument("--cap_bridge", type=int, default=3)
ap.add_argument("--csv", default=f"{R}/.hf27/twohop/TwoHopFact.csv")
args = ap.parse_args()
TAG = tag_of(args.model)
STOP = set("the a an and or but of in on for to with from by at as is was are were be been this that these those his "
           "her their its my our your he she they we you i it not no one two new old first last san los las del de la "
           "le saint st sir lord king queen prince mount lake river north south east west great little big".split())


def normal_form(s):  # = auto/filters.normal_form
    s = s.strip()
    if s[:1] in ("_", "▁", "Ġ"):
        s = s[1:]
    s = s.lower()
    if s.endswith("s") and sum(c.isalpha() for c in s[:-1]) >= 3:
        s = s[:-1]
    return s


def aliases(x, first):
    try:
        a = ast.literal_eval(x)
        flat = [s for tup in a for s in tup] if a and isinstance(a[0], tuple) else list(a)
    except Exception:
        flat = []
    return [first] + [s for s in flat if s and s != first]


def main():
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(args.model)
    enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
    rows = list(csv.DictReader(open(args.csv)))
    cnt = Counter(total=len(rows))
    by_desc = {}
    for r in rows:
        by_desc.setdefault(r["r2(r1(e1)).subject_cut.prompt"], r["e2.value"])
    items, seen = [], set()
    for r in rows:
        e2, e3 = r["e2.value"], r["e3.value"]
        a2, a3 = aliases(r["e2.aliases"], e2), aliases(r["e3.aliases"], e3)
        p2 = r["r2(r1(e1)).prompt"]
        bt = enc(" " + e2)
        single = len(bt) == 1
        bnf = normal_form(tok.decode(bt[:1]))
        if not single and (sum(c.isalpha() for c in bnf) < 4 or bnf in STOP):
            cnt["F1 bridge not single and first token uninformative"] += 1; continue
        low = p2.lower()
        if any(a.lower() in low for a in a2) or re.search(rf"\b{re.escape(bnf)}\b", low):
            cnt["F2 bridge in prompt"] += 1; continue
        anf = normal_form(tok.decode(enc(" " + e3)[:1]))
        if bnf == anf or e2.lower() in [a.lower() for a in a3] or \
                any(re.search(rf"\b{re.escape(bnf)}\b", a.lower()) for a in a3):
            cnt["F3 bridge == answer"] += 1; continue
        desc = r["r2(r1(e1)).subject_cut.prompt"]
        ids2, idsd = enc(p2), enc(desc)
        if ids2[:len(idsd)] != idsd:
            cnt["F4 descriptor not a token prefix"] += 1; continue
        if p2 in seen:
            cnt["F5 duplicate prompt"] += 1; continue
        seen.add(p2)
        ca = r["r2(r1(e1')).prompt"]
        e2a = by_desc.get(r["r2(r1(e1')).subject_cut.prompt"])
        ok_a = bool(ca) and e2a is not None and normal_form(tok.decode(enc(" " + e2a)[:1])) != bnf
        items.append(dict(uid=r["uid"], category=r["category"], comp=r["fact_comp_type"], e1=r["e1.value"], bridge=e2,
                          bridge_aliases=a2, answer=e3, answer_aliases=a3, bridge_tok=bt[0], bridge_single=single,
                          bridge_nf=bnf, twohop=p2, desc=desc, desc_last=len(idsd) - 1, onehop=r["r1(e1).prompt"],
                          ctl_a=ca if ok_a else None, ctl_a_bridge=e2a if ok_a else None,
                          ctl_b=r["cot.r1(e1).prompt"], ctl_d=r["r2(r1'(e1)).prompt"]))
    cnt["passed F1-F5"] = len(items)
    rng = random.Random(0)
    rng.shuffle(items)
    out, per_cb, per_c = [], Counter(), Counter()
    for it in items:
        kc = (it["category"], it["bridge_single"])
        kb = (it["category"], it["bridge_nf"])
        if per_cb[kb] >= args.cap_bridge or per_c[kc] >= args.cap_cat:
            continue
        per_cb[kb] += 1; per_c[kc] += 1
        out.append(it)
    out.sort(key=lambda x: int(x["uid"]))
    os.makedirs(f"{R}/.hf27/twohop", exist_ok=True)
    json.dump(out, open(f"{R}/.hf27/twohop/items_{TAG}.json", "w"), ensure_ascii=False, indent=0)
    for k, v in cnt.items():
        print(f"  {k}: {v}")
    s = [x for x in out if x["bridge_single"]]
    print(f"after caps: {len(out)} items ({len(s)} single-token bridge [primary], {len(out) - len(s)} first-token "
          f"[secondary]); ctl_a available {sum(x['ctl_a'] is not None for x in out)}; distinct bridges "
          f"{len({x['bridge'] for x in out})}")
    print("per category (single / first-token):")
    cc = defaultdict(lambda: [0, 0])
    for x in out:
        cc[x["category"]][0 if x["bridge_single"] else 1] += 1
    for c, (a, b) in sorted(cc.items(), key=lambda z: -sum(z[1])):
        print(f"  {c}: {a} / {b}")
    print("examples:", [(x["twohop"], x["bridge"]) for x in s[:5]])
    print(f"saved .hf27/twohop/items_{TAG}.json")


if __name__ == "__main__":
    main()
