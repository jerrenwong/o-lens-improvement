# o11: an elicitation that gives per-token thoughts (before any more training)
Goal: a question whose answer, asked at token t, says what the model holds at t: content (not the task), and different from the answer a few tokens away when the thought differs.
Problem: an appended question can re-read the whole text, so its answer need not be about token t.
Stage 1 (pilot, held-out WildChat, no benchmark items): 48 passages x 10 consecutive tokens, half cut in the user's prompt, half in the reply; six wordings (scripts/o11/pilot.py). Read them, count task words and change between neighbouring tokens. Change alone is not good: it can be noise.
Stage 2 (best wordings): do answers fit their own token better than others of the same passage? Blind matching, plus an activation check. Include an arm that sees ONLY the activation (injected into an empty prompt), which cannot re-read.
Stage 3: score the answers themselves, no training, on benchmark items against next words. Benchmark items are never used to choose the wording.
Gate for training: beats the current wording (l3) at stage 2 and is not below next words at stage 3.

## Stage 2 result: own-token test (scripts/o11/which.py, .hf27/o11/which.json; 48 passages x 10 tokens; chance .50; released AR, layer 40)
Share of comparisons in which an answer fits its own token's activation better than another token's of the same passage:
l3 .513 [.478, .548] | both .562 | prefill .587 | token .668 | new .690 [.656, .722] | shots .677 [.639, .715] | activation only (layer 40 -> 12, raw) .644 [.614, .674] | next 16 tokens .800 (this AR was trained on next words) | last 10 words of the text .570.
Caveat: `token`, `new` and `shots` quote the last words, so part of the gain may be echoing the word; the test cannot separate that from a thought.
Stage 3 arms, fixed before scoring: l3, token, new, shots, activation only, next words; same sample budget as the lenses.

## Stage 3 result (no training; stage3.json, sonnet_judge.json; 16 blind Sonnet judges, one per file, access checked)
| text | own token | 327: first 10 words | 99 hard | WSB association_hard |
|---|---|---|---|---|
| l3 (o10's) | 51 | 45.9 | 26.5 | 84 |
| token | 67 | 50.6 | 15.2 | 96 |
| new | 69 | 43.5 | 13.4 | 88 |
| shots | 68 | 38.4 | 21.9 | 92 |
| activation only | 64 | 20.7 | 3.8 | 4 |
| next words | 80 (test favours it) | 21.9 | 4.4 | 64 |
| trained lens NEXT RL150 (anchor) | | 35.2 | 11.1 | 78 |
- token, new and shots pass the gate; activation only fails (below l3, and 4 on WSB).
- Text arms can re-read the passage, so stage 3 is what the training text contains, not what one activation contains.
- o10's l3 text scores 84 on WSB but the reader trained on it scored 48 (next words: 64 text, 64 reader). So the loss came between text and lens, consistent with l3 answers not being tied to the token. Not proven.
- All 19 WSB association positions follow the passage (instruction and chat template tokens). This corrects results.md of o10: naming the task there partly describes the token read.
- Choice for a reader test: shots (post hoc judgement: only one that is both token-specific and keeps most of the hard items).

## Echo check (scripts/o11/echo.py)
Own-token test after deleting from each answer every word already in the text read so far: l3 .542 [.513, .574], token .642, new .665, shots .649 [.609, .686], activation only .645. The gain is not echoing.
