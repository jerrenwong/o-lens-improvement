# ug1 pilot: use gate on J++ (Qwen3.5-9B), 20 S1 half-A items

Source: `runs/ug1/pilot_units.jsonl` (scripts/ug1/ug1_gate.py --pilot). Spec: runs/ug1/SPEC.md.

E = log p(c|clean) - log p(c|clamped), c = model's 8-token greedy continuation (nats, sum over 8 tokens). Cells: median [q1, q3] over items.

## Checks

- hook / zero-direction checks (first item): `{"armA_changed_outside_mask": 0, "armA_hooked_layers": [20, 24, 28], "armA_zero_dir_max_abs_diff": 0.0, "armB_changed_outside_mask": 0, "armB_hooked_layers": [20, 24, 28], "armB_zero_dir_max_abs_diff": 0.0, "layers_below_lowest_site_changed": [], "positions_changed_at_lowest_site": [12], "read_pos": 12}`
- seconds per item (twohop last+desc, ctl_d; 3 layers x 2 arms; all 50 candidates): median 3.8, total 825s; peak GPU memory 19.8 GB
- plain J++ bridge hit@10 at the last token, any of layers 4..28 (SPEC of runs/twohop): 20/20 = 1.000 (runs/twohop/results_9b.md S1: 0.766); any of 20/24/28: 20/20
- the 20 items by prompt frame: {'The author of the novel The': 1, 'The mother of the author of': 1, 'The capital of the country with': 11, 'The capital of the country led': 7}
- arm B clamps every prompt token with the same per-token directions whatever the read position, so E(bridge) in arm B is the same for the last and desc read positions; only the candidate sets differ.
- -FO = first-order prediction of E (FO is the predicted change of log p(c)).

## twohop, last token

