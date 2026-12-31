# after collection: finish relabelling on all 4 GPUs, then prep, capture, throughput test
J=/workspace/.fleet/jobs/wong-olens10; V=/root/vllmenv/bin/python; P=/root/o9venv/bin/python
for g in 0 1 2; do ( until [ -f $J/coll$g.exit ]; do sleep 10; done; sleep 10; CUDA_VISIBLE_DEVICES=$g $V relabel.py follow l3 > /root/o10/follow$g.log 2>&1 ) & done; wait
until [ -f $J/follow3.exit ]; do sleep 5; done; sleep 10
rm -f /dev/shm/o10/*.pt; $P prep.py || exit 1
for g in 0 1 2 3; do CUDA_VISIBLE_DEVICES=$g $P cap.py $g 4 & done; wait
CUDA_VISIBLE_DEVICES=0 $P bench.py; ls -la /dev/shm/o10; echo CHAIN1 DONE
