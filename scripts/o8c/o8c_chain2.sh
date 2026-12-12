#!/bin/bash
# o8c follow-up for one GPU: after o8cchain<seed> exits, train READPOS and WORDS (o8c_train4.py: wraps into a 2nd pass for the
# last ~650 pairs), then the scoring pass again (finished score files are skipped). usage: o8c_chain2.sh <gpu> <seed>
g=$1; s=$2; J=/workspace/.fleet/jobs/wong-olens8; O=/dev/shm/olens/o8c; S=/workspace/o-lens-improvement/scripts/o8c; P=/root/jpp_lens/.venv/bin/python
until [ -f $J/o8cchain$s.exit ]; do sleep 60; done
for a in READPOS WORDS; do bash $S/o8c_guard2.sh $g $P $S/o8c_train4.py $a $s $O/arms $O/ar --micro 32; done
args=""; [ $s = 0 ] && args="released=released"
for a in CONTROL READPOS ASKED WORDS; do args="$args ${a}_s$s=$O/ar/${a}_s$s.safetensors"; done
bash $S/o8c_guard2.sh $g $P $S/o8c_score.py $O/eval $O/arms $args
echo CHAIN2 DONE
