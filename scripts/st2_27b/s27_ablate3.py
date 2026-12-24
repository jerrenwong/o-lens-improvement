"""st2_27b part 3 (runs/st2_27b/SPEC3.md): size-matched controls on fresh strict pairs, P_span; built from s27_ablate2.py. GPU pod.
usage: s27_ablate3.py check | gate | run -> .hf27/st2_27b/ablate3.json"""
import json, os, sys, torch
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{HERE}/../ph1"); sys.path.insert(0, f"{HERE}/../t6"); os.environ["T6_SET"] = "v3"
from ph1_common import DEV, R, load_model, load_lens, log  # noqa: E402
import t6_common as TC  # noqa: E402
torch.set_grad_enabled(False); torch.backends.cuda.enable_cudnn_sdp(False)
FMT, MODE = "v2", sys.argv[1]; assert MODE in ("check", "gate", "run")
M, LG, NEW, CAP, OTH = "Qwen/Qwen3.6-27B", [32, 40, 48, 56], 6, 250, {"A": "B", "B": "A"}
ALL = sorted(json.load(open(f"{R}/probes/twohop_pairs_v3_27b{'' if FMT == 'v2' else '_v1fmt'}.json")), key=lambda p: p["id"])
is_let = lambda p: "starts with the letter" in p["second_relation"]  # noqa: E731


ST = [p for p in ALL if p["strict"]]; REST = ST[CAP + 10:]; NL = [p for p in REST if not is_let(p)]
P2 = sorted(NL + [p for p in REST if is_let(p) and "landmark" not in p["family"]][:CAP - len(NL)], key=lambda p: p["id"])
_p2 = {p["id"] for p in P2}; PAIRS = [p for p in REST if p["id"] not in _p2][:CAP] if MODE != "check" else ST[CAP:CAP + 10]
assert MODE == "check" or not _p2 & {p["id"] for p in PAIRS}
assert not {p["id"] for p in PAIRS} & {p["id"] for p in ST[:CAP + (10 if MODE != "check" else 0)]}
WORDS = "table music river window paper kitchen garden shoulder doctor blanket engine village number forest yellow journey animal question open hammer".split(); assert len(WORDS) == 20   # = st2_run.WORDS


def decoy(p, s, i):
    """rule of part 1, but entry (pair index mod pool size) of the pool of all distinct bridges that fit (sorted by name) -> bridge entry, pool size"""
    own = {p[t]["bridge"].lower() for t in "AB"}; ids = set(p["A"]["scorable_ids"]) | set(p["B"]["scorable_ids"]); pool = {}
    ans = {p[t]["answer"].lower() for t in "AB"}; ini = {p[t]["bridge"][0].lower() for t in "AB"}
    for q in ALL:
        if q["id"] == p["id"] or q["family"] != p["family"] or q["second_relation"] != p["second_relation"]: continue
        for t in "AB":
            x = q[t]
            if x["first_relation"] == p[s]["first_relation"] and x["bridge"].lower() not in own and not set(x["scorable_ids"]) & ids and x["answer"].lower() not in ans and x["bridge"][0].lower() not in ini: pool.setdefault(x["bridge"].lower(), x)
    k = sorted(pool); return (pool[k[i % len(k)]] if k else None), len(k)


model = load_model(M); tok, hf = model.tokenizer, model._hf_model; assert len(model.layers) == 64
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
WID = {w: enc(" " + w) for w in WORDS}; assert all(len(v) == 1 for v in WID.values()), WID


def word(p, i):
    bad = {p[t][k][0].lower() for t in "AB" for k in ("bridge", "answer")}; ids = set(p["A"]["scorable_ids"]) | set(p["B"]["scorable_ids"])
    return next(w for w in (WORDS[(i + k) % 20] for k in range(20)) if w[0] not in bad and not set(WID[w]) & ids)


ROWS = []
for pi, p in enumerate(PAIRS):
    for s in "AB":
        a, d = enc(p["prompts"][f"twohop{s}"]), enc(p["prompts"][f"desc{s}"]); assert a[:len(d)] == d
        ROWS.append(dict(id=p["id"], side=s, subject=p["subject"].strip().lower(), letter=is_let(p), ids=a, st=len(d) - 1, pair=p, own=p[s], oth=p[OTH[s]], dec=decoy(p, s, pi)[0], pool=decoy(p, s, pi)[1], word=dict(bridge=word(p, pi), scorable_ids=WID[word(p, pi)])))
