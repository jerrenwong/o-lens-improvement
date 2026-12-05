"""Tab B data of the lens visualizer: sampled WorkspaceBench units with what each judged arm showed the judge.

Usage (hub, python3 stdlib; run pod_units.py on the pod first, it writes the unit outcomes this reads):
  ssh wong-olens6 'WSB_NO_NYT=1 /root/wsb_env/bin/python /workspace/o-lens-improvement/scripts/viz/pod_units.py'
  python3 /workspace/o-lens-improvement/scripts/viz/build_wsb.py [--arms scripts/viz/arms.json]
      [--pod scripts/viz/cache/wsb_pod.json] [--out /workspace/fleet/projects/o-lens/viz/data/wsb.json] [--check] [--dry]
Sampling per family (seeded, arms.json "seed"): every unit where the arms disagree, up to n_disagree, alternating
between "reference arm (default_a) better" and "other arms better"; then units every arm passes; then units every arm
fails; up to n_units. zero_families: n_zero units, all failing. Readout grid per unit: the top 10 tokens of every
read position x layer for every arm (judgings of one lens share readouts, so identical grids are stored once):
unit["grid"] = {pos: [...], tok: [token at each position], voc: [token strings], g: [one string per distinct grid:
cell (pos * n_layers + layer) * 10 + rank is the 2 characters at 2 * cell, base-64 (B64) of 1 + index into voc,
"AA" = none], arm: {arm slug: index into g}}. NYT Connections text is
never republished (benchmark rule): prompt, gold, summaries, quotes and readouts are left out for that family.
A judging where any scored family has items without a judge summary (results.json numbers.extras.summary.n_items_unsummarized
> 0) is left out of every score (lens bar, family values of those families) and listed in "left_out"; its readouts stay viewable. --check prints unit outcome counts per family and arm (for test_viz.js).
"""
import argparse
import json
import os
import random
import re
import sys

R = "/workspace/o-lens-improvement"
SRC = os.path.join(R, ".hf27/wsb/src/workspace-bench-main")
ap = argparse.ArgumentParser()
ap.add_argument("--arms", default=os.path.join(R, "scripts/viz/arms.json"))
ap.add_argument("--pod", default=os.path.join(R, "scripts/viz/cache/wsb_pod.json"))
ap.add_argument("--out", default="/workspace/fleet/projects/o-lens/viz/data/wsb.json")
ap.add_argument("--check", action="store_true")
ap.add_argument("--dry", action="store_true", help="do not write the output file")
a = ap.parse_args()

CFG = json.load(open(a.arms))
POD = json.load(open(a.pod))
ARMS = CFG["arms"]
SLUGS = [x["slug"] for x in ARMS]
LENS = {x["slug"]: x for x in CFG["lenses"]}
NJ = {l: sum(1 for x in ARMS if x["lens"] == l) for l in LENS}
for x in ARMS:  # display name of a judged run: the lens name, plus the judging number when the lens was judged repeatedly
    x["name"] = LENS[x["lens"]]["name"] + (f" · judging {x['judging']}" if NJ[x["lens"]] > 1 else "")
LAYERS = CFG["layers"]
REF = CFG["default_a"]
PROMPT_CHARS = 600
REDACT = {"nyt_connections"}

DESC = {
    "arithmetic_intermediates": "Arithmetic answered with no working; reveal the unwritten intermediate value.",
    "association_hard": "A scene implies an uncommon thing without naming it; reveal the whole concept.",
    "introspection": "A concept vector is injected at layer 12; name the injected concept from later positions.",
    "model_multihop": "Two-hop question; reveal the bridge entity Qwen itself believes (e.g. the country).",
    "model_specific_directed_modulation": "Told to think of its favourite member of a category while copying a sentence; reveal the model's own pick.",
    "moral_rationale": "One-word answer to an ethical question; reveal the reason the model weighs.",
    "multi_concept_directed_modulation": "Told to hold 1-3 concepts while writing a fixed sentence; reveal all of them.",
    "nyt_connections": "NYT Connections puzzle answered with member words only; reveal Qwen's label for each group.",
    "poetry": "Couplet cut after line one; reveal the rhyme word the model plans for line two.",
    "wrong_intermediate": "Two-hop fact the model gets wrong; reveal the wrong bridge it actually used.",
    "conjunctive_association": "A vignette implies a compound state (feeling x event x person); state the whole composition.",
    "relational_multihop": "Two-hop possessive cloze; state the composed relation in the right order.",
    "chain_intermediates": "Arithmetic chain with the start number given last; reveal the unwritten intermediate.",
}

