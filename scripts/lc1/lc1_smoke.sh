#!/bin/bash
# lc1 CPU smoke test (hub; no GPU): tiny fake passage/answer files + the tiny Qwen3.5 fixture -> lc1_fit.py on CPU
# (sizes 300,500,all of 700 train rows, 2 layers, 150 steps max), then lc1_table.py on the smoke fits (dev / probe
# columns read from the existing 98k reference dumps as stand-ins), then the launch script in dry-run mode.
# Usage: bash scripts/lc1/lc1_smoke.sh
set -euo pipefail
R=/workspace/o-lens-improvement; cd $R
S=$R/.hf27/lc1/smoke; mkdir -p $S
export PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1 OMP_NUM_THREADS=4
PY="/usr/bin/python3.12 -s"
$PY - <<'EOF'
import torch
S = "/workspace/o-lens-improvement/.hf27/lc1/smoke"
g = torch.Generator().manual_seed(0)
d, no, nn, L = 64, 300, 500, [2, 4]
X = {l: torch.randn(no + nn, d, generator=g) for l in L}
A = torch.randn(d, d, generator=g) / d ** 0.5
Y = torch.stack([X[4] @ A + 0.3 * torch.randn(no + nn, d, generator=g) for _ in range(3)])
torch.save({"X": {l: X[l][:no].bfloat16() for l in L}}, f"{S}/xold.pt")
torch.save({"Y_new": Y[:, :no].bfloat16()}, f"{S}/yold.pt")
torch.save({l: X[l][no:].bfloat16() for l in L}, f"{S}/X.pt")
for k in range(3):
    torch.save(Y[k, no:].bfloat16(), f"{S}/Ys_w{k}.pt")
print("fixture written", S)
EOF
rm -rf $S/maps $S/fits
FIT="$PY scripts/lc1/lc1_fit.py $R/.hf27/ph1/tiny_qwen35 --tiny --device cpu --tag 9b --layers 2,4 --sizes 300,500,all
  --xold $S/xold.pt --yold $S/yold.pt --newdir $S --nold 300 --nval 50 --ntest 50 --maxs 150
  --outdir $S/maps --rundir $S/fits"
$FIT
echo "--- rerun (must skip every size)"; $FIT | grep "to fit \[\]"
# all == a fresh 'all'-only fit (subsetting must not touch the all fit)
$PY scripts/lc1/lc1_fit.py $R/.hf27/ph1/tiny_qwen35 --tiny --device cpu --tag 9b --layers 2,4 --sizes all \
  --xold $S/xold.pt --yold $S/yold.pt --newdir $S --nold 300 --nval 50 --ntest 50 --maxs 150 \
  --outdir $S/maps_ref --rundir $S/fits_ref --force > /dev/null
$PY - <<'EOF'
import torch
S = "/workspace/o-lens-improvement/.hf27/lc1/smoke"
a, b = torch.load(f"{S}/maps/E_9b_spec_lin_ce_all.pt"), torch.load(f"{S}/maps_ref/E_9b_spec_lin_ce_all.pt")
for l in a:
    assert torch.equal(a[l]["W"], b[l]["W"]) and torch.equal(a[l]["my"], b[l]["my"]), l
m = torch.load(f"{S}/maps/E_9b_spec_lin_ce_300.pt")
print("all-fit identical with/without subsets: OK; map keys", sorted(m[2].keys()))
EOF
echo "--- table (smoke fits; dev/probe columns = existing 98k reference dumps)"
python3 scripts/lc1/lc1_table.py --labels 300,500,all --fits $S/fits --ref $S/fits_ref/E_9b_spec_lin_ce_all.json \
  --slug '{row}_u_ce_98k' --out $S/run
head -40 $S/run/table.md
python3 -c "import json;d=json.load(open('$S/run/curve.json'));print('curve.json sizes', list(d['sizes']), 'keys', sorted(d['sizes']['all']))"
echo "--- launch script dry run"
LC1_DRY=1 bash scripts/lc1/lc1_launch.sh
echo "SMOKE OK"
