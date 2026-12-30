"""o9 collection with the plain base model.
  collect.py pilot                 60 pool passages x 3 wordings -> pilot.json (read by hand)
  collect.py pool <v> <shard> <n>  greedy answer for every pool passage -> here_<shard>.jsonl
  collect.py extra <v>             bench answers (16 samples, 3 seeds, the full-text ceiling) + the cut-test set (ids < 2000)"""
import json, sys, time
import torch
from common import *  # noqa
from transformers import AutoTokenizer
mode = sys.argv[1]
torch.set_grad_enabled(False)
lm = olens._base("cuda").eval(); tok = AutoTokenizer.from_pretrained(olens.MODEL, revision=olens.REVISION)
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
pool = json.load(open(f"{R}/runs/x1/pool_100k.json")); t0 = time.time()
if mode == "pilot":
    ids = list(range(2000, 100000, 1640))[:60]; res = {i: dict(prefix=pool[i]["prefix"]) for i in ids}
    for v, q in QS.items():
        sfx = enc(ask_suffix(q))
        for i, a in zip(ids, gen_ids(lm, tok, [enc(pool[i]["prefix"]) + sfx for i in ids], 64, 16)):
            res[i][v] = clean(a[0])
    json.dump(res, open(f"{D}/pilot.json", "w"), ensure_ascii=False, indent=1)
elif mode == "pool":
    v, sh, n = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); sfx = enc(ask_suffix(QS[v]))
    ids = [i for i in range(len(pool)) if i % n == sh]
    A = gen_ids(lm, tok, [enc(pool[i]["prefix"]) + sfx for i in ids], 160, 16)
    with open(f"{D}/here_{sh}.jsonl", "w") as f:
        for i, a in zip(ids, A):
            f.write(json.dumps(dict(id=i, raw=a[0], answer=clean(a[0])), ensure_ascii=False) + "\n")
else:
    v = sys.argv[2]; sfx = enc(ask_suffix(QS[v]))
    B = json.load(open(f"{R}/.hf27/o8/base_bench.json"))["items"]; ks = sorted(B)
    S = [tok(B[k]["prompt"], truncation=True, max_length=512).input_ids[:B[k]["readout_pos"] + 1] + sfx for k in ks]
    with open(f"{D}/gen_ASKTEXT.jsonl", "w") as f:
        for seed in (0, 1, 2):
            for k, a in zip(ks, gen_ids(lm, tok, S, 16, 16, sample=True, seed=seed, n=16)):
                f.write(json.dumps(dict(key=k, layer=0, seed=seed, spans=[clean(x) for x in a]), ensure_ascii=False) + "\n")
    # cut test: validation passages (never trained on), cut in the middle and at the end
    P = [(i, enc(pool[i]["prefix"])) for i in range(2000)]; P = [(i, x) for i, x in P if len(x) >= 24][:700]
    cap = {}
    hk = olens._blocks(lm)[48].register_forward_hook(lambda m, i, o: cap.__setitem__("h", (o[0] if isinstance(o, tuple) else o).detach()))
    H = {}
    for i, x in P:
        lm(input_ids=torch.tensor([x], device="cuda"), use_cache=False)
        H[i] = cap["h"][0, [len(x) // 2 - 1, len(x) - 1]].half().cpu()
    hk.remove()
    a1 = gen_ids(lm, tok, [x[:len(x) // 2] + sfx for _, x in P], 128, 16); a2 = gen_ids(lm, tok, [x + sfx for _, x in P], 128, 16)
    torch.save(dict(id=[i for i, _ in P], H=torch.stack([H[i] for i, _ in P]), early=[clean(a[0]) for a in a1], late=[clean(a[0]) for a in a2],
                    t_early=[tok.decode(x[:len(x) // 2]) for _, x in P], t_late=[tok.decode(x) for _, x in P]), f"{D}/cuts.pt")
    C = torch.load(f"{D}/cuts.pt"); json.dump({k: v for k, v in C.items() if k != "H"}, open(f"{D}/cuts.json", "w"), ensure_ascii=False)
print("COLLECT DONE", mode, time.time() - t0, flush=True)
