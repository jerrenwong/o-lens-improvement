"""st2_27b (runs/st2_27b/SPEC.md): remove the lens direction of a bridge (projection) at layers 32, 40, 48, 56 together, Qwen3.6-27B. Adapted from scripts/st2/st2_ablate.py (decoy rule, matcher, hook). GPU pod.
usage: s27_ablate.py <v2|v1> check   strict pairs AFTER the first 250 (never units), at most 10 pairs, all arms: code check
       s27_ablate.py <v2|v1> gate    the units: not ablated, zero direction, random direction (cosine left); no lens direction is applied
       s27_ablate.py <v2|v1> run     the units, once -> .hf27/st2_27b/ablate_<fmt>.json"""
import json, os, sys, torch
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{HERE}/../ph1"); sys.path.insert(0, f"{HERE}/../t6"); os.environ["T6_SET"] = "v3"
from ph1_common import DEV, R, load_model, load_lens, log  # noqa: E402
import t6_common as TC  # noqa: E402
torch.set_grad_enabled(False); torch.backends.cuda.enable_cudnn_sdp(False)
FMT, MODE = sys.argv[1:3]; assert FMT in ("v1", "v2") and MODE in ("check", "gate", "run")
M, LG, NEW, CAP, OTH = "Qwen/Qwen3.6-27B", [32, 40, 48, 56], 6, 250, {"A": "B", "B": "A"}
ALL = sorted(json.load(open(f"{R}/probes/twohop_pairs_v3_27b{'' if FMT == 'v2' else '_v1fmt'}.json")), key=lambda p: p["id"])
ST = [p for p in ALL if p["strict"]]; PAIRS = ST[:CAP] if MODE != "check" else (ST[CAP:] or [p for p in ALL if not p["strict"]])[:10]
is_let = lambda p: "starts with the letter" in p["second_relation"]  # noqa: E731


def decoy(p, s):
    """st2_run.decoy: first pair (by id) with the same family, descriptor type and second relation; bridge shares no name or scorable token with this pair's, other answer, other initial"""
    own = {p[t]["bridge"].lower() for t in "AB"}; ids = set(p["A"]["scorable_ids"]) | set(p["B"]["scorable_ids"])
    ans = {p[t]["answer"].lower() for t in "AB"}; ini = {p[t]["bridge"][0].lower() for t in "AB"}
    for q in ALL:
        if q["id"] == p["id"] or q["family"] != p["family"] or q["second_relation"] != p["second_relation"]: continue
        for t in "AB":
            x = q[t]
            if x["first_relation"] == p[s]["first_relation"] and x["bridge"].lower() not in own and not set(x["scorable_ids"]) & ids and x["answer"].lower() not in ans and x["bridge"][0].lower() not in ini: return x
    return None


model = load_model(M); tok, hf = model.tokenizer, model._hf_model; assert len(model.layers) == 64
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
ROWS = []
for p in PAIRS:
    for s in "AB":
        a, d = enc(p["prompts"][f"twohop{s}"]), enc(p["prompts"][f"desc{s}"]); assert a[:len(d)] == d
        ROWS.append(dict(id=p["id"], side=s, subject=p["subject"].strip().lower(), letter=is_let(p), ids=a, st=len(d) - 1, pair=p, own=p[s], oth=p[OTH[s]], dec=decoy(p, s)))
N = len(ROWS); log(FMT, MODE, len(PAIRS), "pairs", N, "prompts, letter", sum(r["letter"] for r in ROWS), "with decoy", sum(r["dec"] is not None for r in ROWS), "distinct decoys", len({r["dec"]["bridge"] for r in ROWS if r["dec"]}))
nw, LMW = model._final_norm.weight.float(), model._lm_head.weight; nrm = lambda x: x / x.norm(dim=-1, keepdim=True)  # noqa: E731
LET = {}
for t in range(len(tok)):
    s = tok.decode([t]).strip(" '\"“‘")
    if len(s) == 1 and "A" <= s <= "Z": LET.setdefault(s, []).append(t)


