"""t5 set C (runs/t5/SPEC.md, probes/t5_setC_v1.json frozen): every token from index 3 on, arms 1-4 raw (alpha 0) and
centred EARLIER (alpha 0.5, 1; no control). Per position and layer: top-10 f4 groups (group-best token id).
Out runs/t5/setC_top10.json: per item tokens, T/E positions, X/background group ids, top10[config][pos][layer] = [[gid, str]...]."""
import importlib.util
import json
import os
import re
import sys

import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from t5_lib import FIRST, LAY, M9, R, Terms, apply_arm, earlier_means, fwd_all  # noqa: E402

sys.path.insert(0, f"{HERE}/../ph1")
from ph1_common import DEV, load_model, log  # noqa: E402

torch.set_grad_enabled(False)
S = json.load(open(f"{R}/probes/t5_setC_v1.json"))
assert S["status"].startswith("FROZEN")
model = load_model(M9)
tok = model.tokenizer
fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py")
fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
from olens.readout import Bench  # noqa: E402
FLT = fm.Filters(tok, model._lm_head.weight.shape[0], [Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")]).apply("f4")
gid = FLT.group_ids.to(DEV); G = int(gid.max()) + 1
excl = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=DEV); excl[FLT.excluded_ids.to(DEV)] = True
T = Terms()
CONF = {"a1_raw": (1, 0.0), "a2_raw": (2, 0.0), "a3_raw": (3, 0.0)}
for a in (1, 2, 3, 4):
    for al in (1.0, 0.5):
        CONF[f"a{a}_al{al:g}"] = (a, al)


def groups_of(words):
    g = set()
    for w in words:
        for s in (" " + w, w, " " + w.lower(), " " + w.capitalize()):
            ids = tok(s, add_special_tokens=False).input_ids
            if ids and sum(c.isalpha() or c.isdigit() for c in tok.decode(ids[:1])) >= 2:
                g.add(int(gid[ids[0]]))
    return sorted(g)


def pos_of_word(text, offs, w):
    m = re.search(rf"(?<![A-Za-z]){re.escape(w)}", text)
    assert m, w
    c = m.start()
    for i, (a, b) in enumerate(offs):
        if a <= c < b or (a <= c and i + 1 < len(offs) and offs[i + 1][0] > c):
            return i
    raise ValueError(w)


out = {"layers": LAY, "configs": list(CONF), "items": []}
for it in S["items"]:
    enc = tok(it["text"], add_special_tokens=False, return_offsets_mapping=True)
    ids, offs = enc.input_ids, enc.offset_mapping
    H = fwd_all(model, ids)
    P = list(range(FIRST, len(ids)))
    e = earlier_means(T, H, P)
    ok = (e["n"] >= 2).to(DEV)
    rec = {}
    for name, (a, al) in CONF.items():
        per = []
        for l in LAY:
            hJ, hA = T.J(H[l][P], l), T.A(H[l][P], l)
            V = apply_arm(a, al, "none", hJ, hA, e["mJ"][l], e["mA"][l], ok, layer=l)
            lg = model.unembed(V).float().masked_fill(excl, float("-inf"))
            gm = torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(1, gid.expand_as(lg), lg, "amax", include_self=True)
            tg = gm.topk(10, -1).indices
            best = torch.stack([lg.masked_fill(gid[None] != tg[:, j:j + 1], float("-inf")).argmax(-1) for j in range(10)], 1)
            per.append((tg.cpu().tolist(), best.cpu().tolist()))
        rec[name] = [[[[g, tok.decode([b])] for g, b in zip(per[li][0][pi], per[li][1][pi])] for li in range(len(LAY))]
                     for pi in range(len(P))]
    d = dict(id=it["id"], cls=it["class"], tokens=[tok.decode([i]) for i in ids], first=FIRST,
             T=pos_of_word(it["text"], offs, it["T"]), E=pos_of_word(it["text"], offs, it["E"]) if it.get("E") else None,
             Xg=groups_of(it["X"]), BGg=groups_of(it["background"]), top10=rec)
    out["items"].append(d)
    log(f"{it['id']}: {len(ids)} tokens, T={d['T']} ({d['tokens'][d['T']]!r}) E={d['E']} Xg={len(d['Xg'])}")
with open(f"{R}/runs/t5/setC_top10.json", "w") as f:
    json.dump(out, f)
log("saved runs/t5/setC_top10.json")
