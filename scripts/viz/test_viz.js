// Tests for the lens visualizer (viz/index.html + data/{wsb,test,probes}.json). Run on the hub:
//   /root/node-v22.23.4-linux-x64/bin/node /workspace/o-lens-improvement/scripts/viz/test_viz.js
// 1. syntax: page contract, node --check on both inline scripts, python parses every builder.
// 2. pure functions vs Python: per-category scores (build_*.py --check --dry), head-to-head counts recomputed in Python
//    from the raw qual dumps / results, WSB macros vs scripts/wsb/noise.py, unit outcomes vs the benchmark's
//    wsbench.fast.units (via build_wsb.py --check) and report.py's diff file, test-split numbers vs the registered runs.
// 3. stub-DOM smoke test: all three tabs, the probe set switch, A/B, filters, item expand, hash.
// Not tested: real browser layout / CSS rendering, focus styles, dark mode, 400px reflow.
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm"), cp = require("child_process");
const R = "/workspace/o-lens-improvement", VIZ = "/workspace/fleet/projects/o-lens/viz";
const NODE = process.execPath, TMP = "/root/.claude/jobs/7d53b276/tmp";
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
ok((html.match(/--barm:/g) || []).length === 1 && !/prefers-color-scheme: dark/.test(html), "light theme only (user: white background, black serif text)");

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
const probePairs = [["v2", "jpp", "a_lens_u_ce_98k"], ["v2", "j_lens", "jpp"], ["v2", "jpp", "jpp_a_lens_decoy_u_q8"], ["v1", "jpp", "a_lens_decoy_u_q8"], ["v1", "j_lens", "jpp_a_lens_u_ce_98k"]];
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
eq(T.lenses.map(l => l.slug), ["j_lens", "jpp", "a_lens_u_ce_98k", "jpp_a_lens_u_ce_98k", "a_lens_decoy_u_q8", "jpp_a_lens_decoy_u_q8"], "test: the six lenses");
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
for a, b in [("jpp", "jpp_a_lens_u_ce_98k"), ("j_lens", "a_lens_decoy_u_q8")]:
    A, B = f(a), f(b); c = dict(a=0, b=0, both=0, neither=0)
    for k in A:
        c["both" if A[k] and B[k] else "a" if A[k] else "b" if B[k] else "neither"] += 1
    out.append(c)
