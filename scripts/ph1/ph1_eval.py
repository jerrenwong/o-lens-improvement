"""ph1 eval: position statistics on the ph1 VAL passages (split 1 of the targets; passages rows 0..999), the "theme"
side of experiment 3. Complements the standard evals (dev f4 + probes v1 / v2 + d2_table theme statistic), which the
launch script runs with auto/candidates/ph1_alens.py.

Arms (per readout layer; decoded as unembed(v), filtered top-10 = no non-word / function / junk tokens, st1 mask):
  jpp                     unit(J++ h)
  <m>                     unit(map_m(h))                                    m in U (reference map), ph1c, ph1u
  jpp+<m>@lam             unit(J++ h) + lam * unit(map_m(h))                lam in --lams
  jpp+<m>@lam:rc          read-time centring (the existing fix, needs the whole passage; = w27_make_readouts --center):
                          unit(J++ h_p) + lam * (a_p - mean_{q != p} a_q), a = unit(map_m(h)), q over the passage's slots
  <m>:rc                  a_p - mean_{q != p} a_q
Statistics (mean over val passages with >= 3 valid slots; NORM-grouped token matching):
  theme    share of TRUNCATION slots whose top-10 contains the passage theme = top-1 of the full-passage slot's
           uncentred target (what the A-lens prints everywhere); lower = less theme
  crowd    share of a passage's top-10 slots (over its slots) taken by its 10 most frequent tokens (= runs/w27 crowding)
  spec     share of the centred target's top-5 found in the top-10 (position-specific content recalled)
  ans      share of the uncentred target's top-5 found in the top-10 (plain answer content recalled)
Output runs/ph1/pos_stats_<tag>.json and a table (per arm: mean over layers and the layer with the best spec).
Usage: python ph1_eval.py <hf model | tiny dir> [--maps U=..,ph1c=..,ph1u=..] [--lams 0.5,1]
"""
import argparse
import glob
import json
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph1_common import DEV, LAYERS, P_, R, REF_MAPS, emap, load_lens, load_map, load_model, log, setup_C, tag_of, unit  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--dir", default="")
ap.add_argument("--maps", default="")
ap.add_argument("--lams", default="0.5,1")
ap.add_argument("--layers", default="")
ap.add_argument("--split", type=int, default=1)
args = ap.parse_args()
torch.set_grad_enabled(False)
TAG = tag_of(args.model)
D = P_(args.dir or f".hf27/ph1/{TAG}")
LAY = [int(x) for x in args.layers.split(",")] if args.layers else LAYERS[TAG]
MAPS = dict(REF_MAPS.get(TAG, {}))
MD, RD = os.environ.get("PH1_MAPS", ".hf27/ph1/maps"), P_(os.environ.get("PH1_RUNS", "runs/ph1"))  # env: w27p
MAPS.update(ph1c=f"{MD}/{TAG}_ph1c.pt", ph1u=f"{MD}/{TAG}_ph1u.pt")
if args.maps:
    MAPS.update(dict(x.split("=") for x in args.maps.split(",")))
MAPS = {k: v for k, v in MAPS.items() if os.path.exists(P_(v)) or log(f"   map {k} missing ({v}), skipped")}
LAMS = [float(x) for x in args.lams.split(",")]

model = load_model(args.model, lite=True)
C = setup_C(model)
MASK = C.mask | C.junk_tok
NORM = C.NORM
TC, TU = torch.load(f"{D}/targets_c.pt"), torch.load(f"{D}/targets_u.pt")
P = TC["P"]
N = len(TC["valid"])
n = N // P
okc = (TC["valid"] & (TC["split"] == args.split)).view(n, P)
oku = TU["valid"].view(n, P)
pas = torch.nonzero(okc.sum(1) >= 3)[:, 0]
log(f"[ph1 eval] {D}: {len(pas)} val passages, P={P}, maps {list(MAPS)}, layers {LAY}")
rows = (pas[:, None] * P + torch.arange(P)[None]).flatten()          # [np*P]
ok = okc[pas]                                                         # [np, P]
theme = NORM[TU["ids"][pas * P + P - 1, 0].long().to(DEV)]           # full-slot uncentred top-1
theme_ok = oku[pas, P - 1].to(DEV)
spec_t = NORM[TC["ids"][rows, :5].long().to(DEV)].view(len(pas), P, 5)
ans_t = NORM[TU["ids"][rows, :5].long().to(DEV)].view(len(pas), P, 5)
JPP = load_lens(args.model, "JPP")
metas = sorted(glob.glob(f"{D}/c*/meta.json"))
M = {k: load_map(v, LAY) for k, v in MAPS.items()}


