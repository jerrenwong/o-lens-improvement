# mp1 task-free measures, 2b, TEST passages 1000..1999 (n=978)

theme / crowd / spec / ans: ph1_eval definitions (mean over layers). ce: cross-entropy to the plain answer target, tau chosen on val passages per arm and layer; mean over layers. Slots t0..t3 = truncations, full = whole passage.

| arm | theme | crowd | spec | ans | ce t0 | ce t1 | ce t2 | ce t3 | ce full |
|---|---|---|---|---|---|---|---|---|---|
| jpp | 0.089 | 0.369 | 0.079 | 0.111 | 8.680 | 9.162 | 9.255 | 9.435 | 10.107 |
| V0 | 0.391 | 0.504 | 0.134 | 0.486 | 4.164 | 4.503 | 4.656 | 4.870 | 4.659 |
| V2 | 0.418 | 0.517 | 0.136 | 0.530 | 3.654 | 4.175 | 4.375 | 4.610 | 4.558 |
| V4 | 0.144 | 0.396 | 0.235 | 0.206 | 7.454 | 8.078 | 8.315 | 8.660 | 8.134 |
| jpp+V0@1 | 0.265 | 0.427 | 0.140 | 0.339 | 5.460 | 6.019 | 6.170 | 6.465 | 6.233 |
| jpp+V2@1 | 0.286 | 0.439 | 0.144 | 0.369 | 5.088 | 5.756 | 5.945 | 6.271 | 6.102 |
| jpp+V4@1 | 0.160 | 0.400 | 0.200 | 0.223 | 6.978 | 7.609 | 7.793 | 8.107 | 7.949 |
| jpp+V2+V4 | 0.251 | 0.412 | 0.210 | 0.348 | 5.170 | 5.914 | 6.185 | 6.627 | 6.141 |
