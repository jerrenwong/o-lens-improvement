# stop workers 4, 6, 7 between runs (their last log line is a result, not a "tier" start line)
left="4 6 7"
while [ -n "$left" ]; do
  nl=""
  for w in $left; do
    last=$(tail -n 1 /workspace/.fleet/jobs/wong-olens8/x1score$w.log)
    if echo "$last" | grep -q "tier"; then nl="$nl $w"; else tmux kill-session -t x1score$w && echo "stopped w$w after: $last"; fi
  done
  left=$(echo $nl); sleep 5
done
