"""o8c (Task 8 step 2) data collection on the pod (runs/o8/SPEC3.md). One process per GPU, a shard of pool ids.

  stage cont : for each passage (runs/x1/pool_100k.json prefix, raw text, no chat template) the 27B model's own continuation,
               64 new tokens, temperature 1, top-p 1, top-k off (on-policy sampled text, as the released AR's data); then one
               plain forward of prefix + continuation with hooks on blocks 40/44/48/56. Passages are batched by exact token
               length, so no padding is ever used (no position / linear-attention padding issues).
               Per passage id, layer L = LAYERS[id % 4]; rng = numpy default_rng(id):
                 CONTROL : t ~ U[P-1, T-2] (P = prefix length, T = P + valid continuation length), n ~ U{1..32};
                           span = tokens t+1 .. t+n (cut at T); activation = residual at token t, layer L.
                 READPOS : t ~ U over {P-1} + {t in [P, T-2]: decoded token t, stripped, ends with . ! ? 。 ！ ？ (optionally
                           followed by closing quotes / brackets) and token t+1 starts with whitespace}; same n draw rule; same span rule.
                 END     : activation at t = P-1 (last token of the passage), layer L  (ASKED and WORDS use this).
  stage ask  : the ASKED answer: chat turn (thinking off) with 4 worked examples, greedy, <= 12 new tokens, cut at the first
               newline; batched by exact prompt length (no padding).
Outputs (RAM disk): <out>/cont_<shard>.jsonl (+ cont_<shard>_<chunk>.pt fp16 [n, 3, 5120] = CONTROL, READPOS, END) and
<out>/ask_<shard>.jsonl. Resumable per chunk.
usage: python o8c_collect.py <stage> <shard> <nshards> <out> [--smoke N] [--bs B]
"""
import json, os, re, sys, time
import numpy as np
import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/o8")
from o8_lib import olens  # noqa: E402

LAYERS = [40, 44, 48, 56]
Q = "In a few words: what is implied here but not stated?"
ASK_EX = [
    ("She pulled on her goggles, tightened her cap and dove into the lane while the coach started the clock", "swimming practice"),
    ("The astronomer who turned his telescope on the moons of Jupiter was put on trial in Rome because", "Galileo"),
    ("El médico le puso el termómetro bajo la lengua y frunció el ceño al ver", "a fever"),
    ("The engine coughed twice, the needle sat on empty, and the car rolled to a", "running out of fuel"),
]
SENT_END = re.compile(r"[.!?。！？][\"'”’)\]]*$")


def ask_prompt(tok, passage):
    user = "".join(f"Passage: {p}\n{Q}\nAnswer: {a}\n\n" for p, a in ASK_EX) + f"Passage: {passage}\n{Q}"
    s = tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False, add_generation_prompt=True,
                                enable_thinking=False)
    if "</think>" not in s.split("<|im_start|>assistant")[-1]:
        s += "<think>\n\n</think>\n\n"
    return s + "Answer:"


