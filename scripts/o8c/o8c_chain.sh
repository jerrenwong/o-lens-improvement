#!/bin/bash
# o8c post-collection chain for one GPU: usage o8c_chain.sh <gpu> <seed>
#  waits for both collection jobs; seed 0 side builds the arm files (the other side waits for BUILD.ok);
#  trains CONTROL, READPOS, ASKED, WORDS with <seed>; then scores its 4 adapters (seed 0 side also the released AR).
g=$1; s=$2; J=/workspace/.fleet/jobs/wong-olens8; O=/dev/shm/olens/o8c; S=/workspace/o-lens-improvement/scripts/o8c
P=/root/jpp_lens/.venv/bin/python; H=/workspace/o-lens-improvement/.hf27/o8c
until [ -f $J/o8ccoll0.exit ] && [ -f $J/o8cg2.exit ]; do sleep 60; done
echo "collection exits: $(cat $J/o8ccoll0.exit) $(cat $J/o8cg2.exit) $(date -u)"
mkdir -p $O/arms $O/ar $O/eval
if [ $s = 0 ]; then
  $P $S/o8c_build.py $O/coll $O/arms && touch $O/arms/BUILD.ok
  mkdir -p $H/coll $H/arms
  ( rsync -r --inplace --size-only --no-perms --no-owner --no-group --no-times $O/coll/ $H/coll/ ;
    rsync -r --inplace --size-only --no-perms --no-owner --no-group --no-times $O/arms/ $H/arms/ ; echo RSYNC1 $? ) &
else
  until [ -f $O/arms/BUILD.ok ]; do sleep 30; done
fi
for a in CONTROL READPOS ASKED WORDS; do
  bash $S/o8c_guard2.sh $g $P $S/o8c_train3.py $a $s $O/arms $O/ar --micro 32
done
args=""; [ $s = 0 ] && args="released=released"
for a in CONTROL READPOS ASKED WORDS; do args="$args ${a}_s$s=$O/ar/${a}_s$s.safetensors"; done
bash $S/o8c_guard2.sh $g $P $S/o8c_score.py $O/eval $O/arms $args
wait
echo CHAIN DONE
