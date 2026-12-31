J=/workspace/.fleet/jobs/wong-olens10; P=/root/o9venv/bin/python
until grep -q "CAP DONE" $J/chain1.log && [ $(grep -c "CAP DONE" $J/chain1.log) = 4 ]; do sleep 5; done; sleep 8
i=1; for a in NEXT ASKL ASKS; do CUDA_VISIBLE_DEVICES=$i $P ar.py $a > $J/ar_$a.log 2>&1 & i=$((i+1)); done
until grep -q "CHAIN1 DONE" $J/chain1.log; do sleep 5; done
CUDA_VISIBLE_DEVICES=0 $P fla_check.py /dev/shm/fla2.pt
$P -c "
import torch
a, b = torch.load('/dev/shm/fla0.pt').float(), torch.load('/dev/shm/fla2.pt').float()
print('KERNEL cos min', torch.nn.functional.cosine_similarity(a, b, dim=-1).min().item())
from data import load, S
d = load('inv', 'NEXT', limit=1200); torch.save(dict(text=d['text'], layer=d['layer'], vec=d['vec']), S + '/inv_SMOKE.pt')"
CUDA_VISIBLE_DEVICES=0 $P reader.py SMOKE --steps 10
wait; echo CHAIN2 DONE
