"""o9: one row per pool passage: activation at the cut (last prefix token) + the text of every arm. ids < 2000 -> val."""
import glob, json, re
import numpy as np
import torch
from transformers import AutoTokenizer
from common import *  # noqa
tok = AutoTokenizer.from_pretrained(olens.MODEL, revision=olens.REVISION)
here, cont = {}, {}
BAD = re.compile(r"\b(I am|I'm) an AI\b|\bincomplete\b|cuts? off|^Nothing\b|not thinking|no thoughts", re.I)  # refusals and remarks about the cut
for f in glob.glob(f"{D}/here_*.jsonl"):
    for l in open(f):
        r = json.loads(l); here[r["id"]] = r["answer"]
for f in glob.glob(f"{R}/.hf27/o8c/coll/cont_*.jsonl"):
    for l in open(f):
        r = json.loads(l); cont[r["id"]] = r["cont"]
for s in ("train", "val"):
    A = torch.load(f"{R}/.hf27/o8c/arms/arm_ASKED_{s}.pt")
    rows = []; bad = 0
    for j, i in enumerate(A["id"]):
        n = int(np.random.default_rng(10**6 + i).integers(1, 33))
        nx = tok.decode(tok.encode(cont.get(i, ""), add_special_tokens=False)[:n])
        if BAD.search(here.get(i, "")):
            bad += 1; continue
        if nx.strip() and here.get(i, "").strip():
            rows.append((j, i, nx, here[i], A["text"][j]))
    J = [r[0] for r in rows]; H = [r[3] for r in rows]; p = np.random.default_rng(0).permutation(len(H))
    o = dict(id=[r[1] for r in rows], layer=A["layer"][J], vec=A["vec"][J], NEXT=[r[2] for r in rows], ASKED=H,
             QUOTED=[r[4] for r in rows], SHUFFLED=[H[k] for k in p])
    torch.save(o, f"{D}/data_{s}.pt"); print(s, "refusals dropped", bad, len(rows), "of", len(A["id"]), [(o["NEXT"][k], H[k], o["QUOTED"][k], o["SHUFFLED"][k]) for k in range(5)], flush=True)
print("BUILD DONE")
