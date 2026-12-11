"""o8_arwords_spaceled.py = o8_arscore.py words mode with ONE change (POST HOC, added 11 Dec after the SPEC word list was seen to
admit word-piece fragments): dictionary tokens must be space-led (decoded text starts with " "). -> .hf27/o8/arwords_bench_spaceled.json

o8 AR pass (pod; AR on the visible GPU).
  spans <acts.pt> <out.jsonl> <in1.jsonl> [in2 ...] : AR score of every sampled span = cosine(AR direction of its first
        32 tokens, raw activation) (olens.ar_direction convention, batched); resumable.
  words : the AR as a word lens on the bench held-out items. Word list (fixed rule): token ids in ascending order (BPE
        merge order, a frequency proxy), keep ids the full filter (f4) does not mask whose stripped text is letters only;
        the first id of each f4 word group is its canonical token; stop at 30,000 groups. One-word span = the stripped
        token text (the loader prepends " "). Rank words by cosine(raw activation, AR direction) at each o8 layer.
        -> .hf27/o8/arwords_bench.json (per item/concept/layer: group rank; per item/layer: top-50 words)"""
import json, os, re, sys, importlib.util
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/o8"); sys.path.insert(0, f"{R}/src")
import o8_lib
from o8_lib import olens, SNAP
torch.set_grad_enabled(False)
LAYERS = [36, 40, 44, 48, 56]
ar = olens.load_ar(f"{SNAP}/ar/model.safetensors", device="cuda")

if sys.argv[1] == "spans":
    acts = torch.load(sys.argv[2], map_location="cpu"); outp = sys.argv[3]
    done = set()
    if os.path.exists(outp):
        for line in open(outp):
            r = json.loads(line); done.add((r["key"], r["layer"], r["seed"]))
    f = open(outp, "a"); n = 0
    for inp in sys.argv[4:]:
        for line in open(inp):
            r = json.loads(line)
            if (r["key"], r["layer"], r["seed"]) in done:
                continue
            D = o8_lib.ar_many(ar, r["spans"], r["layer"])
            r["scores"] = o8_lib.cos_scores(D, acts[r["key"]][r["layer"]]).tolist()
            f.write(json.dumps(r, ensure_ascii=False) + "\n"); n += 1
            done.add((r["key"], r["layer"], r["seed"]))
            if n % 200 == 0:
                f.flush(); print("scored", n, flush=True)
    print("SPANS DONE", n, flush=True)
else:
    from olens.readout import Bench
    fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py"); fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm)
    b = Bench.load(f"{R}/artifacts/bench/qwen3.6-27b.pt"); idx = b.index("held-out")
    tok = ar.tok
    from safetensors import safe_open
    texts = fm.decode_all(tok, len(tok))
    FL = fm.Filters(tok, len(texts), [b]); F4 = FL.get("f4")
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
    print("words", len(words), words[:10], words[-5:], flush=True)
    g2w = {g: j for j, (_, _, g) in enumerate(words)}
    out = {"words": [[i, s] for i, s, _ in words], "ranks": {}, "top50": {}}
    for L in LAYERS:
        D = o8_lib.ar_many(ar, [s for _, s, _ in words], L, bs=512)
        D = torch.nn.functional.normalize(D.float(), dim=-1)
        for i in idx:
            h = torch.nn.functional.normalize(b.resid[L][i].float().to(D.device), dim=0)
            c = (D @ h).cpu()
            order = c.argsort(descending=True)
            key = f"{b.eval_slugs[i]}|{b.item_names[i]}"
            out["top50"][f"{key}|{L}"] = [words[j][1] for j in order[:50].tolist()]
            for conc, cids in b.candidates[i].items():
                cg = {int(gid[t]) for t in cids}
                ws = [g2w[g] for g in cg if g in g2w]
                if not ws:
                    rank = None
                else:
                    m = torch.zeros(len(words), dtype=torch.bool); m[ws] = True
                    best = c[m].max()
                    rank = 1 + int(((c > best) & ~m).sum())
                out["ranks"][f"{key}|{conc}|{L}"] = rank
        print("layer", L, "done", flush=True)
    json.dump(out, open(f"{R}/.hf27/o8/arwords_bench_spaceled.json", "w"), ensure_ascii=False)
    print("WORDS DONE", flush=True)
