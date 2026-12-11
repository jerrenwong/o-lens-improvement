#!/bin/bash
# experiment (i) table + bootstraps (pod or hub with pandas)
cd /workspace/o-lens-improvement
PY=${PY:-/root/jpp_lens/.venv/bin/python}
T="env -u PYTHONPATH $PY scripts/x1/x1_table.py"
A=(
 "A: CE full dist, ridge start, all=t4_9b_t4__asked__nall__ridge__none__T1"
 "A: start = Task 1 ridge, all=x1_9b_map__asked__nall__ridge"
 "A: Task 1 recipe (top-10 CE), all=x1_9b_map__asked__nall__ce"
 "A: CE full dist, ridge start, n1024=t4_9b_t4__asked__n1024__ridge__none__T1"
 "A: start = Task 1 ridge, n1024=x1_9b_map__asked__n1024__ridge"
 "A: Task 1 recipe, n1024=x1_9b_map__asked__n1024__ce"
 "J same: J++ free=t4_9b_t4__next_same__nall__jppfree__none__T1"
 "J same: J++ prox100=t4_9b_t4__next_same__nall__jppprox100__none__T1"
 "J same: ridge start=t4_9b_t4__next_same__nall__ridge__none__T1"
 "J 33 (n16384): J++ free=t4_9b_t4__next_33__n16384__jppfree__none__T1"
 "J 33 (n16384): J++ prox100=t4_9b_t4__next_33__n16384__jppprox100__none__T1"
 "J 33 (n16384): ridge start=t4_9b_t4__next_33__n16384__ridge__none__T1"
 "start: released J++=x1_9b_ref_jpp"
 "start: Task 1 ridge next_same=x1_9b_map__next_same__nall__ridge"
 "Task 1 recipe next_same (tuned lens)=x1_9b_map__next_same__nall__ce"
 "start: Task 1 ridge next_33 n16384=x1_9b_map__next_33__n16384__ridge"
 "Task 1 recipe next_33 n16384=x1_9b_map__next_33__n16384__ce"
 "logit lens=x1_9b_ref_logit")
ok=(); for r in "${A[@]}"; do s=${r#*=}; [ -f auto/runs/${s}_f4_heldout/summary.json ] && ok+=("$r"); done
$T table "${ok[@]}" --out runs/t4/table_i.md > /dev/null
P=(); for x in "A: CE full dist, ridge start, all-A: start = Task 1 ridge, all" "A: CE full dist, ridge start, all-A: Task 1 recipe (top-10 CE), all" \
 "A: CE full dist, ridge start, n1024-A: Task 1 recipe, n1024" "J same: J++ free-start: released J++" "J same: J++ prox100-start: released J++" \
 "J same: ridge start-start: Task 1 ridge next_same" "J same: ridge start-Task 1 recipe next_same (tuned lens)" "J same: J++ prox100-Task 1 recipe next_same (tuned lens)" \
 "J 33 (n16384): J++ free-start: released J++" "J 33 (n16384): J++ prox100-start: released J++" "J 33 (n16384): ridge start-Task 1 recipe next_33 n16384"; do P+=(--pair "$x"); done
ok2=(); for r in "${ok[@]}"; do ok2+=("$r"); done
$T diff "${ok2[@]}" "${P[@]}" --out runs/t4/table_i_diff.md > /dev/null 2>runs/t4/table_i_diff.err || echo "diff failed (see runs/t4/table_i_diff.err)"
cat runs/t4/table_i.md | head -60
