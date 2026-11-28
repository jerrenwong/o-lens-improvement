"""recurring top tokens of an A-lens map (w9 format) on val passages 0..999 (plain last token) and on the val chat
template-end slot (tail8 of .hf27/w27/chat, rows 0..999): count of passages whose masked top-10 holds the token.
python w27_recur.py map.pt [name]  -> prints per layer the 15 most recurring tokens"""
import sys
from collections import Counter
import torch
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/st1"); sys.path.insert(0, f"{R}/scripts/perf1")
from lite_model import get_lite_model  # noqa
import st1_common as C  # noqa
torch.set_grad_enabled(False)
C.setup(get_lite_model("Qwen/Qwen3.6-27B"))
for path in sys.argv[1:]:
    m = torch.load(path, map_location="cpu")
    for l in (24, 40, 56):
        v = m[l]; mx, W, my = v["mx"].cuda().float(), v["W"].cuda().float() * v["scale"], v["my"].cuda().float()
        for site in ("plain", "chat-end"):
            X = torch.load(f"{R}/.hf27/w27/x/X_L{l}.pt")[:1000] if site == "plain" else torch.load(f"{R}/.hf27/w27/chat/XC_L{l}.pt")[:1000, 9]
            top = C.topk((X.cuda().float() - mx) @ W + my, 10)
            c = Counter(C.strs[i].strip() for i in top.flatten().tolist())
            print(f"{path.split('/')[-1]} L{l} {site}: " + ", ".join(f"{t} {n}" for t, n in c.most_common(12)), flush=True)
