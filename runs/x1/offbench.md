# x1 off-benchmark check (9B, 2,000 unused pool rows, read at the last prefix token, full filter)

**In one sentence:** the benchmark's ranking of these lenses is unrelated to their off-benchmark agreement with the model's asked answers (rho +0.05) and runs opposite to their agreement with its real next tokens (rho -0.52).

**Benchmark ranking vs off-benchmark agreement (Spearman over 20 lenses, mean over layers):** with the model's asked answers rho = 0.05 (asked10) / 0.07 (asked1); with the model's own next tokens rho = -0.52 (next10) / -0.51 (real next 32 tokens).

Measures (x1_offbench.py): next10 = overlap of the lens top-10 with the model's own top-10 next tokens; real32 = share of the lens top-10 found among the real next 32 tokens; asked10 = overlap with the model's top-10 answers to the unstated-word question; asked1 = share of rows whose asked top-1 is in the lens top-10. Benchmark = held-out pooled f4 top-10 (%).

Reference (the model's own lists): model_next: next10 1.000, real32 0.260, asked10 0.140, asked1 0.236; model_asked: next10 0.140, real32 0.114, asked10 1.000, asked1 1.000

## Mean over the 7 read layers

| lens | rows | benchmark top-10 | next10 | real32 | asked10 | asked1 |
|---|---|---|---|---|---|---|
| map asked all (CE) | 1982 | 61.2 | 0.072 | 0.118 | 0.265 | 0.483 |
| map asked all (CE, no const) | 1982 | 48.2 | 0.032 | 0.052 | 0.171 | 0.315 |
| map asked_nextword all (CE) | 1982 | 45.6 | 0.174 | 0.229 | 0.160 | 0.298 |
| map asked_nextword all (CE, no const) | 1982 | 38.7 | 0.055 | 0.073 | 0.126 | 0.225 |
| map next_same all (CE) | 1982 | 20.2 | 0.614 | 0.242 | 0.104 | 0.174 |
| map next_same all (CE, no const) | 1982 | 31.5 | 0.495 | 0.176 | 0.094 | 0.163 |
| map next_end all (CE) | 1982 | 17.8 | 0.430 | 0.343 | 0.058 | 0.104 |
| map next_end all (CE, no const) | 1982 | 30.4 | 0.307 | 0.184 | 0.066 | 0.115 |
| J++ single next_end n256 | 1982 | 44.3 | 0.328 | 0.158 | 0.084 | 0.146 |
| J++ experts next_end n256 | 1982 | 56.4 | 0.136 | 0.070 | 0.078 | 0.138 |
| J++ single next_all n256 | 1982 | 43.6 | 0.273 | 0.155 | 0.092 | 0.158 |
| J++ experts next_all n256 | 1982 | 60.0 | 0.157 | 0.090 | 0.093 | 0.161 |
| J++ single asked n256 | 1982 | 50.4 | 0.031 | 0.036 | 0.078 | 0.137 |
| J++ experts asked n256 | 1982 | 52.5 | 0.034 | 0.034 | 0.055 | 0.092 |
| J++ single asked_nextword n256 | 1982 | 55.3 | 0.051 | 0.048 | 0.087 | 0.155 |
| J++ experts asked_nextword n256 | 1982 | 56.1 | 0.039 | 0.037 | 0.056 | 0.102 |
| J++ single asked_reply n256 | 1982 | 51.7 | 0.041 | 0.040 | 0.062 | 0.110 |
| J++ experts asked_reply n256 | 1982 | 53.6 | 0.033 | 0.032 | 0.056 | 0.098 |
| J++ released | 1982 | 60.1 | 0.107 | 0.076 | 0.091 | 0.162 |
| logit lens | 1982 | 33.5 | 0.098 | 0.046 | 0.038 | 0.081 |

## Per layer: next10

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| map asked all (CE) | 0.062 | 0.065 | 0.065 | 0.066 | 0.069 | 0.080 | 0.101 |
| map asked all (CE, no const) | 0.020 | 0.022 | 0.022 | 0.023 | 0.031 | 0.044 | 0.063 |
| map asked_nextword all (CE) | 0.158 | 0.152 | 0.169 | 0.157 | 0.176 | 0.186 | 0.219 |
| map asked_nextword all (CE, no const) | 0.035 | 0.037 | 0.048 | 0.045 | 0.053 | 0.071 | 0.093 |
| map next_same all (CE) | 0.517 | 0.531 | 0.546 | 0.563 | 0.643 | 0.701 | 0.794 |
| map next_same all (CE, no const) | 0.316 | 0.367 | 0.454 | 0.476 | 0.516 | 0.573 | 0.765 |
| map next_end all (CE) | 0.385 | 0.389 | 0.405 | 0.414 | 0.448 | 0.472 | 0.499 |
| map next_end all (CE, no const) | 0.134 | 0.224 | 0.320 | 0.348 | 0.373 | 0.335 | 0.413 |
| J++ single next_end n256 | 0.258 | 0.276 | 0.286 | 0.289 | 0.332 | 0.332 | 0.524 |
| J++ experts next_end n256 | 0.038 | 0.049 | 0.046 | 0.065 | 0.133 | 0.106 | 0.515 |
| J++ single next_all n256 | 0.163 | 0.166 | 0.204 | 0.208 | 0.297 | 0.336 | 0.538 |
| J++ experts next_all n256 | 0.115 | 0.025 | 0.043 | 0.074 | 0.184 | 0.111 | 0.543 |
| J++ single asked n256 | 0.050 | 0.016 | 0.017 | 0.019 | 0.033 | 0.033 | 0.046 |
| J++ experts asked n256 | 0.075 | 0.025 | 0.021 | 0.030 | 0.018 | 0.015 | 0.051 |
| J++ single asked_nextword n256 | 0.080 | 0.041 | 0.028 | 0.029 | 0.045 | 0.056 | 0.080 |
| J++ experts asked_nextword n256 | 0.035 | 0.032 | 0.030 | 0.053 | 0.037 | 0.028 | 0.055 |
| J++ single asked_reply n256 | 0.052 | 0.043 | 0.053 | 0.032 | 0.035 | 0.029 | 0.042 |
| J++ experts asked_reply n256 | 0.005 | 0.038 | 0.060 | 0.040 | 0.026 | 0.028 | 0.035 |
| J++ released | 0.041 | 0.042 | 0.106 | 0.079 | 0.096 | 0.154 | 0.229 |
| logit lens | 0.043 | 0.037 | 0.039 | 0.037 | 0.058 | 0.131 | 0.340 |

## Per layer: real32

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| map asked all (CE) | 0.108 | 0.116 | 0.112 | 0.110 | 0.117 | 0.126 | 0.136 |
| map asked all (CE, no const) | 0.034 | 0.047 | 0.046 | 0.043 | 0.056 | 0.063 | 0.073 |
| map asked_nextword all (CE) | 0.219 | 0.216 | 0.229 | 0.213 | 0.237 | 0.236 | 0.251 |
| map asked_nextword all (CE, no const) | 0.049 | 0.061 | 0.074 | 0.066 | 0.077 | 0.086 | 0.095 |
| map next_same all (CE) | 0.229 | 0.233 | 0.232 | 0.235 | 0.243 | 0.254 | 0.267 |
| map next_same all (CE, no const) | 0.125 | 0.140 | 0.177 | 0.178 | 0.176 | 0.196 | 0.240 |
| map next_end all (CE) | 0.329 | 0.330 | 0.333 | 0.340 | 0.346 | 0.357 | 0.365 |
| map next_end all (CE, no const) | 0.101 | 0.151 | 0.201 | 0.207 | 0.216 | 0.188 | 0.223 |
| J++ single next_end n256 | 0.204 | 0.179 | 0.168 | 0.144 | 0.128 | 0.109 | 0.175 |
| J++ experts next_end n256 | 0.055 | 0.049 | 0.050 | 0.061 | 0.065 | 0.044 | 0.167 |
| J++ single next_all n256 | 0.202 | 0.162 | 0.172 | 0.133 | 0.124 | 0.113 | 0.182 |
| J++ experts next_all n256 | 0.145 | 0.032 | 0.048 | 0.061 | 0.104 | 0.057 | 0.187 |
| J++ single asked n256 | 0.048 | 0.030 | 0.030 | 0.026 | 0.041 | 0.033 | 0.041 |
| J++ experts asked n256 | 0.062 | 0.029 | 0.023 | 0.033 | 0.031 | 0.023 | 0.035 |
| J++ single asked_nextword n256 | 0.061 | 0.047 | 0.038 | 0.033 | 0.052 | 0.047 | 0.059 |
| J++ experts asked_nextword n256 | 0.026 | 0.034 | 0.037 | 0.044 | 0.047 | 0.033 | 0.038 |
| J++ single asked_reply n256 | 0.045 | 0.044 | 0.051 | 0.032 | 0.046 | 0.026 | 0.035 |
| J++ experts asked_reply n256 | 0.013 | 0.037 | 0.051 | 0.033 | 0.037 | 0.027 | 0.029 |
| J++ released | 0.044 | 0.046 | 0.097 | 0.077 | 0.074 | 0.081 | 0.113 |
| logit lens | 0.057 | 0.040 | 0.034 | 0.024 | 0.018 | 0.039 | 0.114 |

## Per layer: asked10

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| map asked all (CE) | 0.192 | 0.245 | 0.246 | 0.243 | 0.289 | 0.309 | 0.329 |
| map asked all (CE, no const) | 0.097 | 0.157 | 0.162 | 0.159 | 0.198 | 0.205 | 0.219 |
| map asked_nextword all (CE) | 0.115 | 0.145 | 0.140 | 0.141 | 0.172 | 0.193 | 0.214 |
| map asked_nextword all (CE, no const) | 0.060 | 0.105 | 0.115 | 0.111 | 0.146 | 0.165 | 0.179 |
| map next_same all (CE) | 0.081 | 0.094 | 0.093 | 0.094 | 0.108 | 0.122 | 0.133 |
| map next_same all (CE, no const) | 0.054 | 0.070 | 0.077 | 0.084 | 0.104 | 0.129 | 0.139 |
| map next_end all (CE) | 0.046 | 0.050 | 0.051 | 0.051 | 0.059 | 0.071 | 0.077 |
| map next_end all (CE, no const) | 0.027 | 0.049 | 0.040 | 0.044 | 0.068 | 0.109 | 0.127 |
| J++ single next_end n256 | 0.036 | 0.057 | 0.062 | 0.058 | 0.090 | 0.126 | 0.159 |
| J++ experts next_end n256 | 0.019 | 0.061 | 0.084 | 0.081 | 0.070 | 0.085 | 0.144 |
| J++ single next_all n256 | 0.038 | 0.063 | 0.077 | 0.074 | 0.097 | 0.132 | 0.162 |
| J++ experts next_all n256 | 0.031 | 0.064 | 0.092 | 0.099 | 0.109 | 0.098 | 0.160 |
| J++ single asked n256 | 0.038 | 0.098 | 0.103 | 0.094 | 0.074 | 0.070 | 0.066 |
| J++ experts asked n256 | 0.028 | 0.075 | 0.059 | 0.057 | 0.073 | 0.039 | 0.057 |
| J++ single asked_nextword n256 | 0.036 | 0.097 | 0.103 | 0.094 | 0.086 | 0.095 | 0.093 |
| J++ experts asked_nextword n256 | 0.014 | 0.057 | 0.088 | 0.060 | 0.059 | 0.057 | 0.059 |
| J++ single asked_reply n256 | 0.015 | 0.071 | 0.081 | 0.072 | 0.074 | 0.061 | 0.062 |
| J++ experts asked_reply n256 | 0.014 | 0.061 | 0.073 | 0.055 | 0.076 | 0.061 | 0.052 |
| J++ released | 0.019 | 0.079 | 0.086 | 0.081 | 0.105 | 0.107 | 0.162 |
| logit lens | 0.016 | 0.017 | 0.015 | 0.013 | 0.024 | 0.064 | 0.115 |

## Per layer: asked1

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| map asked all (CE) | 0.335 | 0.449 | 0.458 | 0.446 | 0.526 | 0.569 | 0.599 |
| map asked all (CE, no const) | 0.172 | 0.288 | 0.304 | 0.292 | 0.362 | 0.382 | 0.408 |
| map asked_nextword all (CE) | 0.202 | 0.264 | 0.252 | 0.250 | 0.328 | 0.378 | 0.413 |
| map asked_nextword all (CE, no const) | 0.105 | 0.184 | 0.207 | 0.191 | 0.265 | 0.300 | 0.326 |
| map next_same all (CE) | 0.129 | 0.156 | 0.153 | 0.154 | 0.184 | 0.209 | 0.230 |
| map next_same all (CE, no const) | 0.093 | 0.117 | 0.136 | 0.146 | 0.187 | 0.224 | 0.237 |
| map next_end all (CE) | 0.072 | 0.083 | 0.077 | 0.084 | 0.107 | 0.142 | 0.164 |
| map next_end all (CE, no const) | 0.043 | 0.076 | 0.068 | 0.074 | 0.126 | 0.195 | 0.223 |
| J++ single next_end n256 | 0.050 | 0.086 | 0.103 | 0.100 | 0.160 | 0.232 | 0.291 |
| J++ experts next_end n256 | 0.028 | 0.092 | 0.137 | 0.140 | 0.129 | 0.170 | 0.268 |
| J++ single next_all n256 | 0.052 | 0.099 | 0.128 | 0.130 | 0.169 | 0.236 | 0.290 |
| J++ experts next_all n256 | 0.040 | 0.099 | 0.153 | 0.173 | 0.198 | 0.182 | 0.281 |
| J++ single asked n256 | 0.061 | 0.170 | 0.179 | 0.164 | 0.130 | 0.136 | 0.117 |
| J++ experts asked n256 | 0.036 | 0.121 | 0.102 | 0.086 | 0.119 | 0.072 | 0.107 |
| J++ single asked_nextword n256 | 0.057 | 0.168 | 0.179 | 0.163 | 0.147 | 0.185 | 0.184 |
| J++ experts asked_nextword n256 | 0.022 | 0.098 | 0.159 | 0.102 | 0.103 | 0.111 | 0.118 |
| J++ single asked_reply n256 | 0.020 | 0.125 | 0.144 | 0.129 | 0.130 | 0.113 | 0.109 |
| J++ experts asked_reply n256 | 0.016 | 0.110 | 0.134 | 0.091 | 0.130 | 0.112 | 0.092 |
| J++ released | 0.031 | 0.128 | 0.148 | 0.147 | 0.179 | 0.197 | 0.305 |
| logit lens | 0.024 | 0.034 | 0.029 | 0.032 | 0.061 | 0.143 | 0.243 |
