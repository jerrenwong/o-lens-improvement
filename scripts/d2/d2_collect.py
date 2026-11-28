"""d2 (I4) collect: answer states Y for the decoy-example question q8 (scripts/d2/d2_qs.py) = scripts/q2/q2_collect.py
with d2_qs instead of q2_qs (same chat prompt builder q2_qs.prompt, batching by exact length, shared-prefix KV cache).
  python d2_collect.py <hf model> --sanity    # answer check: the model's answer (unembed of the answer state, word tokens)
        for the 30 d2_qs.SANITY passages and for passage rows 2000..3999, q8 wordings vs the current U wordings
        -> runs/d2/i4_sanity_<tag>.json + printed table
  python d2_collect.py <hf model> [--wordings 0,1,2] --prefix_cache     # full collection, rows 0..99999
Output .hf27/d2/<tag>/Y_q8_w<k>.pt [n, d] fp16 (resumable per file)."""
import argparse
import copy
import json
import os
import re
import sys
import time
from collections import Counter

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/src")
sys.path.insert(0, f"{R}/scripts/q2")
sys.path.insert(0, f"{R}/scripts/d2")
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--wordings", default="0,1,2")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=100000)
ap.add_argument("--bs", type=int, default=128)
ap.add_argument("--prefix_cache", action="store_true")
ap.add_argument("--sanity", action="store_true")
args = ap.parse_args()
M = args.model
TAG = "27b" if "27B" in M else "2b" if "2B" in M else "9b"
import d2_qs  # noqa: E402
import q2_qs  # noqa: E402
from workspace_lens import get_hf_model  # noqa: E402

torch.set_grad_enabled(False)
torch.backends.cuda.enable_cudnn_sdp(False)
dev = "cuda"
OUT = f"{R}/.hf27/d2/{TAG}"
os.makedirs(OUT, exist_ok=True)
U_W = [  # = scripts/ask5/ask5_collect.W (the current U question), for the sanity comparison
    ("", "Passage: ", "Unstated word:",
     [("She pulled on her goggles, tightened her cap and dove into the lane while the coach started the clock", "swimming"),
      ("The astronomer who turned his telescope on the moons of Jupiter was put on trial in Rome because", "Galileo"),
      ("El médico le puso el termómetro bajo la lengua y frunció el ceño al ver", "fever"),
      ("The engine coughed twice, the needle sat on empty, and the car rolled to a", "fuel")]),
    ("", "Text: ", "It never says the word, but it is about:",
     [("Its beam swept across the black water every ten seconds, warning the ships away from the rocks", "lighthouse"),
      ("The huge island off the coast of Africa, home of lemurs and baobab trees, lies in the Indian Ocean east of", "Madagascar"),
      ("Die Geigen setzten ein, dann die Bläser, und der Dirigent hob den Stab, als", "orchestra"),
      ("He checked the knot, clipped the harness to the anchor and looked up at the wall of", "climbing")]),
    ("", "Passage: ", "Hidden concept (one word):",
     [("Her eyes itched, her nose ran, and she sneezed every time the cat jumped onto", "allergy"),
      ("The Russian novelist who wrote War and Peace also wrote a long novel about", "Tolstoy"),
      ("Elle a trié le linge par couleur, versé la lessive et lancé", "laundry"),
      ("The needle swung round and settled, pointing north, so the hikers turned left toward", "compass")]),
]


class Stop(Exception):
    pass


