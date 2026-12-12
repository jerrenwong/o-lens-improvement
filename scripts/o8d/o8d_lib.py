"""o8d (hub, numpy): shared measures for step 3 (runs/o8/SPEC4.md); same definitions as scripts/o8b/o8b_select.py
(words, stop list, M1, M2, S0/S1/S4/S6, aggregation, paired bootstrap), reorganised to work on any span pool."""
import json, re, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, normal_form, word_forms, _nonlatin  # noqa: F401
R = "/workspace/o-lens-improvement"
TASKS = ("association", "multihop", "multilingual", "poetry", "typo")
TL = [40, 48, 56]
split = json.load(open(f"{R}/auto/split_27b.json"))
where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in split[s]}
keys = sorted(where)
base = json.load(open(f"{R}/.hf27/o8/base_bench.json")); G = base["groups"]
STOP = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json")))
PF = {k: word_forms(base["items"][k]["prompt"]) for k in keys}
guess = {}
for k in keys:
    parts = [p.strip() for p in base["items"][k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    guess[k] = any(names(p, f) for p in parts for f in G[k].values())
WRE = re.compile(r"[^\W_]+")
task = lambda k: k.split("|")[0]  # noqa: E731
SUBS = {"all": keys, "dev": [k for k in keys if where[k] == "dev"], "test": [k for k in keys if where[k] == "test"],
        "not guess.": [k for k in keys if not guess[k]]}
SUBS["primary"] = [k for k in SUBS["not guess."] if task(k) in ("association", "multilingual")]
SUBS["primary test"] = [k for k in SUBS["primary"] if where[k] == "test"]
SUBS["primary dev"] = [k for k in SUBS["primary"] if where[k] == "dev"]


def content(text):
    out, seen = [], set()
    for w in WRE.findall(text):
        f = normal_form(w)
        if f and f not in STOP and f not in seen:
            seen.add(f); out.append(f)
    return out


def in_list(forms, lst):
    s = set(lst)
    return any(f in s or (_nonlatin(f) and any(f in w for w in lst)) for f in forms if f)


def merged(lists, n):
    out, seen = [], set()
    for lst in lists:
        for f in lst:
            if f not in seen:
                seen.add(f); out.append(f)
                if len(out) == n: return out
    return out


class Span:
    __slots__ = ("text", "ar", "cont", "named", "sup")


def make_spans(k, L, texts, ars, FR):
    """FR = formranks dict ('jpp+A|k|L' -> {form: rank}) or None."""
    out = []
    d = FR.get(f"jpp+A|{k}|{L}", {}) if FR is not None else {}
    for t, a in zip(texts, ars):
        s = Span(); s.text = t; s.ar = float(a); s.cont = content(t); wf = word_forms(t)
        s.named = np.array([names(t, f, wf) for f in G[k].values()], bool)
        c = s.cont[:10]; s.sup = sum(1.0 / d[f] for f in c if f in d) / len(c) if c else 0.0
        out.append(s)
    return out


def order(rule, spans, rng=None):
    idx = range(len(spans))
    if rule == "S0": return list(rng.permutation(len(spans)))
    if rule == "S1": return sorted(idx, key=lambda j: (-spans[j].ar, j))
    if rule == "S4": return sorted(idx, key=lambda j: (-spans[j].sup, -spans[j].ar, j))
    if rule == "S6": return sorted(idx, key=lambda j: (-int(spans[j].named.sum()), -spans[j].ar, j))
    raise ValueError(rule)


def measures(k, spans, o):
    """-> (M1 bool vec, M2k4 bool vec) over concepts in G[k] order."""
    m10 = merged([spans[j].cont for j in o], 10)
    m1 = np.array([in_list(f, m10) for f in G[k].values()], bool)
    m2 = np.zeros(len(G[k]), bool)
    for j in o[:4]: m2 |= spans[j].named
    return m1, m2


def macro(sc, ks):
    """sc: {k: float item score} -> macro over tasks (points)."""
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sc[k])
    return 100 * np.mean([np.mean(v) for v in per.values()])


def boot(sa, sb, ks, n=5000):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sa[k] - sb[k])
    per = {t: np.array(v) for t, v in per.items()}
    rng = np.random.default_rng(0)
    pt = np.mean([v.mean() for v in per.values()])
    bs = np.array([np.mean([v[rng.integers(0, len(v), len(v))].mean() for v in per.values()]) for _ in range(n)])
    return f"{100 * pt:+.1f} [{100 * np.percentile(bs, 2.5):+.1f}, {100 * np.percentile(bs, 97.5):+.1f}]"
