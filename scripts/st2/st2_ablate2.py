"""st2 part 3 (runs/st2/SPEC_ablate2.md). GPU pod. --check: first 40 DEV pairs (used before) | --half2: the other DEV strict pairs, once | --v2: completed fact prompts of twohop_pairs_v2 (exploratory).
-> .hf27/st2/ablate2_{check,half2,v2}.json"""
import sys, os
RUNM = next(m for m in ("--check", "--half2", "--v2") if m in sys.argv)[2:]; HD = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], "--dev"] + (["--limit", "40"] if RUNM == "check" else [])
s2 = open(f"{HD}/st2_ablate.py").read(); exec(s2[s2.index("MODE ="):s2.index("LI = [i for i")])       # model, ROWS, START, DIR helpers, f4rank
if RUNM == "half2": used = {p["id"] for p in PAIRS[:40]}; ROWS, START = ROWS[80:], START[80:]; assert not used & {r["id"] for r in ROWS}
if RUNM == "v2":
    ROWS, START, NEW = [], [], 12
    for p in json.load(open(f"{R}/probes/twohop_pairs_v2.json")):
        for s in "AB":
            if not TC.pair_match(p, p["gen"][f"twohop{s}"], p[s]["answer_aliases"], answer=True): continue
            a, d = enc(p["prompts"][f"twohop{s}"]), enc(p["prompts"][f"desc{s}"]); assert a[:len(d)] == d; START.append(len(d) - 1)
            ROWS.append(dict(id=p["id"], side=s, family=p["family"], subject=p["subject"].strip().lower(), letter=False, prompt=p["prompts"][f"twohop{s}"], pair=p, own=p[s], oth=p[OTH[s]], dec=None, word=""))
log(RUNM, len(ROWS), "prompts, letter", sum(r["letter"] for r in ROWS))
JL = load_lens("Qwen/Qwen3.5-9B", "J")
U = lambda toks: torch.stack([nw * LMW[t].float().mean(0) for t in toks])  # noqa: E731  [n, d]
# pull-back of a read-out vector v to the residual: score = v . (M h + const), so the direction is M^T v; the A-lens map is (h - mx) W + my, direction W v, its constant my - mx W does not enter
PB = {"jpp": lambda l, v: v @ JPP[l], "jlens": lambda l, v: v @ JL[l], "A": lambda l, v: v @ MP[l][1].T, "logit": lambda l, v: v}
PB["jpp+A"] = lambda l, v: nrm(PB["jpp"](l, v)) + nrm(PB["A"](l, v))


def go2(rows, st, quote, D, pos):
    """D {layer: [n, d] unit}, any subset of LG; pos desc | mid | prompt (= desc + mid) | gen | span. In the quote context the appended quote token counts as generated.
    -> generations, letter log p of the next token, share of |h|^2 removed per layer (mean over the edited prompt-pass tokens), layer-28 state at the last prompt token"""
    ids = [enc(r["prompt"]) + (QT if quote else []) for r in rows]; n = len(ids); back = 2 if quote else 1
    gen, lp, H28, rem = [None] * n, torch.zeros(n, 26), torch.zeros(n, model.d_model, device=DEV), torch.zeros(n, len(LG)); gr = {}
    for i, x in enumerate(ids): gr.setdefault(len(x), []).append(i)
    for L, idx in sorted(gr.items()):
        for b in range(0, len(idx), 128):
            bi = idx[b:b + 128]; bt = torch.tensor(bi, device=DEV); hk = []; M = torch.zeros(len(bi), L, dtype=torch.bool, device=DEV); last = L - back
            for j, i in enumerate(bi):
                if pos == "desc": M[j, st[i]] = True
                if pos in ("mid", "prompt", "span"): M[j, st[i] + (pos == "mid"):last + 1] = True
                if pos in ("gen", "span") and quote: M[j, last + 1:] = True
            for li, l in enumerate(LG):
                def ab(m, a, o, l=l, li=li):
                    h = o if torch.is_tensor(o) else o[0]; pre = h.shape[1] > 1; y = h
                    if l in D and (pre or pos in ("gen", "span")):
                        x, d = h.float(), D[l][bt][:, None]; c = (x * d).sum(-1, keepdim=True); z = x - c * d
                        if pre: z = torch.where(M[..., None], z, x); sh = (c[..., 0] ** 2 / x.pow(2).sum(-1)) * M; rem[bi, li] = (sh.sum(1) / M.sum(1).clamp_min(1)).cpu()
                        y = z.to(h.dtype)
                        if pre: assert torch.equal(y[~M], h[~M])
                    if l == 28 and pre: H28[bt] = y[:, last].float()
                    return y if torch.is_tensor(o) else (y,) + tuple(o[1:])
                hk.append(model.layers[l].register_forward_hook(ab))
            try:
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=3 if quote else NEW, do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id, output_scores=True, return_dict_in_generate=True)
            finally:
                for h in hk: h.remove()
            p = torch.log_softmax(o.scores[0].float(), -1); lp[torch.tensor(bi)] = torch.stack([p[:, t].logsumexp(1) for t in LTOK], 1).cpu()
            for i, row in zip(bi, o.sequences[:, L:].tolist()): gen[i] = row
    return gen, lp, rem, H28


