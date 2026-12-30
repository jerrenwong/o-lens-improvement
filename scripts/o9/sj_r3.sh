# copy the ten bullets-lens judges' reports into their own folder, collect their answers, print how many batches are in
T=/tmp/claude-0/-workspace-o-lens-improvement/71f4759e-8c0a-408d-be7e-d6e532fb74e5/tasks; O=$CLAUDE_JOB_DIR/tmp/t3; mkdir -p $O
for a in a4d4d8d17253cd72b a41c0abbf200bc55a abbcd067c4cd2a8d8 aaa62df28c34f0423 a89eb3f45ab63671b a3762a4f0dcc1303c a1a9ec5acb2cf550a a88c25f147a405e2f a66409bd5e1b83f35 a03615401e332c366; do cp $T/$a.output $O/; done
python3 scripts/o9/sj_collect.py r3p3 $O