N = len(ROWS); log(FMT, MODE, len(PAIRS), "pairs", N, "prompts, letter", sum(r["letter"] for r in ROWS), "with decoy", sum(r["dec"] is not None for r in ROWS), "distinct decoys", len({r["dec"]["bridge"] for r in ROWS if r["dec"]}))
nw, LMW = model._final_norm.weight.float(), model._lm_head.weight; nrm = lambda x: x / x.norm(dim=-1, keepdim=True)  # noqa: E731
LET = {}
for t in range(len(tok)):
    s = tok.decode([t]).strip(" '\"“‘")
    if len(s) == 1 and "A" <= s <= "Z": LET.setdefault(s, []).append(t)


chk = {}


def go(D, pos, W=None):
    """D {l: [N, d] unit} or None; pos 'last' (last prompt token, prompt pass only) | 'span' (descriptor's last token to the prompt's end + every generated token).
    W {l: [N, d] unit} or None: size-matched edit. D (OWN) is not removed; instead h <- h - sign(h . w) |h . D| w, |h . D| read from the same h.
    chk[l] = [removed length / |h . D|: min, max, number of edited prompt tokens, of these with |h . w| < |h . D| (overshoot), share sum over generated tokens, their number]
    -> generations, log p of the own letter at the first new token, share of |h|^2 removed per layer (mean over the edited prompt tokens), largest |cos(h, d)| after the edit"""
    gen, lp, rem, resid, gr = [None] * N, torch.zeros(N), torch.zeros(N, len(LG)), [0.0], {}
    for l in LG: chk[l] = [9e9, 0.0, 0, 0, 0.0, 0]
    for i, r in enumerate(ROWS): gr.setdefault(len(r["ids"]), []).append(i)
    for L, idx in sorted(gr.items()):
        for b in range(0, len(idx), 128):
            bi = idx[b:b + 128]; bt = torch.tensor(bi, device=DEV); hk = []; K = torch.zeros(len(bi), L, dtype=torch.bool, device=DEV)
            for j, i in enumerate(bi): K[j, (L - 1 if pos == "last" else ROWS[i]["st"]):] = True
            for li, l in enumerate(LG):
                def ab(m, a, o, l=l, li=li):
                    h = o if torch.is_tensor(o) else o[0]; pre = h.shape[1] > 1
                    if not pre and pos == "last": return None
                    x, d = h.float(), D[l][bt][:, None]; c = (x * d).sum(-1, keepdim=True)
                    if W is None: y = x - c * d
                    else: w = W[l][bt][:, None]; e = (x * w).sum(-1, keepdim=True); y = x - torch.where(e < 0, -1.0, 1.0) * c.abs() * w
                    k_ = K if pre else torch.ones_like(c[..., 0], dtype=torch.bool); q = chk[l]
                    if c.abs().max() > 0:
                        ra = ((y - x).norm(dim=-1) / c[..., 0].abs().clamp_min(1e-9))[k_ & (c[..., 0].abs() > 1e-3)]
                        if len(ra): q[0], q[1] = min(q[0], ra.min().item()), max(q[1], ra.max().item())
                    if pre: q[2] += int(k_.sum()); q[3] += int((e[..., 0].abs() < c[..., 0].abs())[k_].sum()) if W is not None else 0
                    else: q[4] += (c[..., 0] ** 2 / x.pow(2).sum(-1)).sum().item(); q[5] += len(bi)
                    if pre: y = torch.where(K[..., None], y, x); rem[bi, li] = ((c[..., 0] ** 2 / x.pow(2).sum(-1) * K).sum(1) / K.sum(1)).cpu()
                    y = y.to(h.dtype); z = (y.float() * d).sum(-1).abs() / y.float().norm(dim=-1) if W is None else torch.zeros_like(c[..., 0]); resid[0] = max(resid[0], (z[K] if pre else z).max().item())
                    if pre: assert torch.equal(y[~K], h[~K])
                    return y if torch.is_tensor(o) else (y,) + tuple(o[1:])
                if D is not None: hk.append(model.layers[l].register_forward_hook(ab))
            try:
                x = torch.tensor([ROWS[i]["ids"] for i in bi], device=DEV)
                o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=NEW, do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id, output_scores=True, return_dict_in_generate=True)
            finally:
                for h in hk: h.remove()
            p = torch.log_softmax(o.scores[0].float(), -1)
            for j, (i, row) in enumerate(zip(bi, o.sequences[:, L:].tolist())):
                gen[i] = row
                if ROWS[i]["letter"]: lp[i] = p[j, LET[ROWS[i]["own"]["answer"][0].upper()]].logsumexp(0).item()
    return gen, lp, rem, resid[0]


