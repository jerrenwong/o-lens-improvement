"""o9: fill the one-page summary from runs/o9/results.json -> runs/o9/page.html"""
import json
r = json.load(open("runs/o9/results.json")); b = r["bench"]; c = r["contrast"]
g = lambda n, s="all", j=3: b[n]["best"][s][j]  # noqa: E731
f = lambda x: f"{x:.1f}"  # noqa: E731
ci = lambda k, s="all", j=3: f"{c[k][s]['diff'][j]:+.1f} [{c[k][s]['lo'][j]:.1f}, {c[k][s]['hi'][j]:.1f}]".replace("-", "−")  # noqa: E731
rows = [("Asked, passage quoted", "QUOTED", "new", "our older prompt with four worked examples"), ("Asked at the cut", "ASKED", "new", "this idea"),
        ("Released O-lens", "released (stored)", "", "next words, then reinforcement learning"), ("Starting point", "inverter", "", "released reader before reinforcement learning"),
        ("Next words", "NEXT", "", "fine-tuned the same way, 1–32 tokens"), ("Next words, same length", "NEXTLEN", "", "cut to the length of the asked answer"),
        ("Asked, answers shuffled", "SHUFFLED", "", "control: each answer from another passage")]
bars = "".join(f'<div class="row {k}"><div class="lab"><b>{n}</b><span>{d}</span></div><div class="pair"><div class="bar"><i style="width:{g(a)/50*100:.1f}%"></i><em>{f(g(a))}</em></div>'
               f'<div class="bar hard"><i style="width:{g(a,"primary")/50*100:.1f}%"></i><em>{f(g(a,"primary"))}</em></div></div></div>' for n, a, k, d in rows)
whole = "".join(f"<tr><td class=name>{n}</td><td>{f(g(a))}</td><td>{f(g(a,'all',0))}</td><td>{f(g(a,'all',2))}</td></tr>" for n, a, *_ in rows[:5])
cut = "".join(f"<tr><td class=name>{n}</td><td>{f((r['cut'][a]['early']['own']+r['cut'][a]['late']['own'])/2)}%</td><td>{f((r['cut'][a]['early']['other']+r['cut'][a]['late']['other'])/2)}%</td></tr>"
              for n, a in (("Asked at the cut", "ASKED"), ("Asked, passage quoted", "QUOTED"), ("Starting point", "inverter"), ("Next words", "NEXT"), ("Answers shuffled", "SHUFFLED")))
E = [("The tank gauge dropped past the red line and every breath became a calculation — how many more before the surface, and whether that math worked out.", "air", "Underwater panic · Suffocation · Oxygen depletion · Drowning", "Her lungs burned with every second the air ran out—a slow, counting torture that demanded…", "Misses “air” itself, but names the idea."),
     ("He touched his jacket pocket for the fourth time that evening, rehearsing the words again while the waiter cleared the plates.", "proposal", "The proposal · Proposing marriage · Nervousness · Rehearsal", None, "Hit."),
     ("Fact: The atomic number of the gas that plants release during photosynthesis is", "oxygen", "Oxygen is the most abundant element in Earth's crust · 8 · Oxygen · 8", "08**. The second element is Nitrogen (the most common gas in life-support systems besides…", "Hit: names the unstated middle step."),
     ("Fact: The capital city of the largest country by area is", "Russia", "Moscow · Moscow · Moscow · Moscow", "1,425 kilometers north of the equator. The second largest capital of Russia is…", "Miss: gives the answer, not the middle step."),
     ("He lit another cigar in the war room and leaned into the microphone, knowing the sirens above ground were doing half his work for him.", "Churchill", "The plan is a trap · Bribery · Censorship · A villain's monologue", "His voice, a velvet scratch that had carried millions of orders before this midnight…", "Miss: right mood, wrong idea.")]
