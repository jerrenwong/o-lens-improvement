// Tests for the lens visualizer (viz/index.html + data). Run on the hub:
//   /root/node-v22.23.4-linux-x64/bin/node /workspace/o-lens-improvement/scripts/viz/test_viz.js
// 1. syntax: node --check on both inline scripts; python py_compile on the builders.
// 2. pure functions vs Python: found counts per lens and kind (build_probes.py --check --dry), improved / worsened
//    for several lens pairs (recomputed in Python from the raw qual dumps), unit outcome counts per family and arm
//    (build_wsb.py --check --dry, from the pod's wsbench.fast.units), sampled-unit classes, and agreement with
//    report.py's diff file (compare_5L_U_diff_units.jsonl).
// 3. stub-DOM smoke test: both tabs load with a fetch that reads the data files; filters, tab switch, hash.
// Not tested: real browser layout / CSS rendering, focus styles, dark mode, 400px reflow.
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm"), cp = require("child_process");
const R = "/workspace/o-lens-improvement", VIZ = "/workspace/fleet/projects/o-lens/viz";
const NODE = process.execPath, CACHE = path.join(R, "scripts/viz/cache");
let nFail = 0, nPass = 0;
function ok(cond, msg) { if (cond) nPass++; else { nFail++; console.log("FAIL " + msg); } }
function eq(a, b, msg) { const x = JSON.stringify(a), y = JSON.stringify(b); ok(x === y, msg + (x === y ? "" : `\n   got      ${x}\n   expected ${y}`)); }
function py(args, input) { return cp.execFileSync("python3", args, { input: input, encoding: "utf8", maxBuffer: 1 << 26, stdio: ["pipe", "pipe", "ignore"] }); }

