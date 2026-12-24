"""st2 part 2 (runs/st2/SPEC_ablate.md): remove the lens direction of a bridge (projection) at layers 16, 20, 24, 28 together. GPU pod.
--dev [--limit N] : code check. --test : TEST once. -> .hf27/st2/ablate_{dev,test}.json
d_L = J_L^T (w * mean of the unembedding rows of the bridge's scorable tokens), w = weights of the final RMS norm. NOT ug1's gradient: the read-out does not change when h is
rescaled, so its gradient at h is orthogonal to h and projecting it out of h changes nothing (measured below as grad_cos)."""
import sys, os
MODE = "--dev" if "--dev" in sys.argv else "--test"; LIM = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
sys.argv = [sys.argv[0]] + (["--dev"] if MODE == "--dev" else ["--test", "x", "x"]) + ["--limit", str(LIM)]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "st2_run.py")).read(); exec(src[:src.index("def ctx_rows")])   # model, ROWS, decoy, run, score, lens
sys.argv = sys.argv[:1]; os.environ["T6_HALF"] = "all"
import t6_readout as T6  # noqa: E402
FLT = T6.make_filters(model); gid = FLT.group_ids.to(DEV); G = int(gid.max()) + 1; excl = torch.zeros(NV, dtype=torch.bool, device=DEV); excl[FLT.excluded_ids.to(DEV)] = True
torch.set_grad_enabled(False)
nw = NORM.weight.float(); nrm = lambda x: x / x.norm(dim=-1, keepdim=True)  # noqa: E731
DIR = lambda l, toks: nrm(torch.stack([(nw * LMW[t].float().mean(0)) @ JPP[l] for t in toks]))  # noqa: E731
QT = enc(QUOTE); START = []
for r in ROWS:
    a, d = enc(r["prompt"]), enc(r["pair"]["prompts"][f"desc{r['side']}"]); assert a[:len(d)] == d; START.append(len(d) - 1)


def same_ini(p, s):
    """as decoy(), but with the same answer letter as the own bridge; letter prompts only"""
    ini = {p[t]["bridge"].lower() for t in "AB"}; ids = set(p["A"]["scorable_ids"]) | set(p["B"]["scorable_ids"])
    for q in ALL if is_let(p) else []:
        if q["id"] == p["id"] or q["family"] != p["family"]: continue
        for t in "AB":
            x = q[t]
            if x["first_relation"] == p[s]["first_relation"] and x["bridge"].lower() not in ini and not set(x["scorable_ids"]) & ids and is_let(q) and x["answer"] == p[s]["answer"]: return x
    return None


def f4rank(H, toks):
    """rank of the bridge in the J++ list at layer 28, as in v3 (best scorable word group under filter f4)"""
    out = []
    for b in range(0, len(H), 64):
        lg = model.unembed(unit(H[b:b + 64] @ JPP[28].T)).float().masked_fill(excl, float("-inf")); gm = torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(1, gid.expand_as(lg), lg, "amax", include_self=True)
        for j in range(lg.shape[0]): out.append(int((gm[j] > gm[j, gid[torch.tensor(toks[b + j], device=DEV)]].max()).sum()) + 1)
    return out


