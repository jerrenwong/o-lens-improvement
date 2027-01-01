"""Shared data access for o10: load(split, arm) -> text, layer, vec (one entry per cut x layer)."""
import glob, torch
S = "/dev/shm/o12"
def load(split, arm, nlay=4, vec=True, limit=None):
    arm = arm.split("_")[0]   # SHOTS_SCR / NEXT_SCR use the same text as SHOTS / NEXT
    rows = torch.load(f"{S}/rows.pt"); T, L, V, C = [], [], [], []
    for p in sorted(glob.glob(f"{S}/vec_*.pt")):
        d = torch.load(p, mmap=True); k = [j for j, i in enumerate(d["rows"]) if rows[i]["split"] == split]
        if limit: k = k[:limit]
        for j in k:
            r = rows[d["rows"][j]]; T += [r[arm]] * nlay; L += r["layers"][:nlay]; C += [d["rows"][j]] * nlay
        if vec: V.append(d["vec"][k][:, :nlay].reshape(-1, 5120).clone())
    return dict(text=T, layer=torch.tensor(L), vec=torch.cat(V) if vec else None, cut=C)
