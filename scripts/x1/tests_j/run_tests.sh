#!/bin/bash
# CPU tests of the x1 Jacobian fitter (hub). Tiny model copied to /dev/shm/x1j/tiny (cp -r .hf27/ph1/tiny_qwen35);
# pandas for jpp_cli in .hf27/x1/jtest/pydeps (pip install --target). /dev/shm is noexec, so native libs stay on /workspace. Result: runs/x1/j/cpu_tests.json
set -euo pipefail
R=/workspace/o-lens-improvement; S=${X1J_SHM:-/dev/shm/x1j}
export PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src:$R/.hf27/x1/jtest/pydeps PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1 OMP_NUM_THREADS=4
export X1J_WORK=$S/work X1J_TINY=$S/tiny
cd $S && /usr/bin/python3.12 -s $R/scripts/x1/tests_j/test_x1j.py "$@"
