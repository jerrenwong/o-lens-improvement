"""x1: the one shared read-out wrapper for every x1 lens (scripts/x1/INTERFACE.md, "Lens file").

env X1_LENS = path of a lens file {"model", "layers", "W": {layer: [d, d]}, "b": {layer: [d]} | None, "meta"}
             or the word "identity" (logit lens: out = h, no file).
env X1_CONST = 1 | 0: add b[layer] (default 1 when the file has b, else 0; X1_CONST=1 without b is an error).
transport: out = h @ W[layer].T (+ b[layer]). No unit-normalisation, no mixing, nothing fitted, ctx.fit unused."""
import os

import torch


class Lens:
    def __init__(self, W, b):
        self.W, self.b = W, b

    def transport(self, h, layer, resid_all=None):
        if self.W is None:
            return h.clone()
        out = h @ self.W[layer].T
        if self.b is not None:
            out = out + self.b[layer]
        return out


def build(ctx):
    path = os.environ["X1_LENS"]
    const = os.environ.get("X1_CONST", "")
    if path == "identity":
        assert const in ("", "0"), "identity lens has no constants"
        print("[x1_lens] identity (logit lens)", flush=True)
        return Lens(None, None)
    d = torch.load(path, map_location="cpu", weights_only=False)
    W = {int(l): v.to(ctx.device).float() for l, v in d["W"].items()}
    missing = [l for l in ctx.readout_layers if l not in W]
    assert not missing, f"{path}: no W for layers {missing}"
    dm = ctx.model.d_model
    for l in ctx.readout_layers:
        assert tuple(W[l].shape) == (dm, dm), f"W[{l}] has shape {tuple(W[l].shape)}, model d = {dm}"
    has_b = d.get("b") is not None
    use_b = has_b if const == "" else const == "1"
    if use_b and not has_b:
        raise ValueError(f"X1_CONST=1 but {path} has no b")
    b = {int(l): v.to(ctx.device).float() for l, v in d["b"].items()} if use_b else None
    m = d.get("meta", {})
    print(f"[x1_lens] {path} model={d.get('model')} estimator={m.get('estimator')} target={m.get('target')} "
          f"n={m.get('n')} draw={m.get('draw')} constants={'on' if use_b else 'off'}", flush=True)
    return Lens(W, b)
