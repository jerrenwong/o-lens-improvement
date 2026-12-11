cd /workspace/o-lens-improvement
J=/workspace/.fleet/jobs/wong-olens8
until [ -f $J/x1static.exit ]; do sleep 10; done; cat $J/x1static.exit
export X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 X1_GPU_ONLY=0 X1_FILTERS=f4 X1_FORCE=1
L=.hf27/x1/lenses/9b
X1_CONST=  bash scripts/x1/x1_score.sh     9b $L/ref__released_jpp.pt x1v_old_jpp
X1_CONST=  bash scripts/x1/x1_score_ram.sh 9b $L/ref__released_jpp.pt x1v_new_jpp
X1_CONST=1 bash scripts/x1/x1_score.sh     9b $L/map__asked__nall__ce.pt x1v_old_mapasked
X1_CONST=1 bash scripts/x1/x1_score_ram.sh 9b $L/map__asked__nall__ce.pt x1v_new_mapasked
echo ramcheck done
