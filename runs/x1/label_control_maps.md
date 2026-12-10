# Label control for the trained A-lens map: `asked_nextword` (10 Dec)

Target = `asked`, but the question prompt uses label "nextword" (`x1_prompts.build_question(tok, passage, "nextword")`). Same passages, inputs (`.hf27/x1/9b/last4`, reused, not rewritten), top-10 word-token masking, id list, validation split and fit recipe.

## What was run (pod wong-olens8, GPU 2)
- `scripts/x1/x1_nextword_collect.py --label nextword`: pool ids 0..99,999 -> `.hf27/x1/9b/last4_nextword/c*/{T_asked.pt,meta.pt}`, same chunk names. Fitter asserts chunk ids match last4 one to one.
- `scripts/x1/x1_label_check.py`: noise check -> `runs/x1/label_check_nextword.json`
- `scripts/x1/x1_fit_maps_lbl.py --target asked_nextword --n 16384,all --tokens last4` (launcher `x1_label_launch.sh`)
- Lens files: `.hf27/x1/lenses/9b/map__asked_nextword__{n16384,nall}__{ridge,ce}.pt`; logs `runs/x1/maps/`
- Same ids as `asked` (ids_sha1 match: n16384 ffde0ecc, all 6cf5a793; same row counts 80,528 / 477,140).

## Code differences from the originals
- `x1_fit_maps_lbl.py` = `x1_fit_maps.py` + docstring header; `--target` choice `asked_nextword`; in `NewData` a branch loading `T_asked.pt` from `<tokens>_nextword/<chunk>` with an id assertion; `per_example` includes `asked_nextword`. Nothing else. (Its docstring calls the collector `x1_collect_label.py`; the file is `x1_nextword_collect.py`.)
- `x1_nextword_collect.py`: question pass = `x1_collect.question_pass` with the label changed. One difference: exact-length batches (no padding, as in the original) but short batches are filled to 32 rows with copies (discarded). Reason: Triton autotune for every new (batch, length) shape made the original batching ~100 s per chunk here, versus ~7 s.

## Noise check (limit)
| comparison | n | min cos | max abs | top-1 word same | top-10 overlap |
|---|---|---|---|---|---|
| nextword stored vs alone | 8 | 0.9994 | 1.5 | 0.75 | 0.988 |
| unstated stored (`asked`) vs alone | 8 | 0.9995 | 1.0 | 0.875 | 0.975 |
| unstated stored vs recomputed with filled batches | 500 | 0.9973 | 2.25 | 0.964 | 0.982 |
- Pass rule (orchestrator): min cos > 0.995 and top-10 overlap >= 0.8. Passed.
- With the original batching, the recompute of the stored `asked` was bit-exact (max abs 0). So the differences above come from batch shape, i.e. bf16 noise on near-ties.

## Fit statistics (validation KL / agreement@10, per layer)


### n16384 ridge
| layer | asked val KL | asked agree@10 | nextword val KL | nextword agree@10 |
|---|---|---|---|---|
| 4 | 7.550 | 0.134 | 7.518 | 0.131 |
| 8 | 7.297 | 0.193 | 7.432 | 0.144 |
| 12 | 7.341 | 0.184 | 7.418 | 0.146 |
| 16 | 7.362 | 0.176 | 7.418 | 0.146 |
| 20 | 7.063 | 0.236 | 7.255 | 0.173 |
| 24 | 6.874 | 0.263 | 7.198 | 0.188 |
| 28 | 6.857 | 0.275 | 7.080 | 0.214 |


### n16384 ce
| layer | asked val KL | asked agree@10 | nextword val KL | nextword agree@10 |
|---|---|---|---|---|
| 4 | 5.724 | 0.196 | 5.817 | 0.187 |
| 8 | 5.313 | 0.252 | 5.646 | 0.210 |
| 12 | 5.322 | 0.248 | 5.602 | 0.209 |
| 16 | 5.352 | 0.245 | 5.594 | 0.213 |
| 20 | 5.106 | 0.289 | 5.346 | 0.233 |
| 24 | 4.992 | 0.316 | 5.261 | 0.252 |
| 28 | 4.949 | 0.329 | 5.245 | 0.270 |


### nall ridge
| layer | asked val KL | asked agree@10 | nextword val KL | nextword agree@10 |
|---|---|---|---|---|
| 4 | 7.461 | 0.146 | 7.455 | 0.146 |
| 8 | 7.206 | 0.209 | 7.364 | 0.161 |
| 12 | 7.254 | 0.197 | 7.357 | 0.161 |
| 16 | 7.273 | 0.193 | 7.353 | 0.162 |
| 20 | 7.049 | 0.248 | 7.196 | 0.191 |
| 24 | 6.953 | 0.270 | 7.127 | 0.209 |
| 28 | 6.930 | 0.277 | 7.073 | 0.225 |


### nall ce
| layer | asked val KL | asked agree@10 | nextword val KL | nextword agree@10 |
|---|---|---|---|---|
| 4 | 5.329 | 0.251 | 5.497 | 0.219 |
| 8 | 4.903 | 0.316 | 5.286 | 0.248 |
| 12 | 4.929 | 0.309 | 5.280 | 0.249 |
| 16 | 4.945 | 0.308 | 5.267 | 0.250 |
| 20 | 4.669 | 0.355 | 5.056 | 0.275 |
| 24 | 4.598 | 0.370 | 4.961 | 0.292 |
| 28 | 4.578 | 0.375 | 4.862 | 0.314 |

The CE fits get worse with the nextword target at every layer except ridge L4 (all: KL +0.17..0.39, agree@10 -0.03..-0.08). The two targets are different but close in difficulty.

## Does the model answer "Next word:"? (2,000 validation ids, word-token top-1)
- nextword top-1 == real next token (pool cont_ids[0]): 13.7% exact, 15.0% as NORM word groups
- nextword top-1 == unstated top-1: 27.3% exact, 27.6% NORM
- reference: unstated top-1 == real next token: 7.3% NORM
- Unmasked top-1 of the nextword answer is often " **" (smoke ids 1,3,5,6,7). Real next tokens are often punctuation or newlines, which the word mask excludes.
- File: runs/x1/label_agree_nextword.json