def top10(V):
    out = []
    for i in range(0, V.shape[0], 256):
        lg = model.unembed(V[i:i + 256]).float().masked_fill(MASK, float("-inf"))
        out.append(NORM[lg.topk(10, -1).indices])
    return torch.cat(out).view(len(pas), P, 10)


def loo(a):
    """a [np, P, d] -> a_p - mean over the passage's OTHER valid slots."""
    m = ok.to(DEV)[..., None].float()
    s = (a * m).sum(1, keepdim=True)
    c = (m.sum(1, keepdim=True) - 1).clamp_min(1)
    return a - (s - a * m) / c


def stats(top):
    okd = ok.to(DEV)
    inn = lambda t: (t[..., :, None] == top[..., None, :]).any(-1)  # noqa: E731
    th = (top == theme[:, None, None]).any(-1)                        # [np, P]
    tm = okd.clone(); tm[:, -1] = False; tm &= theme_ok[:, None]
    spec = inn(spec_t).float().mean(-1)
    ans = inn(ans_t).float().mean(-1)
    cr = []
    for i in range(len(pas)):
        t = top[i][okd[i]].flatten()
        u, c = t.unique(return_counts=True)
        cr.append(c.sort(descending=True).values[:10].sum().item() / len(t))
    return dict(theme=(th & tm).sum().item() / max(1, tm.sum().item()), crowd=sum(cr) / len(cr),
                spec=spec[okd].mean().item(), ans=ans[okd].mean().item())


res = {}
for l in LAY:
    X = torch.cat([torch.load(f"{os.path.dirname(m)}/X_L{l}.pt", mmap=True) for m in metas])[rows].to(DEV).float()
    base = unit(X @ JPP[l].T)
    arms = {"jpp": base}
    for k, m in M.items():
        a = unit(emap(m, X, l))
        a3 = a.view(len(pas), P, -1)
        arms[k] = a
        arms[f"{k}:rc"] = loo(a3).flatten(0, 1)
        for lam in LAMS:
            arms[f"jpp+{k}@{lam:g}"] = base + lam * a
            arms[f"jpp+{k}@{lam:g}:rc"] = base + lam * loo(a3).flatten(0, 1)
    for name, V in arms.items():
        res.setdefault(name, {})[l] = stats(top10(V))
    log(f"   L{l}: " + "; ".join(f"{k} th {v[l]['theme']:.2f} sp {v[l]['spec']:.2f}" for k, v in res.items()
                                if k in ("jpp", "U", "ph1c", f"jpp+U@{LAMS[-1]:g}", f"jpp+ph1c@{LAMS[-1]:g}")))
    del X, arms
os.makedirs(RD, exist_ok=True)
json.dump(dict(passages=len(pas), P=P, layers=LAY, maps=MAPS, stats={k: {str(l): s for l, s in v.items()} for k, v in res.items()}),
          open(f"{RD}/pos_stats_{TAG}.json", "w"), indent=1)
print(f"\n| arm | theme (mean L) | crowd | spec | ans | best-spec layer: theme / spec / ans |\n|---|---|---|---|---|---|")
for k, v in res.items():
    mean = {s: sum(x[s] for x in v.values()) / len(v) for s in ("theme", "crowd", "spec", "ans")}
    bl = max(v, key=lambda l: v[l]["spec"])
    print(f"| {k} | {mean['theme']:.3f} | {mean['crowd']:.3f} | {mean['spec']:.3f} | {mean['ans']:.3f} | "
          f"L{bl}: {v[bl]['theme']:.3f} / {v[bl]['spec']:.3f} / {v[bl]['ans']:.3f} |")
log(f"[ph1 eval] saved {RD}/pos_stats_{TAG}.json")