def go(rows, st, quote, D, pos, new):
    """D {l: [n, d] unit} or None; pos 'last' (last prompt token) | 'span' (descriptor's last token to the end, and generated tokens). -> generations, letter log p at step 1, layer-28 state at the last prompt token, removed share |h.d|/|h| at that token per layer"""
    ids = [enc(r["prompt"]) + (QT if quote else []) for r in rows]; n = len(ids); back = 2 if quote else 1
    gen, lp, H28, rem, resid = [None] * n, torch.zeros(n, 26), torch.zeros(n, model.d_model, device=DEV), torch.zeros(n, len(LG)), [0.0]; gr = {}
    for i, x in enumerate(ids): gr.setdefault(len(x), []).append(i)
    for L, idx in sorted(gr.items()):
        for b in range(0, len(idx), 128):
            bi = idx[b:b + 128]; bt = torch.tensor(bi, device=DEV); hk = []; M = torch.zeros(len(bi), L, dtype=torch.bool, device=DEV)
            for j, i in enumerate(bi):
                if pos == "last": M[j, L - back] = True
                else: M[j, st[i]:] = True
            for li, l in enumerate(LG):
                def ab(m, a, o, l=l, li=li):
                    h = o if torch.is_tensor(o) else o[0]; pre = h.shape[1] > 1; new_ = h
                    if D is not None and (pre or pos == "span"):
                        x, d = h.float(), D[l][bt][:, None]; c = (x * d).sum(-1, keepdim=True); y = x - c * d
                        if pre: y = torch.where(M[..., None], y, x); rem[bi, li] = (c[:, L - back, 0].abs() / x[:, L - back].norm(dim=-1)).cpu()
                        new_ = y.to(h.dtype); z = (new_.float() * d).sum(-1).abs() / new_.float().norm(dim=-1); resid[0] = max(resid[0], (z[M] if pre else z).max().item())
                        if pre: assert torch.equal(new_[~M], h[~M])
                    if l == 28 and pre: H28[bt] = new_[:, L - back].float()
                    return None if D is None else new_ if torch.is_tensor(o) else (new_,) + tuple(o[1:])
                hk.append(model.layers[l].register_forward_hook(ab))
            try:
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=new, do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id, output_scores=True, return_dict_in_generate=True)
            finally:
                for h in hk: h.remove()
            p = torch.log_softmax(o.scores[0].float(), -1); lp[torch.tensor(bi)] = torch.stack([p[:, t].logsumexp(1) for t in LTOK], 1).cpu()
            for i, row in zip(bi, o.sequences[:, L:].tolist()): gen[i] = row
    return gen, lp, H28, rem, resid[0]


LI = [i for i, r in enumerate(ROWS) if r["letter"]]; LR = [ROWS[i] for i in LI]; LS = [START[i] for i in LI]
own, xt = [r["own"]["scorable_ids"] for r in ROWS], [r["oth"]["scorable_ids"] for r in ROWS]; dt = [(r["dec"] or r["oth"])["scorable_ids"] for r in ROWS]
xans = [r["oth"]["answer_aliases"] for r in ROWS]; kk = lambda z: ord(z[0].upper()) - 65  # noqa: E731
SM = [same_ini(r["pair"], r["side"]) for r in ROWS]; st_ = [(x or r["oth"])["scorable_ids"] for x, r in zip(SM, ROWS)]
rnd = {}; g = torch.Generator().manual_seed(0)
for l in LG: rnd[l] = nrm(torch.randn(len(ROWS), model.d_model, generator=g).to(DEV))
DD = {"OWN": {l: DIR(l, own) for l in LG}, "OTHER": {l: DIR(l, xt) for l in LG}, "DECOY": {l: DIR(l, dt) for l in LG}, "RANDOM": rnd, "SAME": {l: DIR(l, st_) for l in LG}}
log("cos OWN-OTHER / OWN-DECOY direction, mean per layer", {l: (round((DD["OWN"][l] * DD["OTHER"][l]).sum(-1).mean().item(), 3), round((DD["OWN"][l] * DD["DECOY"][l]).sum(-1).mean().item(), 3)) for l in LG})
g0, _, H0, _, _ = go(ROWS, START, False, None, "last", NEW); q0, lq0, _, _, _ = go(LR, LS, True, None, "last", 3)
hh = H0[:64].clone().requires_grad_(True)
with torch.enable_grad(): gg = torch.autograd.grad((NORM(unit(hh @ JPP[28].T)) * torch.stack([LMW[t].float().mean(0) for t in own[:64]])).sum(), hh)[0]
log("grad_cos: max |cos(h, ug1 gradient at h)| at layer 28", (gg * H0[:64]).sum(-1).abs().div(gg.norm(dim=-1) * H0[:64].norm(dim=-1)).max().item())
Z = {l: torch.zeros_like(rnd[l]) for l in LG}; z0 = go(ROWS, START, False, Z, "span", NEW)[0]; log("gate: zero direction identical generations", sum(a == b for a, b in zip(z0, g0)), "of", len(g0))
res = {}; r0 = f4rank(H0, own)
S3 = torch.load(f"{R}/.hf27/t6v3/readout_all.pt", weights_only=False); at = {p["id"]: i for i, p in enumerate(S3["pairs"])}; old = [int(S3["ranks"]["jpp"][f"twohop{r['side']}.last.B{r['side']}"][at[r["id"]], 6]) for r in ROWS]
log("own bridge top 10 at layer 28 unablated:", sum(x <= 10 for x in r0), "stored v3:", sum(x <= 10 for x in old), "disagree:", sum((x <= 10) != (y <= 10) for x, y in zip(r0, old)))