print(json.dumps(out))
`)); } catch (e) { ok(false, "raw test dumps readable"); }
[["jpp", "jpp_a_lens_u_ce_98k"], ["j_lens", "a_lens_decoy_u_q8"]].forEach((p, i) => { if (!T.out[p[0]] || !T.out[p[1]]) { ok(false, "test: lens missing " + p); return; } const h = ctx.h2h(T, p[0], p[1]).all; eq({ a: h.a, b: h.b, both: h.both, neither: h.neither }, pyTH[i], `test head-to-head ${p[0]} vs ${p[1]} (page vs raw dumps)`); });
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
W.cats.forEach(c => {
  const us = W.items.filter(u => u.cat === c.key);
  ok(us.length <= (c.zero ? 3 : 20), `${c.key}: sample size ${us.length}`);
  ok(us.every(u => u.cells.length <= 3 && u.cells.every(x => Object.keys(x.by).length === Object.keys(u.arms).length)), `${c.key}: <= 3 cells, same cells for every arm`);
  ok(us.every(u => u.prompt.length <= 600 && Object.values(u.arms).every(a => a.sum.length <= 8)), `${c.key}: prompt / summary limits`);
});
const nyt = W.items.filter(u => u.cat === "nyt_connections");
ok(nyt.length > 0 && nyt.every(u => u.cells.length === 0 && Object.values(u.arms).every(a => !a.quote && !a.sum.length) && /not republished/.test(u.prompt)), "NYT text not republished");
// sizes
const sizes = ["index.html", "data/wsb.json", "data/test.json", "data/probes.json"].map(f => fs.statSync(path.join(VIZ, f)).size);
ok(sizes.reduce((s, x) => s + x, 0) < 16e6, `page + data < 16 MB (${(sizes.reduce((s, x) => s + x, 0) / 1e6).toFixed(2)} MB)`);

// ---------- 3. stub-DOM smoke test ----------
const SELECTS = /^(lensA|lensB|fCat)$/;
function makeDom() {
  const els = {};
  class El {
    constructor(id) { this.id = id; this._html = ""; this.hidden = false; this.attrs = {}; this.listeners = {}; this.value = ""; this.textContent = ""; this.dataset = {}; this.parentNode = null; this.classList = { contains: () => false }; }
    set innerHTML(h) { this._html = h; if (SELECTS.test(this.id)) { this._opts = [...h.matchAll(/<option value="([^"]*)"/g)].map(x => x[1]); this.value = this._opts[0] || ""; } }
    get innerHTML() { return this._html; }
    setAttribute(k, v) { this.attrs[k] = String(v); }
    getAttribute(k) { return this.attrs[k]; }
    addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); }
    fire(t, ev) { (this.listeners[t] || []).forEach(f => f(ev || { target: this, preventDefault() {} })); }
    focus() {}
    closest() { return null; }
  }
  ids.forEach(id => { els[id] = new El(id); });
  const tabs = new El("tabs");
  ["tab-wsb", "tab-test", "tab-probes"].forEach(t => { els[t].parentNode = tabs; });
  els.setRow.hidden = true;
  return { els, doc: { getElementById: id => els[id] || null, querySelector: () => null } };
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
  return { els, loc };
}
const nItems = E => (E.list.innerHTML.match(/<div class="item[ "]/g) || []).length;
const click = (el, data) => el.fire("click", { target: { closest: () => ({ dataset: data }) } });
const status = E => { const o = {}; [...E.h2hStatus.innerHTML.matchAll(/<b>(\d+)<\/b><span>([^<]+)<\/span>/g)].forEach(m => { o[m[2]] = +m[1]; }); return o; };
(async () => {
  const flush = () => new Promise(r => setTimeout(r, 30));
  let s = smoke(""); await flush(); await flush();
  let E = s.els;
  eq(E.pane.attrs["aria-labelledby"], "tab-wsb", "WSB tab by default");
  eq([E.lensA.value, E.lensB.value], ["jpp_L5", "jpp_A4_L5"], "WSB defaults: J++ vs centred A-lens");
  eq(E.lensA._opts.length, 15, "WSB: 15 judged runs selectable");
  eq((E.scores.innerHTML.match(/class="srow/g) || []).length, W.lenses.length + 1, "WSB: one score row per lens + axis");
  eq((E.scores.innerHTML.match(/class="dot/g) || []).length, 9, "WSB: 9 judging dots");
  eq((E.scores.innerHTML.match(/class="dot on"/g) || []).length, 2, "WSB: A and B judgings filled");
  let h = ctx.h2h(W, "jpp_L5", "jpp_A4_L5").all;
  eq(status(E), Object.assign({ "A only": h.a, "B only": h.b, both: h.both, neither: h.neither }, h.other ? { other: h.other } : {}, { units: h.n }), "WSB head-to-head tiles");
  eq((E.h2hTable.innerHTML.match(/<tr class="click/g) || []).length, W.cats.length, "WSB: head-to-head row per family");
  eq((E.catTable.innerHTML.match(/<tbody>[\s\S]*/)[0].match(/<tr/g) || []).length, 15, "WSB: category table row per judged run");
  eq(nItems(E), W.items.length, "WSB: every sampled unit listed");
  click(E.fChips, { c: "b" });
  eq(nItems(E), ctx.filterItems(W, "jpp_L5", "jpp_A4_L5", { cls: "b", cat: "all" }).length, "WSB: B only filter");
  E.fCat.value = "conjunctive_association"; E.fCat.fire("change");
  click(E.fChips, { c: "all" });
  eq(nItems(E), 3, "WSB: zero family has 3 units");
  ok(/not run/.test(E.list.innerHTML), "WSB: arm not run on a zero family is labelled");
  E.fCat.value = "nyt_connections"; E.fCat.fire("change");
  ok(/not republished/.test(E.list.innerHTML), "WSB: NYT units render redacted");
  E.lensB.value = "jpp_rep2_L5"; E.lensB.fire("change");
  ok((E.scores.innerHTML.match(/class="dot on"/g) || []).length === 2 && /<b>AB<\/b>/.test(E.scores.innerHTML), "WSB: two judgings of J++ as A and B");
  // test tab
  E["tab-test"].fire("click"); await flush(); await flush();
  eq(s.loc.hash, "#test", "hash #test");
  eq(E.pane.attrs["aria-labelledby"], "tab-test", "test tab selected");
  eq([E.lensA.value, E.lensB.value], [T.default_a, T.default_b], "test defaults");
  eq((E.scores.innerHTML.match(/class="ci"/g) || []).length, 6, "test: CI whisker per lens");
  eq((E.scores.innerHTML.match(/reg \d/g) || []).length, 2, "test: registered value shown for J-lens and J++");
  h = ctx.h2h(T, T.default_a, T.default_b).all;
  eq(status(E)["A only"], h.a, "test head-to-head tile");
  eq(nItems(E), T.items.length, "test: every unit listed");
  click(E.h2hTable, { c: "poetry" });
  eq(nItems(E), T.items.filter(i => i.cat === "poetry").length, "test: head-to-head row click filters the category");
  click(E.list, { id: T.items.find(i => i.cat === "poetry").id });
  ok(/class="layers"/.test(E.list.innerHTML) && (E.list.innerHTML.match(/class="lrow/g) || []).length === T.layers.length, "test: click shows every layer for A and B");
  ok(/class="t hit/.test(E.list.innerHTML), "test: accepted forms highlighted");
  // probes tab, set switch
  E["tab-probes"].fire("click"); await flush(); await flush();
  ok(!E.setRow.hidden && /set-v1/.test(E.setSw.innerHTML), "probes: set switch shown");
  eq(E.lensA._opts.length, P2.sel.length, "probes v2: every curated lens selectable");
  eq(nItems(E), 165, "probes v2: 165 probes listed");
  ok(/class="t theme"/.test(E.list.innerHTML) && /class="t near"/.test(E.list.innerHTML), "probes: near and theme marks rendered");
  click(E.setSw, { s: "v1" });
  eq(nItems(E), 121, "probes v1: 121 probes listed");
  ok(/not in the model's own next-token top 10/.test(E.note.textContent), "probes v1: subset stated");
  click(E.fChips, { c: "neither" });
  eq(nItems(E), ctx.h2h(P1, E.lensA.value, E.lensB.value).all.neither, "probes v1: neither filter");
  E["tab-wsb"].fire("click"); await flush();
  ok(E.setRow.hidden, "set switch hidden outside probes");
  // start on #probes
  s = smoke("#probes"); await flush(); await flush();
  eq(s.els.pane.attrs["aria-labelledby"], "tab-probes", "#probes opens the probes tab");
  ok(nItems(s.els) > 0, "probes tab renders when opened first");
  s = smoke("#test"); await flush(); await flush();
  ok(nItems(s.els) === T.items.length, "test tab renders when opened first");
  console.log(`${nPass} passed, ${nFail} failed`);
  process.exit(nFail ? 1 : 0);
})().catch(e => { console.log("FAIL smoke: " + (e.stack || e)); process.exit(1); });
