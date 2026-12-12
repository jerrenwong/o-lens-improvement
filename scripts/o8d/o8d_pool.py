"""o8d step 3 PART B sampling (pod; reader on the visible GPU). runs/o8/SPEC4.md.
usage: o8d_pool.py <cond b1|b2|b3> <acts.pt> <keys json list> <out jsonl>
b1 = T 1.3, b2 = T 0.7: 8 reads x 16 samples per generate call (128 rows), partial batches padded with copies.
b3 = T 1.0 repetition-free: 16 rounds; each round one generate call per 128 reads x 1 sample; a per-row logits processor bans,
     while the new span has t < 8 tokens, every token that would make its prefix equal to the first t+1 tokens of an earlier span.
Same injection, template ban, 128 new tokens, top-p 1, top-k off as o8_lib.read_many. Resumable per (key, layer, seed)."""
import json, os, sys, time
import torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append("/workspace/o-lens-improvement/scripts/o8")
from o8_lib import olens, SNAP
from transformers import LogitsProcessor, LogitsProcessorList
torch.set_grad_enabled(False)
cond, acts_p, keys_p, out_p = sys.argv[1:5]
TEMP = {"b1": 1.3, "b2": 0.7, "b3": 1.0}[cond]; CID = {"b1": 1, "b2": 2, "b3": 3}[cond]
LAYERS, SEEDS, N, MAXNEW, PRE = [40, 48, 56], [0, 1], 16, 128, 8
acts = torch.load(acts_p, map_location="cpu"); keys = json.load(open(keys_p))
done = set()
if os.path.exists(out_p):
    for line in open(out_p):
        r = json.loads(line); done.add((r["key"], r["layer"], r["seed"]))
lens = olens.load_lens(f"{SNAP}/lens_rl_step600/model.safetensors", device="cuda")
tok = lens.tok
BAN = [tok.convert_tokens_to_ids(t) for t in olens.BAN_TEMPLATE]


class PrefixBan(LogitsProcessor):
    def __init__(self, earlier):  # earlier[row] = list of token-id lists (first PRE generated tokens of earlier spans)
        self.earlier = earlier; self.start = None

    def __call__(self, input_ids, scores):
        if self.start is None: self.start = input_ids.shape[1]
        t = input_ids.shape[1] - self.start
        if t >= PRE: return scores
        gen = input_ids[:, self.start:].tolist()
        for r, prev in enumerate(self.earlier):
            ban = {e[t] for e in prev if len(e) > t and e[:t] == gen[r]}
            if ban: scores[r, list(ban)] = float("-inf")
        return scores


def generate(H, layer, n, proc=None):
    text = tok.apply_chat_template([{"role": "user", "content": olens.PROMPT.format(layer=layer)}], tokenize=False,
                                   add_generation_prompt=True, enable_thinking=False)
    ids0 = tok(text, return_tensors="pt", add_special_tokens=False).input_ids
    m = H.shape[0]
    ids = ids0.to(lens.lm.device).repeat(m * n, 1)
    emb = lens.lm.get_input_embeddings()(ids)
    V = H.float().to(emb.device)
    inj = (olens.ALPHA * V / V.norm(dim=-1, keepdim=True).clamp_min(1e-9)).to(emb.dtype).repeat_interleave(n, dim=0)
    mask = ids == olens.SLOT_ID
    assert int(mask.sum(1).max()) == 1 and int(mask.sum(1).min()) == 1
    emb = emb.masked_scatter(mask[..., None], inj.contiguous())
    kw = {"logits_processor": LogitsProcessorList([proc])} if proc else {}
    out = lens.lm.generate(inputs_embeds=emb, attention_mask=torch.ones_like(ids), max_new_tokens=MAXNEW, do_sample=True,
                           temperature=TEMP, top_p=1.0, top_k=0, use_cache=True, suppress_tokens=BAN,
                           min_new_tokens=olens.BAN_MIN_NEW, **kw)
    out = out[:, -MAXNEW:] if out.shape[1] > MAXNEW else out
    return out.tolist()


eos = {tok.eos_token_id, tok.pad_token_id, tok.convert_tokens_to_ids("<|im_end|>"), tok.convert_tokens_to_ids("<|endoftext|>")}


def strip_ids(o):
    r = []
    for x in o:
        if x in eos: break
        r.append(x)
    return r


f = open(out_p, "a"); t0 = time.time()
for seed in SEEDS:
    for layer in LAYERS:
        todo = [k for k in keys if (k, layer, seed) not in done]
        if not todo: continue
        B = 8 if cond != "b3" else 128
        for ci, bi in enumerate(range(0, len(todo), B)):
            batch = todo[bi:bi + B]; real = len(batch)
            batch = batch + [batch[-1]] * (B - real)
            torch.manual_seed(1000003 * seed + 1009 * layer + ci + 7919 * CID)
            H = torch.stack([acts[k][layer].float() for k in batch])
            if cond != "b3":
                out = generate(H, layer, N)
                spans = [[tok.decode(strip_ids(o), skip_special_tokens=True) for o in out[j * N:(j + 1) * N]] for j in range(real)]
            else:
                ids_prev = [[] for _ in batch]; spans = [[] for _ in batch]
                for rnd in range(N):
                    out = generate(H, layer, 1, PrefixBan([[e[:PRE] for e in p] for p in ids_prev]))
                    for j, o in enumerate(out):
                        s = strip_ids(o); ids_prev[j].append(s); spans[j].append(tok.decode(s, skip_special_tokens=True))
                spans = spans[:real]
            for k, sp in zip(batch[:real], spans):
                f.write(json.dumps({"key": k, "layer": layer, "seed": seed, "cond": cond, "spans": sp}, ensure_ascii=False) + "\n")
            f.flush()
            print(f"{cond} seed {seed} L{layer} call {ci} ({real}) {time.time() - t0:.0f}s", flush=True)
print("POOL DONE", flush=True)
