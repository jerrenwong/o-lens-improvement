# x1 trained maps (tuned lens, A-lens): collection, fits, off-benchmark check

Files: `x1_collect.py` (GPU), `x1_fit_maps.py` (GPU), `x1_offbench.py`, `x1_maps_launch.sh` (pod commands in order).
Formats and names: `INTERFACE.md`. Recipe and variants: docstring of `x1_fit_maps.py`.

## One recipe, four targets

| target | ridge target state | CE target distribution |
|---|---|---|
| next_end | final-block state, last prefix token | top-10 word tokens of its unembedding |
| next_same | final-block state, same token | same rule |
| next_33 | mean final-block state, token .. token+32 | mean of the 33 next-token distributions (word tokens, renormalised), top 10 |
| asked | final-block state, last token of the "Unstated word:" prompt | top-10 word tokens |

- Ridge (c from 8-point grid, chosen by validation KL) -> CE (Adam, batch 256 or full batch, eval/50, patience 6, max 3000).
- Validation = min(20% of the n examples, 2,000 examples), by example. Penalty or temperature on a grid edge: grid extended two steps (logged in grid_edges). Early stopping uses at most 8,192 validation rows.
- Both stages saved: `map__<target>__n<N>[_d<k>]__ridge.pt`, `...__ce.pt` (+ `_last`, `_inprompt`, `_shuf`; `__ident`, `__const`).

## Storage estimate (9B, d = 4096, 7 layers, fp16)

Assumes a mean prefix of ~26 tokens -> ~23 stored tokens per example (`all`), 5 (`last4`).
Per stored token: 7 inputs + T_same + T33 = 9 x 8 KB = 72 KB; per example + T_end + T_asked = 16 KB.

| collection | examples | size |
|---|---|---|
| all + in-prompt (first ~1,100) | ~1,100 | ~1.7 MB + 1.3 MB in-prompt each -> ~3.3 GB |
| all (rest, to 4,096 valid) | ~3,100 | ~1.7 MB each -> ~5.3 GB |
| last4, whole pool | 100,000 | ~0.38 MB each -> ~38 GB |
| total | | ~47 GB on /workspace |

Lens files: fp16 W and b on disk (INTERFACE, 10 Dec) = 7 x 32 MB = 235 MB per file; ~170 files -> ~40 GB.

## Time estimate (H100, rough; replaced by runs/x1/collect_timing_9b_*.json)

- Raw pass: ~80 tokens/example, plus 33-window softmax over the vocabulary per position: ~20-40 examples/s/… ~1-1.5 h for 100k.
- Question pass (~250 tokens): ~10-20 min for 100k.
- Fits: small sizes seconds-minutes per layer; `all` with last4 (~500k rows) up to ~5 min per layer per stage.
  Whole fit stage ~6-10 GPU-hours worst case (most fits stop early).

## Tests on the hub CPU

See the agent report (synthetic planted map at n = 64 and 2,000; tiny Qwen3.5 collector check).