LI = [i for i, r in enumerate(ROWS) if r["letter"]]; LR, LS = [ROWS[i] for i in LI], [START[i] for i in LI]
own, xt, xans = [r["own"]["scorable_ids"] for r in ROWS], [r["oth"]["scorable_ids"] for r in ROWS], [r["oth"]["answer_aliases"] for r in ROWS]; kk = lambda z: ord(z[0].upper()) - 65  # noqa: E731
Uo, Ux = U(own), U(xt); g = torch.Generator().manual_seed(0); RV = {l: torch.randn(len(ROWS), model.d_model, generator=g).to(DEV) for l in LG}
DD = {("random", "RANDOM"): {l: nrm(RV[l]) for l in LG}}
for k, f_ in PB.items():
    for a, v in (("OWN", lambda l: Uo), ("OTHER", lambda l: Ux), ("RANDOM", lambda l: RV[l])): DD[(k, a)] = {l: nrm(f_(l, v(l))) for l in LG}   # RANDOM of a lens = a random read-out vector pulled back through its map
assert all(torch.allclose(DD[("jpp", "OWN")][l], DIR(l, own), atol=1e-5) for l in LG)
g0, _, _, H0 = go2(ROWS, START, False, {}, "span"); lq0 = go2(LR, LS, True, {}, "span")[1] if LR else None
r0 = f4rank(H0, own); res = {}; m_ = lambda S, k: round(sum(float(x[k]) for x in S if k in x) / max(1, sum(k in x for x in S)), 3)  # noqa: E731


def do(key, D, pos):
    if D is None: gen, lq, rem, H = g0, lq0, torch.zeros(len(ROWS), 4), H0
    else:
        gen, _, rem, H = go2(ROWS, START, False, D, pos); lq = go2(LR, LS, True, {l: v[LI] for l, v in D.items()}, pos)[1] if LR else None
    S = score(ROWS, gen, torch.zeros(len(ROWS), 26), "last", xans); rk = f4rank(H, own)
    for i, x in enumerate(S):
        x.update(rk=rk[i], rem=[round(v, 6) for v in rem[i].tolist()], ok=True)
        for k in ("top", "lp_t", "lp_o", "fflip", "fkeep", "foth"): x.pop(k, None)
    for j, i in enumerate(LI): k = kk(ROWS[i]["own"]["answer"]); S[i].update(dlp=(lq[j, k] - lq0[j, k]).item())
    res[key] = S; fa = [x for x, r in zip(S, ROWS) if not r["letter"]]
    log(key, {k: m_(S, k) for k in ("keep", "flip", "dlp")}, "fact keep", m_(fa, "keep"), "removed |h|^2 %", [round(100 * v, 3) for v in rem.mean(0).tolist()], "own top10", round(sum(x <= 10 for x in rk) / len(rk), 3))


do("NONE", None, None)
if RUNM == "check":
    od = json.load(open(f"{R}/.hf27/st2/ablate_dev.json"))["res"]      # part 2, same prompts
do("span|random|RANDOM", DD[("random", "RANDOM")], "span")
for k in (("jpp",) if RUNM == "v2" else ("jpp", "jlens", "A", "logit", "jpp+A")):
    for a in ("OWN", "OTHER", "RANDOM"): do(f"span|{k}|{a}", DD[(k, a)], "span")
if RUNM == "check": log("span jpp OWN / OTHER texts equal to part 2:", [sum(x["text"] == y["text"] for x, y in zip(res[f"span|jpp|{a}"], od[f"span|{a}"])) for a in ("OWN", "OTHER")])
for pos in (() if RUNM == "v2" else ("desc", "mid", "gen", "prompt")):
    for a in ("OWN", "OTHER"): do(f"{pos}|jpp|{a}", DD[("jpp", a)], pos)
for l in (() if RUNM == "v2" else LG):
    for a in ("OWN", "OTHER"): do(f"span@{l}|jpp|{a}", {l: DD[("jpp", a)][l]}, "span")
cos = {k: [round((DD[("jpp", "OWN")][l] * DD[(k, "OWN")][l]).sum(-1).mean().item(), 3) for l in LG] for k in PB}; cox = {k: [round((DD[(k, "OWN")][l] * DD[(k, "OTHER")][l]).sum(-1).mean().item(), 3) for l in LG] for k in PB}
log("cos with jpp OWN", cos); log("cos OWN-OTHER within lens", cox)
meta = [dict(id=r["id"], side=r["side"], subject=r["subject"], family=r["family"], letter=r["letter"], rel=r["pair"]["second_relation"], prompt=r["prompt"], own_bridge=r["own"]["bridge"], own=r["own"]["answer"], oth_bridge=r["oth"]["bridge"], oth=r["oth"]["answer"], ntok_span=len(enc(r["prompt"])) - s_) for r, s_ in zip(ROWS, START)]
f = f"{R}/.hf27/st2/ablate2_{RUNM}.json"; json.dump(dict(rows=meta, res=res, cos_jpp=cos, cos_other=cox), open(f, "w"), ensure_ascii=False); log("saved", f)
