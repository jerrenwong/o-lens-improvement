"""t6 shared helpers: half split, first-token rule, alias matching. No model imports."""
import hashlib
import os
import re

R = "/workspace/o-lens-improvement"
# which pairs a script works on. Defaults = the original Task 6 run (v1, half A). T6_HALF=B | AB | all, T6_TAG = suffix for a repeat.
SET, HALF, TAG = os.environ.get("T6_SET", "v1"), os.environ.get("T6_HALF", "A"), os.environ.get("T6_TAG", "")
CAND = f"{R}/probes/twohop_pairs_{SET}_candidates.json"
FROZEN = f"{R}/probes/twohop_pairs_{SET}.json"
SFX = "" if SET == "v1" else SET
RAW = f"{R}/.hf27/t6{SFX}"                                  # generations and read-outs
RUN = f"{R}/runs/t6{SFX}"                                   # verify.md, fmt_choice.json
KEY = HALF + TAG                                            # readout_<KEY>.pt, x_<KEY>.pt
OUT = f"{RUN}/auto" if SET != "v1" else RUN if KEY == "A" else f"{RUN}/half{KEY}"   # analysis outputs
# = scripts/th1/hop_data.py STOP and normal_form (runs/twohop/SPEC.md "secondary set")
STOP = set("the a an and or but of in on for to with from by at as is was are were be been this that these those his "
           "her their its my our your he she they we you i it not no one two new old first last san los las del de la "
           "le saint st sir lord king queen prince mount lake river north south east west great little big".split())


def normal_form(s):
    s = s.strip()
    if s[:1] in ("_", "▁", "Ġ"):
        s = s[1:]
    s = s.lower()
    if s.endswith("s") and sum(c.isalpha() for c in s[:-1]) >= 3:
        s = s[:-1]
    return s


def half_of(subject):
    return "A" if int(hashlib.md5(subject.strip().lower().encode()).hexdigest()[0], 16) % 2 == 0 else "B"


def has_alias(text, aliases):
    t = text.lower()
    return any(a.lower() in t for a in aliases)


def bridge_token(tok, bridge):
    """-> (first token id of ' '+bridge, single, normal form, informative). Informative = single token, or first token
    normal form has >= 4 letters and is not a stop word (hop_data F1)."""
    ids = tok(" " + bridge, add_special_tokens=False).input_ids
    nf = normal_form(tok.decode(ids[:1]))
    single = len(ids) == 1
    informative = single or (sum(c.isalpha() for c in nf) >= 4 and nf not in STOP)
    return ids[0], single, nf, informative


def load_pairs():
    """Kept pairs of the frozen set selected by T6_SET / T6_HALF (default v1 half A; 'all' = no split, 'AB' = A then B)."""
    import json
    P = json.load(open(FROZEN))
    return P if HALF == "all" else [p for h in HALF for p in P if p["half"] == h]


# ---------------- round 2 (orchestrator decisions A-D, 2026-12-10)
def match(text, aliases, year=False):
    """Alias match; for year answers the four digits must appear as a separate number."""
    import re as _re
    if year:
        return any(_re.search(rf"(?<!\d){_re.escape(a)}(?!\d)", text) for a in aliases)
    return has_alias(text, aliases)


def pair_match(pair, text, aliases, answer=False):
    """Alias match by set. v1: match() as before (substring; years as four digits). Later sets: whole words, any case (else "UK" is
    found in "Ukraine", "Niger" in "Nigeria"); one- or two-letter answers (chemical symbols, initial letters): whole word, exact case, first line of the continuation only."""
    if SET == "v1":
        return match(text, aliases, answer and is_year(pair))
    fl = re.I
    if answer and len(aliases[0]) <= 2:       # in v2 these are exactly the chemical symbols; in v3 also initial letters
        text, fl = text.strip().split("\n")[0], 0
    return any(re.search(rf"(?<!\w){re.escape(a)}(?!\w)", text, fl) for a in aliases)


def is_year(pair):
    return "year" in pair["second_relation"]


def scorable(tok, aliases):
    """d': tokens of ' ' + any alias whose normal form has >= 4 letters and is not a stop word -> sorted ids, nfs."""
    ids, nfs = set(), set()
    for a in aliases:
        for t in tok(" " + a, add_special_tokens=False).input_ids:
            nf = normal_form(tok.decode([t]))
            if sum(c.isalpha() for c in nf) >= 4 and nf not in STOP:
                ids.add(t); nfs.add(nf)
    return sorted(ids), sorted(nfs)


def _overlap(p, q):
    def words(x):
        s = {x["subject"].lower()}
        for side in "AB":
            s |= {a.lower() for a in x[side]["bridge_aliases"] + x[side]["answer_aliases"]}
        return s
    return bool(words(p) & words(q))


def v2_prefixes(pair, allpairs):
    """3-shot prefixes: (twohop_prefix, onehop_prefix) or None. Donors: other pairs, same family and second relation,
    no shared subject / bridge / answer alias; 3 chosen with a seed fixed by the pair id; side of each donor by the same rng."""
    import random as _r
    don = [q for q in allpairs if q["id"] != pair["id"] and q["family"] == pair["family"]
           and q["second_relation"] == pair["second_relation"] and not _overlap(pair, q)]
    if len(don) < 3:
        return None
    rng = _r.Random(int(hashlib.md5(pair["id"].encode()).hexdigest()[:8], 16))
    ch = rng.sample(don, 3)
    sides = [rng.choice("AB") for _ in ch]
    two = "".join(f"{q[s]['twohop']} {q[s]['answer']}.\n" for q, s in zip(ch, sides))
    one = "".join(f"{q[s]['onehop']} {q[s]['bridge_aliases'][0]}.\n" for q, s in zip(ch, sides))
    return two, one


def prompts_of(pair, fmt, allpairs):
    """-> dict of full prompt strings and prefix lengths (chars) for fmt raw | v1 | v2; None if no v2 version.
    Keys onehopA/B, twohopA/B, mention, namedA/B; 'pre_twohop' = prefix used before two-hop / mention / named."""
    if fmt == "raw":
        p2 = p1 = ""
    elif fmt == "v1":
        p2 = p1 = "Fact: "
    else:
        v = v2_prefixes(pair, allpairs)
        if v is None:
            return None
        p2, p1 = v
    out = {"pre_twohop": p2, "pre_onehop": p1, "mention": p2 + pair["mention"]}
    for s in "AB":
        out[f"onehop{s}"] = p1 + pair[s]["onehop"]
        out[f"twohop{s}"] = p2 + pair[s]["twohop"]
        out[f"desc{s}"] = p2 + pair[s]["desc"]
        out[f"named{s}"] = p2 + pair[s]["named"]
    return out