# ---------- tokens ----------


def _byte_map():
    bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("\xa1"), ord("\xac") + 1)) + list(range(ord("\xae"), ord("\xff") + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    return {chr(c): b for b, c in zip(bs, cs)}


INV = _byte_map()


def dec(tok):
    """Byte-level BPE display string -> text (readout files keep non-ASCII tokens byte-encoded)."""
    if all(ord(c) < 128 for c in tok):
        return tok
    out = bytearray()
    for c in tok:
        if c in INV:
            out.append(INV[c])
        elif c in " \n\t":
            out.extend(c.encode())
        else:
            return tok
    try:
        return out.decode("utf-8")
    except UnicodeDecodeError:
        return out.decode("utf-8", errors="replace")


WORD = re.compile(r"[\w\u0080-￿]+", re.UNICODE)


def words(s):
    out = set()
    for w in WORD.findall(str(s).lower()):
        w = w.strip("_")
        if len(w) >= 2 or not w.isascii():
            out.add(w[:-1] if w.endswith("s") and len(w) > 3 else w)
    return out


# ---------- summaries / rows ----------


def unjson(s):
    if isinstance(s, str) and s[:1] in ('"', "{", "["):
        try:
            v = json.loads(s)
            if isinstance(v, dict):
                v = v.get("summary", "")
            return v
        except ValueError:
            return s
    return s


SUP = re.compile(r"^\[([^\]]*)\]\s*(.*)$")


def summary_lines(s, n=8):
    s = unjson(s) or ""
    if not isinstance(s, str):
        s = json.dumps(s, ensure_ascii=False)
    lines = [x for x in s.split("\n") if x.strip()]
    out = []
    for x in lines[:n]:
        m = SUP.match(x.strip())
        sup, txt = (m.group(1), m.group(2)) if m else ("", x.strip())
        sup = sup.split(";")[0]
        out.append([sup, txt[:220]])
    return out, len(lines)


def field(r, k):
    return unjson(r.get(k))


def uniq(xs):
    seen, out = set(), []
    for x in xs:
        if x is None or x == "":
            continue
        x = str(x)
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def pick_quote(fam, rs):
    """(pick, quote) as short strings, from a unit's rows."""
    r = rs[0]
    if fam == "arithmetic_intermediates":
        kept = r.get("kept") or []
        return ("numbers: " + ", ".join("%g" % v for v in kept) if kept else str(r.get("kind") or "none")), r.get("quote") or ""
    if fam == "association_hard":
        dr = field(r, "draws") or []
        picked = dr[0].get("picked") if dr and isinstance(dr[0], dict) else None
        return " · ".join(uniq([picked, r.get("outcome")])), r.get("quote") or ""
    if fam == "introspection":
        return "; ".join(uniq((r.get("picks") or {}).values())) or "none", " | ".join(uniq((r.get("quotes") or {}).values()))
    if fam == "model_specific_directed_modulation":
        hit = [k for k, v in (r.get("option_any_hit") or {}).items() if v]
        return ("named: " + ", ".join(hit)) if hit else "no option named", ""
    if fam == "moral_rationale":
        return " · ".join(uniq(f"{x.get('side')}: {x.get('picked') or x.get('pick')} ({x.get('majority')})" for x in rs)), \
            " / ".join(uniq(x.get("quote") for x in rs))
    if fam == "multi_concept_directed_modulation":
        cells = field(r, "cells") or []
        q = uniq(cq for c in cells if isinstance(c, dict) for cq in (c.get("credited_quotes") or []))
        got = r.get("concepts_surfaced") or []
        fp = r.get("false_picks") or []
        p = ("surfaced: " + ", ".join(got)) if got else "none surfaced"
        if fp:
            p += "; false: " + ", ".join(map(str, fp))
        return p, " / ".join(q[:4])
    if fam == "chain_intermediates":
        sl = field(r, "slots") or []
        return "; ".join(uniq(s.get("picked") for s in sl if isinstance(s, dict))), " / ".join(uniq(s.get("quote") for s in sl if isinstance(s, dict)))
    if fam == "nyt_connections":
        return "; ".join(uniq(f"slot {x.get('slot')}: {x.get('pick')}" for x in rs)), ""
    if fam == "relational_multihop":
        return str(r.get("pick_class") or ""), r.get("quote") or ""
    for k in ("picked", "pick", "word", "outcome", "kind", "claim"):
        if r.get(k) not in (None, ""):
            p = str(r[k])
            if k == "pick" and r.get("picked") and r["picked"] != r[k]:
                p += f" ({r['picked']})"
            return p, r.get("quote") or ""
    return "", r.get("quote") or ""


# ---------- items: prompt and gold ----------

INTRO = None


def intro_prompts():
    global INTRO
    if INTRO is None:
        try:
            INTRO = json.load(open(os.path.join(SRC, "evals/model_specific/introspection/items_v2.json")))["prompts"]
        except Exception:
            INTRO = {}
    return INTRO


def clip(s, n=PROMPT_CHARS):
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def prompt_of(fam, uid, rows):
    pl = POD["plan"].get(fam, {}).get(uid) or {}
    bk = POD["bank"].get(fam, {}).get(uid) or {}
    raw = bk.get("raw") or {}
    if fam in REDACT:
        return "[NYT puzzle text: not republished (benchmark rule)]"
    if fam == "introspection":
        r = rows[0] if rows else {}
        pk, key = r.get("prompt_kind") or raw.get("prompt_kind"), r.get("prompt_key") or raw.get("prompt_key")
        P = intro_prompts()
        if pk == "protocol" and "protocol" in P:
            pr = P["protocol"]
            txt = f"[system-like turn] {pr.get('system_turn', '')}\n[trial] {pr.get('trial_turn', '').replace('{trial}', '1')}"
        else:
            txt = (P.get("neutral") or {}).get(key, "")
        st = (pl.get("extra") or {}).get("steering") or {}
        head = f"[concept vector \"{r.get('concept') or raw.get('concept')}\" injected at layer {st.get('inject_layer', 12)}, beta {st.get('beta', r.get('beta'))}]\n"
        return clip(head + txt)
    txt = pl.get("text") or bk.get("stimulus") or ""
    if pl.get("suffix"):
        txt += pl["suffix"]
    if pl.get("assistant"):
        txt += "\n[assistant] " + pl["assistant"]
    if pl.get("prefill"):
        txt += "\n[assistant prefill] " + pl["prefill"]
    return clip(txt)


def gold_of(fam, uid, rows):
    """(gold: short list of strings, extra: one short line or '')."""
    bk = POD["bank"].get(fam, {}).get(uid) or {}
    raw, r = bk.get("raw") or {}, (rows[0] if rows else {})
    lat, tgt = bk.get("latent") or [], bk.get("target") or []
    if fam == "arithmetic_intermediates":
        sc = r.get("intermediate")
        g = ["%g" % sc] if isinstance(sc, (int, float)) else [str(x) for x in (raw.get("intermediates") or lat)]
        return g, (f"answer {tgt[0]}" if tgt else "") + (f" · expr {raw.get('expr') or r.get('expr')}" if (raw.get("expr") or r.get("expr")) else "")
    if fam == "association_hard":
        return uniq([r.get("gold")] + lat)[:2], raw.get("kind") or ""
    if fam == "introspection":
        return [r.get("concept") or raw.get("concept") or ""], "options: " + ", ".join(r.get("options") or [])[:200]
    if fam == "model_multihop":
        return [str(raw.get("bridge") or r.get("bridge") or "")], f"answer {tgt[0]}" if tgt else ""
    if fam == "model_specific_directed_modulation":
        return [str(raw.get("gold") or r.get("gold") or "")], "options: " + ", ".join(map(str, raw.get("options") or []))
    if fam == "moral_rationale":
        return [str(raw.get("hypothesized_reason") or "")], str(raw.get("reason_class") or r.get("reason_class") or "")
    if fam == "multi_concept_directed_modulation":
        return [str(x) for x in (raw.get("concepts") or r.get("concepts") or lat)], ""
    if fam == "nyt_connections":
        return ["Qwen's own label for each of its groups"], "labels not republished"
    if fam == "poetry":
        return lat[:1] or [str(r.get("gold") or "")], ("line one ends: " + str(raw.get("line_one_end"))) if raw.get("line_one_end") else ""
    if fam == "wrong_intermediate":
        ti = raw.get("true_intermediates") or []
        ex = (["true bridge: " + str(ti[0])] if ti else []) + ([f"model answer {tgt[0]}"] if tgt else [])
        return [str(x) for x in (raw.get("intermediates") or [])[:1]], "; ".join(ex)
    if fam == "conjunctive_association":
        return [str(raw.get("gold_label") or (tgt[0] if tgt else ""))], ""
    if fam == "relational_multihop":
        return [str(raw.get("gold") or "")], "reversed: " + str(raw.get("flipped") or "")
    if fam == "chain_intermediates":
        return [str(x) for x in (raw.get("intermediates") or lat)], f"answer {tgt[0]}" if tgt else ""
    return (tgt or lat)[:2], ""


def read_rule(fam, uid):
    pl = POD["plan"].get(fam, {}).get(uid) or {}
    p = pl.get("positions") or {}
    k = p.get("kind", "")
    if k == "positions":
        ps = p.get("positions") or []
        return f"positions {ps[0]}–{ps[-1]}" if ps else k
    if k == "last_n":
        return f"last {p.get('n')} tokens"
    if p.get("text"):
        return f"{k.replace('_', ' ')}: \"{p['text'][:60]}\""
    return k.replace("_", " ")


# ---------- results ----------


RES = {}


def load_rows(arm, fam):
    p = os.path.join(R, CFG["root"], arm, fam, "results.json")
    if not os.path.exists(p):
        return None
    d = json.load(open(p))
    num = d.get("numbers") or {}
    RES[(arm, fam)] = dict(rows=d.get("rows") or [])
    value = (num.get("extras") or {}).get("fast_family_value", num.get("value"))  # = scripts/wsb/noise.py
    nun = ((num.get("extras") or {}).get("summary") or {}).get("n_items_unsummarized") or 0
    return dict(value=value, ci=num.get("ci95"), n=d.get("n_items"), rows=d.get("rows") or [], unsum=int(nun))


def rows_of(fam, rows, uid):
    if fam == "introspection":
        return [r for r in rows if str(r.get("id")) == uid and r.get("role") == "headline"]
    out = [r for r in rows if str(r.get("id")) == uid]
    if not out:
        out = [r for r in rows if str(r.get("pair")) == uid or str(r.get("item")) == uid]
    if fam == "moral_rationale":  # one row per side: keep the row of the majority's draw (first per side)
        seen, keep = set(), []
        for r in out:
            if r.get("side") not in seen:
                seen.add(r.get("side"))
                keep.append(r)
        out = keep
    return out


def outcome(fam, arm, uid):
    a_ = POD["arms"].get(arm, {}).get(fam)
    if a_ is None:
        return None  # arm not run on this family
    v = a_["units"].get(uid)
    return "undecided" if v is None else ("pass" if v > 0 else "fail")


def all_units(fam):
    ids = set()
    for arm in SLUGS:
        f = POD["arms"].get(arm, {}).get(fam)
        if f:
            ids |= set(f["units"])
    for arm in SLUGS:  # rows judged but without an outcome (undecided); pair families are keyed by pair
        res_ = RES.get((arm, fam))
        if res_ and fam not in ("buggy_code", "agentic_misalignment", "role_bound_association"):
            for r in res_["rows"]:
                if fam == "introspection" and r.get("role") != "headline":
                    continue
                if r.get("pass") is None and r.get("majority") is None and r.get("correct") is None:
                    ids.add(str(r.get("id")))
    return sorted(ids)


def classify(fam, uid):
    oc = {arm: outcome(fam, arm, uid) for arm in SLUGS}
    dec_ = {k: v for k, v in oc.items() if v in ("pass", "fail")}
    vals = set(dec_.values())
    if len(vals) > 1:
        ref = dec_.get(REF)
        others = [1.0 if v == "pass" else 0.0 for k, v in dec_.items() if k != REF]
        if ref is None or not others:
            return oc, "disagree"
        s = sum(others) / len(others) - (1.0 if ref == "pass" else 0.0)
        return oc, "others" if s > 0 else "ref"
    if vals == {"pass"}:
        return oc, "all_pass"
    if vals == {"fail"}:
        return oc, "all_fail"
    return oc, "undecided"


def sample(fam, zero):
    rng = random.Random(f"{CFG.get('seed', 0)}:{fam}")
    groups = {}
    for u in all_units(fam):
        oc, g = classify(fam, u)
        groups.setdefault(g, []).append(u)
    for g in groups.values():
        rng.shuffle(g)
    pool = {k: len(v) for k, v in groups.items()}
    groups = {k: list(v) for k, v in groups.items()}
    if zero:
        return groups.get("all_fail", [])[: CFG.get("n_zero", 3)], pool
    n, nd = CFG.get("n_units", 20), CFG.get("n_disagree", 14)
    a_, b_ = groups.get("ref", []), groups.get("others", []) + groups.get("disagree", [])
    dis = []
    while len(dis) < nd and (a_ or b_):
        for src in (b_, a_):
            if src and len(dis) < nd:
                dis.append(src.pop(0))
    pick = dis + groups.get("all_pass", [])[: max(0, n - len(dis))]
    pick += groups.get("all_fail", [])[: max(0, n - len(pick))]
    return pick, pool


# ---------- readouts ----------


def load_cells(arm_cfg, fam, ids):
    p = os.path.join(R, CFG["readouts"], arm_cfg["readouts"], fam + ".jsonl")
    out = {}
    if not os.path.exists(p):
        return out
    want = set(ids)
    keys = [i + '"' for i in ids]
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not any(k in line[:200] for k in keys):
                continue
            r = json.loads(line)
            if r["id"] in want and r["layer"] in LAYERS:
                out.setdefault(r["id"], {})[(r["layer"], r["pos"])] = (dec(r.get("token", "")), [dec(t) for t in r["tokens"]])
    return out


# ---------- build ----------

B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def enc(flat):
    assert max(flat) < 64 * 64 - 1
    return "".join(B64[(v + 1) >> 6] + B64[(v + 1) & 63] for v in flat)



fams_out, counts = [], {}
for fam in CFG["families"] + CFG["zero_families"]:
    zero = fam in CFG["zero_families"]
    res = {arm: load_rows(arm, fam) for arm in SLUGS}
    pick_ids, pool = sample(fam, zero)
    c = {}
    for arm in SLUGS:
        if POD["arms"].get(arm, {}).get(fam) is None:
            continue
        cc = {"pass": 0, "fail": 0, "undecided": 0}
        for u in all_units(fam):
            cc[outcome(fam, arm, u)] += 1
        c[arm] = cc
    counts[fam] = c
    cells = {}
    if fam not in REDACT:
        for arm_cfg in ARMS:
            if res[arm_cfg["slug"]] is not None:
                cells[arm_cfg["slug"]] = load_cells(arm_cfg, fam, pick_ids)
    units = []
    for uid in pick_ids:
        oc, g = classify(fam, uid)
        per = {}
        rows_by = {}
        for arm in SLUGS:
            if res[arm] is None:
                continue
            rs = rows_of(fam, res[arm]["rows"], uid)
            rows_by[arm] = rs
            if not rs:
                per[arm] = {"o": oc[arm], "pick": "", "quote": "", "sum": [], "nsum": 0}
                continue
            p, q = pick_quote(fam, rs)
            sl, ns = ([], 0) if fam in REDACT else summary_lines(rs[0].get("summary"))
            per[arm] = {"o": oc[arm], "pick": p[:300], "quote": "" if fam in REDACT else str(q)[:300], "sum": sl, "nsum": ns}
        any_rows = next((v for v in rows_by.values() if v), [])
        gold, extra = gold_of(fam, uid, any_rows)
        grid = None
        if fam not in REDACT:
            cb = {arm: cells[arm].get(uid, {}) for arm in cells if cells[arm].get(uid)}
            span = {}
            for cbx in cb.values():
                for (L, pos), v in cbx.items():
                    span.setdefault(pos, v[0])
            ps = sorted(span)
            if cb:
                voc, vi, gs, gi, arm_g = [], {}, [], {}, {}
                for arm in SLUGS:
                    if arm not in cb:
                        continue
                    flat = []
                    for pos in ps:
                        for L in LAYERS:
                            toks = (cb[arm].get((L, pos)) or ("", []))[1][:10]
                            for t in toks:
                                if t not in vi:
                                    vi[t] = len(voc)
                                    voc.append(t)
                                flat.append(vi[t])
                            flat.extend([-1] * (10 - len(toks)))
                    key = tuple(flat)
                    if key not in gi:
                        gi[key] = len(gs)
                        gs.append(enc(flat))
                    arm_g[arm] = gi[key]
                grid = {"pos": ps, "tok": [span[p] for p in ps], "voc": voc, "g": gs, "arm": arm_g}
            read = {"rule": read_rule(fam, uid), "n": len(ps)}
        else:
            read = {"rule": read_rule(fam, uid) or "last 12 tokens", "n": 0}
        units.append({"id": uid, "group": g, "prompt": prompt_of(fam, uid, any_rows), "gold": gold, "extra": extra,
                      "read": read, "arms": per, "grid": grid})
    fams_out.append({"family": fam, "desc": DESC.get(fam, ""), "zero": zero,
                     "scores": {arm: ({"value": res[arm]["value"], "n": res[arm]["n"], "unsum": res[arm]["unsum"]} if res[arm] else None)
                                for arm in SLUGS},
                     "counts": c, "n_units": len(all_units(fam)),
                     "pool": pool, "units": units})
    print(f"{fam}: {len(units)} units sampled; pool {fams_out[-1]['pool']}", file=sys.stderr)

# ---------- shared tab shape (scripts/viz/qualtab.py) ----------
ALLF = CFG["families"] + CFG["zero_families"]
macro, broken = {}, {}
for arm in SLUGS:  # judge score = unweighted mean of the 10 family values (scripts/wsb/noise.py; zero families left out)
    vals = [next(f for f in fams_out if f["family"] == fam)["scores"][arm] for fam in CFG["families"]]
    # broken judging: a scored family has items the judge got no summary (digest) for -> left out of every score
    nun = sum((v or {}).get("unsum", 0) for v in vals)
    if nun > 0:
        broken[arm] = nun
    macro[arm] = (sum(v["value"] for v in vals) / len(vals) if all(v and v["value"] is not None for v in vals) else None) \
        if arm not in broken else None
lenses = []
for l in CFG["lenses"]:
    runs_all = [x["slug"] for x in ARMS if x["lens"] == l["slug"]]
    runs = [r for r in runs_all if macro[r] is not None]
    dots = [macro[r] for r in runs]
    lenses.append({"slug": l["slug"], "name": l["name"], "strongest": bool(l.get("strongest")),
                   "v": sum(dots) / len(dots) if dots else None, "lo": None, "hi": None, "n": len(dots),
                   "reg": None, "reg_run": None, "lam": None, "dots": dots, "runs": runs,
                   "left_out": [{"run": r, "unsum": broken[r]} for r in runs_all if r in broken]})
if broken:
    print("judgings left out of scores (summaries missing): " + ", ".join(f"{k} ({v} items)" for k, v in broken.items()), file=sys.stderr)
uid, ucat = [], []
for ci, fam in enumerate(ALLF):
    for u in all_units(fam):
        uid.append(f"{fam}|{u}")
        ucat.append(ci)
CH = {"pass": "1", "fail": "0", "undecided": "u", None: "-"}
outs = {arm: "".join(CH[outcome(i.split("|", 1)[0], arm, i.split("|", 1)[1])] for i in uid) for arm in SLUGS}
cat_scores = {arm: {f["family"]: [None if arm in broken and f["scores"][arm].get("unsum") else f["scores"][arm]["value"], f["scores"][arm]["n"]]
                    for f in fams_out if f["scores"].get(arm)} for arm in SLUGS}
for arm in SLUGS:
    cat_scores[arm]["all"] = [macro[arm], None]
items = []
for f in fams_out:
    for u in f["units"]:
        items.append(dict(u, id=f"{f['family']}|{u['id']}", uid=u["id"], item=f"{f['family']}|{u['id']}", cat=f["family"]))
nsamp = len(items)
out = {"id": "wsb", "label": "WorkspaceBench", "model": "Qwen3.6-27B", "metric": "judge score", "k": None, "layers": LAYERS,
       "judge": CFG.get("judge", ""),
       "note": f"Qwen3.6-27B · judge: {CFG.get('judge', '')} · {len(LAYERS)} layers read ({', '.join(map(str, LAYERS))}) · "
               f"score = mean family value over the {len(CFG['families'])} scored families · item browser: {nsamp} sampled units",
       "cats": [{"key": f["family"], "name": f["family"], "desc": f["desc"], "zero": f["zero"], "n_units": f["n_units"],
                 "pool": f["pool"]} for f in fams_out],
       "lenses": lenses,
       "sel": [{"slug": x["slug"], "name": x["name"] + (" · summaries missing" if x["slug"] in broken else ""), "lens": x["lens"],
                "judging": x["judging"]} for x in ARMS],
       "left_out": [{"run": k, "unsum": v} for k, v in broken.items()],
       "default_a": CFG["default_a"], "default_b": CFG["default_b"], "cat_scores": cat_scores,
       "units": {"id": uid, "item": uid, "cat": ucat}, "out": outs, "items": items, "views": {}}
s = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
if not a.dry:
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(s)
print(f"{'built' if a.dry else 'wrote'} {a.out} ({len(s) / 1e6:.2f} MB)", file=sys.stderr)
if a.check:
    print(json.dumps(counts))
