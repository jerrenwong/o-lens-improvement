"""st2: steering with the lens direction of the intermediate entity (runs/st2/SPEC.md). GPU pod.
--dev : gates + SWAP grid (L x s) on the DEV half, contexts 'last' and 'quote'. -> .hf27/st2/dev.json
--test last=L,s quote=L,s : all arms on TEST at that (L, s) and at layer 28 with the same s. -> .hf27/st2/test.json
Contexts: last  = the prompt as is, edit at its last token;
          quote = the prompt + " '" (what the model itself writes first on ~95% of letter prompts), edit at that quote token. Letter prompts only.
Edit: h_L <- h_L + s |h_L| g/|g| at one token in the prompt pass only; g = gradient (at the clean h) of
[mean readout logit of the target's scorable tokens - mean of the own bridge's], ug1's definition (through the final norm)."""
import argparse, copy, hashlib, json, os, sys, torch
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f"{HERE}/../ph1"); sys.path.insert(0, f"{HERE}/../t6")
from ph1_common import DEV, R, load_lens, load_map, emap, load_model, log, unit  # noqa: E402
os.environ["T6_SET"] = "v3"
import t6_common as TC  # noqa: E402
ap = argparse.ArgumentParser()
ap.add_argument("--dev", action="store_true"); ap.add_argument("--test", nargs=2, default=None); ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--ondev", action="store_true", help="--test on DEV pairs (code check of the arms)")
a_ = ap.parse_args(); assert a_.dev != bool(a_.test)
torch.set_grad_enabled(False)
TC.SET = "v3"
LG, SG, NEW, QUOTE = [16, 20, 24, 28], [0.5, 1.0, 2.0, 4.0], 6, " '"
WORDS = "table music river window paper kitchen garden shoulder doctor blanket engine letter village number forest yellow journey animal question open".split()
WORDS = [w for w in WORDS if w not in ("letter",)] + ["hammer"]      # 'letter' stands in the prompts
OTH = {"A": "B", "B": "A"}
model = load_model("Qwen/Qwen3.5-9B"); tok, hf = model.tokenizer, model._hf_model
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
JPP = load_lens("Qwen/Qwen3.5-9B", "JPP"); MP = load_map(".hf27/w9/maps/E_9b_spec_lin_ce_98k.pt", LG)
NORM = copy.deepcopy(model._final_norm).float(); LMW = model._lm_head.weight; NV = LMW.shape[0]
WID = {w: enc(" " + w) for w in WORDS}; WCAP = {w: enc(" " + w.capitalize()) for w in WORDS}
log("words", {w: (len(WID[w]), len(WCAP[w])) for w in WORDS}); assert all(len(v) == 1 for v in WID.values())
# tokens that are one capital letter, quote marks and spaces ignored
LET = torch.full((NV,), -1, dtype=torch.long)
for t in range(min(NV, len(tok))):
    s = tok.decode([t]).strip(" '\"“‘")
    if len(s) == 1 and "A" <= s <= "Z": LET[t] = ord(s) - 65
LTOK = [torch.nonzero(LET == k)[:, 0].to(DEV) for k in range(26)]; log("letter tokens", [len(x) for x in LTOK])

ALL = sorted(json.load(open(f"{R}/probes/twohop_pairs_v3.json")), key=lambda p: p["id"])
dev = lambda p: int(hashlib.md5(p["subject"].strip().lower().encode()).hexdigest()[0], 16) % 2 == 0  # noqa: E731
PAIRS = [p for p in ALL if p["strict"] and dev(p) == (a_.dev or a_.ondev)]
if a_.limit: PAIRS = PAIRS[:a_.limit]
is_let = lambda p: "starts with the letter" in p["second_relation"]  # noqa: E731