def go(D, pos):
    """D {l: [N, d] unit} or None; pos 'last' (last prompt token, prompt pass only) | 'span' (descriptor's last token to the prompt's end + every generated token).
    -> generations, log p of the own letter at the first new token, removed share |h.d|/|h| at the last prompt token per layer, largest |cos(h, d)| after the edit"""
    gen, lp, rem, resid, gr = [None] * N, torch.zeros(N), torch.zeros(N, len(LG)), [0.0], {}
    for i, r in enumerate(ROWS): gr.setdefault(len(r["ids"]), []).append(i)
    for L, idx in sorted(gr.items()):
        for b in range(0, len(idx), 128):
            bi = idx[b:b + 128]; bt = torch.tensor(bi, device=DEV); hk = []; K = torch.zeros(len(bi), L, dtype=torch.bool, device=DEV)
            for j, i in enumerate(bi): K[j, (L - 1 if pos == "last" else ROWS[i]["st"]):] = True
            for li, l in enumerate(LG):
                def ab(m, a, o, l=l, li=li):
                    h = o if torch.is_tensor(o) else o[0]; pre = h.shape[1] > 1
                    if not pre and pos == "last": return None
                    x, d = h.float(), D[l][bt][:, None]; c = (x * d).sum(-1, keepdim=True); y = x - c * d
                    if pre: y = torch.where(K[..., None], y, x); rem[bi, li] = (c[:, -1, 0].abs() / x[:, -1].norm(dim=-1)).cpu()
                    y = y.to(h.dtype); z = (y.float() * d).sum(-1).abs() / y.float().norm(dim=-1); resid[0] = max(resid[0], (z[K] if pre else z).max().item())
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
        d = dict(id=r["id"], side=r["side"], text=tok.decode(gen[i]), keep=m(r["own"]), flip=m(r["oth"]), rem=[round(v, 4) for v in rem[i].tolist()], ok=arm != "DECOY" or r["dec"] is not None)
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
    for pos in ("span", "last"): z = go(Z, pos)[0]; log("GATE zero direction", pos, "identical generations", sum(a == b for a, b in zip(z, g0)), "of", N)
    for pos in ("span", "last"): z = go(rnd, pos); log("GATE random direction", pos, "largest |cos| left", "%.5f" % z[3], "removed share", [round(v, 4) for v in z[2].mean(0).tolist()])
    if MODE == "gate": sys.exit()
JPP = load_lens(M, "JPP"); log("J++ layers in the file", sorted(JPP)); JPP = {l: JPP[l] for l in LG}; torch.cuda.empty_cache()
U = lambda who: torch.stack([nw * LMW[(r[who] or r["oth"])["scorable_ids"]].float().mean(0) for r in ROWS])  # noqa: E731
UU = {"OWN": U("own"), "OTHER": U("oth"), "DECOY": U("dec")}
DD = {("rand", "RANDOM"): rnd}
for a, u in UU.items(): DD[("jpp", a)] = {l: nrm(u @ JPP[l]) for l in LG}; DD[("logit", a)] = {l: nrm(u) for l in LG}
res = {"NONE": NONE}
for pos in ("span", "last"):
    for (k, a), D in DD.items():
        gen, lp, rem, e = go(D, pos); S = pack(gen, lp, rem, a); res[f"{pos}|{k}|{a}"] = S; V = [x for x in S if x["ok"]]
        log(pos, k, a, "n", len(V), {q: m_(V, q) for q in ("keep", "flip", "dlp")}, "removed", [round(v, 3) for v in rem.mean(0).tolist()], "left %.5f" % e)
        if MODE == "run": json.dump(dict(partial=True, res=res), open(f"/root/jobs/s27_partial_{FMT}.json", "w"))
cos = lambda x, y: torch.stack([(DD[x][l] * DD[y][l]).sum(-1) for l in LG], 1).cpu()  # noqa: E731
C = {f"{k}:{a}": cos((k, "OWN"), (k, a)) for k in ("jpp", "logit") for a in ("OTHER", "DECOY")}; C["jpp-logit"] = cos(("jpp", "OWN"), ("logit", "OWN"))
log("mean cos", {k: [round(v, 3) for v in c.mean(0).tolist()] for k, c in C.items()})
meta = [dict(id=r["id"], side=r["side"], subject=r["subject"], family=r["pair"]["family"], letter=r["letter"], rel=r["pair"]["second_relation"], prompt=r["own"]["twohop"], own_bridge=r["own"]["bridge"], own=r["own"]["answer"], oth_bridge=r["oth"]["bridge"], oth=r["oth"]["answer"],
             dec_bridge=r["dec"] and r["dec"]["bridge"], ntok_span=len(r["ids"]) - r["st"], cos={k: [round(v, 3) for v in c[i].tolist()] for k, c in C.items()}) for i, r in enumerate(ROWS)]
f = f"{R}/.hf27/st2_27b/ablate_{FMT}{'_check' if MODE == 'check' else ''}.json"; json.dump(dict(rows=meta, res=res, layers=LG), open(f, "w"), ensure_ascii=False); log("saved", f)