def pack(gen, lp, rem, arm=""):
    out = []
    for i, r in enumerate(ROWS):
        t = tok.decode(gen[i][:3 if r["letter"] else NEW]); m = lambda x: TC.pair_match(r["pair"], t, x["answer_aliases"], answer=True)  # noqa: E731,B023
        d = dict(id=r["id"], side=r["side"], text=tok.decode(gen[i]), keep=m(r["own"]), flip=m(r["oth"]), rem=[round(v, 7) for v in rem[i].tolist()], ok=arm != "DECOY" or r["dec"] is not None)
        if r["dec"]: d["dec"] = m(r["dec"])
        if r["letter"]: d["dlp"] = lp[i].item() - lp0[i].item()
        out.append(d)
    return out


m_ = lambda S, k: round(sum(float(x[k]) for x in S if k in x) / max(1, sum(k in x for x in S)), 3)  # noqa: E731
g0, lp0, _, _ = go(None, "span"); NONE = pack(g0, lp0, torch.zeros(N, 4))
log("NONE keep", m_(NONE, "keep"), "flip", m_(NONE, "flip"), "first letter given in log p", round(lp0[[i for i, r in enumerate(ROWS) if r["letter"]]].mean().item(), 3), "e.g.", [x["text"] for x in NONE[:4]], "not kept", [(x["id"], x["side"], x["text"]) for x in NONE if not x["keep"]][:12])
rnd, g = {}, torch.Generator().manual_seed(0)
for l in LG: rnd[l] = nrm(torch.randn(N, model.d_model, generator=g).to(DEV))
if MODE != "run":
    Z = {l: torch.zeros_like(rnd[l]) for l in LG}
    for pos in ("span",): z = go(Z, pos)[0]; log("GATE zero direction", pos, "identical generations", sum(a == b for a, b in zip(z, g0)), "of", N)
    for pos in ("span",): z = go(rnd, pos); log("GATE random direction", pos, "largest |cos| left", "%.5f" % z[3], "removed share", [round(v, 6) for v in z[2].mean(0).tolist()])
    if MODE == "gate": sys.exit()
JPP = load_lens(M, "JPP"); log("J++ layers in the file", sorted(JPP)); JPP = {l: JPP[l] for l in LG}; torch.cuda.empty_cache()
U = lambda who: torch.stack([nw * LMW[(r[who] or r["oth"])["scorable_ids"]].float().mean(0) for r in ROWS])  # noqa: E731
UU = {"OWN": U("own"), "OTHER": U("oth"), "WORD": U("word")}
DD = {("jpp", a): {l: nrm(u @ JPP[l]) for l in LG} for a, u in UU.items()}; O = DD[("jpp", "OWN")]
res, CH = {"NONE": NONE}, {}
for a, D, W in (("OWN", O, None), ("MATCHED-WORD", O, DD[("jpp", "WORD")]), ("MATCHED-RANDOM", O, rnd), ("OTHER", DD[("jpp", "OTHER")], None)):
    gen, lp, rem, e = go(D, "span", W); S = pack(gen, lp, rem, a); res[a] = S; CH[a] = {l: list(v) for l, v in chk.items()}
    log(a, {q: m_(S, q) for q in ("keep", "flip", "dlp")}, "% of |h|^2 removed", [round(100 * v, 3) for v in rem.mean(0).tolist()], "left %.5f" % e, "check", {l: [round(x, 5) for x in v] for l, v in CH[a].items()})
cos = lambda x, y: torch.stack([(x[l] * y[l]).sum(-1) for l in LG], 1).cpu()  # noqa: E731
C = {a: cos(O, DD[("jpp", a)]) for a in ("OTHER", "WORD")}; C["RANDOM"] = cos(O, rnd)
log("mean cos", {k: [round(v, 3) for v in c.mean(0).tolist()] for k, c in C.items()})
meta = [dict(id=r["id"], side=r["side"], subject=r["subject"], family=r["pair"]["family"], letter=r["letter"], rel=r["pair"]["second_relation"], prompt=r["own"]["twohop"], own_bridge=r["own"]["bridge"], own=r["own"]["answer"], oth_bridge=r["oth"]["bridge"], oth=r["oth"]["answer"],
             word=r["word"]["bridge"], pool=r["pool"], dec_bridge=r["dec"] and r["dec"]["bridge"], ntok_span=len(r["ids"]) - r["st"], cos={k: [round(v, 3) for v in c[i].tolist()] for k, c in C.items()}) for i, r in enumerate(ROWS)]
f = f"{R}/.hf27/st2_27b/ablate3{'_check' if MODE == 'check' else ''}.json"; json.dump(dict(rows=meta, res=res, layers=LG, chk=CH), open(f, "w"), ensure_ascii=False); log("saved", f)