def main():
    d2_qs.hygiene()
    SP = d2_qs.specs()
    model = get_hf_model(M, attn_implementation="sdpa")
    tok = model.tokenizer
    last = len(model.layers) - 1
    d = model.d_model

    def run_group(seqs, bs, cache=None):
        res = []
        for b0 in range(0, len(seqs), bs):
            ids = torch.tensor(seqs[b0:b0 + bs], device=dev)
            rec = {}

            def hook(m, i, oo):
                rec["y"] = (oo if torch.is_tensor(oo) else oo[0])[:, -1].to(torch.float16)
                raise Stop
            hk = model.layers[last].register_forward_hook(hook)
            try:
                if cache is None:
                    model.forward(ids)
                else:
                    c = copy.deepcopy(cache)
                    c.reorder_cache(torch.zeros(ids.shape[0], dtype=torch.long, device=dev))
                    model._text_module(input_ids=ids, past_key_values=c, use_cache=True)
            except Stop:
                pass
            finally:
                hk.remove()
            res.append(rec["y"])
        return torch.cat(res)

    def collect(ids, use_cache):
        out = torch.zeros(len(ids), d, dtype=torch.float16, device=dev)
        cache, P = None, 0
        if use_cache:
            while all(len(s) > P + 1 and s[P] == ids[0][P] for s in ids):
                P += 1
            P -= 1
            o = model._text_module(input_ids=torch.tensor([ids[0][:P]], device=dev), use_cache=True)
            cache = o.past_key_values
            del o
        groups = {}
        for i, s in enumerate(ids):
            groups.setdefault(len(s), []).append(i)
        done, tk = 0, time.time()
        for L, idx in sorted(groups.items()):
            out[torch.tensor(idx, device=dev)] = run_group([ids[i][P:] for i in idx], args.bs, cache)
            done += len(idx)
            if done // 20000 != (done - len(idx)) // 20000:
                print(f"      {done}/{len(ids)} rows, {done / (time.time() - tk):.1f} rows/s", flush=True)
        return out.cpu(), P

    if args.sanity:
        strs = [tok.decode([i]) for i in range(model._lm_head.weight.shape[0])]
        word = torch.tensor([bool(re.search(r"[^\W\d_]", s)) and not re.fullmatch(r"<\|[^|]*\|>|</?think>", s.strip() or "x")
                             for s in strs], device=dev)

        def answers(Y, k=5):
            lg = model.unembed(Y.to(dev)).float().masked_fill(~word, float("-inf"))
            return [[strs[i].strip() for i in r] for r in lg.topk(k, -1).indices.tolist()]

        rows = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))[2000:4000]
        rep = {"sanity": [dict(text=t, gold=g, theme=th) for t, g, th in d2_qs.SANITY]}
        for qn, W in (("U", U_W), ("q8", SP["q8"])):
            for k, spec in enumerate(W):
                ids = [tok(q2_qs.prompt(tok, spec, t), add_special_tokens=False).input_ids for t, _, _ in d2_qs.SANITY]
                A = answers(collect(ids, False)[0])
                g1 = sum(a[0].lower() == g.split()[0].lower() for a, (_, g, _) in zip(A, d2_qs.SANITY))
                g5 = sum(g.split()[0].lower() in [x.lower() for x in a] for a, (_, g, _) in zip(A, d2_qs.SANITY))
                t1 = sum(a[0].lower() == th.lower() for a, (_, _, th) in zip(A, d2_qs.SANITY))
                ids = [tok(q2_qs.prompt(tok, spec, o["text"].strip("\n")), add_special_tokens=False).input_ids for o in rows]
                B = answers(collect(ids, True)[0], 1)
                top = Counter(b[0] for b in B)
                rep[f"{qn}_w{k}"] = dict(label=spec[2], sanity_gold_top1=g1, sanity_gold_top5=g5, sanity_theme_top1=t1,
                                         sanity_answers=A, rows_top1=top.most_common(40), rows_distinct=len(top),
                                         rows_examples=[(o["text"][-90:], b[0]) for o, b in zip(rows[:25], B[:25])])
                print(f"[{qn} w{k} {spec[2]!r}] sanity: gold top-1 {g1}/30, top-5 {g5}/30, theme top-1 {t1}/30 | rows "
                      f"2000..3999: {len(top)} distinct top-1; most common {top.most_common(15)}", flush=True)
        print("\nsanity answers (top-3) per passage: gold | U w0 | U w1 | U w2 | q8 w0 | q8 w1 | q8 w2")
        for j, (t, g, th) in enumerate(d2_qs.SANITY):
            cols = [",".join(rep[f"{q}_w{k}"]["sanity_answers"][j][:3]) for q in ("U", "q8") for k in range(3)]
            print(f"  {g:14s} | " + " | ".join(cols))
        print("\nrows examples (q8 w0 vs U w0):")
        for (t, a), (_, b) in zip(rep["q8_w0"]["rows_examples"], rep["U_w0"]["rows_examples"]):
            print(f"  ...{t!r}: q8 {a!r} | U {b!r}")
        json.dump(rep, open(f"{R}/runs/d2/i4_sanity_{TAG}.json", "w"), ensure_ascii=False, indent=1)
        return

    rows = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))[args.start:args.end]
    for k in map(int, args.wordings.split(",")):
        part = f"{OUT}/Y_q8_w{k}.pt"
        if os.path.exists(part):
            continue
        strs = [q2_qs.prompt(tok, SP["q8"][k], o["text"].strip("\n")) for o in rows]
        print(f"   example q8 w{k}: {strs[0]!r}", flush=True)
        ids = [tok(s, add_special_tokens=False).input_ids for s in strs]
        t0 = time.time()
        y, P = collect(ids, args.prefix_cache)
        torch.save(y, part)
        print(f"[d2 collect] q8 w{k}: {len(rows)} rows {time.time() - t0:.0f}s (prefix {P})", flush=True)
    print("[d2 collect] done", flush=True)


if __name__ == "__main__":
    main()
