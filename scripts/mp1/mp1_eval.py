"""mp1 task-free measures on the TEST passages 1000..1999 (split 2; never used for fitting or early stopping).
Statistics = scripts/ph1/ph1_eval.py (theme, crowd, spec, ans; same definitions and code), plus:
  ce@<slot>  cross-entropy of the lens's full-vocabulary distribution softmax(t * unembed(v)) to the plain uncentred
             answer target (top-10 softmax, targets_u) at each slot type (trunc0..3, full); t chosen per arm and layer
             on the VAL passages (split 1) from a 9-point grid, applied unchanged on test. Reported: mean over layers.
Targets: <dir>/targets_u.pt (ans, ce) and <dir>/targets_c.pt (spec, passage filter >= 3 slots), mp1_targets.py.
Arms (unit = rms-normalised; J++ = unit(J++ h)):  jpp; <m> = unit(m(h)); jpp+<m>@lam; and --combo arms
  name=m1+m2 -> unit(J++ h) + unit(m1(h)) + unit(m2(h)).
Usage: python mp1_eval.py <model> --dir .hf27/mp1/9b --maps V0=..,V2=.. [--lams 1] [--combo jpp+V2+V4=V2+V4] --out runs/mp1/pos_stats_9b
"""
import argparse
import json
import os
import sys

import torch

sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/../ph1")
from ph1_common import DEV, LAYERS, P_, emap, load_lens, load_map, load_model, log, setup_C, tag_of, unit  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--dir", required=True)
ap.add_argument("--maps", required=True)
ap.add_argument("--lams", default="1")
ap.add_argument("--combo", default="")
ap.add_argument("--out", required=True)
args = ap.parse_args()
torch.set_grad_enabled(False)
TAG = tag_of(args.model)
LAY = LAYERS[TAG]
D = P_(args.dir)
MAPS = dict(x.split("=") for x in args.maps.split(","))
LAMS = [float(x) for x in args.lams.split(",")]
COMBO = dict(x.split("=") for x in args.combo.split(",")) if args.combo else {}
TAUS = [-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]

model = load_model(args.model, lite=True)
C = setup_C(model)
MASK = C.mask | C.junk_tok
NORM = C.NORM
Wu, gamma = C.Wu.float(), C.gamma
TC, TU = torch.load(f"{D}/targets_c.pt"), torch.load(f"{D}/targets_u.pt")
metas = json.load(open(f"{D}/chunks.json"))
P = TC["P"]; N = len(TC["valid"]); n = N // P
JPP = load_lens(args.model, "JPP")
M = {k: load_map(v, LAY) for k, v in MAPS.items()}


def sel(split):
    okc = (TC["valid"] & (TC["split"] == split)).view(n, P)
    pas = torch.nonzero(okc.sum(1) >= 3)[:, 0]
    return pas, okc[pas], (pas[:, None] * P + torch.arange(P)[None]).flatten()


pas, ok, rows = sel(2)
vpas, vok, vrows = sel(1)
oku = TU["valid"].view(n, P)
theme = NORM[TU["ids"][pas * P + P - 1, 0].long().to(DEV)]
theme_ok = oku[pas, P - 1].to(DEV)
spec_t = NORM[TC["ids"][rows, :5].long().to(DEV)].view(len(pas), P, 5)
ans_t = NORM[TU["ids"][rows, :5].long().to(DEV)].view(len(pas), P, 5)
log(f"[mp1 eval] {D}: {len(pas)} test passages ({len(vpas)} val for tau), P={P}, maps {list(MAPS)}, layers {LAY}")


def top10(V):
    out = []
    for i in range(0, V.shape[0], 256):
        lg = model.unembed(V[i:i + 256]).float().masked_fill(MASK, float("-inf"))
        out.append(NORM[lg.topk(10, -1).indices])
    return torch.cat(out).view(len(pas), P, 10)


def stats(top):
    okd = ok.to(DEV)
    inn = lambda t: (t[..., :, None] == top[..., None, :]).any(-1)  # noqa: E731
    th = (top == theme[:, None, None]).any(-1)
    tm = okd.clone(); tm[:, -1] = False; tm &= theme_ok[:, None]
    spec = inn(spec_t).float().mean(-1)
    ans = inn(ans_t).float().mean(-1)
    cr = []
    for i in range(len(pas)):
        t = top[i][okd[i]].flatten()
        _, c = t.unique(return_counts=True)
        cr.append(c.sort(descending=True).values[:10].sum().item() / len(t))
    return dict(theme=(th & tm).sum().item() / max(1, tm.sum().item()), crowd=sum(cr) / len(cr),
                spec=spec[okd].mean().item(), ans=ans[okd].mean().item())