def main():
    stage, shard, nsh, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    smoke = int(sys.argv[sys.argv.index("--smoke") + 1]) if "--smoke" in sys.argv else 0
    bs = int(sys.argv[sys.argv.index("--bs") + 1]) if "--bs" in sys.argv else 128
    os.makedirs(out, exist_ok=True)
    pool = json.load(open(f"{R}/runs/x1/pool_100k.json"))
    ids = [i for i in range(len(pool)) if i % nsh == shard]
    if smoke:
        ids = ids[:smoke]
    lm = olens._base("cuda")
    lm.eval()
    tok = __import__("transformers").AutoTokenizer.from_pretrained(olens.MODEL, revision=olens.REVISION)
    eos = {tok.eos_token_id, tok.convert_tokens_to_ids("<|endoftext|>"), tok.convert_tokens_to_ids("<|im_end|>")}
    t0 = time.time()
    if stage == "cont":
        P = {i: tok(pool[i]["prefix"], add_special_tokens=False).input_ids for i in ids}
        groups = {}
        for i in ids:
            groups.setdefault(len(P[i]), []).append(i)
        batches = [g[s:s + bs] for _, g in sorted(groups.items()) for s in range(0, len(g), bs)]
        metaf = f"{out}/cont_{shard}.jsonl"
        done = set()
        if os.path.exists(metaf):
            for line in open(metaf):
                done.add(json.loads(line)["chunk"])
        blocks = olens._blocks(lm)
        cap = {}
        hooks = [blocks[L].register_forward_hook(
            lambda m, i, o, L=L: cap.__setitem__(L, (o[0] if isinstance(o, tuple) else o).detach())) for L in LAYERS]
        hooks_on = [False]
        npairs = 0
        maxc = int(sys.argv[sys.argv.index("--maxchunks") + 1]) if "--maxchunks" in sys.argv else 10**9
        if maxc < 10**9:  # smoke: the largest batches
            batches = sorted(batches, key=len, reverse=True)[:maxc]
        for c, b in enumerate(batches):
            if c in done:
                continue
            tm = [time.time()]
            bp = b + [b[j % len(b)] for j in range(bs - len(b))]  # pad partial batches with copies (fixed batch shape)
            x = torch.tensor([P[i] for i in bp], device="cuda")
            torch.manual_seed(1000003 * shard + c)
            with torch.no_grad():
                g = lm.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=64, do_sample=True,
                                temperature=1.0, top_p=1.0, top_k=0, use_cache=True, pad_token_id=tok.pad_token_id)
                torch.cuda.synchronize(); tm.append(time.time())
                cap.clear()
                lm.model(input_ids=g, use_cache=False)  # decoder only (no logits)
                torch.cuda.synchronize(); tm.append(time.time())
            Pl = x.shape[1]
            vec = torch.zeros(len(b), 3, 5120, dtype=torch.float16)
            recs = []
            for r, i in enumerate(b):
                seq = g[r].tolist()
                gen = seq[Pl:]
                vlen = next((j for j, t in enumerate(gen) if t in eos), len(gen))
                T = Pl + vlen
                L = LAYERS[i % 4]
                rng = np.random.default_rng(i)
                rec = dict(id=i, chunk=c, P=Pl, g=vlen, layer=L, cont=tok.decode(gen[:vlen]))
                if vlen >= 1:
                    tc = int(rng.integers(Pl - 1, T - 1)); nc = int(rng.integers(1, 33))
                    cand = [Pl - 1] + [t for t in range(Pl, T - 1) if SENT_END.search(tok.decode([seq[t]]).strip())
                                        and tok.decode([seq[t + 1]])[:1].isspace()]
                    tr = cand[int(rng.integers(0, len(cand)))]; nr = int(rng.integers(1, 33))
                    rec.update(ctrl_t=tc, ctrl_text=tok.decode(seq[tc + 1:min(tc + 1 + nc, T)]),
                               rp_t=tr, rp_text=tok.decode(seq[tr + 1:min(tr + 1 + nr, T)]), rp_ncand=len(cand))
                    vec[r, 0] = cap[L][r, tc].half().cpu(); vec[r, 1] = cap[L][r, tr].half().cpu()
                vec[r, 2] = cap[L][r, Pl - 1].half().cpu()
                recs.append(rec)
            tm.append(time.time())
            torch.save(vec, f"{out}/cont_{shard}_{c}.pt")
            with open(metaf, "a") as f:
                for rec in recs:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            tm.append(time.time())
            npairs += len(b)
            el = time.time() - t0
            print(f"chunk {c}/{len(batches)} len {Pl} n {len(b)} passages {npairs} {npairs / el:.2f}/s "
                  f"mem {torch.cuda.max_memory_allocated() / 2**30:.1f}G times gen/fwd/pairs/write "
                  + "/".join(f"{tm[j + 1] - tm[j]:.2f}" for j in range(len(tm) - 1)), flush=True)
        for h in hooks:
            h.remove()
    else:
        outf = f"{out}/ask_{shard}.jsonl"
        done = set()
        if os.path.exists(outf):
            for line in open(outf):
                done.add(json.loads(line)["id"])
        S = {i: tok(ask_prompt(tok, pool[i]["prefix"]), add_special_tokens=False).input_ids for i in ids if i not in done}
        groups = {}
        for i in S:
            groups.setdefault(len(S[i]), []).append(i)
        batches = [g[s:s + bs] for _, g in sorted(groups.items()) for s in range(0, len(g), bs)]
        n = 0
        maxc = int(sys.argv[sys.argv.index("--maxchunks") + 1]) if "--maxchunks" in sys.argv else 10**9
        batches = sorted(batches, key=len, reverse=True)[:maxc] if maxc < 10**9 else batches
        for c, b in enumerate(batches):
            ta = time.time()
            bp = b + [b[j % len(b)] for j in range(bs - len(b))]  # pad partial batches with copies (outputs discarded)
            x = torch.tensor([S[i] for i in bp], device="cuda")
            with torch.no_grad():
                g = lm.generate(input_ids=x, attention_mask=torch.ones_like(x), max_new_tokens=12, do_sample=False,
                                use_cache=True, pad_token_id=tok.pad_token_id)
            with open(outf, "a") as f:
                for r, i in enumerate(b):
                    gen = g[r, x.shape[1]:].tolist()
                    gen = gen[:next((j for j, t in enumerate(gen) if t in eos), len(gen))]
                    raw = tok.decode(gen)
                    f.write(json.dumps(dict(id=i, raw=raw, answer=raw.strip().split("\n")[0].strip()), ensure_ascii=False) + "\n")
            n += len(b)
            print(f"ask batch {c}/{len(batches)} len {x.shape[1]} done {n} {n / (time.time() - t0):.2f}/s batch {time.time() - ta:.2f}s", flush=True)
    print("STAGE DONE", stage, time.time() - t0, flush=True)


if __name__ == "__main__":
    main()
