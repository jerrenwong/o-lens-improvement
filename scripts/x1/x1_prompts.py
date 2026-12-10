"""x1 question prompts (Task 1): build_question(tok, passage, label) -> (prompt, (char_start, char_end) of passage).

label "unstated": string-identical to scripts/ao1/ao1_fit.py build_prompt(tok, "unstated", passage) (same 4 worked examples,
                  chat template, enable_thinking=False, empty think block appended if missing, label prefilled).
label "nextword": same layout, label "Next word:", 4 worked examples cut just before a content word, answered with that
                  real next word (written for x1; checked against listed benchmark concepts and both probe sets).
label "reply":    same layout, label "Reply:", the 4 "unstated" example passages, each answered "OK".
Passage span convention = ao1_fit.py: the span of the LAST "Passage: {passage}\n{label}" occurrence; tokens of the
passage = tokens whose offset-mapping interval overlaps the span (see encode()).

    python scripts/x1/x1_prompts.py --test     # identity test vs ao1_fit.build_prompt + hygiene + runs/x1/prompts_frozen.json
"""
import ast
import json
import sys

R = "/workspace/o-lens-improvement"
Q = "Passage: "
UNSTATED_EX = [  # = scripts/ao1/ao1_fit.py WORD["unstated"] (asserted in --test)
    ("She pulled on her goggles, tightened her cap and dove into the lane while the coach started the clock", "swimming"),
    ("The astronomer who turned his telescope on the moons of Jupiter was put on trial in Rome because", "Galileo"),
    ("El médico le puso el termómetro bajo la lengua y frunció el ceño al ver", "fever"),
    ("The engine coughed twice, the needle sat on empty, and the car rolled to a", "fuel"),
]
NEXTWORD_EX = [  # each passage is cut just before a content word; the answer is that real next word
    ("The baker dusted the long wooden counter with flour, rolled out the", "pastry"),
    ("After the storm passed, the children pulled on their boots and ran outside to splash in the", "puddles"),
    ("Mi abuela siempre esconde la llave de la casa debajo de la", "maceta"),
    ("He folded the letter twice, slid it into the envelope and licked the", "flap"),
]
LABELS = {
    "unstated": ("Unstated word:", UNSTATED_EX),
    "nextword": ("Next word:", NEXTWORD_EX),
    "reply": ("Reply:", [(p, "OK") for p, _ in UNSTATED_EX]),
}


def build_question(tok, passage, label):
    lab, ex = LABELS[label]
    shots = "".join(f"{Q}{a}\n{lab} {w}\n\n" for a, w in ex)
    user = shots + f"{Q}{passage}\n{lab}"
    s = tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False, add_generation_prompt=True,
                                enable_thinking=False)
    if "</think>" not in s.split("<|im_start|>assistant")[-1]:
        s += "<think>\n\n</think>\n\n"
    s += lab
    a = s.rfind(f"{Q}{passage}\n{lab}") + len(Q)
    assert s[a:a + len(passage)] == passage
    return s, (a, a + len(passage))


def encode(tok, s, span):  # = scripts/ao1/ao1_fit.py encode
    enc = tok(s, add_special_tokens=False, return_offsets_mapping=True)
    ids = enc.input_ids
    pos = [i for i, (b, e) in enumerate(enc.offset_mapping) if b < span[1] and e > span[0]]
    assert pos and pos == list(range(pos[0], pos[-1] + 1)), pos
    return ids, pos


def _old_build_prompt():
    """ao1_fit.build_prompt and WORD, executed from the file's own source (avoids its GPU-side imports)."""
    src = open(f"{R}/scripts/ao1/ao1_fit.py").read()
    tree = ast.parse(src)
    keep = [n for n in tree.body if (isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "WORD" for t in n.targets))
            or (isinstance(n, ast.FunctionDef) and n.name == "build_prompt")]
    g = {}
    exec(compile(ast.Module(body=keep, type_ignores=[]), "ao1_fit.py", "exec"), g)
    return g["build_prompt"], g["WORD"]


def hygiene():
    E = {l.strip().lower() for l in open(f"{R}/runs/sub1/exclude_concepts.txt") if l.strip()}
    pc = set()
    for f in ("probes_v1.json", "probes_v2.json"):
        P = json.load(open(f"{R}/probes/{f}"))
        P = P["probes"] if isinstance(P, dict) else P
        pc |= {x.lower() for p in P for x in p["accepted"] + (p.get("near") or []) if isinstance(x, str)}
    bad = []  # the d2_qs.py rule: an answer must not occur in its passage, nor be a listed concept or a probe word
    for p, w in NEXTWORD_EX:
        assert w.lower() not in p.lower(), (p, w)
        if w.lower() in E or w.lower() in pc:
            bad.append(w)
    assert not bad, f"nextword examples contain / are answered by a listed concept or probe word: {bad}"
    return len(E), len(pc)


def main():
    sys.path.insert(0, f"{R}/.hf27/cpuenv")
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(f"{R}/.hf27/cpu9b")
    old, WORD = _old_build_prompt()
    assert WORD["unstated"][3] == UNSTATED_EX and WORD["unstated"][:3] == ("", Q, "Unstated word:")
    pool = json.load(open(f"{R}/runs/x1/pool_100k.json"))
    tests = [pool[i]["prefix"] for i in (0, 1, 2, 3, 4)]
    for t in tests:
        a, b = old(tok, "unstated", t), build_question(tok, t, "unstated")
        assert a == b, (a, b)
        for lab in LABELS:
            s, sp = build_question(tok, t, lab)
            ids, pos = encode(tok, s, sp)
    print(f"identity ok on {len(tests)} pool passages (prompt string and span equal to ao1_fit.build_prompt)")
    nE, nP = hygiene()
    print(f"hygiene ok: nextword examples vs {nE} listed benchmark concepts and {nP} probe words (v1, v2)")
    fixed = pool[0]["prefix"]
    out = dict(passage_id=0, passage=fixed, tokenizer="Qwen/Qwen3.5-9B (.hf27/cpu9b)",
               worked_examples={k: [list(e) for e in v[1]] for k, v in LABELS.items()},
               labels={k: v[0] for k, v in LABELS.items()}, prompts={}, spans={})
    for lab in LABELS:
        s, sp = build_question(tok, fixed, lab)
        out["prompts"][lab], out["spans"][lab] = s, list(sp)
    with open(f"{R}/runs/x1/prompts_frozen.json", "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(out["prompts"]["nextword"])


if __name__ == "__main__":
    if "--test" in sys.argv:
        main()
