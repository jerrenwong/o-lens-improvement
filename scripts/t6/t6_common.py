"""t6 shared helpers: half split, first-token rule, alias matching. No model imports."""
import hashlib
import re

R = "/workspace/o-lens-improvement"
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


def load_half_a():
    """Kept pairs of half A from the frozen set. Half B never leaves this function."""
    import json
    return [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1.json")) if p["half"] == "A"]
