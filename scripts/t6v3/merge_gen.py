import json, sys
P = "/workspace/o-lens-improvement/.hf27/t6v3/verify_gen_v1"
D = [json.load(open(f"{P}_{i}.json")) for i in range(int(sys.argv[1]))]
G = {k: v for d in D for k, v in d["gen"].items()}
json.dump(dict(D[0], gen=G), open(P + ".json", "w"), ensure_ascii=False, indent=0); print(len(G))
