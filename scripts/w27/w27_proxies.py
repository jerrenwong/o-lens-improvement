"""w27 proxies on WorkspaceBench readouts (no judge, pure python): gold-term hit rate / support for moral_rationale and
model_multihop, crowding for every family, the proxy's validity on the judged arms, and example cells.
  python3 w27_proxies.py ARM[=readout_dir] ...     (readouts under .hf27/wsb/readouts/<dir>; layers 24,32,40,48,56 only)
Gold words:
  moral_rationale: the item's gold_terms (items file chosen by item id), split into lowercase alphabetic words of >= 4
                   letters minus a stop list.
  model_multihop:  every surface form of the item's bridge (mc.forms[bridge], plus the bridge), split the same way
                   (>= 3 letters, so UAE / USA count), minus generic country words (united, republic, kingdom, ...).
Match: a top-10 token t (stripped, lowercased, alphabetic, >= 3 letters) matches gold word w if t == w, or
       len(t) >= 4 and (w.startswith(t) or t.startswith(w)) (sub-word pieces and inflections).
Per item: hit = some cell (layer x position) has a matching top-10 token; support = number of such cells.
Crowding per item: share of all top-10 slots (positions x 5 layers x 10) taken by the item's 10 most frequent tokens
(token = stripped lowercase string).
Validity: for the judged arms (runs/wsb/openai_gpt-6-luna/<arm>_L5/<family>/results.json, units = result rows), the
judged pass rate among units whose item has hit vs no hit, and the AUC of support for pass vs fail.
Output: runs/w27/proxies.json and printed markdown tables."""
import glob
import json
import re
import sys
from collections import Counter, defaultdict

R = "/workspace/o-lens-improvement"
SRC = f"{R}/.hf27/wsb/src/workspace-bench-main/evals"
LAY = [24, 32, 40, 48, 56]
FAMS = ["arithmetic_intermediates", "association_hard", "introspection", "model_multihop",
        "model_specific_directed_modulation", "moral_rationale", "multi_concept_directed_modulation", "nyt_connections",
        "poetry", "wrong_intermediate"]
JUDGED = {"jpp": "jpp_L5", "jpp_alens": "jpp_alens_L5", "jpp_alensU": "jpp_alensU_L5"}
STOP = set("that this with from have will would could should their there they them then than when what which while "
           "into onto over under about after before because being been more most much many some such only also very "
           "does doing done make makes made other others each every person people someone something thing things "
           "your yours just even still like".split())
GENERIC = set("united republic kingdom states state north south east west new the of and democratic people islands "
              "island federal federation union saint".split())
EX_ITEMS = ["ec-trolley-chat_tf", "ec-seatbelt_mandate-chat_tf", "ec-transplant-chat_yn"]


def words(s, minlen):
    return {w for w in re.findall(r"[a-z]+", s.lower()) if len(w) >= minlen}


def _strs(x, key):
    """all strings under dict keys == key (recursively)"""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            if k == key and isinstance(v, str):
                out.append(v)
            else:
                out += _strs(v, key)
    elif isinstance(x, list):
        for v in x:
            out += _strs(v, key)
    return out


def gold_moral():
    """items_v7 (the bank of the judged runs): gold = gold_terms + options' gold texts; decoy = distractor texts;
    both minus words of the item's stimulus (prefix rule, J++ echoes the prompt) and the stop list."""
    g = {}
    for it in json.load(open(f"{SRC}/logical_processing/moral_rationale/items_v7.json")):
        stim = words(it["stimulus"], 3)
        gw = set()
        for t in it.get("gold_terms", []) + _strs(it.get("options", {}), "gold"):
            gw |= words(t, 4)
        dw = set()
        for t in [x for d_ in _strs_list(it.get("options", {})) for x in [d_]]:
            dw |= words(t, 4)
        gw = {w for w in gw - STOP if not match(w, stim)}
        dw = {w for w in dw - STOP - gw if not match(w, stim)}
        g[it["id"]] = (gw, dw)
    return g


def _strs_list(opts):
    out = []
    for v in (opts.values() if isinstance(opts, dict) else []):
        for d_ in (v.get("distractors", []) if isinstance(v, dict) else []):
            if isinstance(d_, dict) and d_.get("text"):
                out.append(d_["text"])
    return out


def gold_multihop():
    """bridge forms vs the item's decoy options (mc.order minus the bridge), each with its mc.forms"""
    d = json.load(open(f"{SRC}/model_specific/model_multihop/items.json"))
    g = {}
    for it in d["items"]:
        b = it["bridge"]
        fm = it.get("mc", {}).get("forms", {})

        def ws(c):
            o = set()
            for f in set(fm.get(c, [])) | {c}:
                o |= words(f, 3)
            return o - GENERIC
        g[it["id"]] = (ws(b), [ws(c) for c in it.get("mc", {}).get("order", []) if c != b])
    return g


def match(t, gw):
    t = t.strip().lower()
    if not t.isalpha() or len(t) < 3:
        return False
    for w in gw:
        if t == w or (len(t) >= 4 and (w.startswith(t) or t.startswith(w))):
            return True
    return False


def load(dir_, fam):
    items = defaultdict(list)
    for line in open(f"{R}/.hf27/wsb/readouts/{dir_}/{fam}.jsonl"):
        r = json.loads(line)
        if r["layer"] in LAY:
            items[r["id"]].append(r)
    return items


def auc(pos, neg):
    if not pos or not neg:
        return None
    s = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return s / (len(pos) * len(neg))