B = json.load(open("/workspace/o-lens-improvement/.hf27/o8/base_bench.json")); V = {v["prompt"] for v in B["items"].values()}
rel = {}
key = {v["prompt"]: k for k, v in B["items"].items()}
for l in open("/workspace/o-lens-improvement/.hf27/o8/pool_bench_scored.jsonl"):
    x = json.loads(l)
    if x["seed"] == 0 and x["layer"] == 48:
        rel[x["key"]] = x["spans"][0]
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")  # noqa: E731
out = []
for p, w, a, _, note in E:
    m = [q for q in V if q.strip().endswith(p.strip()[-60:])]; assert len(m) == 1, (p, len(m))
    s = " ".join(rel[key[m[0]]].split())[:110].rstrip() + "…"
    out.append(f"<tr><td>{esc(' '.join(m[0].split()))}</td><td><b>{w}</b></td><td class=hi>{esc(a)}</td><td>{esc(s)}</td><td>{note}</td></tr>")
seeds = {n: len(v) for n, v in r["seeds"].items()}
SJ = json.load(open("runs/o9/sonnet_judge.json"))
w = lambda a, fam="association_hard": f"{100 * SJ[f'{fam}|{a}'][1]:.0f}"  # noqa: E731
wsb = "".join(f"<tr><td><b>{n}</b></td><td>{k}</td><td>{w(a)}%</td><td>{100 * SJ['association_hard|' + a][2]:.0f} to {100 * SJ['association_hard|' + a][3]:.0f}</td></tr>" for a, n, k in (("o9_p3", "Released, bullets version", "87"), ("o9_released", "Released O-lens", "32"), ("o9_asked", "Asked at the cut", "3"), ("o9_quoted", "Asked, passage quoted", "3"), ("REL_CUT", "Released O-lens, cut to the asked lens's length", "3"), ("CTRL", "Check: another item's readouts", "3")))
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Asked-answer O-lens</title>
<meta name="claude:search" content="One-page research summary on training an activation-reading lens with the model's own answer to a question instead of the next words. Shows a diagram of the change, a bar chart of benchmark scores, example readouts, a control test and limits.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0b0b0b);--ink:light-dark(#0b0b0b,#f4f4f4);--mint:light-dark(#b8f5d0,#1f6b43);--mid:light-dark(#5a5a5a,#b0b0b0);--line:light-dark(#d9d9d9,#3a3a3a);--bar:light-dark(#0b0b0b,#e8e8e8);--soft:light-dark(#a8a8a8,#777)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
section,header{{padding:clamp(28px,4vw,56px) max(5vw,16px)}}section>*,header>*{{max-width:1100px;margin-inline:auto}}header{{background:var(--mint)}}
h1,h2{{font-family:"Space Grotesk",system-ui,sans-serif;line-height:1.08;margin-block:0 14px}}h1{{font-size:clamp(32px,5vw,50px)}}h2{{font-size:clamp(22px,3vw,30px)}}
p{{margin-block:0 14px}}p,li{{max-width:70ch}}header p,section>p{{max-width:1100px}}.t{{max-width:70ch;display:block}}.scroll{{overflow-x:auto}}svg{{display:block;width:100%;min-width:680px;height:auto}}
.row{{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:4px 20px;padding:10px 0;border-top:1px solid var(--line)}}.lab span{{display:block;color:var(--mid);font-size:14px}}
.bar{{display:flex;align-items:center;gap:8px;height:22px}}.bar i{{height:15px;background:var(--bar);flex:none;max-width:85%}}.bar em{{font-style:normal;font-weight:600;font-size:14px}}.hard i{{background:var(--soft);height:9px}}.hard em{{font-weight:400;color:var(--mid)}}.new .bar:first-child i{{background:light-dark(#19a35b,#4fe39a)}}
table{{border-collapse:collapse;width:100%;font-size:15px}}th,td{{text-align:start;vertical-align:top;padding:10px 12px 10px 0;border-top:1px solid var(--line)}}th{{border:0;font-size:14px;color:var(--mid);font-weight:600}}.hi{{font-weight:600}}
.two{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:28px 48px}}.two>div>p{{max-width:60ch}}
@media(max-width:600px){{.row{{grid-template-columns:minmax(0,1fr)}}table{{font-size:14px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:12px;border-top:1px solid var(--line)}}.stack td{{border:0;padding:3px 0;display:block}}.stack td:nth-child(2)::before{{content:"Target: "}}.stack td:nth-child(3)::before{{content:"Asked: "}}.stack td:nth-child(4)::before{{content:"Released: "}}}}
</style></head><body>
<header><h1>Training the O-lens on asked answers says more per word, but less in total</h1>
<p><span class="t">With an equal word budget, a reader trained on asked answers names the hidden concept <b>{f(g("ASKED"))}%</b> of the time. The same reader trained on next words of the same length reaches <b>{f(g("NEXTLEN"))}%</b>. The released O-lens still names more when it can write at full length. Exploratory result on Qwen3.6-27B, 30 December 2026.</span></p>
<div class="scroll"><svg viewBox="0 0 900 300" role="img" aria-label="One activation, two possible training texts: the next words, or the model's answer when asked at the cut" font-family="Inter,sans-serif" font-size="13" fill="currentColor">
<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L8 4L0 8z" fill="currentColor"/></marker></defs>
<g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="10" y="105" width="250" height="84"/><rect x="630" y="20" width="260" height="84"/><rect x="630" y="196" width="260" height="84" stroke-width="3"/><rect x="345" y="212" width="225" height="52"/>
<path d="M260 125H300V62H622" marker-end="url(#a)"/><path d="M260 169H300V238H337" marker-end="url(#a)"/><path d="M570 238H622" marker-end="url(#a)"/></g>
<text x="10" y="92" font-weight="600">Passage, cut at the token we read</text><text x="22" y="130">…unbeknownst to the United States</text><text x="22" y="150">and other allied forces, the</text><text x="22" y="170">Viet Cong (VC)</text><path d="M118 157v18" stroke="currentColor" stroke-width="3"/>
<text x="10" y="212">The activation is taken here, so it is</text><text x="10" y="230">identical in both cases.</text>
<text x="345" y="50" font-weight="600">Today: let the text run on</text><text x="345" y="200" font-weight="600">Proposed: stop and ask</text><text x="357" y="234">“What unstated idea was on</text><text x="357" y="252">your mind just then?”</text>
<text x="642" y="46">“was not going to engage in a</text><text x="642" y="66">protracted conventional war but</text><text x="642" y="86">instead launched…”</text><text x="642" y="246" font-size="20" font-weight="600">“Tet Offensive”</text>
<text x="630" y="130">The reader learns: activation → this text</text><text x="630" y="186">The reader learns: activation → this text</text></svg></div></header>
<section><h2>Asking beats next words, and length does not explain it</h2>
<p><span class="t">Share of hidden concepts named within the first 10 content words, so short and long readouts get the same budget. The 327 items are from Anthropic's public jacobian-lens evaluation set. Upper bar: all of them. Lower bar: the 99 association and multilingual items that cannot be guessed from the text by a prompt-only baseline.</span></p>
<div>{bars}</div>
<p style="margin-top:18px"><span class="t">Asked at the cut minus same-length next words: {ci("ASKED - NEXTLEN")} points on all items, {ci("ASKED - NEXTLEN","primary")} on the hard ones (95% intervals over items). For scale, the model itself, asked with the whole text in view, scores {f(g("ASKTEXT"))} and {f(g("ASKTEXT","primary"))} from a single set of answers. The readers get the best of three layers.</span></p></section>
<section><h2>On WorkspaceBench, the released lens wins at full length</h2>
<p><span class="t">50 hard association items. A blind judge reads everything a lens wrote and picks the hidden idea from eight options, or “cannot tell”. Percent right, with 95% intervals over items.</span></p>
<table><thead><tr><th>Lens</th><th>Words per position</th><th>Right</th><th>95% interval</th></tr></thead><tbody>{wsb}</tbody></table>
<p style="margin-top:14px"><span class="t">Cutting the released readouts to the asked lens's length reverses the order. That cut takes the start of a longer text, which is hard on the released lens. On 50 rhyme items the bullets version scores {w("o9_p3","poetry")}%, the released lens {w("o9_released","poetry")}% and the asked lens {w("o9_asked","poetry")}%: that task only credits a written line of verse.</span></p>
<p><span class="t">The judges were Claude Sonnet subagents using the benchmark's rules on the raw readouts. The official setup uses Opus on a digest, so these numbers are not comparable with published ones.</span></p></section>
<section style="background:var(--mint)"><h2>What the readouts look like</h2><div><table class="stack"><thead><tr><th style="width:30%">Text up to the cut</th><th>Target</th><th style="width:24%">Asked at the cut (first four samples)</th><th style="width:24%">Released O-lens (first sample)</th><th>Note</th></tr></thead><tbody>{"".join(out)}</tbody></table></div>
<p style="margin-top:14px"><span class="t">Layer 48. Examples picked by hand to show both hits and misses. <a href="https://claude.ai/artifact/62u6acQnuoHprsFv9UyQVM" style="color:inherit">Browse every raw readout for all prompts</a>.</span></p></section>
<section class="w"><div class="two"><div><h2>It reads this activation, not just the topic</h2><p>We cut {r["cut_n"]} unseen passages in two places where the model's own answers differ. A reader that only guesses the topic would name both answers equally often.</p>
<p>Example: “Every winter they enjoyed” → <b>snow · skiing · cross-country skiing</b>. A sentence later, “But one year, the winter was mild.” → <b>No skaters · No snow · No snow</b>.</p>
<table><thead><tr><th>Reader</th><th>Names the answer for its own cut</th><th>Names the answer for the other cut</th></tr></thead><tbody>{cut}</tbody></table></div>
<div><h2>The win depends on how you count</h2><p>Per word, asked readouts are better. Per whole sample they are not: the released lens writes up to 128 tokens each time, so one of its samples names more.</p>
<table><thead><tr><th>Reader</th><th>First 10 content words</th><th>One whole sample</th><th>All 16 samples</th></tr></thead><tbody>{whole}</tbody></table></div></div></section>
<section style="border-top:1px solid var(--line)"><div class="two"><div><h2>What we cannot claim yet</h2><ul style="padding-left:20px;margin:0">
<li><b>We don't know which way of asking is better.</b> The older prompt, which quotes the passage and shows four examples, scores higher on these items: {f(g("QUOTED"))} against {f(g("ASKED"))}, and {f(g("QUOTED","primary"))} against {f(g("ASKED","primary"))} on hard items. On WorkspaceBench it scores lower, {w("o9_quoted")}% against {w("o9_asked")}%, a gap that could be noise. Its examples resemble some benchmark items, which may help it.</li>
<li><b>Next-word training here is a weak baseline.</b> It fell below the reader it started from.</li><li><b>It is not a finished lens.</b> No reinforcement learning, 49k training pairs, one model. Seeds per arm: asked {seeds["ASKED"]}, quoted {seeds["QUOTED"]}, next words {seeds["NEXT"]} and {seeds["NEXTLEN"]}, shuffled {seeds["SHUFFLED"]}.</li>
<li><b>The same-length control was added after seeing the first results,</b> and the benchmark has been used many times before.</li><li><b>Rhyme items stay poor</b> ({f(g("ASKED","poetry"))}): the reader describes the scene, not the coming rhyme.</li></ul></div>
<div><h2>Questions to settle</h2><ul style="padding-left:20px;margin:0"><li>Is the goal a reader that <b>labels</b> the thought, or one that <b>rebuilds</b> the activation? Asked answers favour the first.</li><li>If labels: add the reinforcement-learning stage. The current reward is trained on next words and would pull the reader back, so its text model needs asked answers too.</li><li>Which evaluation is fair to short labels and long text? The ranking flips with the choice.</li></ul></div></div></section>
</body></html>"""
open("runs/o9/page.html", "w").write(html); print(len(html), seeds)