def pack(gen, qg, lq, H, rem):
    S = score(ROWS, gen, torch.zeros(len(ROWS), 26), "last", xans); rk = f4rank(H, own)
    for i, x in enumerate(S):
        x["rk"] = rk[i]; x["rem"] = [round(v, 4) for v in rem[i].tolist()]
        for k in ("top", "lp_t", "lp_o", "fflip", "fkeep", "foth"): x.pop(k, None)
    for j, i in enumerate(LI): k = kk(ROWS[i]["own"]["answer"]); S[i].update(dlp=(lq[j, k] - lq0[j, k]).item(), qkeep=int(lq[j].argmax()) == k, qtext=tok.decode(qg[j]))
    return S


res["NONE"] = pack(g0, q0, lq0, H0, torch.zeros(len(ROWS), 4))
m_ = lambda S, k: round(sum(float(x[k]) for x in S if k in x) / max(1, sum(k in x for x in S)), 3)  # noqa: E731
log("NONE", {k: m_(res["NONE"], k) for k in ("keep", "flip", "qkeep")})
for pos in ("last", "span"):
    for a, D in DD.items():
        gen, _, H, rem, e1 = go(ROWS, START, False, D, pos, NEW); qg, lq, _, _, e2 = go(LR, LS, True, {l: D[l][LI] for l in LG}, pos, 3)
        S = pack(gen, qg, lq, H, rem)
        for x, r, q in zip(S, ROWS, SM): x["ok"] = r["dec"] is not None if a == "DECOY" else q is not None if a == "SAME" else True
        res[f"{pos}|{a}"] = S; U = [x for x in S if x["ok"]]
        log(pos, a, "n", len(U), {k: m_(U, k) for k in ("keep", "flip", "dlp", "qkeep")}, "own top10", round(sum(x["rk"] <= 10 for x in U) / len(U), 3), "removed share", [round(v, 3) for v in rem.mean(0).tolist()], "left along d %.4f" % max(e1, e2))
for x, r in zip(res["NONE"], ROWS): x["ok"] = True
meta = [dict(id=r["id"], side=r["side"], subject=r["subject"], family=r["family"], letter=r["letter"], prompt=r["prompt"], own_bridge=r["own"]["bridge"], own=r["own"]["answer"], oth_bridge=r["oth"]["bridge"], oth=r["oth"]["answer"], dec_bridge=r["dec"] and r["dec"]["bridge"], same_bridge=q and q["bridge"], cos={a: [round((DD["OWN"][l][i] * DD[a][l][i]).sum().item(), 3) for l in LG] for a in DD}) for i, (r, q) in enumerate(zip(ROWS, SM))]
f = f"{R}/.hf27/st2/ablate_{MODE[2:]}.json"; json.dump(dict(rows=meta, res=res), open(f, "w"), ensure_ascii=False); log("saved", f)