def decoy(p, s):
    """first pair (by id) with the same family, descriptor type and second relation; bridge shares no name or scorable token with this pair's, other answer and other initial."""
    own = {p[t]["bridge"].lower() for t in "AB"}; ids = set(p["A"]["scorable_ids"]) | set(p["B"]["scorable_ids"])
    ans = {p[t]["answer"].lower() for t in "AB"}; ini = {p[t]["bridge"][0].lower() for t in "AB"}
    for q in ALL:
        if q["id"] == p["id"] or q["family"] != p["family"] or q["second_relation"] != p["second_relation"]: continue
        for t in "AB":
            x = q[t]
            if x["first_relation"] == p[s]["first_relation"] and x["bridge"].lower() not in own and not set(x["scorable_ids"]) & ids \
                    and x["answer"].lower() not in ans and x["bridge"][0].lower() not in ini:
                return x
    return None


ROWS = []
for i, p in enumerate(PAIRS):
    for s in "AB":
        o, x = p[s], p[OTH[s]]; bad = {o["answer"][0].lower(), x["answer"][0].lower(), o["bridge"][0].lower(), x["bridge"][0].lower()}
        w = next(WORDS[(i + k) % 20] for k in range(20) if WORDS[(i + k) % 20][0] not in bad)
        ROWS.append(dict(id=p["id"], side=s, family=p["family"], subject=p["subject"].strip().lower(), letter=is_let(p), prompt=p["prompts"][f"twohop{s}"], pair=p, own=o, oth=x, dec=decoy(p, s), word=w))
log(f"{len(PAIRS)} pairs, {len(ROWS)} prompts, letter {sum(r['letter'] for r in ROWS)}, with decoy {sum(r['dec'] is not None for r in ROWS)}, distinct decoys {len({r['dec']['bridge'] for r in ROWS if r['dec']})}")
READ = {"jpp": lambda h, l: unit(h @ JPP[l].T), "A": lambda h, l: unit(emap(MP, h, l))}


def lens_lg(h, l, lens): return NORM(READ[lens](h, l)) @ LMW.float().T


def direction(h, l, tgt, own, lens="jpp"):
    """h [n, d] clean; tgt, own: lists of token-id lists -> unit(gradient)"""
    out = torch.zeros_like(h)
    for b in range(0, len(h), 64):
        x = h[b:b + 64].clone().requires_grad_(True)
        with torch.enable_grad():
            n = NORM(READ[lens](x, l)); ud = torch.stack([LMW[t].float().mean(0) - LMW[o].float().mean(0) for t, o in zip(tgt[b:b + 64], own[b:b + 64])])
            out[b:b + 64] = torch.autograd.grad((n * ud).sum(), x)[0]
    return out / out.norm(dim=-1, keepdim=True)


def run(ids, l=None, D=None, s=0.0, cap=None):
    """greedy NEW tokens with the edit h <- h + s |h| D at block l's output, last prompt token. cap: layers whose last-token state (after the edit) is stored."""
    n = len(ids); gen, lp = [None] * n, torch.zeros(n, 26); H = {c: torch.zeros(n, model.d_model, device=DEV) for c in cap or []}; gr, bads = {}, []
    for i, x in enumerate(ids): gr.setdefault(len(x), []).append(i)
    for L, idx in sorted(gr.items()):
        for b in range(0, len(idx), 128):
            bi = idx[b:b + 128]; bt = torch.tensor(bi, device=DEV); hk = []
            if l is not None:
                def ed(m, a, o):
                    h = o if torch.is_tensor(o) else o[0]
                    if h.shape[1] == 1: return None
                    v = h[:, -1].float(); new = h.clone(); new[:, -1] = (v + s * v.norm(dim=-1, keepdim=True) * D[bt]).to(h.dtype)
                    bads.append(((new[:, -1].float() - v).norm(dim=-1) / v.norm(dim=-1)).cpu()); assert torch.equal(new[:, :-1], h[:, :-1])
                    return new if torch.is_tensor(o) else (new,) + tuple(o[1:])
                hk.append(model.layers[l].register_forward_hook(ed))
            for c in cap or []:
                def rec(m, a, o, c=c):
                    h = o if torch.is_tensor(o) else o[0]
                    if h.shape[1] > 1: H[c][bt] = h[:, -1].float()
                hk.append(model.layers[c].register_forward_hook(rec))
            try:
                x = torch.tensor([ids[i] for i in bi], device=DEV)
                o = hf.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=NEW, do_sample=False, pad_token_id=tok.pad_token_id or tok.eos_token_id, output_scores=True, return_dict_in_generate=True)
            finally:
                for h in hk: h.remove()
            p = torch.log_softmax(o.scores[0].float(), -1); lp[bt.cpu()] = torch.stack([p[:, t].logsumexp(1) for t in LTOK], 1).cpu()
            for i, row in zip(bi, o.sequences[:, L:].tolist()): gen[i] = row
    return gen, lp, H, (torch.cat(bads) if bads else None)


