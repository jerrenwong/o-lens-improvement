"""t6 EXPLORATORY analysis (post hoc, not in the SPEC; half A only): X1-X4 on .hf27/t6/readout_A.pt + .hf27/t6/x_A.pt.
Appends an EXPLORATORY section to runs/t6/results.md (replacing an earlier one), writes runs/t6/x_results.json and
runs/t6/examples_desc.md (automatic counts; the reading is added by hand). Pod python (torch + tokenizer), CPU."""
import json
import random
import re
import sys
from pathlib import Path

import torch

sys.argv = sys.argv[:1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from t6_common import KEY, OUT as _RT, RAW  # noqa: E402
import os  # noqa: E402
_keep = {k: open(f"{_RT}/{k}").read() for k in ("results.md", "examples.md", "results.json") if os.path.exists(f"{_RT}/{k}")}
import t6_analyze as T  # noqa: E402  (re-runs the SPEC analysis, rewriting results.md / examples.md identically)

for _k, _v in _keep.items():  # restore the committed SPEC outputs (identical numbers; keeps the hand-written notes)
    open(f"{_RT}/{_k}", "w").write(_v)
D, P, LAY, n = T.D, T.P, T.LAY, T.n
X = torch.load(f"{RAW}/x_{KEY}.pt", weights_only=False)
assert X["pairs"] == [p["id"] for p in P]
XR = X["ranks"]
ARMS, OTHER, grp, SUBJ = T.ARMS, T.OTHER, T.grp, T.SUBJ


def h(r, layer=None):
    """hit from ranks [n, L]; nan where target empty (-2)."""
    if layer is None:
        x = ((r > 0) & (r <= 10)).any(1).float()
    else:
        x = ((r[:, layer] > 0) & (r[:, layer] <= 10)).float()
    x[(r == -2).all(1)] = float("nan")
    return x


def xunits(arm, pos, kind, layer=None, mask=None):
    """kind dist | first: needed vs associated through that token class; role: needed (full) vs role-shuffled."""
    N, O, C = [], [], []
    for s in "AB":
        o = OTHER[s]
        v = f"twohop{s}.{pos}"
        if kind == "role":
            hn = T.hitm(arm, f"{v}.B{s}", layer).clone()
            ho = h(XR[arm][f"{v}.role{s}"], layer)
        else:
            hn = h(XR[arm][f"{v}.{kind}{s}"], layer)
            ho = h(XR[arm][f"{v}.{kind}{o}"], layer)
        drop = T.excluded(v, grp[s], 1) | T.excluded(v, grp[o], 1) | hn.isnan() | ho.isnan()
        if mask is not None:
            drop |= ~mask
        hn, ho = hn.clone(), ho.clone()
        hn[drop] = float("nan"); ho[drop] = float("nan")
        N.append(hn); O.append(ho); C.append(SUBJ)
    return torch.cat(N), torch.cat(O), torch.cat(C)


res, md = {}, []
md.append(f"\n\n# EXPLORATORY (post hoc, NOT in the SPEC; {T.LAB})\n")
md.append("Asked for after the pre-specified results were read. Code: scripts/t6/t6_x.py (read-out), t6_xanalyze.py.\n")
nd = sum(len(X["split"][f"{i}{s}"][0]) > 0 for i in range(n) for s in "AB")
nf = sum(len(X["split"][f"{i}{s}"][1]) > 0 for i in range(n) for s in "AB")
nr = sum(X["role_shuffle"][f"{i}{s}"] is not None for i in range(n) for s in "AB")
md.append(f"## X1. Name tokens\n\nFirst-name tokens = scorable tokens that come only from the given-name word of a multi-word person "
          f"alias (titles such as Lord / Prince / King removed). Distinctive = all other scorable tokens (surnames, single-word names, "
          f"all tokens of city bridges). Prompts whose needed bridge has >= 1 distinctive token: {nd} of {2 * n}; with >= 1 "
          f"first-name token: {nf}. A prompt is used only when BOTH bridges have tokens of the class.\n")
for kind, lab in (("dist", "(a) distinctive tokens only"), ("first", "(b) first-name tokens only")):
    for pos in ("desc", "last"):
        md.append(f"\n### {lab}, {pos}\n\n{T.HDR}")
        for a in ARMS:
            r = T.contrast(*xunits(a, pos, kind))
            res[f"X1.{kind}.{pos}.{a}"] = r
            md.append(f"| {a} | {T.f(r)} |")
md.append(f"\n## X2. Role-matched shuffle\n\nThe needed bridge vs the needed bridge of another pair of the same half with the same first "
          f"relation (years removed; seed 0; never the same subject). Available for {nr} of {2 * n} prompts. Full scorable sets.\n")
for pos in ("desc", "last"):
    md.append(f"\n### {pos}\n\n| lens | needed | role-shuffled | needed - role-shuffled [95% CI] | n |\n|---|---|---|---|---|")
    for a in ARMS:
        r = T.contrast(*xunits(a, pos, "role"))
        res[f"X2.{pos}.{a}"] = r
        md.append(f"| {a} | {T.f(r)} |")
md.append("\n## X3. Subsets at the descriptor (primary definition: full scorable sets)\n\nCells: needed/associated: difference [95% CI].")


def subset_desc(title, keyf):
    md.append(f"\n### {title}, desc\n\n| subset | pairs | " + " | ".join(ARMS) + " |\n|" + "---|" * (len(ARMS) + 2))
    vals = sorted({keyf(p) for p in P}, key=lambda v: -sum(keyf(p) == v for p in P))
    for v in vals:
        m = torch.tensor([keyf(p) == v for p in P])
        cells = []
        for a in ARMS:
            r = T.contrast(*T.units(a, "desc", 1, mask=m))
            res[f"X3.{title}.{v}.{a}"] = r
            cells.append(f"{r['a']:.2f}/{r['b']:.2f}: {r['est']:+.2f} [{r['lo']:+.2f}, {r['hi']:+.2f}]")
        md.append(f"| {v} | {int(m.sum())} | " + " | ".join(cells) + " |")


subset_desc("per family", lambda p: p["family"])
subset_desc("per second relation", lambda p: p["second_relation"])
subset_desc("both bridges single-token", lambda p: "both single" if p["both_single"] else "not both single")
subset_desc("confidence", lambda p: p["confidence"])
md.append("\n### X1(a) distinctive tokens only, desc, per layer: needed / associated / difference\n")
md.append("| lens | " + " | ".join(f"L{l}" for l in LAY) + " |\n|" + "---|" * (len(LAY) + 1))
for a in ARMS:
    cells = []
    for li in range(len(LAY)):
        r = T.contrast(*xunits(a, "desc", "dist", layer=li))
        res[f"X3.distlayer.{a}.L{LAY[li]}"] = r
        cells.append(f"{r['a']:.2f} / {r['b']:.2f} / {r['est']:+.2f}")
    md.append(f"| {a} | " + " | ".join(cells) + " |")
txt = open(f"{_RT}/results.md").read()
txt = txt.split("\n\n# EXPLORATORY")[0]
open(f"{_RT}/results.md", "w").write(txt.rstrip("\n") + "\n" + "\n".join(md) + "\n")
json.dump(res, open(f"{_RT}/x_results.json", "w"), indent=1)

# ---- X4 examples at the descriptor, fixed layers L28, L24
from transformers import AutoTokenizer  # noqa: E402
tok = AutoTokenizer.from_pretrained(D["model"])
dec = lambda i: tok.decode([int(i)]).strip()  # noqa: E731
ROLE = set("director directors directed film films cinema actor actress actors acting author writer novelist novel novels "
           "book writing singer singers band music musician composer score songwriter guitarist bassist drummer president "
           "presidency politician king queen monarch founder ceo executive capital city mathematician poet filmm cinemat "
           "screenwriter producer".split())
idx = random.Random(0).sample(range(n), min(20, n))
EXA = ["jpp", "A", "jpp+A"]
LL = [LAY.index(28), LAY.index(24)]
ex = ["# Task 6 EXPLORATORY: the 20 pairs of examples.md read at the DESCRIPTOR's last token (post hoc)\n",
      "Fixed layers L28 and L24. Top-10 = f4 groups (best member token). In brackets: rank of the needed bridge's best scorable "
      "group (N), of its best distinctive group (Nd; '-' if none), and of the associated bridge's best scorable group (S).\n"]
cnt = {k: 0 for k in ("needed distinctive", "needed first-name only", "associated", "both", "subject repeated", "role words",
                      "neither bridge")}
rows = []
for i in idx:
    p = P[i]
    ex.append(f"\n## {p['id']} {p['subject']} ({p['family']}; {p['second_relation']})\n")
    ex.append(f"| | A: {p['A']['desc']} | B: {p['B']['desc']} |\n|---|---|---|")
    ex.append(f"| needed bridge | {p['A']['bridge']} | {p['B']['bridge']} |")
    subj = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", p["subject"])}
    for s in "AB":
        o = OTHER[s]
        flags = dict(nd=False, nf=False, sa=False, sub=False, role=False)
        for a in EXA:
            for li in LL:
                rN = int(T.rk[a][f"twohop{s}.desc.B{s}"][i, li]); rS = int(T.rk[a][f"twohop{s}.desc.B{o}"][i, li])
                rD = int(XR[a][f"twohop{s}.desc.dist{s}"][i, li])
                words = [dec(t) for t in D["top10"][a][f"twohop{s}.desc"][i, li].tolist()]
                flags["nd"] |= 0 < rD <= 10
                flags["nf"] |= 0 < rN <= 10
                flags["sa"] |= 0 < rS <= 10
                flags["sub"] |= any(w.lower() in subj for w in words)
                flags["role"] |= any(w.lower() in ROLE for w in words)
        rows.append(flags)
    for a in EXA:
        for li in LL:
            cells = []
            for s in "AB":
                o = OTHER[s]
                rN = int(T.rk[a][f"twohop{s}.desc.B{s}"][i, li]); rS = int(T.rk[a][f"twohop{s}.desc.B{o}"][i, li])
                rD = int(XR[a][f"twohop{s}.desc.dist{s}"][i, li])
                words = [dec(t) for t in D["top10"][a][f"twohop{s}.desc"][i, li].tolist()]
                cells.append(f"(N {rN}, Nd {rD if rD > 0 else '-'}, S {rS}) " + ", ".join(words))
            ex.append(f"| {a} L{LAY[li]} | {cells[0]} | {cells[1]} |")
for fl in rows:
    cnt["needed distinctive"] += fl["nd"]
    cnt["needed first-name only"] += fl["nf"] and not fl["nd"]
    cnt["associated"] += fl["sa"]
    cnt["both"] += fl["nf"] and fl["sa"]
    cnt["subject repeated"] += fl["sub"]
    cnt["role words"] += fl["role"]
    cnt["neither bridge"] += not fl["nf"] and not fl["sa"]
ex.append(f"\n## Automatic counts over the 40 prompts of the 20 pairs (any of jpp / A / jpp+A, at L28 or L24)\n")
ex.append("| pattern | prompts (of 40) |\n|---|---|")
for k, v in cnt.items():
    ex.append(f"| {k} | {v} |")
open(f"{_RT}/examples_desc.md", "w").write("\n".join(ex) + "\n")
json.dump(cnt, open(f"{_RT}/x_examples_counts.json", "w"))
print("\n".join(md))
print(cnt)
