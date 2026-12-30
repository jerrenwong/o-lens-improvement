"""NEXTLEN texts: the continuation cut to the token length of the same passage's ASKED answer. Written beside the data files."""
import glob, json
import torch
from transformers import AutoTokenizer
from common import *  # noqa
tok = AutoTokenizer.from_pretrained(olens.MODEL, revision=olens.REVISION); cont = {}
for f in glob.glob(f"{R}/.hf27/o8c/coll/cont_*.jsonl"):
    for l in open(f):
        r = json.loads(l); cont[r["id"]] = r["cont"]
for s in ("train", "val"):
    d = torch.load(f"{D}/data_{s}.pt"); o = []; n = 0
    for i, a in zip(d["id"], d["ASKED"]):
        L = len(tok.encode(a, add_special_tokens=False)); n += L
        o.append(tok.decode(tok.encode(cont[i], add_special_tokens=False)[:L]))
    json.dump(o, open(f"{D}/nextlen_{s}.json", "w"), ensure_ascii=False); print(s, len(o), "mean tokens", n / len(o), list(zip(d["ASKED"], o))[:8], flush=True)
