"""o8b (pod, CPU): full-filter (f4) group rank, under J++, A-lens and J++ + A-lens (lenses exactly as scripts/o8/o8_toklens.py),
of every word form in a given per-item form list.  Group form = normal_form(decoded canonical token) (o8 naming rule);
a form's rank = best rank among f4 groups with that form; forms that are no f4 group get no entry (support 0).
usage: python o8b_formranks.py <acts.pt {key:{L:h}}> <forms.json {key:[forms]}> <out.json> [layers=40,48,56] [jpp path]
Self-check (bench only): for each concept, min rank over its groups' forms == toklens_bench.json rank."""
import importlib.util, json, sys
from pathlib import Path
import torch
R = Path("/workspace/o-lens-improvement")
sys.path.insert(0, str(R / "src")); sys.path.insert(0, str(R / "scripts/perf1")); sys.path.insert(0, str(R / "scripts/o8"))
torch.set_grad_enabled(False); torch.set_num_threads(32)
from o8_name import normal_form
acts_p, forms_p, out_p = sys.argv[1:4]
LAYERS = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else "40,48,56").split(",")]
JP = sys.argv[5] if len(sys.argv) > 5 else "/dev/shm/olens/o8b/jpp27b_released.pt"
MODEL = "Qwen/Qwen3.6-27B"; dev = "cpu"
unit = lambda x: x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)  # noqa: E731
from olens.readout import Bench
from lite_model import get_lite_model
from workspace_lens.utils import load_lens_file
fs = importlib.util.spec_from_file_location("w1_filters", R / "auto/filters.py"); fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm)
bench = Bench.load(R / "artifacts/bench/qwen3.6-27b.pt")
model = get_lite_model(MODEL, device="cpu", dtype=torch.float32)
FL = fm.Filters(model.tokenizer, model._lm_head.weight.shape[0], [bench]); F4 = FL.apply("f4")
V = model._lm_head.weight.shape[0]
G = F4.group_ids.long().cpu(); NG = int(G.max()) + 1
keep = torch.ones(V, dtype=torch.bool); keep[F4.excluded_ids.long().cpu()] = False
texts = FL.texts
gform = [None] * NG
for t in range(V):
    g = int(G[t])
    if keep[t] and gform[g] is None:
        gform[g] = normal_form(texts[t])
form2groups = {}
for g, f in enumerate(gform):
    if f is not None:
        form2groups.setdefault(f, []).append(g)
print("groups", NG, "forms", len(form2groups), flush=True)
JPP = {int(l): v.float() for l, v in load_lens_file(JP, hf_model_name=MODEL).jacobians_L_dict_FN.items() if int(l) in LAYERS}
m = torch.load(R / ".hf27/w27/maps/a1.pt", map_location="cpu")
maps = {int(l): (v["mx"].float(), v["W"].float() * v["scale"], v["my"].float()) for l, v in m.items() if l != "_meta" and int(l) in LAYERS}
A = lambda h, l: unit((h - maps[l][0]) @ maps[l][1] + maps[l][2])  # noqa: E731
lenses = {"jpp": lambda h, l: unit(h @ JPP[l].T), "A": A, "jpp+A": lambda h, l: unit(h @ JPP[l].T) + A(h, l)}
acts = torch.load(acts_p, map_location="cpu"); forms = json.load(open(forms_p))
keys = [k for k in forms if k in acts]
out = {"layers": LAYERS, "ranks": {}}
for l in LAYERS:
    H = torch.stack([acts[k][l].float() for k in keys])
    for name, f in lenses.items():
        lg = model.unembed(f(H, l)).float()
        lg[:, ~keep] = float("-inf")
        for j, k in enumerate(keys):
            gm = torch.full((NG,), float("-inf")).scatter_reduce(0, G, lg[j], "amax")
            order = torch.argsort(gm, descending=True)
            rk = torch.empty(NG, dtype=torch.long); rk[order] = torch.arange(1, NG + 1)
            d = {}
            for fo in forms[k]:
                gs = form2groups.get(fo)
                if gs:
                    d[fo] = int(min(int(rk[g]) for g in gs))
            out["ranks"][f"{name}|{k}|{l}"] = d
        print(name, l, "done", flush=True)
json.dump(out, open(out_p, "w"), ensure_ascii=False)
if "bench" in acts_p:
    tok = json.load(open(R / ".hf27/o8/toklens_bench.json"))
    base = json.load(open(R / ".hf27/o8/base_bench.json"))["groups"]
    ok = bad = 0
    for l in LAYERS:
        H = torch.stack([acts[k][l].float() for k in keys])
        for name, f in lenses.items():
            lg = model.unembed(f(H, l)).float(); lg[:, ~keep] = float("-inf")
            for j, k in enumerate(keys):
                gm = torch.full((NG,), float("-inf")).scatter_reduce(0, G, lg[j], "amax")
                order = torch.argsort(gm, descending=True); rk = torch.empty(NG, dtype=torch.long); rk[order] = torch.arange(1, NG + 1)
                for c, cf in base[k].items():
                    mine = min((int(rk[g]) for fo in cf for g in form2groups.get(fo, [])), default=10 ** 9)
                    ref = tok["ranks"][f"{name}|{k}|{c}|{l}"]
                    ok += mine == ref; bad += mine != ref
                    if mine != ref and bad < 10:
                        print("MISMATCH", name, k, c, l, mine, ref, flush=True)
    print(f"SELFCHECK same {ok} differ {bad}", flush=True)
print("FORMRANKS DONE", flush=True)