def score(rows, gen, lp, ctx, tgt_ans, any_case=False):
    """tgt_ans: list of alias lists. letter prompts: matcher on the first 3 new tokens; facts: first 6."""
    out = []
    for i, r in enumerate(rows):
        t = tok.decode(gen[i][:3 if r["letter"] else NEW]); t = ("'" + t) if ctx == "quote" else t
        m = lambda al: TC.pair_match(r["pair"], t, al, answer=True)  # noqa: E731,B023
        T = tgt_ans[i]; d = dict(id=r["id"], side=r["side"], text=tok.decode(gen[i]), flip=m(T) or (any_case and m([T[0].lower()])), keep=m(r["own"]["answer_aliases"]), oth=m(r["oth"]["answer_aliases"]))
        if r["letter"]:
            k = lambda z: ord(z[0].upper()) - 65  # noqa: E731
            d.update(top=chr(65 + int(lp[i].argmax())), lp_t=lp[i, k(T[0])].item(), lp_o=lp[i, k(r["own"]["answer"])].item()); d.update(fflip=d["top"] == T[0].upper(), fkeep=d["top"] == r["own"]["answer"], foth=d["top"] == r["oth"]["answer"])
        out.append(d)
    return out


def ctx_rows(c): return ROWS if c == "last" else [r for r in ROWS if r["letter"]]


def ctx_ids(c, rows): return [enc(r["prompt"]) + (enc(QUOTE) if c == "quote" else []) for r in rows]