def ce_rows(V, r):
    """[len(r), len(TAUS)] cross-entropy to the uncentred target (rows r of the targets), per tau."""
    Ik, Pv = TU["ids"][r].long().to(DEV), TU["val"][r].float().to(DEV)
    out = []
    for i in range(0, V.shape[0], 256):
        lg0 = (unit(V[i:i + 256]) * gamma) @ Wu.T
        cols = []
        for a in TAUS:
            lg = lg0 * float(torch.tensor(a).exp())
            lq = lg.gather(1, Ik[i:i + 256]) - torch.logsumexp(lg, -1, keepdim=True)
            cols.append(-(Pv[i:i + 256] * lq).sum(-1))
        out.append(torch.stack(cols, 1))
    return torch.cat(out)


def loadX(l, r):
    X = torch.load(f"{os.path.dirname(metas[0])}/X_L{l}.pt", mmap=True)   # val/test passages 0..1999 are in chunk 0
    assert int(r.max()) < len(X) and json.load(open(metas[0]))["rows"][0] == 0
    return X[r].to(DEV).float()


def arms_of(X, l):
    base = unit(X @ JPP[l].T)
    a = {k: unit(emap(m, X, l)) for k, m in M.items()}
    out = {"jpp": base, **a}
    for k in M:
        for lam in LAMS:
            out[f"jpp+{k}@{lam:g}"] = base + lam * a[k]
    for name, spec in COMBO.items():
        out[name] = base + sum(a[k] for k in spec.split("+"))
    return out


res, ce = {}, {}
tv = (TU["valid"][vrows] & vok.flatten()).to(DEV)
tt = (TU["valid"][rows] & ok.flatten()).to(DEV)
slot_t = torch.arange(P).repeat(len(pas)).to(DEV)
for l in LAY:
    Xt, Xv = loadX(l, rows), loadX(l, vrows)
    At, Av = arms_of(Xt, l), arms_of(Xv, l)
    for name in At:
        res.setdefault(name, {})[l] = stats(top10(At[name]))
        j = ce_rows(Av[name], vrows)[tv].mean(0).argmin().item()
        c = ce_rows(At[name], rows)[:, j]
        ce.setdefault(name, {})[l] = {f"s{s}": c[tt & (slot_t == s)].mean().item() for s in range(P)}
        ce[name][l]["tau"] = TAUS[j]
    log(f"   L{l}: " + "; ".join(f"{k} th {v[l]['theme']:.2f} sp {v[l]['spec']:.2f} ce4 {ce[k][l]['s4']:.2f}"
                                for k, v in res.items() if "@" not in k))
    del Xt, Xv, At, Av
json.dump(dict(passages=len(pas), split="test 1000..1999", P=P, layers=LAY, maps=MAPS, stats=res, ce=ce),
          open(P_(args.out + ".json"), "w"), indent=1)
L = [f"# mp1 task-free measures, {TAG}, TEST passages 1000..1999 (n={len(pas)})\n",
     "theme / crowd / spec / ans: ph1_eval definitions (mean over layers). ce: cross-entropy to the plain answer "
     "target, tau chosen on val passages per arm and layer; mean over layers. Slots t0..t3 = truncations, full = whole passage.\n",
     "| arm | theme | crowd | spec | ans | ce t0 | ce t1 | ce t2 | ce t3 | ce full |", "|---|---|---|---|---|---|---|---|---|---|"]
for k, v in res.items():
    m = {s: sum(x[s] for x in v.values()) / len(v) for s in ("theme", "crowd", "spec", "ans")}
    c = [sum(ce[k][l][f"s{s}"] for l in LAY) / len(LAY) for s in range(P)]
    L.append(f"| {k} | {m['theme']:.3f} | {m['crowd']:.3f} | {m['spec']:.3f} | {m['ans']:.3f} | " + " | ".join(f"{x:.3f}" for x in c) + " |")
open(P_(args.out + ".md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
log(f"[mp1 eval] saved {args.out}.md/.json")
