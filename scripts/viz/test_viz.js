// Tests for the lens visualizer (viz/index.html + data/{wsb,test,probes}.json). Run on the hub:
//   /root/node-v22.23.4-linux-x64/bin/node /workspace/o-lens-improvement/scripts/viz/test_viz.js
// 1. syntax: page contract, node --check on both inline scripts, python parses every builder.
// 2. pure functions vs Python: per-category scores (build_*.py --check --dry), head-to-head counts recomputed in Python
//    from the raw qual dumps / results, WSB macros vs scripts/wsb/noise.py, unit outcomes vs the benchmark's
//    wsbench.fast.units (via build_wsb.py --check) and report.py's diff file, test-split numbers vs the registered runs.
// 3. WSB readout grids vs the raw readout files (independent decode in Python).
// 4. stub-DOM smoke test: all three tabs, the probe set switch, A/B pickers, head-to-head counts as filters, the
//    one-at-a-time Examples deck (arrows, keys, outcome/category filters), grid cells vs the data, WSB position picker.
// Not tested: real browser layout / CSS rendering, focus styles, sticky lens bar, 400px reflow.
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm"), cp = require("child_process");
const R = "/workspace/o-lens-improvement", VIZ = "/workspace/fleet/projects/o-lens/viz";
const NODE = process.execPath, TMP = "/dev/shm/viz_test_tmp";
let nFail = 0, nPass = 0;
function ok(cond, msg) { if (cond) nPass++; else { nFail++; console.log("FAIL " + msg); } }
function eq(a, b, msg) { const x = JSON.stringify(a), y = JSON.stringify(b); ok(x === y, msg + (x === y ? "" : `\n   got      ${x.slice(0, 400)}\n   expected ${y.slice(0, 400)}`)); }
function near(a, b, msg, tol = 1e-9) { ok(a != null && b != null && Math.abs(a - b) <= tol, `${msg} (${a} vs ${b})`); }
function py(args, input) { return cp.execFileSync("python3", args, { input: input, encoding: "utf8", maxBuffer: 1 << 28, stdio: ["pipe", "pipe", "ignore"], cwd: R }); }
function lastJSON(s) { return JSON.parse(s.trim().split("\n").pop()); }