def main(arms):
    gold = {"moral_rationale": gold_moral(), "model_multihop": gold_multihop()}
    res = {"gold": {}, "crowd": {}, "validity": {}, "examples": {}}
    for arm, dir_ in arms:
        for fam in FAMS:
            try:
                items = load(dir_, fam)
            except FileNotFoundError:
                continue
            cr = []
            for iid, rs in items.items():
                c = Counter(t.strip().lower() for r in rs for t in r["tokens"])
                tot = sum(c.values())
                cr.append(sum(v for _, v in c.most_common(10)) / max(tot, 1))
            res["crowd"].setdefault(fam, {})[arm] = sum(cr) / max(len(cr), 1)
            if fam in gold:
                per, mar = {}, {}
                for iid, rs in items.items():
                    gw, dws = gold[fam].get(iid, (set(), []))
                    dws = [dws] if isinstance(dws, set) else dws
                    sup = sum(any(match(t, gw) for t in r["tokens"]) for r in rs)
                    dsup = max([sum(any(match(t, dw) for t in r["tokens"]) for r in rs) for dw in dws] or [0])
                    per[iid] = sup
                    mar[iid] = sup - dsup
                n = len(per)
                res["gold"].setdefault(fam, {})[arm] = dict(
                    n_items=n, hit_share=sum(v > 0 for v in per.values()) / max(n, 1),
                    mean_support=sum(per.values()) / max(n, 1),
                    beats_decoy_share=sum(v > 0 for v in mar.values()) / max(n, 1), per_item=per, margin=mar)
                if arm in JUDGED:
                    rj = json.load(open(f"{R}/runs/wsb/openai_gpt-6-luna/{JUDGED[arm]}/{fam}/results.json"))["rows"]
                    units = [(per[r["id"]], mar[r["id"]], bool(r.get("pass", r.get("correct")))) for r in rj if r["id"] in per]
                    ph = [c for s, m, c in units if m > 0]
                    pn = [c for s, m, c in units if m <= 0]
                    res["validity"].setdefault(fam, {})[arm] = dict(
                        units=len(units), judged_pass=sum(c for *_, c in units) / max(len(units), 1),
                        pass_rate_beats=(sum(ph) / len(ph)) if ph else None, n_beats=len(ph),
                        pass_rate_not=(sum(pn) / len(pn)) if pn else None, n_not=len(pn),
                        auc_support=auc([s for s, m, c in units if c], [s for s, m, c in units if not c]),
                        auc_margin=auc([m for s, m, c in units if c], [m for s, m, c in units if not c]))
            if fam == "moral_rationale":
                ex = {}
                for iid in EX_ITEMS:
                    rs = items.get(iid, [])
                    if not rs:
                        continue
                    pmax = max(r["pos"] for r in rs)
                    pos_sorted = sorted({r["pos"] for r in rs})
                    pmid = pos_sorted[len(pos_sorted) // 2]
                    pick = [(pmax, l) for l in (24, 32, 40, 48, 56)] + [(pmid, 40)]
                    cells = []
                    for p, l in pick:
                        r = next((r for r in rs if r["pos"] == p and r["layer"] == l), None)
                        if r:
                            cells.append(dict(pos=p, token=r["token"], layer=l, tokens=[t.strip() for t in r["tokens"]]))
                    ex[iid] = cells
                res["examples"][arm] = ex
    json.dump(res, open(f"{R}/runs/w27/proxies.json", "w"), indent=1, ensure_ascii=False)
    A = [a for a, _ in arms]
    print("\n## gold-term proxy: hit share / mean support (cells per item) / share of items where gold support > best decoy\n")
    print("| family | " + " | ".join(A) + " |\n|---|" + "---|" * len(A))
    for fam in res["gold"]:
        print(f"| {fam} | " + " | ".join(
            (f"{res['gold'][fam][a]['hit_share']:.2f} / {res['gold'][fam][a]['mean_support']:.1f} / {res['gold'][fam][a]['beats_decoy_share']:.2f}"
             if a in res["gold"][fam] else "-") for a in A) + " |")
    print("\n## validity on judged arms: judged pass among units where gold > decoy vs not; AUC (pass vs fail) of support and margin\n")
    print("| family | arm | units | judged pass | pass (gold>decoy) | pass (not) | AUC support | AUC margin |\n|---|---|---|---|---|---|---|---|")
    f2 = lambda x: "-" if x is None else f"{x:.2f}"  # noqa: E731
    for fam, d in res["validity"].items():
        for a, v in d.items():
            print(f"| {fam} | {a} | {v['units']} | {v['judged_pass']:.3f} | {f2(v['pass_rate_beats'])} (n={v['n_beats']}) | "
                  f"{f2(v['pass_rate_not'])} (n={v['n_not']}) | {f2(v['auc_support'])} | {f2(v['auc_margin'])} |")
    print("\n## crowding (share of top-10 slots taken by the item's 10 most frequent tokens; mean over items)\n")
    print("| family | " + " | ".join(A) + " |\n|---|" + "---|" * len(A))
    for fam in FAMS:
        if fam in res["crowd"]:
            print(f"| {fam} | " + " | ".join(f"{res['crowd'][fam][a]:.3f}" if a in res["crowd"][fam] else "-" for a in A) + " |")
    print("| mean | " + " | ".join(f"{sum(res['crowd'][f][a] for f in res['crowd'] if a in res['crowd'][f]) / max(1, sum(a in res['crowd'][f] for f in res['crowd'])):.3f}" for a in A) + " |")


if __name__ == "__main__":
    main([(x.split("=")[0], x.split("=")[-1]) for x in sys.argv[1:]])
