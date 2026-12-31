# end each arm job once its RL readouts are done (the pre-RL readouts already exist)
J=/workspace/.fleet/jobs/wong-olens10
for a in ASKS ASKL NEXT; do ( until grep -q "WSB DONE o10_RL150_$a" $J/arm_$a.log || [ -f $J/arm_$a.exit ]; do sleep 5; done; tmux kill-session -t arm_$a; echo ENDED $a ) & done; wait
