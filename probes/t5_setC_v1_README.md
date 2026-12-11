# t5 set C v1 (Task 5, read-time centring)
12 short transcripts written in advance by the t5 agent, each with a note fixed before any read-out:
- `T` = the word at whose (first) token concept X should first be readable; before T it should not be.
- `X` = target word list; a hit = any token of ' '+word or word (first token, >= 3 letters; at analysis, groups whose top-10 string has < 4 letters/digits and is not the whole word are dropped: fragments such as " IC" of Iceland, " ca" of café, "pe" of peanut, " rel" of relativity) in the top 10 (f4 groups).
- `background` = words present throughout (theme words centring is expected to remove).
Read at every token from index 3 on, arms 1-4 of runs/t5/SPEC.md, raw and centred (EARLIER).

## Frozen 2026-12-10 (orchestrator check)
- `class`: "surprise" (X cannot be known before T: c03 c04 c05 c06 c07 c09 c12; 7 items) or "inferable" (c01 E="pole", c02 E="left", c08 E="locks", c10 E="Ulm", c11 E="Unfortunately" with T="close"; 5 items).
  (The orchestrator's list put c11 in both; its rule 2 makes c11 inferable, so the split is 7 / 5.)
- Position of a word = its first token's index at its first occurrence in the text (T and E).
- Reported per transcript and arm, raw beside centred: first position with X in the top 10 relative to T (and to E for inferable);
  X in the top 10 AT T; surprise: count of positions before T with X in the top 10 (false early hits); inferable: count of
  positions in [E, T) with X in the top 10 (more is better); share of top-10 slots repeated from the previous position;
  share of positions with a background word in the top 10. Class summaries as counts (no intervals).
- Top 10 = f4-masked groups, any of the 7 layers (a position "has X" if X is in the top 10 at any layer); repetition is computed per layer and averaged.
