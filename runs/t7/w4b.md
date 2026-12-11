# T7 W4(b): linear algebra, A-lens (trained, const on) vs released J++ (val ids 0..1999, last prefix token, n=2000)

| layer | eff. rank A | eff. rank J | #SV for 90% A | #SV 90% J | cos(out A, out J) mean | top-10 group overlap | var(A out) in J top-256 span | var(J out) in A top-256 span | |b_A|^2 / mean |out_A|^2 |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 437.4 | 648.4 | 626 | 1003 | 0.407 | 0.129 | 0.494 | 0.424 | 0.479 |
| 20 | 578.7 | 1886.5 | 725 | 2119 | 0.307 | 0.150 | 0.396 | 0.343 | 0.545 |
| 24 | 661.7 | 2052.2 | 833 | 2287 | 0.292 | 0.125 | 0.323 | 0.285 | 0.618 |
| 28 | 677.3 | 2416.3 | 900 | 2577 | 0.437 | 0.192 | 0.350 | 0.305 | 0.617 |