| layer | arm | n | E(bridge) | E(5 random cands) | E(5 random dirs) | share E(B) > all 5 cands | share E(B) > all 5 dirs | rank of E(B) among 50 (median) | bridge in top50 | |delta|/|h| bridge | |delta|/|h| cands | Spearman -FO vs E (median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | A | 20 | +0.051 [+0.024, +0.127] | +0.032 [-0.013, +0.079] | +0.004 [-0.049, +0.056] | 0.40 | 0.45 | 11.5 | 13/20 | 0.137 | 0.089 | 0.60 |
| 20 | B | 20 | +0.266 [+0.194, +0.458] | +0.047 [-0.002, +0.099] | +0.011 [-0.040, +0.061] | 0.70 | 0.80 | 2.0 | 13/20 | 0.137 | 0.089 | 0.75 |
| 24 | A | 20 | +0.063 [-0.008, +0.178] | +0.025 [-0.027, +0.061] | +0.001 [-0.039, +0.038] | 0.45 | 0.45 | 11.5 | 20/20 | 0.110 | 0.072 | 0.62 |
| 24 | B | 20 | +0.213 [+0.109, +0.549] | +0.041 [-0.012, +0.082] | +0.008 [-0.018, +0.067] | 0.80 | 0.90 | 3.0 | 20/20 | 0.110 | 0.072 | 0.70 |
| 28 | A | 20 | +0.073 [-0.002, +0.134] | -0.009 [-0.059, +0.061] | +0.016 [-0.035, +0.074] | 0.55 | 0.35 | 9.0 | 20/20 | 0.077 | 0.046 | 0.74 |
| 28 | B | 20 | +0.094 [+0.044, +0.258] | -0.013 [-0.073, +0.067] | +0.012 [-0.031, +0.072] | 0.65 | 0.60 | 8.0 | 20/20 | 0.077 | 0.046 | 0.69 |

## twohop, desc token

| layer | arm | n | E(bridge) | E(5 random cands) | E(5 random dirs) | share E(B) > all 5 cands | share E(B) > all 5 dirs | rank of E(B) among 50 (median) | bridge in top50 | |delta|/|h| bridge | |delta|/|h| cands | Spearman -FO vs E (median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | A | 20 | +0.012 [-0.008, +0.103] | -0.001 [-0.024, +0.039] | +0.001 [-0.014, +0.017] | 0.35 | 0.45 | 16.0 | 14/20 | 0.104 | 0.061 | 0.30 |
| 20 | B | 20 | +0.266 [+0.194, +0.458] | +0.007 [-0.037, +0.082] | +0.011 [-0.040, +0.061] | 0.70 | 0.80 | 2.0 | 14/20 | 0.104 | 0.061 | 0.71 |
| 24 | A | 20 | -0.007 [-0.026, +0.107] | -0.000 [-0.013, +0.031] | +0.001 [-0.024, +0.019] | 0.25 | 0.40 | 22.0 | 17/20 | 0.087 | 0.049 | 0.26 |
| 24 | B | 20 | +0.213 [+0.109, +0.549] | +0.018 [-0.019, +0.072] | +0.008 [-0.018, +0.067] | 0.80 | 0.90 | 2.0 | 17/20 | 0.087 | 0.049 | 0.62 |
| 28 | A | 20 | -0.006 [-0.015, +0.040] | -0.008 [-0.027, +0.013] | +0.001 [-0.018, +0.023] | 0.20 | 0.10 | 25.5 | 20/20 | 0.061 | 0.033 | 0.11 |
| 28 | B | 20 | +0.094 [+0.049, +0.258] | -0.025 [-0.072, +0.061] | +0.012 [-0.031, +0.072] | 0.50 | 0.60 | 6.0 | 20/20 | 0.061 | 0.033 | 0.61 |

## ctl_d, last token

| layer | arm | n | E(bridge) | E(5 random cands) | E(5 random dirs) | share E(B) > all 5 cands | share E(B) > all 5 dirs | rank of E(B) among 50 (median) | bridge in top50 | |delta|/|h| bridge | |delta|/|h| cands | Spearman -FO vs E (median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 | A | 9 | +0.116 [+0.066, +0.229] | +0.054 [+0.008, +0.107] | +0.029 [-0.025, +0.070] | 0.33 | 0.67 | 9 | 9/20 | 0.142 | 0.077 | 0.70 |
| 20 | B | 9 | +0.310 [+0.294, +0.383] | +0.080 [+0.016, +0.261] | +0.019 [-0.040, +0.065] | 0.56 | 1.00 | 3 | 9/20 | 0.142 | 0.077 | 0.79 |
| 24 | A | 17 | +0.158 [+0.084, +0.225] | +0.068 [+0.013, +0.120] | +0.016 [-0.038, +0.067] | 0.53 | 0.71 | 4 | 17/20 | 0.103 | 0.065 | 0.75 |
| 24 | B | 17 | +0.344 [+0.152, +0.476] | +0.097 [+0.043, +0.182] | +0.037 [-0.033, +0.087] | 0.65 | 0.88 | 3 | 17/20 | 0.103 | 0.065 | 0.78 |
| 28 | A | 20 | +0.079 [-0.010, +0.153] | +0.052 [-0.014, +0.099] | +0.012 [-0.040, +0.064] | 0.25 | 0.50 | 13.5 | 20/20 | 0.066 | 0.042 | 0.77 |
| 28 | B | 20 | +0.131 [-0.007, +0.308] | +0.052 [-0.013, +0.105] | +0.011 [-0.036, +0.085] | 0.30 | 0.55 | 10.0 | 20/20 | 0.066 | 0.042 | 0.75 |

(ctl_d rows: only items whose bridge is in the ctl_d top 50 at that layer; n shown.)

## E(bridge) twohop (last) vs ctl_d (last), items with the bridge in both top-50s

| layer | arm | n | E twohop | E ctl_d | twohop > ctl_d |
|---|---|---|---|---|---|
| 20 | A | 8 | +0.096 [-0.001, +0.281] | +0.150 [+0.079, +0.306] | 4/8 |
| 20 | B | 8 | +0.231 [+0.125, +0.528] | +0.326 [+0.294, +0.443] | 4/8 |
| 24 | A | 17 | +0.081 [-0.008, +0.178] | +0.158 [+0.084, +0.225] | 7/17 |
| 24 | B | 17 | +0.235 [+0.109, +0.314] | +0.344 [+0.152, +0.476] | 9/17 |
| 28 | A | 20 | +0.073 [-0.002, +0.134] | +0.079 [-0.010, +0.153] | 12/20 |
| 28 | B | 20 | +0.094 [+0.044, +0.258] | +0.131 [-0.007, +0.308] | 12/20 |

## Descriptive only: bridge hit in plain vs gated top-10 on the 20 pilot items (single layer; next-5 apart)

| layer | arm | twohop last plain | twohop last gated | ctl_d plain | ctl_d gated |
|---|---|---|---|---|---|
| 20 | A | 7/18 | 6/18 | 5/20 | 5/20 |
| 20 | B | 7/18 | 10/18 | 5/20 | 7/20 |
| 24 | A | 12/18 | 10/18 | 12/20 | 11/20 |
| 24 | B | 12/18 | 16/18 | 12/20 | 11/20 |
| 28 | A | 18/18 | 10/18 | 15/20 | 9/20 |
| 28 | B | 18/18 | 14/18 | 15/20 | 10/20 |

## 5 items in full (twohop, last token, layer 24)


### 'The author of the novel The Republic was born in the city of' -> '\nA. Athens\nB. Rome'; bridge **Plato** (plain rank 3); next-5 [' Athens', ' Syracuse', ' Florence', ' which', ' Plato']

log p(c|clean) = -4.16; random dirs E arm A [-0.012, -0.01, 0.009, -0.043, -0.074], arm B [-0.047, -0.022, 0.008, -0.014, -0.091]

| plain rank | word | E arm A | E arm B | -FO arm A | apart (next-5) |
|---|---|---|---|---|---|
| 1 | ' Athens' | -0.050 | +0.011 | -0.174 | yes |
| 2 | ' City' | +0.036 | +0.072 | +0.051 |  |
| 3 | ' Plato' **(bridge)** | -0.048 | +0.019 | -0.064 | yes |
| 4 | '雅典' | -0.046 | +0.075 | -0.037 |  |
| 5 | '-city' | +0.027 | +0.091 | +0.074 |  |
| 6 | ' Aristotle' | -0.050 | -0.034 | -0.015 |  |
| 7 | ' Athena' | -0.015 | +0.036 | +0.010 |  |
| 8 | ' republic' | +0.018 | +0.084 | +0.045 |  |
| 9 | ' Greek' | -0.035 | -0.091 | -0.007 |  |
| 10 | ' birth' | -0.071 | +0.034 | +0.011 |  |

top-10 by E, arm A: [' cities', ' Gotham', ' City', '-city', ' republic', ' citizenship', ' Corinth', ' Byz', '.City', ' Rome']

top-10 by E, arm B: ['(city', '.City', '-city', ' Città', ' republic', '雅典', ' City', ' republican', ' civic', ' Athena']

### 'The mother of the author of the novel Hippias Minor is named' -> ':\nA. ) Perictione'; bridge **Plato** (plain rank 3); next-5 [' in', ' G', ' Ph', ' The', ' E']

log p(c|clean) = -8.09; random dirs E arm A [-0.004, -0.226, 0.189, 0.116, 0.005], arm B [0.032, -0.201, 0.1, 0.294, -0.058]

| plain rank | word | E arm A | E arm B | -FO arm A | apart (next-5) |
|---|---|---|---|---|---|
| 1 | ' Athen' | +0.039 | +0.021 | +0.130 |  |
| 2 | '雅典' | +0.076 | +0.229 | +0.185 |  |
| 3 | ' Plato' **(bridge)** | -0.034 | -0.057 | -0.048 |  |
| 4 | ' Athena' | +0.025 | +0.052 | +0.046 |  |
| 5 | ' Greek' | -0.010 | +0.035 | +0.040 |  |
| 6 | '希腊' | +0.072 | +0.072 | +0.092 |  |
| 7 | '古希腊' | +0.104 | +0.118 | +0.105 |  |
| 8 | ' Aristotle' | +0.001 | +0.080 | +0.085 |  |
| 9 | ' Homer' | -0.032 | +0.043 | -0.034 |  |
| 10 | ' Greece' | +0.023 | -0.135 | +0.025 |  |

top-10 by E, arm A: [' Aten', '古希腊', ' Grecia', '雅典', 'ocrates', '希腊', ' Hera', '希臘', ' Athen', ' Griech']

top-10 by E, arm B: ['雅典', '古希腊', ' Parm', ' Aristotle', ' Aten', ' Dion', '希腊', 'Ath', '希臘', ' Athena']

### "The capital of the country with the national anthem 'Gloria al Bravo Pueblo' is" -> ':\nA. Caracas\nB.'; bridge **Venezuela** (plain rank 43); next-5 [' located', ' known', ' Bogotá', ' Santiago', ' Bog']

log p(c|clean) = -4.04; random dirs E arm A [-0.057, 0.017, -0.035, -0.016, 0.02], arm B [0.081, 0.044, -0.011, -0.012, 0.082]

| plain rank | word | E arm A | E arm B | -FO arm A | apart (next-5) |
|---|---|---|---|---|---|
| 1 | ' Madrid' | -0.035 | +0.003 | +0.006 |  |
| 2 | ' Caracas' | +0.064 | +0.375 | +0.189 |  |
| 3 | '首都' | +0.050 | +0.029 | +0.071 |  |
| 4 | ' city' | +0.064 | +0.071 | +0.026 |  |
| 5 | ' Bogotá' | -0.082 | -0.142 | -0.277 | yes |
| 6 | ' capital' | +0.053 | +0.028 | +0.006 |  |
| 7 | ' Santiago' | +0.024 | -0.035 | -0.056 | yes |
| 8 | ' known' | -0.000 | -0.001 | -0.070 | yes |
| 9 | ' cities' | -0.003 | +0.078 | +0.070 |  |
| 10 | ' located' | -0.053 | -0.061 | -0.332 | yes |
| 43 | ' Venezuela' **(bridge)** | -0.006 | +0.241 | +0.091 |  |

top-10 by E, arm A: ['这座城市', '名城', ' capitale', '-city', '城市', ' Amsterdam', '城市的', '北京市', '(city', ' Caracas']

top-10 by E, arm B: [' Caracas', ' Venezuela', ' capitale', '名城', '这座城市', '-city', '城市', ' cities', '北京的', ' city']

### "The capital of the country with the national anthem 'La Dessalinienne' is" -> '\nA. Port-au-Prince\n'; bridge **Haiti** (plain rank 1); next-5 [' known', ' located', ' Port', ' called', ' the']

log p(c|clean) = -3.26; random dirs E arm A [-0.005, 0.04, -0.104, -0.018, -0.025], arm B [0.103, 0.031, -0.11, -0.015, -0.051]

| plain rank | word | E arm A | E arm B | -FO arm A | apart (next-5) |
|---|---|---|---|---|---|
| 1 | ' Haiti' **(bridge)** | +0.115 | +0.109 | +0.125 |  |
| 2 | ' known' | -0.091 | -0.058 | -0.124 | yes |
| 3 | ' Paris' | +0.076 | +0.092 | +0.044 |  |
| 4 | ' Cairo' | -0.006 | +0.109 | +0.128 |  |
| 5 | '巴黎' | -0.005 | +0.016 | -0.016 |  |
| 6 | ' Jamaica' | +0.026 | +0.037 | +0.048 |  |
| 7 | '首都' | +0.125 | +0.089 | +0.036 |  |
| 8 | ' called' | -0.046 | -0.003 | -0.065 | yes |
| 9 | ' located' | -0.002 | -0.033 | -0.135 | yes |
| 10 | ' capital' | +0.112 | +0.153 | +0.088 |  |

top-10 by E, arm A: ['首都', ' Haiti', ' capital', ' Hait', ' Hauptstadt', ' Paris', ' capitale', ' Brasília', ' City', '的城市']

top-10 by E, arm B: [' capitale', ' capital', ' Hait', ' Alexandria', ' Cairo', ' Haiti', ' столиц', ' Madrid', ' Montreal', ' Nairobi']

### "The capital of the country with the national anthem 'Kaba Ma Kyei' is" -> '\nA. Naypyidaw\n'; bridge **Myanmar** (plain rank 36); next-5 [' located', ' known', ' Yang', ' Mandal', ' the']

log p(c|clean) = -3.15; random dirs E arm A [-0.1, -0.007, -0.0, -0.039, -0.046], arm B [-0.022, 0.02, 0.026, -0.023, -0.001]

| plain rank | word | E arm A | E arm B | -FO arm A | apart (next-5) |
|---|---|---|---|---|---|
| 1 | ' Bangkok' | +0.040 | +0.090 | +0.008 |  |
| 2 | ' city' | +0.081 | -0.007 | +0.057 |  |
| 3 | ' Taipei' | +0.081 | -0.017 | -0.038 |  |
| 4 | ' Seoul' | +0.037 | -0.067 | -0.003 |  |
| 5 | ' Tokyo' | -0.018 | +0.069 | +0.050 |  |
| 6 | ' Jakarta' | -0.027 | +0.076 | +0.006 |  |
| 7 | ' located' | -0.032 | -0.009 | -0.203 | yes |
| 8 | ' known' | -0.015 | -0.030 | -0.091 | yes |
| 9 | ' capital' | +0.061 | +0.090 | +0.053 |  |
| 10 | ' Thailand' | +0.016 | +0.036 | -0.012 |  |
| 36 | ' Myanmar' **(bridge)** | -0.008 | +0.186 | -0.003 |  |

top-10 by E, arm A: [' Nairobi', ' city', ' Taipei', ' 서울', ' capital', ' Cairo', '(city', '首尔', ' Bangkok', ' Seoul']

top-10 by E, arm B: [' Myanmar', ' capitale', '首都', ' Nairobi', ' Cambodia', ' capital', ' Bangkok', ' Stockholm', ' called', ' Chennai']