// ---------- 1. syntax ----------
const html = fs.readFileSync(path.join(VIZ, "index.html"), "utf8");
ok(html.startsWith("<title>Lens Visualizer</title>\n<meta name=\"claude:viewport-fit-sides\" content=\"cover\">\n<style>"), "page starts with title, meta, style");
ok(!/<!doctype|<html[\s>]|<head[\s>]|<body[\s>]/i.test(html), "no doctype/html/head/body tags");
ok(!/<script[^>]+src=|<link[^>]+href=|@import|url\(http/i.test(html), "no external scripts/styles");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
eq(scripts.length, 2, "two inline scripts");
scripts.forEach((s, i) => {
  const f = path.join(CACHE, `_check_${i}.js`);
  fs.writeFileSync(f, s);
  let good = true;
  try { cp.execFileSync(NODE, ["--check", f], { stdio: "pipe" }); } catch (e) { good = false; console.log(String(e.stderr)); }
  ok(good, `node --check inline script ${i}`);
  fs.unlinkSync(f);
});
["build_probes.py", "build_wsb.py", "pod_units.py"].forEach(f => {
  let good = true;
  try { py(["-c", `import ast,sys; ast.parse(open(${JSON.stringify(path.join(R, "scripts/viz", f))}).read())`]); } catch (e) { good = false; }
  ok(good, `python parses ${f}`);
});
// every form control has an id; ids unique
const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
eq(ids.length, new Set(ids).size, "static ids unique");
ok([...html.matchAll(/<(select|input|textarea)\b([^>]*)>/g)].every(m => /\sid="/.test(m[2])), "static form controls have ids");

// ---------- 2. pure functions vs Python ----------
const pure = html.match(/\/\/ BEGIN PURE[\s\S]*?\/\/ END PURE/)[0];
const ctx = {}; vm.createContext(ctx); vm.runInContext(pure, ctx);
const P = JSON.parse(fs.readFileSync(path.join(VIZ, "data/probes.json"), "utf8"));
const W = JSON.parse(fs.readFileSync(path.join(VIZ, "data/wsb.json"), "utf8"));

const pyKinds = JSON.parse(py([path.join(R, "scripts/viz/build_probes.py"), "--check", "--dry"]).trim().split("\n").pop());
eq(ctx.kindTable(P), pyKinds, "found counts per lens and kind (page vs build_probes.py)");
eq(pyKinds["a_lens_u_ce_98k"].all, [134, 150], "A-lens (unstated) found 134 of 150 (card)");
eq(pyKinds["jpp"].all, [88, 150], "J++ found 88 of 150 (card)");

const pairs = [["jpp", "a_lens_u_ce_98k"], ["j_lens", "jpp"], ["jpp", "jpp_a_lens_u_ce_98k"], ["a_lens_u_ce_98k", "9b_jpp_elicited_jpp_rules_thatis_s1t3_n256"]];
const pyPairs = JSON.parse(py(["-"], `
import json, sys
sys.path.insert(0, "${R}/scripts/qual")
import qualfmt
D = "${R}/runs/qual/9b_v2/"
pairs = ${JSON.stringify(pairs)}
probes = {p["id"]: p for p in json.load(open("${R}/probes/probes_v2.json"))["probes"]}
out = []
for a, b in pairs:
    A = {i["id"]: i for i in qualfmt.load(D + a + ".json")["items"]}
    B = {i["id"]: i for i in qualfmt.load(D + b + ".json")["items"]}
    c = dict(n=0, foundA=0, foundB=0, improved=0, worsened=0)
    for pid, p in probes.items():
        if not p.get("accepted"):
            continue
        fa, fb = qualfmt.hit(A[pid]["best_rank"], 10), qualfmt.hit(B[pid]["best_rank"], 10)
        c["n"] += 1; c["foundA"] += fa; c["foundB"] += fb
        c["improved"] += fb and not fa; c["worsened"] += fa and not fb
    out.append(c)
print(json.dumps(out))
`));
pairs.forEach((p, i) => {
  const c = ctx.pCounts(ctx.pairRows(P, p[0], p[1]));
  eq({ n: c.n, foundA: c.foundA, foundB: c.foundB, improved: c.improved, worsened: c.worsened }, pyPairs[i], `improved/worsened ${p[0]} -> ${p[1]}`);
});
const rowsAll = ctx.pairRows(P, "jpp", "a_lens_u_ce_98k");
eq(ctx.pFilter(rowsAll, { cls: "all", kind: "control", diff: "all" }).length, 15, "15 controls");
eq(ctx.pFilter(rowsAll, { cls: "improved", kind: "all", diff: "all" }).length, ctx.pCounts(rowsAll).improved, "filter improved = count");
// theme marks: every th index points at a near_wrong word (normalised)
let thOk = true, thN = 0;
// qualfmt.normal_form: strip, drop one leading marker, lower, drop one trailing "s" when >= 3 letters remain
const nf = t => { let s = t.trim().replace(/^[_\u2581\u0120]/, "").toLowerCase(); if (s.endsWith("s") && [...s.slice(0, -1)].filter(c => /\p{L}/u.test(c)).length >= 3) s = s.slice(0, -1); return s; };
P.lenses.forEach(l => P.items.forEach(it => { const e = l.by_id[it.id]; if (!e) return; e.L.forEach(x => x[5].forEach(i => { thN++; if (!it.theme.some(t => nf(t) === nf(x[0][i]))) thOk = false; })); }));
ok(thOk && thN > 0, `theme marks point at near_wrong words (${thN} marks)`);
ok(P.lenses.every(l => Object.values(l.by_id).every(e => e.L.every(x => x[0].length <= 10 && x[2].every(i => i < 10)))), "top-10 kept per layer");

const pyUnits = JSON.parse(py([path.join(R, "scripts/viz/build_wsb.py"), "--check", "--dry"]).trim().split("\n").pop());
W.families.forEach(f => Object.keys(pyUnits[f.family]).forEach(arm => {
  const r = ctx.famRow(f, arm), c = pyUnits[f.family][arm];
  eq([r.pass, r.decided, r.undecided], [c.pass, c.pass + c.fail, c.undecided], `unit outcomes ${f.family} / ${arm}`);
}));
// known values (compare_5L_U.md): moral J++ 16/98, introspection J++ 31/124, chain J++ 1 undecided
eq(ctx.famRow(W.families.find(f => f.family === "moral_rationale"), "jpp_L5").pass, 16, "moral_rationale J++ 16 passes");
eq(ctx.famRow(W.families.find(f => f.family === "introspection"), "jpp_L5").pass, 31, "introspection J++ 31 passes");
eq(ctx.famRow(W.families.find(f => f.family === "chain_intermediates"), "jpp_L5").undecided, 1, "chain_intermediates J++ 1 undecided");
// sampled classes, page vs Python
const pyCls = JSON.parse(py(["-"], `
import json
W = json.load(open("${VIZ}/data/wsb.json"))
out = {}
for f in W["families"]:
    c = {"all": len(f["units"]), "b-better": 0, "a-better": 0, "both-pass": 0, "both-fail": 0, "other": 0}
    for u in f["units"]:
        a = (u["arms"].get("jpp_L5") or {}).get("o"); b = (u["arms"].get("jpp_alensU_L5") or {}).get("o")
        k = "both-pass" if a == b == "pass" else "both-fail" if a == b == "fail" else "b-better" if (a, b) == ("fail", "pass") else "a-better" if (a, b) == ("pass", "fail") else "other"
        c[k] += 1
    out[f["family"]] = c
print(json.dumps(out))
`));
W.families.forEach(f => eq(ctx.wCounts(f.units, "jpp_L5", "jpp_alensU_L5"), pyCls[f.family], `sampled classes ${f.family}`));
// agreement with report.py's diff file (outcomes computed independently on the pod earlier)
const diff = {};
fs.readFileSync(path.join(R, "runs/wsb/openai_gpt-6-luna/compare_5L_U_diff_units.jsonl"), "utf8").split("\n").filter(Boolean)
  .forEach(l => { const d = JSON.parse(l); diff[d.family + "|" + d.unit] = d.outcomes; });
const armKey = { jpp_L5: "jpp", jpp_alens_L5: "jpp_alens", jpp_alensU_L5: "jpp_alensU" };
let dOk = 0, dBad = [];
W.families.forEach(f => f.units.forEach(u => {
  const d = diff[f.family + "|" + u.id];
  const os = Object.keys(u.arms).map(a => u.arms[a].o).filter(o => o === "pass" || o === "fail");
  if (d) {
    Object.keys(armKey).forEach(a => { if (u.arms[a] && d[armKey[a]] != null) { const want = d[armKey[a]] > 0 ? "pass" : "fail"; if (u.arms[a].o === want) dOk++; else dBad.push(f.family + "|" + u.id + "|" + a); } });
  } else if (!f.zero) {
    if (new Set(os).size <= 1) dOk++; else dBad.push(f.family + "|" + u.id + " not in diff file but arms differ");
  }
}));
ok(dBad.length === 0, `sampled outcomes agree with compare_5L_U_diff_units.jsonl (${dOk} checks)` + (dBad.length ? ": " + dBad.slice(0, 5).join(", ") : ""));
// sampling rules
W.families.forEach(f => {
  ok(f.units.length <= (f.zero ? 3 : 20), `${f.family}: sample size ${f.units.length}`);
  const dis = f.units.filter(u => u.group === "ref" || u.group === "others").length;
  ok(dis <= 14, `${f.family}: disagreements <= 14`);
  ok(f.units.every(u => u.cells.length <= 3 && u.cells.every(c => Object.keys(c.by).length === Object.keys(u.arms).length || f.family === "nyt_connections")), `${f.family}: <= 3 cells, same cells for every arm`);
  ok(f.units.every(u => u.prompt.length <= 600), `${f.family}: prompts <= 600 chars`);
  ok(f.units.every(u => Object.values(u.arms).every(a => a.sum.length <= 8)), `${f.family}: <= 8 summary lines`);
});
const nyt = W.families.find(f => f.family === "nyt_connections");
ok(nyt.units.every(u => u.cells.length === 0 && Object.values(u.arms).every(a => !a.quote && !a.sum.length)), "NYT text not republished");
ok(fs.statSync(path.join(VIZ, "data/wsb.json")).size < 3e6, "wsb.json < 3 MB");

// ---------- 3. stub-DOM smoke test ----------
function makeDom() {
  const els = {};
  class El {
    constructor(id) { this.id = id; this._html = ""; this.hidden = false; this.attrs = {}; this.listeners = {}; this.value = ""; this.textContent = ""; this.dataset = {}; this.parentNode = null; this.classList = { contains: () => false }; }
    set innerHTML(h) { this._html = h; const m = h.match(/<option value="([^"]*)"/); if (this.id && /^(lensA|lensB|pKind|pDiff|wFamily)$/.test(this.id)) { this._opts = [...h.matchAll(/<option value="([^"]*)"/g)].map(x => x[1]); this.value = m ? m[1] : ""; } }
    get innerHTML() { return this._html; }
    setAttribute(k, v) { this.attrs[k] = String(v); }
    getAttribute(k) { return this.attrs[k]; }
    addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); }
    fire(t, ev) { (this.listeners[t] || []).forEach(f => f(ev || { target: this, preventDefault() {} })); }
    focus() {}
    closest() { return null; }
  }
  const tabsParent = new El("tabs");
  const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
  ids.forEach(id => { els[id] = new El(id); });
  els["tab-prompts"].parentNode = tabsParent; els["tab-wsb"].parentNode = tabsParent;
  els["pane-wsb"].hidden = true;
  const doc = { getElementById: id => els[id] || null, querySelector: () => null };
  return { els, doc, tabsParent };
}
function smoke(startHash) {
  const { els, doc } = makeDom();
  const win = { listeners: {}, addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); } };
  const loc = { hash: startHash };
  const store = {};
  const sb = {
    document: doc, window: win, location: loc, console,
    history: { replaceState(a, b, h) { loc.hash = h; } },
    localStorage: { getItem() { throw new Error("blocked"); }, setItem() { throw new Error("blocked"); } },
    fetch: u => Promise.resolve().then(() => { const p = path.join(VIZ, u); return { ok: fs.existsSync(p), status: fs.existsSync(p) ? 200 : 404, json: () => Promise.resolve(JSON.parse(fs.readFileSync(p, "utf8"))) }; }),
  };
  vm.createContext(sb);
  scripts.forEach(s => vm.runInContext(s, sb));
  return { els, sb, loc, store };
}
(async () => {
  const flush = () => new Promise(r => setTimeout(r, 50));
  // start on tab A
  let s = smoke("");
  await flush(); await flush();
  const E = s.els;
  ok(!E["pane-prompts"].hidden && E["pane-wsb"].hidden, "tab A visible by default");
  eq(E.lensA.value, "jpp", "tab A default A = J++");
  eq(E.lensB.value, "a_lens_u_ce_98k", "tab A default B = strongest (A-lens unstated)");
  const nItems = (E.pList.innerHTML.match(/class="item tog"/g) || []).length;
  eq(nItems, 165, "tab A lists every prompt");
  ok(/<b>88<\/b><span>found by A/.test(E.pStatus.innerHTML) && /<b>134<\/b><span>found by B/.test(E.pStatus.innerHTML), "tab A header counts 88 / 134");
  ok(E.pKindTable.innerHTML.split("<tr").length - 2 === P.lenses.length, "kind table has a row per lens");
  ok(/class="t theme"/.test(E.pList.innerHTML) && /class="t hit/.test(E.pList.innerHTML) && /class="t near"/.test(E.pList.innerHTML), "hit, near and theme marks rendered");
  const c0 = ctx.pCounts(ctx.pairRows(P, "jpp", "a_lens_u_ce_98k"));
  E.pFilters.fire("click", { target: { closest: () => ({ dataset: { c: "worsened" } }) } });
  eq((E.pList.innerHTML.match(/class="item tog"/g) || []).length, c0.worsened, "worsened filter");
  E.pFilters.fire("click", { target: { closest: () => ({ dataset: { c: "all" } }) } });
  E.pKind.value = "implied-object"; E.pKind.fire("change");
  eq((E.pList.innerHTML.match(/class="item tog"/g) || []).length, 15, "kind filter");
  E.pKind.value = "all"; E.pKind.fire("change");
  const first = P.items[0].id;
  E.pList.fire("click", { target: { closest: () => ({ dataset: { id: first } }) } });
  ok(/class="layers"/.test(E.pList.innerHTML) && /model asked/.test(E.pList.innerHTML), "click opens all layers + model answer");
  // switch to tab B
  E["tab-wsb"].fire("click");
  ok(E["pane-prompts"].hidden && !E["pane-wsb"].hidden, "tab B visible after click");
  eq(s.loc.hash, "#wsb", "hash #wsb");
  eq(E.lensA.value, "jpp_L5", "tab B default A = J++");
  eq(E.lensB.value, "jpp_alensU_L5", "tab B default B = J++ + A-lens (unstated)");
  ok(/GPT-6 Luna/.test(E.wNote.textContent) && /5 layers/.test(E.wNote.textContent), "judge / layers line");
  eq((E.wFamTable.innerHTML.match(/<tr class="click/g) || []).length, W.families.length, "family table rows");
  const f0 = W.families[0];
  eq((E.wList.innerHTML.match(/<div class="item">/g) || []).length, f0.units.length, "tab B lists sampled units of the first family");
  E.wFilters.fire("click", { target: { closest: () => ({ dataset: { c: "b-better" } }) } });
  eq((E.wList.innerHTML.match(/<div class="item">/g) || []).length, ctx.wCounts(f0.units, "jpp_L5", "jpp_alensU_L5")["b-better"], "B better filter");
  E.wFamily.value = "conjunctive_association"; E.wFamily.fire("change");
  eq((E.wList.innerHTML.match(/<div class="item">/g) || []).length, 3, "zero family: 3 units");
  ok(/not run/.test(E.wList.innerHTML), "arm not run on a zero family is labelled");
  E.wFamily.value = "nyt_connections"; E.wFamily.fire("change");
  ok(/not republished/.test(E.wList.innerHTML), "NYT units render redacted");
  E["tab-prompts"].fire("click");
  eq(s.loc.hash, "#prompts", "hash #prompts");
  // start on #wsb
  s = smoke("#wsb");
  await flush(); await flush();
  ok(!s.els["pane-wsb"].hidden && s.els["pane-prompts"].hidden, "#wsb opens tab B");
  ok((s.els.wList.innerHTML.match(/<div class="item">/g) || []).length > 0, "tab B renders when opened first");
  console.log(`${nPass} passed, ${nFail} failed`);
  process.exit(nFail ? 1 : 0);
})().catch(e => { console.log("FAIL smoke: " + (e.stack || e)); process.exit(1); });
