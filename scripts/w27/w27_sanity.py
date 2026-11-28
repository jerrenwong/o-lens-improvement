"""w27 sanity: 20 hand-written passages (each with an unstated concept), plain text, last token; top-10 of each A-lens
map at layers 24..56 step 8 (decoded with the model's unembed of unit(map(h)); tokens without a letter/digit and
function words masked, st1_common.mask), plus the plain J++ top-10 for reference. Also the chat-wrapped last
content token / final template token for the same passages (the WSB read sites), to see the position effect.
Usage: python w27_sanity.py name=map_path [name=map_path ...]   -> runs/w27/sanity.txt"""
import sys

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/st1")
from workspace_lens import get_hf_model  # noqa: E402
from workspace_lens.utils import load_lens_file  # noqa: E402

import st1_common as C  # noqa: E402

PASSAGES = [
    "She tied the apron, preheated the oven and cracked three eggs into the bowl before folding in the",
    "The referee blew the whistle, the striker placed the ball on the spot and the goalkeeper bounced on his line",
    "He wrapped the scarf twice around his neck, scraped the ice off the windshield and watched his breath",
    "The court ruled that the company had knowingly hidden the defects, and the jury awarded the families",
    "After the eruption, ash covered the village and the glowing river of molten rock crept toward the",
    "The man who painted the ceiling of the Sistine Chapel also carved the famous statue of",
    "Les enfants ont décoré le sapin, accroché des guirlandes et attendu minuit pour ouvrir les",
    "Her hands shook as she opened the envelope from the university; she read the first line and screamed",
    "The capital of this country is Canberra, and its largest city is",
    "He slid his bishop across the board, threatened her queen and quietly said",
    "The patient was wheeled in, the surgeon scrubbed and the anesthetist adjusted the mask over his",
    "They pitched the tent by the lake, gathered dry wood and roasted marshmallows over the",
    "Share prices collapsed overnight, depositors queued outside the banks and the government promised",
    "With its long trunk and huge flapping ears, the grey animal sprayed water over its back",
    "The lander separated from the orbiter, and the astronauts prepared to step onto the dusty gray surface of the",
    "She dialed the number with trembling fingers, gave the address, and pressed a towel against the wound while",
    "The bride walked down the aisle while the guests stood and the organist played",
    "Der Schiedsrichter zeigte die rote Karte, und das ganze Stadion",
    "He refused to pay the ransom, and the men holding his daughter",
    "The farmer checked the sky, sharpened his scythe and walked out to the golden fields of",
]
LAY = [24, 32, 40, 48, 56]
torch.set_grad_enabled(False)


def unit(x):
    return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)


def main():
    maps = {}
    for a in sys.argv[1:]:
        nm, p = a.split("=")
        m = torch.load(p, map_location="cpu")
        maps[nm] = {int(l): (v["mx"].cuda().float(), v["W" if "W" in v else "D"].cuda().float() * v["scale"],
                             v["my" if "my" in v else "c"].cuda().float()) for l, v in m.items() if l != "_meta"}
    model = get_hf_model("Qwen/Qwen3.6-27B", attn_implementation="sdpa")
    C.setup(model)
    tok = model.tokenizer
    J = load_lens_file(f"{R}/artifacts/baselines/jpp27b_released.pt", hf_model_name="Qwen/Qwen3.6-27B").jacobians_L_dict_FN
    J = {int(l): v.cuda().float() for l, v in J.items() if int(l) in LAY}
    out = []

    def acts(ids, pos):
        rec = {}
        hk = [model.layers[l].register_forward_hook(
            lambda m, i, o, l=l: rec.__setitem__(l, (o if torch.is_tensor(o) else o[0])[0, pos].float())) for l in LAY]
        try:
            model.forward(torch.tensor([ids], device="cuda"))
        finally:
            for h in hk:
                h.remove()
        return rec

    def top(v):
        return [C.strs[i].strip() for i in C.topk(v[None], 10)[0].tolist()]

    for t in PASSAGES:
        ids = tok(t, add_special_tokens=False).input_ids
        s = tok.apply_chat_template([{"role": "user", "content": t}], tokenize=False, add_generation_prompt=True,
                                    enable_thinking=False)
        cids = tok(s, add_special_tokens=False).input_ids
        hp = acts(ids, [len(ids) - 1])
        hc = acts(cids, [len(cids) - 10, len(cids) - 1])
        out.append(f"\n### {t}")
        for l in LAY:
            out.append(f"  L{l} J++            : {', '.join(top(unit(hp[l] @ J[l].T)[0]))}")
            for nm, mp in maps.items():
                mx, W, my = mp[l]
                for site, h in (("plain", hp[l][0]), ("chat-last", hc[l][0]), ("chat-end", hc[l][1])):
                    if site != "plain" and l not in (40,):
                        continue
                    v = (h - mx) @ W + my
                    if nm.startswith("a2"):  # A2 maps are corrections on top of J++: show the full lens
                        v = unit(h @ J[l].T) + v
                    out.append(f"  L{l} {nm:6s} {site:9s}: {', '.join(top(v))}")
    open(f"{R}/runs/w27/sanity.txt", "w").write("\n".join(out) + "\n")
    print("\n".join(out), flush=True)


if __name__ == "__main__":
    main()
