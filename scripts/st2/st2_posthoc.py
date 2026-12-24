"""post hoc: in `last`, letter prompts: does the model still write a quote mark first, and what follows. Plus FLIP recounted with a plain first-character rule in `quote`."""
import json
R = "/workspace/o-lens-improvement"; D = json.load(open(f"{R}/.hf27/st2/test.json")); L = {(m["id"], m["side"]) for m in D["rows"] if m["letter"]}
for l in (20, 28):
    print(f"\n| arm (`last`, L {l}, s 1, letter prompts) | n | quote mark first | then: KEEP / FLIP | no quote mark | then: KEEP / FLIP |\n|" + "---|" * 6)
    for a in ("SWAP", "DECOY", "RANDOM", "WORD", "WORDCAP", "SWAP_A"):
        S = [x for x in D["res"][f"last|{l}|1.0|{a}"] if x["ok"] and (x["id"], x["side"]) in L]; q = [x for x in S if x["text"].strip()[:1] in "'\"“‘"]; o = [x for x in S if x not in q]
        f = lambda z: f"{sum(x['keep'] for x in z) / max(1, len(z)):.3f} / {sum(x['flip'] for x in z) / max(1, len(z)):.3f}"  # noqa: E731
        print(f"| {a} | {len(S)} | {len(q) / len(S):.3f} ({len(q)}) | {f(q)} | {len(o)} | {f(o)} |")
for l in (20, 28):
    for a in ("SWAP", "DECOY", "RANDOM", "WORD"):
        S = [x for x in D["res"][f"quote|{l}|1.0|{a}"] if x["ok"]]; g = lambda x: x["text"][:1] in ((x["tgt"], x["tgt"].lower()) if a == "WORD" else (x["tgt"],)) and not x["text"][1:2].isalnum()  # noqa: E731
        print("recount", l, a, sum(map(g, S)), "stored", sum(x["flip"] for x in S))
