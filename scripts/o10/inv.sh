export CUDA_VISIBLE_DEVICES=0; P=/root/o9venv/bin/python; C=/workspace/o-lens-improvement/.hf27/o10/ckpt; J=/workspace/.fleet/jobs/wong-olens10
for a in ASKS ASKL NEXT; do
  until grep -q "READER DONE" $J/arm_$a.log; do ls $J/arm_$a.exit 2>/dev/null && break; sleep 20; done; sleep 60
  $P wsb_gen.py o10_INV_$a INV_$a 128 0 --fams association_hard,poetry; $P gen.py INV_$a INV_$a; echo INVEVAL DONE $a
done
