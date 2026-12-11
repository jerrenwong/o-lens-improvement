# Pod-local drivers used for Task 1 (kept for the record)

These were run on the GPU pod from /root (the orchestrator's launchers), not from the repo:
- `x1_pilot.sh <gpu> <n> <layout...>`: router (if missing) + Jacobian fit to n + lens files (single and 8 experts).
- `x1_cont.sh <gpu> <layout> <n> "<post specs>"`: continue a layout's fit to n (resumes), then write lenses.
  Post spec `128` = lens from snap_n128; `128+128` = snap_n256 minus snap_n128 (a second disjoint draw of 128, named n128_d1);
  `256+256` = snap_n512 minus snap_n256 (named n256_d1). Falls back from the given rows-per-pass to 16 on failure.
- `x1_maps_prio.sh`: trained maps: asked and next_same main fits first, then the full launcher.
Launch pattern: `ssh pod 'tmux new-session -d -s <job> "RPP=32 bash /root/x1_cont.sh <gpu> <layout> 512 \"256+256\" > /workspace/.fleet/jobs/<pod>/<job>.log 2>&1; echo \$? > /workspace/.fleet/jobs/<pod>/<job>.exit"'`,
preferably behind a wait-for-free-GPU-memory guard.
