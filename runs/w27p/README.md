# w27p: position-specific A-lens (ph1) on Qwen3.6-27B, WSB readouts (2026-12-05)

- Pod wong-olens7 (1 GPU). Scripts: scripts/w27p/{setup,fit,gate,ro,ro_arms,report,launch_hub}.sh/.py
- 27B weights: no download; /root/hf27 symlinks into the blobs on /workspace (scripts/fix_hf27_links.py) + tokenizer at the wsbench revision.
- Gate (association_hard, regenerated vs stored): jpp 10448/10450 cells token-identical, jpp_A4 4748/4750; the 4 others are adjacent near-tie swaps (same token set). Not byte-identical.
- Maps: .hf27/w27p/maps/27b_ph1c.pt (ph1c27), 27b_ph1u.pt (ph1u27). Fits: runs/w27p/fits/. Position stats: runs/w27p/pos_stats_27b.json.
- Readouts: .hf27/wsb/readouts/jpp_P1, jpp_P1u, jpp_P1c (+ byte copies jpp_P1r2, jpp_P1r3). Statistics: runs/w27p/report.md.
- DRY (hub env): runs/wsb/dry/hub_jpp_P1*_L5. Judge: scripts/w27p/launch_hub.sh <arm>.