assert len(enc(QUOTE)) == 1
mean = lambda S, k: sum(x[k] for x in S if k in x) / max(1, sum(k in x for x in S))  # noqa: E731
res = {}
for c in ("last", "quote"):
    rows = ctx_rows(c); ids = ctx_ids(c, rows); own = [r["own"]["scorable_ids"] for r in rows]
    oans, xans = [r["own"]["answer_aliases"] for r in rows], [r["oth"]["answer_aliases"] for r in rows]
    gen, lp0, H, _ = run(ids, cap=LG); base = score(rows, gen, lp0, c, xans); res[f"{c}|base"] = base
    log(c, "BASE n", len(rows), {k: round(mean(base, k), 4) for k in ("keep", "flip", "fkeep", "fflip")}, "not kept:", [(x["id"], x["side"], x["text"]) for x in base if not x["keep"]][:12])
    log(c, "same first 6 tokens as the stored verification text:", sum((("'" if c == "quote" else "") + x["text"]).strip()[:4] == r["pair"]["gen"]["twohop" + r["side"]].strip()[:4] for x, r in zip(base, rows)))
    if a_.dev:
        for l in LG:
            D = direction(H[l], l, [r["oth"]["scorable_ids"] for r in rows], own)
            if l == 16:
                g0, lz, _, _ = run(ids, l, D, 0.0); log(c, "gate s=0: identical generations", sum(x == y for x, y in zip(g0, gen)), "of", len(ids), "max letter lp diff", (lz - lp0).abs().max().item())
            for s in SG:
                gen1, lp, _, nr = run(ids, l, D, s); S = score(rows, gen1, lp, c, xans); res[f"{c}|{l}|{s}"] = S
                for x, r in zip(S, rows): x["named"] = r["oth"]["bridge"].lower() in x["text"].lower()
                log(c, "L", l, "s", s, "norm ratio %.3f..%.3f" % (nr.min(), nr.max()), {k: round(mean(S, k), 3) for k in ("flip", "keep", "named", "fflip", "fkeep")}, "| letter", {k: round(mean([x for x, r in zip(S, rows) if r["letter"]], k), 3) for k in ("flip", "keep")}, S[0]["text"])
    else:
        l0, s = a_.test[0 if c == "last" else 1].split("=")[1].split(","); l0, s = int(l0), float(s)
        for l in dict.fromkeys((l0, 28)):
            g = torch.Generator().manual_seed(0); rnd = torch.randn(len(rows), model.d_model, generator=g).to(DEV); rnd /= rnd.norm(dim=-1, keepdim=True)
            hasd = [r["dec"] is not None for r in rows]
            dt = [(r["dec"] or r["oth"])["scorable_ids"] for r in rows]; da = [(r["dec"] or r["oth"])["answer_aliases"] for r in rows]
            xt = [r["oth"]["scorable_ids"] for r in rows]; wa = [[r["word"][0].upper()] for r in rows]
            wt, wc = [WID[r["word"]] for r in rows], [WCAP[r["word"]] for r in rows]
            for arm, D, T, tt in (("SWAP", direction(H[l], l, xt, own), xans, xt), ("DECOY", direction(H[l], l, dt, own), da, dt), ("RANDOM", rnd, xans, xt),
                                  ("WORD", direction(H[l], l, wt, own), wa, wt), ("WORDCAP", direction(H[l], l, wc, own), wa, wc), ("SWAP_A", direction(H[l], l, xt, own, "A"), xans, xt)):
                gen1, lp, H1, nr = run(ids, l, D, s, cap=[l]); S = score(rows, gen1, lp, c, T, any_case=arm.startswith("WORD"))
                bl = score(rows, gen, lp0, c, T, any_case=arm.startswith("WORD"))
                for b in range(0, len(rows), 64):      # check of the edit: rank of the target's / own best token in the lens after it (full vocabulary)
                    for tag, h in (("post", H1[l]), ("pre", H[l])):
                        lg = lens_lg(h[b:b + 64], l, "A" if arm == "SWAP_A" else "jpp")
                        for j in range(lg.shape[0]):
                            S[b + j][f"rk_t_{tag}"] = int((lg[j] > lg[j, tt[b + j]].max()).sum()) + 1; S[b + j][f"rk_o_{tag}"] = int((lg[j] > lg[j, own[b + j]].max()).sum()) + 1
                for x, y, r, h_, tg in zip(S, bl, rows, hasd, T):
                    x.update(tgt=tg[0], ok=(h_ if arm == "DECOY" else r["letter"] if arm.startswith("WORD") else True), base_flip=y["flip"])
                    if r["letter"]: x.update(dlp_t=x["lp_t"] - y["lp_t"], dlp_o=x["lp_o"] - y["lp_o"])
                    nm = {"DECOY": (r["dec"] or r["oth"])["bridge"], "WORD": r["word"], "WORDCAP": r["word"]}.get(arm, r["oth"]["bridge"]); x["tname"] = nm; x["named"] = nm.lower() in x["text"].lower()
                res[f"{c}|{l}|{s}|{arm}"] = S; U = [x for x in S if x["ok"]]
                log(c, "L", l, "s", s, arm, "n", len(U), "norm %.3f..%.3f" % (nr.min(), nr.max()), {k: round(mean(U, k), 3) for k in ("flip", "keep", "oth", "fflip", "fkeep", "named", "dlp_t", "dlp_o")}, U[0]["text"])
meta = [dict(id=r["id"], side=r["side"], family=r["family"], subject=r["subject"], letter=r["letter"], prompt=r["prompt"], own_bridge=r["own"]["bridge"], own=r["own"]["answer"], oth_bridge=r["oth"]["bridge"], oth=r["oth"]["answer"], dec_bridge=r["dec"] and r["dec"]["bridge"], word=r["word"]) for r in ROWS]
f = f"{R}/.hf27/st2/{'dev' if a_.dev else 'arms_ondev' if a_.ondev else 'test'}{'_lim' if a_.limit else ''}.json"; json.dump(dict(rows=meta, res=res, words=WORDS, args=vars(a_)), open(f, "w"), ensure_ascii=False); log("saved", f)
