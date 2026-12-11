"""o8c evaluation pass (pod, one GPU): for each AR (the released one and fine-tuned adapters) compute
  bench : AR score of every span of the step 0 benchmark pool (.hf27/o8/pool_bench_scored.jsonl) at layers 40/44/48/56
          (same convention as step 0: o8_lib.ar_many, first 32 tokens, cosine with the raw activation)
  twohop: same on the two-hop pool, HALF A keys only (lines whose key has "|twohopA|"; other lines are skipped unparsed),
          layers 40/48/56
  words : the AR as a word lens (rule of scripts/o8/o8_arwords_spaceled.py: space-led canonical tokens of f4 word groups,
          ascending id, first 30,000 groups), layers 40/48/56: concept group ranks + top-50 per item
  val   : cosine on each arm's 2,000 held-out pairs (E5)
usage: python o8c_score.py <out_dir> <data_dir> <name>=<path|released> [...]   -> <out_dir>/score_<name>.json"""
import json, os, re, sys, importlib.util
import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/o8"); sys.path.insert(0, f"{R}/src")
import o8_lib  # noqa: E402
from o8_lib import olens, SNAP  # noqa: E402

torch.set_grad_enabled(False)
BL, TL = [40, 44, 48, 56], [40, 48, 56]
ARMS = ("CONTROL", "READPOS", "ASKED", "WORDS")


def main():
    od, dd = sys.argv[1], sys.argv[2]
    jobs = [a.split("=", 1) for a in sys.argv[3:]]
    os.makedirs(od, exist_ok=True)
    ar = olens.load_ar(f"{SNAP}/ar/model.safetensors", device="cuda")
    acts = torch.load(f"{R}/.hf27/o8/acts_bench.pt", map_location="cpu")
    bench = [json.loads(l) for l in open(f"{R}/.hf27/o8/pool_bench_scored.jsonl")]
    bench = [r for r in bench if r["layer"] in BL]
    th = []
    for fn in sorted(os.listdir(f"{R}/.hf27/o8")):
        if fn.startswith("pool_twohop_") and fn.endswith(".jsonl") and "scored" not in fn:
            for line in open(f"{R}/.hf27/o8/{fn}"):
                k = line[:120]
                if "|twohopA|" not in k:
                    continue
                r = json.loads(line)
                if r["layer"] in TL:
                    th.append(r)
    tacts = torch.load(f"{R}/.hf27/o8/acts_twohop.pt", map_location="cpu")
    print("bench cells", len(bench), "twohop A cells", len(th), flush=True)
    from olens.readout import Bench
    fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py"); fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm)
    b = Bench.load(f"{R}/artifacts/bench/qwen3.6-27b.pt"); idx = b.index("held-out")
    tok = ar.tok
    texts = fm.decode_all(tok, len(tok))
    F4 = fm.Filters(tok, len(texts), [b]).get("f4")
    ex = set(F4.excluded_ids.tolist()); gid = F4.group_ids
    words, seen = [], set()
    for i, t in enumerate(texts):
        s = t.strip()
        if i in ex or not s or not t.startswith(" ") or not re.fullmatch(r"[^\W\d_]+", s):
            continue
        g = int(gid[i])
        if g in seen:
            continue
        seen.add(g); words.append((i, s, g))
        if len(words) == 30000:
            break
    if os.environ.get("O8C_SMOKE"):
        bench, th, words, idx = bench[:20], th[:20], words[:500], list(idx)[:5]
    g2w = {g: j for j, (_, _, g) in enumerate(words)}
    val = {a: torch.load(f"{dd}/arm_{a}_val.pt") for a in ARMS if os.path.exists(f"{dd}/arm_{a}_val.pt")}
    for name, path in jobs:
        outp = f"{od}/score_{name}.json"
        if os.path.exists(outp):
            print("skip", name, flush=True); continue
        olens._load(ar, f"{SNAP}/ar/model.safetensors" if path == "released" else path)
        ar.eval()
        out = dict(name=name, path=path, bench={}, twohop={}, ranks={}, top50={}, val={})
        for r in bench:
            D = o8_lib.ar_many(ar, r["spans"], r["layer"])
            out["bench"][f'{r["key"]}|{r["layer"]}|{r["seed"]}'] = o8_lib.cos_scores(D, acts[r["key"]][r["layer"]]).tolist()
        if path == "released":  # gate: reproduce step 0's stored scores
            dif = max(abs(a - c) for r in bench for a, c in zip(out["bench"][f'{r["key"]}|{r["layer"]}|{r["seed"]}'], r["scores"]))
            out["gate_maxdiff"] = dif; print("gate max |diff| vs step 0 scores", dif, flush=True)
        for r in th:
            D = o8_lib.ar_many(ar, r["spans"], r["layer"])
            out["twohop"][f'{r["key"]}|{r["layer"]}|{r["seed"]}'] = o8_lib.cos_scores(D, tacts[r["key"]][r["layer"]]).tolist()
        print(name, "spans done", flush=True)
        for L in TL:
            D = torch.nn.functional.normalize(o8_lib.ar_many(ar, [s for _, s, _ in words], L, bs=512).float(), dim=-1)
            for i in idx:
                h = torch.nn.functional.normalize(b.resid[L][i].float().to(D.device), dim=0)
                c = (D @ h).cpu(); order = c.argsort(descending=True)
                key = f"{b.eval_slugs[i]}|{b.item_names[i]}"
                out["top50"][f"{key}|{L}"] = [words[j][1] for j in order[:50].tolist()]
                for conc, cids in b.candidates[i].items():
                    ws = [g2w[g] for g in {int(gid[t]) for t in cids} if g in g2w]
                    if not ws:
                        rank = None
                    else:
                        m = torch.zeros(len(words), dtype=torch.bool); m[ws] = True
                        rank = 1 + int(((c > c[m].max()) & ~m).sum())
                    out["ranks"][f"{key}|{conc}|{L}"] = rank
        for a, d in val.items():
            res = torch.zeros(len(d["text"]))
            for L in BL:
                ii = [j for j in range(len(d["text"])) if int(d["layer"][j]) == L]
                for s in range(0, len(ii), 64):
                    sl = ii[s:s + 64]
                    D = o8_lib.ar_many(ar, [d["text"][j] for j in sl], L)
                    res[sl] = torch.nn.functional.cosine_similarity(D, d["vec"][sl].float().to(D.device), dim=-1).cpu()
            out["val"][a] = dict(mean=res.mean().item(), per_layer={L: res[d["layer"] == L].mean().item() for L in BL})
        json.dump(out, open(outp, "w"))
        print("SCORED", name, {a: round(v["mean"], 4) for a, v in out["val"].items()}, flush=True)
    print("SCORE DONE", flush=True)


if __name__ == "__main__":
    main()