// ---------- 1. syntax ----------
const html = fs.readFileSync(path.join(VIZ, "index.html"), "utf8");
ok(html.startsWith("<title>Lens Visualizer</title>\n<meta name=\"claude:viewport-fit-sides\" content=\"cover\">\n<style>"), "page starts with title, meta, style");
ok(!/<!doctype|<html[\s>]|<head[\s>]|<body[\s>]/i.test(html), "no doctype/html/head/body tags");
ok(!/<script[^>]+src=|<link[^>]+href=|@import|url\(http/i.test(html), "no external scripts/styles");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
eq(scripts.length, 2, "two inline scripts");
fs.mkdirSync(TMP, { recursive: true });
scripts.forEach((s, i) => {
  const f = path.join(TMP, `_check_${i}.js`);
  fs.writeFileSync(f, s);
  let good = true;
  try { cp.execFileSync(NODE, ["--check", f], { stdio: "pipe" }); } catch (e) { good = false; console.log(String(e.stderr)); }
  ok(good, `node --check inline script ${i}`);
  fs.unlinkSync(f);
});
["build_probes.py", "build_wsb.py", "build_test.py", "qualtab.py", "pod_units.py", "qual_cpu.py", "fetch_lite9b.py"].forEach(f => {
  let good = true;
  try { py(["-c", `import ast; ast.parse(open(${JSON.stringify(path.join(R, "scripts/viz", f))}).read())`]); } catch (e) { good = false; }
  ok(good, `python parses ${f}`);
});
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
eq(ids.length, new Set(ids).size, "static ids unique");
ok([...html.matchAll(/<(select|input|textarea)\b([^>]*)>/g)].every(m => /\sid="/.test(m[2])), "static form controls have ids");
// --root color tokens redefined for dark mode in both places
ok((html.match(/--barm:/g) || []).length === 1 && !/prefers-color-scheme|data-theme/.test(html), "light theme only (user: white background, black serif text)");
ok(/--bg:#ffffff/.test(html) && /--fg:#000000/.test(html) && /body\{[^}]*background:var\(--bg\);color:var\(--fg\);font-family:var\(--f-body\)/.test(html) && /--f-body:Georgia[^;]*serif/.test(html), "white background, black text, serif body");
ok([...html.matchAll(/font-family:var\(--f-mono\)/g)].length > 0 && !/body\{[^}]*f-mono/.test(html), "monospace only for tokens / prompt text");
ok(!/\.item\{|id="list"|class="layers"/.test(html), "old long item list removed");

// ---------- 2. pure functions vs Python ----------
const pure = html.match(/\/\/ BEGIN PURE[\s\S]*?\/\/ END PURE/)[0];
const ctx = {}; vm.createContext(ctx); vm.runInContext(pure, ctx);
const W = JSON.parse(fs.readFileSync(path.join(VIZ, "data/wsb.json"), "utf8"));
const T = JSON.parse(fs.readFileSync(path.join(VIZ, "data/test.json"), "utf8"));
const P = JSON.parse(fs.readFileSync(path.join(VIZ, "data/probes.json"), "utf8"));
const P2 = P.sets.find(s => s.id === "v2"), P1 = P.sets.find(s => s.id === "v1");
const ALL = [W, T, P2, P1];
// shared shape
ALL.forEach(S => {
  ok(["id", "label", "note", "cats", "lenses", "sel", "default_a", "default_b", "cat_scores", "units", "out", "items", "views"].every(k => k in S), `${S.id}: shared tab shape`);
  ok(S.sel.some(x => x.slug === S.default_a) && S.sel.some(x => x.slug === S.default_b), `${S.id}: defaults are selectable`);
  ok(S.sel.every(x => S.out[x.slug] && S.out[x.slug].length === S.units.id.length), `${S.id}: one outcome per unit for every A/B choice`);
  ok(S.sel.every(x => S.lenses.some(l => l.slug === x.lens)), `${S.id}: every choice belongs to a lens`);
  const ui = ctx.unitIndex(S);
  ok(S.items.every(it => ui[it.id] != null), `${S.id}: every browser item is a unit`);
  ok(S.units.cat.every(c => c >= 0 && c < S.cats.length), `${S.id}: unit categories valid`);
  const h = ctx.h2h(S, S.default_a, S.default_b);
  eq(h.all.a + h.all.b + h.all.both + h.all.neither + h.all.other, S.units.id.length, `${S.id}: head-to-head classes partition the units`);
  eq(h.cats.reduce((s, c) => s + c.n, 0), S.units.id.length, `${S.id}: per-category counts add up`);
  const f = ctx.filterItems(S, S.default_a, S.default_b, { cls: "a", cat: "all" }).length;
  ok(f <= h.all.a && (S.id === "wsb" || f === h.all.a), `${S.id}: 'A only' filter = head-to-head count (all units shown outside WSB)`);
});

// probes: per-kind found counts, JS recomputation vs build_probes.py --check
const pyProbes = lastJSON(py([path.join(R, "scripts/viz/build_probes.py"), "--check", "--dry"]));
[P2, P1].forEach(S => S.lenses.forEach(l => {
  const js = ctx.catValues(S, l.slug), want = pyProbes[S.id][l.slug];
  const got = {}; Object.keys(js).forEach(k => { got[k] = [Math.round(js[k][0] * js[k][1]), js[k][1]]; });
  eq(Object.keys(got).sort().reduce((o, k) => (o[k] = got[k], o), {}), Object.keys(want).sort().reduce((o, k) => (o[k] = want[k], o), {}), `probes ${S.id} / ${l.slug}: found per kind (page vs build_probes.py)`);
  near(js.all[0], l.v, `probes ${S.id} / ${l.slug}: bar value = recomputed`);
  ok(l.lo <= l.v + 1e-12 && l.v <= l.hi + 1e-12, `probes ${S.id} / ${l.slug}: CI holds the value`);
}));
eq(pyProbes.v2.a_lens_u_ce_98k.all, [134, 150], "v2: A-lens (unstated) found 134 of 150 (card)");
eq(pyProbes.v2.jpp.all, [88, 150], "v2: J++ found 88 of 150 (card)");
eq(P1.units.id.length, 121, "v1: 121 not-next-word probes");
// head-to-head from the raw dumps (independent of the builders)
const probePairs = [["v2", "jpp", "a_lens_u_ce_98k"], ["v2", "j_lens", "jpp"], ["v2", "jpp", "jpp_a_lens_u_ce_98k"], ["v1", "jpp", "a_lens_u_ce_98k"], ["v1", "j_lens", "jpp_a_lens_u_ce_98k"]];
const pyH = JSON.parse(py(["-"], `
import json, sys
sys.path.insert(0, "${R}/scripts/qual")
import qualfmt
cfg = {"v2": ("${R}/runs/qual/9b_v2/", "${R}/probes/probes_v2.json"), "v1": ("${R}/runs/qual/9b/", "${R}/probes/probes_v1.json")}
out = []
for s, a, b in ${JSON.stringify(probePairs)}:
    D, pf = cfg[s]
    probes = json.load(open(pf))["probes"]
    A = {i["id"]: i for i in qualfmt.load(D + a + ".json")["items"] if i.get("set", "probes") == "probes"}
    B = {i["id"]: i for i in qualfmt.load(D + b + ".json")["items"] if i.get("set", "probes") == "probes"}
    c = dict(a=0, b=0, both=0, neither=0)
    for p in probes:
        if not p.get("accepted") or (s == "v1" and A[p["id"]].get("is_next") is not False):
            continue
        fa, fb = qualfmt.hit(A[p["id"]]["best_rank"], 10), qualfmt.hit(B[p["id"]]["best_rank"], 10)
        c["both" if fa and fb else "a" if fa else "b" if fb else "neither"] += 1
    out.append(c)
print(json.dumps(out))
`));
probePairs.forEach((p, i) => {
  const S = p[0] === "v2" ? P2 : P1, h = ctx.h2h(S, p[1], p[2]).all;
  eq({ a: h.a, b: h.b, both: h.both, neither: h.neither }, pyH[i], `probes ${p[0]} head-to-head ${p[1]} vs ${p[2]} (page vs raw dumps)`);
});
eq(ctx.h2h(P2, "jpp", "a_lens_u_ce_98k").all.other, 15, "v2: 15 controls are 'other'");
let thOk = true, thN = 0;
const nf = t => { let s = t.trim().replace(/^[_▁Ġ]/, "").toLowerCase(); if (s.endsWith("s") && [...s.slice(0, -1)].filter(c => /\p{L}/u.test(c)).length >= 3) s = s.slice(0, -1); return s; };
[P2, P1].forEach(S => S.items.forEach(it => Object.values(S.views).forEach(v => { const e = v[it.id]; if (!e) return; e.L.forEach(x => x[5].forEach(i => { thN++; if (!it.theme.some(t => nf(t) === nf(x[0][i]))) thOk = false; })); })));
ok(thOk && thN > 0, `theme marks point at near_wrong words (${thN} marks)`);
ok([T, P2, P1].every(S => Object.values(S.views).every(v => Object.values(v).every(e => e.L.length === S.layers.length && e.L.every(x => x[0].length <= 10 && x[2].every(i => i < 10))))), "top-10 kept per layer, every layer present");

// test split: JS vs build_test.py, registered runs, dumps
let pyTest = {};  // VIZ_TEST_MANIFEST: a reduced manifest while dumps are still running (development only)
try { pyTest = lastJSON(py([path.join(R, "scripts/viz/build_test.py"), "--check", "--dry"].concat(process.env.VIZ_TEST_MANIFEST ? ["--manifest", process.env.VIZ_TEST_MANIFEST] : []))); }
catch (e) { ok(false, "build_test.py --check (consistency check) failed"); }
const REG = { j_lens: "w1_9b_J0_f4_test", jpp: "w1_9b_JPP0_f4_test" };
eq(T.lenses.map(l => l.slug), ["j_lens", "jpp", "a_lens_u_ce_98k", "jpp_a_lens_u_ce_98k"], "test: the four lenses (decoy removed)");
eq(new Set(T.units.item).size, 153, "test: 153 items");
T.lenses.forEach(l => {
  const js = ctx.catValues(T, l.slug);
  Object.keys(pyTest[l.slug] || {}).forEach(k => { near(js[k][0], pyTest[l.slug][k][0], `test ${l.slug} / ${k}: page vs build_test.py`); eq(js[k][1], pyTest[l.slug][k][1], `test ${l.slug} / ${k}: n`); });
  near(js.all[0], l.v, `test ${l.slug}: bar = recomputed pass@10`);
  const sc = JSON.parse(fs.readFileSync(path.join(R, `runs/qual/9b_test/score_${l.slug}.json`), "utf8"));
  near(l.v, sc.pass10, `test ${l.slug}: = CPU harness score`, 5e-4);
  if (REG[l.slug]) {
    const s = JSON.parse(fs.readFileSync(path.join(R, "auto/runs", REG[l.slug], "summary.json"), "utf8"));
    near(l.v, s.pass10, `test ${l.slug}: = registered ${REG[l.slug]}`, 5e-4);
    near(l.reg, s.pass10, `test ${l.slug}: reg shown = registered`, 1e-12);
    Object.keys(s.per_task_pass10).forEach(k => near(js[k][0], s.per_task_pass10[k], `test ${l.slug} / ${k}: = registered`, 5e-4));
  } else ok(l.reg == null, `test ${l.slug}: no registered number shown`);
});
near((T.lenses.find(l => l.slug === "jpp") || {}).v, 0.5906, "test: J++ 59.1 (PREREG_v5 amendment 7)", 5e-5);
near((T.lenses.find(l => l.slug === "j_lens") || {}).v, 0.4080, "test: J-lens 40.8 (w1_9b_J0_f4_test)", 5e-5);
let pyTH = [];
try { pyTH = JSON.parse(py(["-"], `
import json
D = "${R}/runs/qual/9b_test/"
def f(s):
    return {i["id"]: (i["best_rank"] is not None and i["best_rank"] <= 10) for i in json.load(open(D + s + ".json"))["items"] if i["set"] == "bench-test"}
out = []
for a, b in [("jpp", "jpp_a_lens_u_ce_98k"), ("j_lens", "a_lens_u_ce_98k")]:
    A, B = f(a), f(b); c = dict(a=0, b=0, both=0, neither=0)
    for k in A:
        c["both" if A[k] and B[k] else "a" if A[k] else "b" if B[k] else "neither"] += 1
    out.append(c)
print(json.dumps(out))
`)); } catch (e) { ok(false, "raw test dumps readable"); }
[["jpp", "jpp_a_lens_u_ce_98k"], ["j_lens", "a_lens_u_ce_98k"]].forEach((p, i) => { if (!T.out[p[0]] || !T.out[p[1]]) { ok(false, "test: lens missing " + p); return; } const h = ctx.h2h(T, p[0], p[1]).all; eq({ a: h.a, b: h.b, both: h.both, neither: h.neither }, pyTH[i], `test head-to-head ${p[0]} vs ${p[1]} (page vs raw dumps)`); });
ok(T.items.every(it => it.text && it.gold.length), "test: every item has text and an intermediate");

// WSB: unit outcomes vs wsbench.fast.units (build_wsb.py --check), macros vs noise.py, diff file
const pyUnits = lastJSON(py([path.join(R, "scripts/viz/build_wsb.py"), "--check", "--dry"]));
W.cats.forEach((c, ci) => Object.keys(pyUnits[c.key]).forEach(arm => {
  const o = W.out[arm], cnt = { pass: 0, fail: 0, undecided: 0, none: 0 };
  W.units.cat.forEach((k, i) => { if (k !== ci) return; const x = o[i]; cnt[x === "1" ? "pass" : x === "0" ? "fail" : x === "u" ? "undecided" : "none"]++; });
  const want = pyUnits[c.key][arm];
  eq([cnt.pass, cnt.fail, cnt.undecided, cnt.none], [want.pass, want.fail, want.undecided, 0], `WSB unit outcomes ${c.key} / ${arm}`);
}));
const fam = k => W.cats.findIndex(c => c.key === k);
const passes = (arm, k) => W.units.cat.reduce((s, c, i) => s + (c === fam(k) && W.out[arm][i] === "1"), 0);
eq(passes("jpp_L5", "moral_rationale"), 16, "moral_rationale J++ 16 passes");
eq(passes("jpp_L5", "introspection"), 31, "introspection J++ 31 passes");
eq(W.units.cat.reduce((s, c, i) => s + (c === fam("chain_intermediates") && W.out.jpp_L5[i] === "u"), 0), 1, "chain_intermediates J++ 1 undecided");
ok(W.units.cat.every((c, i) => !W.cats[c].zero || "jpp_A4_L5" in W.out && W.out.jpp_A4_L5[i] === "-"), "zero families: arms not run are '-' (no crash)");
const noise = py([path.join(R, "scripts/wsb/noise.py")]);
const nm = {}; [...noise.matchAll(/\| [^|]+: (\S+) \| ([0-9.]+) \|/g)].forEach(m => { nm[m[1]] = +m[2]; });
eq(Object.keys(nm).length, 9, "noise.py: 9 judgings parsed");
Object.keys(nm).forEach(r => near(W.cat_scores[r].all[0], nm[r], `WSB macro ${r} = noise.py`, 5e-5));
const lj = W.lenses.find(l => l.slug === "jpp"), la = W.lenses.find(l => l.slug === "jpp_A4");
eq([lj.dots.length, la.dots.length], [5, 4], "WSB: 5 J++ judgings, 4 centred A-lens judgings as dots");
near(lj.v, lj.dots.reduce((s, x) => s + x, 0) / 5, "WSB: J++ bar = mean of judgings");
near(lj.v, +noise.match(/J\+\+: n=5 mean=([0-9.]+)/)[1], "WSB: J++ mean = noise.py", 5e-5);
near(la.v, +noise.match(/centred A-lens: n=4 mean=([0-9.]+)/)[1], "WSB: A4 mean = noise.py", 5e-5);
const diff = {};
fs.readFileSync(path.join(R, "runs/wsb/openai_gpt-6-luna/compare_5L_U_diff_units.jsonl"), "utf8").split("\n").filter(Boolean)
  .forEach(l => { const d = JSON.parse(l); diff[d.family + "|" + d.unit] = d.outcomes; });
const armKey = { jpp_L5: "jpp", jpp_alens_L5: "jpp_alens", jpp_alensU_L5: "jpp_alensU" };
let dOk = 0; const dBad = [];
Object.keys(diff).forEach(k => {
  const i = ctx.unitIndex(W)[k]; if (i == null) { dBad.push(k + " missing"); return; }
  Object.keys(armKey).forEach(a => { const v = diff[k][armKey[a]]; if (v == null) return; if (W.out[a][i] === (v > 0 ? "1" : "0")) dOk++; else dBad.push(k + "|" + a); });
});
ok(dBad.length === 0 && dOk > 0, `WSB outcomes agree with compare_5L_U_diff_units.jsonl (${dOk} checks)` + (dBad.length ? ": " + dBad.slice(0, 5).join(", ") : ""));
const ui = ctx.unitIndex(W);
ok(W.items.every(u => Object.keys(u.arms).every(a => ({ pass: "1", fail: "0", undecided: "u" })[u.arms[a].o] === W.out[a][ui[u.id]])), "WSB: browser outcomes = unit outcomes");
const NL = W.layers.length;
W.cats.forEach(c => {
  const us = W.items.filter(u => u.cat === c.key);
  ok(us.length <= (c.zero ? 3 : 20), `${c.key}: sample size ${us.length}`);
  if (c.key !== "nyt_connections") ok(us.every(u => u.grid && Object.keys(u.arms).every(a => (W.out[a][ui[u.id]] === "-") || u.grid.arm[a] != null) &&
    u.grid.g.every(g => g.length === 2 * u.grid.pos.length * NL * 10) && u.grid.tok.length === u.grid.pos.length), `${c.key}: a readout grid for every arm that ran, full size`);
  ok(us.every(u => u.prompt.length <= 600 && Object.values(u.arms).every(a => a.sum.length <= 8)), `${c.key}: prompt / summary limits`);
});
const nyt = W.items.filter(u => u.cat === "nyt_connections");
ok(nyt.length > 0 && nyt.every(u => !u.grid && !u.cells && Object.values(u.arms).every(a => !a.quote && !a.sum.length) && /not republished/.test(u.prompt)), "NYT text not republished (no prompt, readouts, quotes, summaries)");
ok(W.items.every(u => !("cells" in u)), "WSB: old 3-cell excerpts dropped (grid replaces them)");
// judgings of one lens share readouts: stored once
ok(W.items.filter(u => u.grid).every(u => u.grid.g.length <= W.lenses.length), "WSB: identical grids stored once (<= one per lens)");

// ---------- 3. WSB grids vs raw readout files ----------
const ARMSCFG = JSON.parse(fs.readFileSync(path.join(R, "scripts/viz/arms.json"), "utf8"));
const RD = {}; ARMSCFG.arms.forEach(x => { RD[x.slug] = x.readouts; });
const gridPicks = [];
W.cats.forEach(c => { const u = W.items.find(x => x.cat === c.key && x.grid); if (u) [W.default_a, W.default_b].forEach(a => { if (u.grid.arm[a] != null) gridPicks.push([c.key, u.uid, a, RD[a]]); }); });
let rawGrid = {};
try { rawGrid = JSON.parse(py(["-"], `
import ast, json
src = open("${R}/scripts/viz/build_wsb.py").read()
ns = {}
for n in ast.parse(src).body:
    if isinstance(n, ast.FunctionDef) and n.name in ("_byte_map", "dec"):
        exec(compile(ast.Module([n], []), "b", "exec"), ns)
ns["INV"] = ns["_byte_map"]()
L = set(${JSON.stringify(W.layers)})
out = {}
for fam, uid, arm, rd in ${JSON.stringify(gridPicks)}:
    g = {}
    with open("${R}/.hf27/wsb/readouts/" + rd + "/" + fam + ".jsonl", encoding="utf-8") as f:
        for line in f:
            if uid not in line[:300]:
                continue
            r = json.loads(line)
            if r["id"] == uid and r["layer"] in L:
                g["%d|%d" % (r["layer"], r["pos"])] = [ns["dec"](t) for t in r["tokens"][:10]]
    out[fam + "|" + uid + "|" + arm] = g
print(json.dumps(out, ensure_ascii=False))
`)); } catch (e) { ok(false, "raw WSB readouts readable: " + e.message); }
let gChecked = 0;
gridPicks.forEach(([fam, uid, arm]) => {
  const u = W.items.find(x => x.id === fam + "|" + uid), raw = rawGrid[fam + "|" + uid + "|" + arm] || {}, G = ctx.gridOf(u, arm, NL);
  const rawPos = [...new Set(Object.keys(raw).map(k => +k.split("|")[1]))].sort((x, y) => x - y);
  eq(u.grid.pos, rawPos, `WSB grid ${fam} / ${arm}: read positions = raw readouts`);
  let bad = 0;
  u.grid.pos.forEach((p, pi) => W.layers.forEach((L, li) => {
    const want = raw[L + "|" + p] || [];
    for (let r = 0; r < 10; r++) { const got = ctx.gridTok(G, pi, li, r); gChecked++; if (got !== (r < want.length ? want[r] : null)) bad++; }
  }));
  eq(bad, 0, `WSB grid ${fam} / ${arm}: every cell = raw readout top 10`);
});
ok(gChecked > 10000, `WSB grid cells checked against raw files: ${gChecked}`);
// gold marks / default position (brute force over the grid)
let dpOk = 0, dpN = 0;
W.items.filter(u => u.grid).forEach(u => {
  const gs = ctx.wordSet(u.gold, true), Ga = ctx.gridOf(u, W.default_a, NL), Gb = ctx.gridOf(u, W.default_b, NL), np = u.grid.pos.length;
  let best = null;
  [Ga, Gb].forEach(G => { if (!G) return; for (let p = 0; p < np; p++) for (let l = 0; l < NL; l++) for (let r = 0; r < 10; r++) { const t = ctx.gridTok(G, p, l, r); if (t != null && ctx.overlaps(t, gs) && (!best || r + 1 < best.r || (r + 1 === best.r && p > best.p))) best = { r: r + 1, p }; } });
  dpN++; if (ctx.defaultPos(Ga, Gb, gs, np) === (best ? best.p : np - 1)) dpOk++;
});
eq(dpOk, dpN, `WSB default position = best-ranked gold (else last), ${dpN} units`);
ok(!ctx.overlaps(" the", ctx.wordSet(["the reason of the law"], true)) && ctx.overlaps(" law", ctx.wordSet(["the reason of the law"], true)) && ctx.overlaps("7", ctx.wordSet(["7"], true)), "gold marks skip stop words, keep single digits");

// ---------- mp1 additions: broken-judging rule (WSB) and new probes lenses ----------
const unsum = JSON.parse(py(["-"], `
import json, os
root = "${R}/runs/wsb/openai_gpt-6-luna"; fams = ${JSON.stringify(ARMS_FAMS())}
out = {}
for a in ${JSON.stringify(W.sel.map(x => x.slug))}:
    n = 0
    for f in fams:
        p = os.path.join(root, a, f, "results.json")
        if os.path.exists(p):
            n += int(((json.load(open(p)).get("numbers") or {}).get("extras") or {}).get("summary", {}).get("n_items_unsummarized") or 0)
    out[a] = n
print(json.dumps(out))
`));
function ARMS_FAMS() { return JSON.parse(fs.readFileSync(path.join(R, "scripts/viz/arms.json"), "utf8")).families; }
const brokenRuns = Object.keys(unsum).filter(a => unsum[a] > 0).sort();
eq(brokenRuns, ["jpp_A1_L5", "jpp_P1_L5"], "WSB: broken judgings found from results.json (n_items_unsummarized > 0 in a scored family)");
eq(W.left_out.map(x => x.run).sort(), brokenRuns, "WSB: left_out = broken judgings");
W.left_out.forEach(x => eq(x.unsum, unsum[x.run], `WSB: ${x.run} unsummarized count`));
eq([unsum.jpp_A1_L5, unsum.jpp_P1_L5], [102, 77], "WSB: A1 52+50, P1 9+61+7 items without a summary");
ok(W.lenses.every(l => l.runs.every(r => !brokenRuns.includes(r))), "WSB: no broken judging counts in any lens score");
brokenRuns.forEach(r => ok(W.cat_scores[r].all[0] == null, `WSB: ${r} has no overall score`));
ok(W.sel.filter(x => brokenRuns.includes(x.slug)).every(x => /summaries missing/.test(x.name)), "WSB: broken judgings marked in the pickers");
const lA1 = W.lenses.find(l => l.slug === "jpp_A1"), lP1 = W.lenses.find(l => l.slug === "jpp_P1");
ok(lA1.v == null && lA1.dots.length === 0 && lA1.left_out.length === 1, "WSB: uncentred A-lens: no valid judging, readouts kept");
ok(W.items.some(u => u.grid && u.grid.arm.jpp_A1_L5 != null), "WSB: uncentred A-lens readouts still viewable");
eq(lP1.name, "J++ + A-lens with learned centring", "WSB: learned-centring lens name");
eq(lP1.runs, ["jpp_P1r2_L5", "jpp_P1r3_L5"], "WSB: learned centring scored on judgings 2 and 3");
near(lP1.dots[0], 0.1034, "WSB: learned centring judging 2 = 0.1034", 5e-5);
near(lP1.dots[1], 0.0926, "WSB: learned centring judging 3 = 0.0926", 5e-5);
near(lP1.v, 0.098, "WSB: learned centring mean 0.098", 5e-4);
near(lj.v, 0.106, "WSB: J++ mean 0.106", 5e-4);
near(la.v, 0.1155, "WSB: read-time centred mean 0.1155 (~0.116)", 5e-5);
ok(W.items.some(u => u.grid && u.grid.arm.jpp_P1r2_L5 != null), "WSB: learned-centring readouts in the grids");
// probes: the seven new lenses, values = runs/mp1/table_9b.md
const MP1 = {
  jpp_a_lens_mp1_v0_u98k_lam1: ["J++ + A-lens, equal weight", 108, 131],
  a_lens_mp1_v2_uncentred_98k_x5: ["A-lens, trained at 5 positions", 112, 131],
  jpp_a_lens_mp1_v2_uncentred_98k_x5_lam1: ["J++ + A-lens trained at 5 positions, equal weight", 110, 131],
  a_lens_mp1_v3_half_centred_98k_x5: ["A-lens, half-centred", 108, 138],
  jpp_a_lens_mp1_v3_half_centred_98k_x5_lam1: ["J++ + half-centred A-lens, equal weight", 109, 129],
  a_lens_mp1_v4_centred_98k_x5: ["A-lens, fully centred", 101, 128],
  jpp_a_lens_mp1_v4_centred_98k_x5_lam1: ["J++ + fully centred A-lens, equal weight", 103, 127],
  jpp_a_lens_u_ce_98k: ["J++ + A-lens, fitted weight 0.5", 106, 124],
};
Object.keys(MP1).forEach(sl => {
  const [nm, v1, v2] = MP1[sl];
  [[P1, v1, 121], [P2, v2, 150]].forEach(([S, k, n]) => {
    const l = S.lenses.find(x => x.slug === sl);
    ok(l && l.name === nm, `probes ${S.id}: ${nm} present`);
    eq(pyProbes[S.id][sl] && pyProbes[S.id][sl].all, [k, n], `probes ${S.id}: ${nm} found ${k}/${n} (table_9b.md)`);
    if (l) near(l.v, k / n, `probes ${S.id}: ${nm} bar = ${k}/${n}`);
  });
});
eq(P2.lenses.find(l => l.slug === "jpp_a_lens_u_ce_98k").lam, 0.5, "probes: fitted-weight J++ + A-lens has lam 0.5");
[P1, P2].forEach(S => {
  ok(!S.lenses.some(l => /decoy|q8|lc1|fitlam|v1_ph1u|v2_v4|ph1/.test(l.slug)), `probes ${S.id}: no decoy / q8 / skipped mp1 / ph1 lenses`);
  const order = S.lenses.map(l => l.slug), ix = s => order.indexOf(s);
  ok(ix("j_lens") === 0 && ix("jpp") === 1 && ix("a_lens_mp1_v4_centred_98k_x5") < ix("jpp_a_lens_u_ce_98k") && ix("jpp_a_lens_u_ce_98k") < ix("jpp_a_lens_mp1_v0_u98k_lam1"), `probes ${S.id}: picker order J-lens, J++, A-lens alone, J++ + A-lens`);
  eq(S.lenses.length, 16, `probes ${S.id}: 16 curated lenses`);
});

// sizes
const sizes = ["index.html", "data/wsb.json", "data/test.json", "data/probes.json"].map(f => fs.statSync(path.join(VIZ, f)).size);
ok(sizes.reduce((s, x) => s + x, 0) < 16e6, `page + data < 16 MB (${(sizes.reduce((s, x) => s + x, 0) / 1e6).toFixed(2)} MB)`);

// ---------- 4. stub-DOM smoke test ----------
const SELECTS = /^(lensA|lensB|fCat)$/;
function makeDom() {
  const els = {};
  class El {
    constructor(id) { this.id = id; this._html = ""; this.hidden = false; this.disabled = false; this.title = ""; this.attrs = {}; this.listeners = {}; this.value = ""; this.textContent = ""; this.dataset = {}; this.parentNode = null; this.classList = { contains: () => false }; this.scrolled = 0; }
    set innerHTML(h) { this._html = h; if (SELECTS.test(this.id)) { this._opts = [...h.matchAll(/<option value="([^"]*)"/g)].map(x => x[1]); this.value = this._opts[0] || ""; } }
    get innerHTML() { return this._html; }
    setAttribute(k, v) { this.attrs[k] = String(v); }
    getAttribute(k) { return this.attrs[k]; }
    addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); }
    fire(t, ev) { (this.listeners[t] || []).forEach(f => f(ev || { target: this, preventDefault() {}, stopPropagation() {} })); }
    focus() {}
    scrollIntoView() { this.scrolled++; }
    closest() { return null; }
  }
  ids.forEach(id => { els[id] = new El(id); });
  els.topK.value = "5";
  const tabs = new El("tabs");
  ["tab-wsb", "tab-test", "tab-probes"].forEach(t => { els[t].parentNode = tabs; });
  els.setRow.hidden = true;
  const docL = {};
  const doc = { getElementById: id => els[id] || null, querySelector: () => null, addEventListener(t, f) { (docL[t] = docL[t] || []).push(f); } };
  doc.key = (key, shift, target) => (docL.keydown || []).forEach(f => f({ key, shiftKey: !!shift, target: target || { tagName: "BODY", getAttribute: () => null }, preventDefault() {} }));
  return { els, doc };
}
function smoke(startHash) {
  const { els, doc } = makeDom();
  const win = { listeners: {}, addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); } };
  const loc = { hash: startHash };
  const sb = {
    document: doc, window: win, location: loc, console,
    history: { replaceState(a, b, h) { loc.hash = h; } },
    localStorage: { getItem() { throw new Error("blocked"); }, setItem() { throw new Error("blocked"); } },
    fetch: u => Promise.resolve().then(() => { const p = path.join(VIZ, u); return { ok: fs.existsSync(p), status: fs.existsSync(p) ? 200 : 404, json: () => Promise.resolve(JSON.parse(fs.readFileSync(p, "utf8"))) }; }),
  };
  vm.createContext(sb);
  scripts.forEach(s => vm.runInContext(s, sb));
  return { els, loc, doc };
}
// a click whose target.closest(sel) answers per selector: {button: data, "tr[data-cat]": {dataset: {cat}}, "td[data-c]": ...}
const click = (el, m) => el.fire("click", { target: { closest: sel => { const k = Object.keys(m).find(x => sel.indexOf(x) === 0); return k ? m[k] : null; } } });
const btn = data => ({ button: Object.assign({ dataset: data }, data.id ? { id: data.id } : {}) });
const counter = E => E.exCount.textContent;
const big = E => { const o = {}; [...E.h2hBig.innerHTML.matchAll(/data-c="(\w+)"[^>]*><b>(\d+)<\/b>/g)].forEach(m => { o[m[1]] = +m[2]; }); return o; };
const unesc = x => x.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
// grid rows of one lens in the card: [[{t, c}] per rank]
function gridRows(E, who) {
  return [...E.card.innerHTML.matchAll(new RegExp('<tr data-who="' + who + '"><td class="rk">\\d+</td>([\\s\\S]*?)</tr>', "g"))]
    .map(m => [...m[1].matchAll(/<td(?: title="[^"]*")?>(?:<span class="([^"]*)">([\s\S]*?)<\/span>)?<\/td>/g)].map(c => c[2] == null ? null : { c: c[1], t: unesc(c[2]) }));
}
const curId = E => (E.card.innerHTML.match(/<div class="card" data-id="([^"]*)"/) || [])[1];
(async () => {
  const flush = () => new Promise(r => setTimeout(r, 30));
  let s = smoke(""); await flush(); await flush();
  let E = s.els;
  // ---- WSB ----
  eq(E.pane.attrs["aria-labelledby"], "tab-wsb", "WSB tab by default");
  eq([E.lensA.value, E.lensB.value], ["jpp_L5", "jpp_A4_L5"], "WSB defaults: J++ vs centred A-lens (strongest)");
  ok(/task families/.test(E.note.textContent) && /Qwen3\.6-27B/.test(E.note.textContent) && /judge/.test(E.note.textContent), "WSB: one-line description (what, model, how scored)");
  eq(E.lensA._opts.length, 17, "WSB: 17 judged runs selectable (decoy arm removed; 3 learned-centring judgings added)");
  ok(/2 judgings left out: summaries missing for 179 items\./.test(E.scoresNote.textContent), "WSB: left-out judgings noted under Scores");
  eq((E.scores.innerHTML.match(/no valid judging/g) || []).length, 1, "WSB: one lens (uncentred probability A-lens) shows 'no valid judging'");
  eq((E.scores.innerHTML.match(/class="srow/g) || []).length, W.lenses.length + 1, "WSB: one score row per lens + axis");
  eq((E.scores.innerHTML.match(/class="dot on"/g) || []).length, 2, "WSB: A and B judgings filled");
  let h = ctx.h2h(W, "jpp_L5", "jpp_A4_L5").all;
  eq(big(E), { a: h.a, b: h.b, both: h.both, neither: h.neither }, "WSB head-to-head: four big counts");
  eq((E.h2hTable.innerHTML.match(/<tr class="click/g) || []).length, W.cats.length, "WSB: head-to-head row per family");
  eq((E.catTable.innerHTML.match(/<tbody>[\s\S]*/)[0].match(/<tr/g) || []).length, W.cats.length + 1, "WSB: category table row per family + all");
  eq((E.catTable.innerHTML.match(/<th class="ln/g) || []).length, 17, "WSB: category table column per judged run");
  eq(counter(E), "1 / " + W.items.length, "WSB: deck = every sampled unit, one at a time");
  eq((E.card.innerHTML.match(/<div class="card"/g) || []).length, 1, "WSB: exactly one example shown");
  ok(E.exPrev.disabled && !E.exNext.disabled, "WSB: ← disabled on the first example");
  eq(curId(E), W.items[0].id, "WSB: first example first");
  E.exNext.fire("click");
  eq([counter(E), curId(E)], ["2 / " + W.items.length, W.items[1].id], "→ button: next example");
  s.doc.key("ArrowRight");
  eq([counter(E), curId(E)], ["3 / " + W.items.length, W.items[2].id], "ArrowRight key: next example");
  s.doc.key("ArrowLeft");
  eq(curId(E), W.items[1].id, "ArrowLeft key: previous example");
  s.doc.key("ArrowRight", false, { tagName: "SELECT", getAttribute: () => null });
  eq(curId(E), W.items[1].id, "arrow keys ignored inside a select");
  E.exPrev.fire("click");
  eq(curId(E), W.items[0].id, "← button: previous example");
  // grid of the current example vs the data, default position
  const checkWsbCard = (label) => {
    const u = W.items.find(x => x.id === curId(E)), a = E.lensA.value, b = E.lensB.value, k = +E.topK.value;
    const Ga = ctx.gridOf(u, a, NL), Gb = ctx.gridOf(u, b, NL), gs = ctx.wordSet(u.gold, true);
    const pi = ctx.defaultPos(Ga, Gb, gs, u.grid.pos.length);
    const posTxt = (E.card.innerHTML.match(/<b class="mono" id="posCur">([^<]*)<\/b>/) || [])[1];
    eq(posTxt && unesc(posTxt), u.grid.pos[pi] + " · " + ctx.showTok(u.grid.tok[pi]), `${label}: default position = best-ranked gold (else last)`);
    [["A", Ga], ["B", Gb]].forEach(([w, G]) => {
      const rows = gridRows(E, w);
      eq(rows.length, G ? k : 0, `${label}: ${w} grid has ${k} rank rows`);
      const want = []; for (let r = 0; r < k; r++) want.push(W.layers.map((L, l) => { const t = ctx.gridTok(G, pi, l, r); return t == null ? null : ctx.showTok(t); }));
      eq(rows.map(r => r.map(c => c && c.t)), want, `${label}: ${w} grid cells = data (columns = layers, rows = ranks)`);
      ok(rows.every((r, ri) => r.every((c, l) => !c || (/hit/.test(c.c) === ctx.overlaps(ctx.gridTok(G, pi, l, ri), gs)))), `${label}: ${w} gold tokens highlighted`);
    });
    return u;
  };
  checkWsbCard("WSB first example");
  // find a unit where the gold appears, go there with the arrows
  const ji = W.items.findIndex(u => u.grid && ctx.gridBest(ctx.gridOf(u, "jpp_L5", NL), ctx.wordSet(u.gold, true)));
  for (let q = 0; q < ji; q++) E.exNext.fire("click");
  eq(counter(E), (ji + 1) + " / " + W.items.length, "→ reaches example " + (ji + 1));
  let u0 = checkWsbCard("WSB gold example");
  ok(/class="t hit"/.test(E.card.innerHTML), "WSB: a gold token is highlighted");
  ok(/judge: <span class="badge/.test(E.card.innerHTML) && /what the judge read/.test(E.card.innerHTML), "WSB: judge verdict + what the judge read");
  E.topK.value = "10"; E.topK.fire("change");
  checkWsbCard("WSB top 10");
  // position picker
  const before = (E.card.innerHTML.match(/id="posCur">([^<]*)</) || [])[1];
  const pi0 = u0.grid.pos.map(String).indexOf(unesc(before).split(" · ")[0]);
  click(E.card, btn({ id: pi0 > 0 ? "posPrev" : "posNext" }));
  const after = (E.card.innerHTML.match(/id="posCur">([^<]*)</) || [])[1];
  eq(unesc(after).split(" · ")[0], String(u0.grid.pos[pi0 > 0 ? pi0 - 1 : pi0 + 1]), "WSB: position ← / → moves one position");
  const rowsAt = gridRows(E, "A"), pNew = pi0 > 0 ? pi0 - 1 : pi0 + 1;
  eq(rowsAt.map(r => r.map(c => c && c.t)), [...Array(10).keys()].map(r => W.layers.map((L, l) => { const t = ctx.gridTok(ctx.gridOf(u0, "jpp_L5", NL), pNew, l, r); return t == null ? null : ctx.showTok(t); })), "WSB: grid follows the picked position");
  click(E.card, btn({ p: "0" }));
  ok(new RegExp('id="posCur">' + u0.grid.pos[0] + " ").test(E.card.innerHTML), "WSB: clicking a token picks that position");
  s.doc.key("ArrowRight", true);
  ok(new RegExp('id="posCur">' + u0.grid.pos[1] + " ").test(E.card.innerHTML), "WSB: shift+ArrowRight moves the position");
  eq(curId(E), u0.id, "shift+arrow keeps the example");
  E.topK.value = "5"; E.topK.fire("change");
  // big counts filter the deck
  click(E.h2hBig, btn({ c: "b" }));
  const deckB = ctx.filterItems(W, "jpp_L5", "jpp_A4_L5", { cls: "b", cat: "all" });
  eq(counter(E), "1 / " + deckB.length, "WSB: clicking 'B only' count sets the deck");
  ok(/id="f-b" data-c="b" aria-pressed="true"/.test(E.fChips.innerHTML) && /id="big-b" data-c="b" aria-pressed="true"/.test(E.h2hBig.innerHTML), "WSB: B only shown as selected");
  ok(E.ex.scrolled > 0, "WSB: clicking a count scrolls to the examples");
  eq(curId(E), deckB[0].id, "filter change goes to the first example");
  ok(/class="tag strong">B only/.test(E.card.innerHTML), "WSB: card tagged B only");
  click(E.fChips, btn({ c: "all" }));
  // category row click filters the deck
  click(E.h2hTable, { "tr[data-cat]": { dataset: { cat: "conjunctive_association" } } });
  eq([E.fCat.value, counter(E)], ["conjunctive_association", "1 / 3"], "WSB: head-to-head row click filters by family (zero family: 3 units)");
  ok(/not run/.test(E.card.innerHTML), "WSB: arm not run on a zero family is labelled");
  click(E.h2hTable, { "tr[data-cat]": { dataset: { cat: "poetry" } }, "td[data-c]": { dataset: { c: "neither" } } });
  eq([E.fCat.value, counter(E)], ["poetry", "1 / " + ctx.filterItems(W, "jpp_L5", "jpp_A4_L5", { cls: "neither", cat: "poetry" }).length], "WSB: clicking a count cell filters family and outcome");
  click(E.catTable, { "tr[data-cat]": { dataset: { cat: "nyt_connections" } } });
  ok(/not republished/.test(E.card.innerHTML) && !/<table class="grid"/.test(E.card.innerHTML), "WSB: NYT units render redacted, no readouts");
  eq(E.fCat.value, "nyt_connections", "category table row click filters");
  E.fCat.value = "all"; E.fCat.fire("change");
  E.lensB.value = "jpp_rep2_L5"; E.lensB.fire("change");
  ok((E.scores.innerHTML.match(/class="dot on"/g) || []).length === 2 && /<b>AB<\/b>/.test(E.scores.innerHTML), "WSB: two judgings of J++ as A and B");
  // ---- test tab ----
  E["tab-test"].fire("click"); await flush(); await flush();
  eq(s.loc.hash, "#test", "hash #test");
  eq(E.pane.attrs["aria-labelledby"], "tab-test", "test tab selected");
  eq([E.lensA.value, E.lensB.value], [T.default_a, T.default_b], "test defaults (J++ vs strongest A-lens arm)");
  ok(/153 prompts/.test(E.note.textContent) && /Qwen3\.5-9B/.test(E.note.textContent) && /pass@10/.test(E.note.textContent), "test: one-line description");
  eq((E.scores.innerHTML.match(/class="ci"/g) || []).length, 4, "test: CI whisker per lens");
  eq((E.scores.innerHTML.match(/reg \d/g) || []).length, 2, "test: registered value shown for J-lens and J++");
  h = ctx.h2h(T, T.default_a, T.default_b).all;
  eq(big(E), { a: h.a, b: h.b, both: h.both, neither: h.neither }, "test head-to-head counts");
  eq(counter(E), "1 / " + T.items.length, "test: deck = every unit");
  const checkDump = (S, label) => {
    const it = S.items.find(x => x.id === curId(E)), k = +E.topK.value;
    [["A", E.lensA.value], ["B", E.lensB.value]].forEach(([w, slug]) => {
      const e = S.views[slug][it.id], rows = gridRows(E, w);
      const want = []; for (let r = 0; r < k; r++) want.push(S.layers.map((_, l) => { const x = ctx.dumpCell(e, l, r); return x && { c: x.c, t: ctx.showTok(x.t) }; }));
      eq(rows, want, `${label}: ${w} grid = views (columns = layers, rows = ranks, marks)`);
      const foot = (E.card.innerHTML.split('data-who="' + w + '"').slice(-1)[0].match(/<tr class="gr">([\s\S]*?)<\/tr>/) || [])[1] || "";
      eq([...foot.matchAll(/<td>([^<]*)<\/td>/g)].map(m => m[1]), e.L.map(x => x[1] == null ? "–" : String(x[1])), `${label}: ${w} gold rank per layer`);
      ok(new RegExp("<b>" + w + "</b> · " + ctx.esc(ctx.selName(S, slug)).replace(/[+()]/g, "\\$&")).test(E.card.innerHTML), `${label}: ${w} labelled with the lens`);
    });
    ok(E.card.innerHTML.indexOf(ctx.esc(it.text)) >= 0, `${label}: prompt shown`);
    return it;
  };
  checkDump(T, "test first example");
  click(E.h2hTable, { "tr[data-cat]": { dataset: { cat: "poetry" } } });
  eq(counter(E), "1 / " + T.items.filter(i => i.cat === "poetry").length, "test: head-to-head row click filters the category");
  const jt = ctx.filterItems(T, T.default_a, T.default_b, { cls: "all", cat: "poetry" }).findIndex(it => T.views[T.default_a][it.id].L.some(x => x[2].some(r => r < 5)));
  for (let q = 0; q < jt; q++) s.doc.key("ArrowRight");
  checkDump(T, "test poetry example");
  ok(/class="t hit"/.test(E.card.innerHTML), "test: accepted forms highlighted");
  ok(/found|missed/.test(E.card.innerHTML) && /at L\d+/.test(E.card.innerHTML), "test: verdict with best rank and layer");
  E.topK.value = "10"; E.topK.fire("change");
  checkDump(T, "test top 10");
  E.topK.value = "5"; E.topK.fire("change");
  // ---- probes tab, set switch ----
  E["tab-probes"].fire("click"); await flush(); await flush();
  ok(!E.setRow.hidden && /set-v1/.test(E.setSw.innerHTML), "probes: set switch shown");
  eq(E.lensA._opts.length, P2.sel.length, "probes v2: every curated lens selectable");
  eq([E.lensA.value, E.lensB.value], [P2.default_a, P2.default_b], "probes defaults");
  eq(counter(E), "1 / 165", "probes v2: 165 probes in the deck");
  ok(/150 scored, 15 controls/.test(E.note.textContent), "probes v2: description");
  checkDump(P2, "probes v2 first");
  E.topK.value = "10"; E.topK.fire("change");
  const jp = P2.items.findIndex(it => { const e = P2.views[P2.default_a][it.id]; return e.L.some(x => x[5].length) && e.L.some(x => x[4].length && !x[2].length); });
  for (let q = 0; q < jp; q++) E.exNext.fire("click");
  checkDump(P2, "probes v2 marks example");
  ok(/class="t theme"/.test(E.card.innerHTML) && /class="t near"/.test(E.card.innerHTML), "probes: near and theme marks rendered");
  click(E.setSw, btn({ s: "v1" }));
  eq(counter(E), "1 / 121", "probes v1: 121 probes");
  ok(/not in the model's own next-token top 10/.test(E.note.textContent), "probes v1: subset stated");
  click(E.h2hBig, btn({ c: "neither" }));
  eq(counter(E), "1 / " + ctx.h2h(P1, E.lensA.value, E.lensB.value).all.neither, "probes v1: neither count = deck size");
  E["tab-wsb"].fire("click"); await flush();
  ok(E.setRow.hidden, "set switch hidden outside probes");
  eq(counter(E), "1 / " + W.items.length, "tab switch resets the filters");
  // start on #probes / #test
  s = smoke("#probes"); await flush(); await flush();
  eq(s.els.pane.attrs["aria-labelledby"], "tab-probes", "#probes opens the probes tab");
  ok(/<table class="grid"/.test(s.els.card.innerHTML), "probes tab renders when opened first");
  s = smoke("#test"); await flush(); await flush();
  eq(counter(s.els), "1 / " + T.items.length, "test tab renders when opened first");
  console.log(`${nPass} passed, ${nFail} failed`);
  process.exit(nFail ? 1 : 0);
})().catch(e => { console.log("FAIL smoke: " + (e.stack || e)); process.exit(1); });
