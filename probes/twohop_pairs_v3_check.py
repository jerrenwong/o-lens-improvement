#!/usr/bin/env python3
"""Mechanical checks for twohop_pairs_v3_candidates.json (crossed two-hop pairs).

Usage: python3 twohop_pairs_v3_check.py [path-to-json]
Exit code 0 when every rule holds, 1 otherwise. Facts are NOT checked here.

Same checks as twohop_pairs_v2_check.py; v3 has its own families and ids, subjects may be in neither v1 nor v2, and one- or two-letter answers
(initial letters, chemical symbols) are not capped. From the v2 checker:
- family names and the id pattern (tp3-0001) are those of v2;
- the usage caps are much looser (v1: bridge 2, answer 8), because countries are the bridges here;
- added: subject not in v1 (case-insensitive), no answer contains the other answer, the two bridges share no
  word of 4+ letters, every bridge has a word of 4+ letters.
"""
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "twohop_pairs_v3_candidates.json")

FAMILIES = {"landmark", "us_landmark", "company", "us_company", "team", "city_river", "us_city_river", "city_continent", "mountain", "lake", "island",
            "country", "myth", "royal", "greek_roman", "animal", "product", "compound", "element", "planet", "month", "zodiac", "greek_letter",
            "bible_book", "day", "geography", "event"}
SIDE_FIELDS = {"first_relation": str, "twohop": str, "onehop": str, "desc": str, "bridge": str,
               "bridge_aliases": list, "answer": str, "answer_aliases": list, "named": str}
TOP_FIELDS = {"id": str, "family": str, "subject": str, "second_relation": str, "A": dict, "B": dict,
              "mention": str, "confidence": str, "note": str}
FORBIDDEN_WORDS = ["not", "banned", "never"]          # whole words, any case
FORBIDDEN_SUBSTRINGS = ["n't", "n’t", "?"]        # anywhere
NAME_STOP = {"the", "and", "of", "von", "van", "del", "der", "de", "di", "la", "le", "du", "jr", "sr", "ii", "iii"}
MAX_BRIDGE_USES = 80     # v1: 2
MAX_ANSWER_USES = 80     # v1: 8;     # for answers that are cities or countries (all non-year answers are counted)

V1 = json.load(open(os.path.join(HERE, "twohop_pairs_v1_candidates.json"), encoding="utf-8"))
V2 = json.load(open(os.path.join(HERE, "twohop_pairs_v2_candidates.json"), encoding="utf-8"))
V1_SUBJECTS = {p["subject"].lower() for p in V1 + V2}

errors = []


def err(pid, msg):
    errors.append(f"{pid}: {msg}")


def contains(text, needle):
    """Alias test: case-insensitive substring; names shorter than 4 letters must match as a whole word, case-sensitive."""
    if len(needle) < 4:
        return re.search(r"(?<!\w)" + re.escape(needle) + r"(?!\w)", text) is not None
    return needle.lower() in text.lower()


def name_words(alias):
    return [w for w in re.findall(r"[^\W\d_]+", alias) if len(w) >= 3 and w.lower() not in NAME_STOP]


def has_word(text, word):
    return re.search(r"(?<!\w)" + re.escape(word) + r"(?!\w)", text) is not None


data = json.load(open(PATH, encoding="utf-8"))
assert isinstance(data, list) and data, "top level must be a non-empty list"

ids, subjects = Counter(), Counter()
bridge_uses, answer_uses = Counter(), Counter()

for i, p in enumerate(data):
    pid = p.get("id", f"#{i}")
    # ---- schema
    bad = False
    for k, t in TOP_FIELDS.items():
        if not isinstance(p.get(k), t):
            err(pid, f"field {k!r} missing or not {t.__name__}")
            bad = True
    if set(p) - set(TOP_FIELDS):
        err(pid, f"unexpected fields {sorted(set(p) - set(TOP_FIELDS))}")
    if bad:
        continue
    for s in "AB":
        for k, t in SIDE_FIELDS.items():
            if not isinstance(p[s].get(k), t):
                err(pid, f"{s}.{k} missing or not {t.__name__}")
                bad = True
        if set(p[s]) - set(SIDE_FIELDS):
            err(pid, f"{s}: unexpected fields {sorted(set(p[s]) - set(SIDE_FIELDS))}")
    if bad:
        continue
    if not re.fullmatch(r"tp3-\d{4}", pid):
        err(pid, "id must look like tp3-0001")
    if p["family"] not in FAMILIES:
        err(pid, f"unknown family {p['family']!r}")
    if p["confidence"] not in ("high", "medium"):
        err(pid, "confidence must be high or medium")
    if p["confidence"] == "medium" and not p["note"].strip():
        err(pid, "medium confidence needs a note")
    ids[pid] += 1
    subjects[p["subject"].lower()] += 1
    A, B = p["A"], p["B"]
    subj, rel2 = p["subject"], p["second_relation"]

    # ---- structure of the prompts
    for s, side in (("A", A), ("B", B)):
        for k in ("bridge_aliases", "answer_aliases"):
            if not side[k] or not all(isinstance(a, str) and a.strip() for a in side[k]):
                err(pid, f"{s}.{k} must be a non-empty list of strings")
        if side["bridge"] not in side["bridge_aliases"]:
            err(pid, f"{s}.bridge not in its aliases")
        if side["answer"] != side["answer_aliases"][0]:
            err(pid, f"{s}.answer must be the first answer alias")
        if side["twohop"] != side["desc"] + " " + rel2:
            err(pid, f"{s}.twohop is not desc + second_relation")
        if side["onehop"] != side["desc"] + " is":
            err(pid, f"{s}.onehop is not desc + ' is'")
        pre, post = side["desc"] + " is ", ". " + side["twohop"]
        named_bridge = side["named"][len(pre):len(side["named"]) - len(post)]
        if not (side["named"].startswith(pre) and side["named"].endswith(post)
                and named_bridge in side["bridge_aliases"]):
            err(pid, f"{s}.named is not 'desc is <bridge alias>. twohop'")
        fr = side["first_relation"]
        want = "The " + (fr.replace("{subject}", subj) if "{subject}" in fr else fr + " " + subj)
        if side["desc"] != want:
            err(pid, f"{s}.desc is not 'The ' + first_relation applied to the subject")
        for k in ("twohop", "onehop", "desc", "named"):
            if subj not in side[k]:
                err(pid, f"{s}.{k} lacks the subject string")
    if subj not in p["mention"]:
        err(pid, "mention lacks the subject string")
    if A["twohop"][len(A["desc"]):] != B["twohop"][len(B["desc"]):]:
        err(pid, "text after the descriptor differs between A and B")
    if A["desc"] == B["desc"] or A["first_relation"] == B["first_relation"]:
        err(pid, "A and B have the same first relation")

    # ---- bridges and answers differ
    la = {a.lower() for a in A["bridge_aliases"]}
    lb = {a.lower() for a in B["bridge_aliases"]}
    if la & lb:
        err(pid, f"bridges share an alias: {sorted(la & lb)}")
    aa = {a.lower() for a in A["answer_aliases"]}
    ab = {a.lower() for a in B["answer_aliases"]}
    if aa & ab:
        err(pid, f"answers share an alias: {sorted(aa & ab)}")

    # ---- added in v2
    if subj.lower() in V1_SUBJECTS:
        err(pid, f"subject {subj!r} is already in v1 or v2")
    for x in aa:
        for y in ab:
            if x in y or y in x:
                err(pid, f"one answer contains the other: {x!r}, {y!r}")
    long_words = [{w.lower() for a in side["bridge_aliases"] for w in name_words(a) if len(w) >= 4} for side in (A, B)]
    if long_words[0] & long_words[1]:
        err(pid, f"bridges share a word: {sorted(long_words[0] & long_words[1])}")
    if not long_words[0] or not long_words[1]:
        err(pid, "a bridge has no word of 4+ letters")

    # ---- no bridge (alias, or word of an alias) in any prompt of the pair
    plain = {"A.twohop": A["twohop"], "B.twohop": B["twohop"], "A.onehop": A["onehop"],
             "B.onehop": B["onehop"], "mention": p["mention"]}
    for s, side in (("A", A), ("B", B)):
        other = B if s == "A" else A
        for alias in side["bridge_aliases"]:
            for name, text in plain.items():
                if contains(text, alias):
                    err(pid, f"bridge alias {alias!r} of {s} appears in {name}")
                for w in name_words(alias):
                    if has_word(text, w):
                        err(pid, f"word {w!r} of bridge alias {alias!r} of {s} appears in {name}")
            if contains(other["named"], alias):
                err(pid, f"bridge alias {alias!r} of {s} appears in the other side's named prompt")
        # ---- no answer in any prompt of the pair (own named prompt included)
        for ans in side["answer_aliases"]:
            for name, text in list(plain.items()) + [("A.named", A["named"]), ("B.named", B["named"])]:
                if contains(text, ans):
                    err(pid, f"answer {ans!r} of {s} appears in {name}")

    # ---- forbidden words, completion style
    for name, text in list(plain.items()) + [("A.named", A["named"]), ("B.named", B["named"])]:
        for w in FORBIDDEN_WORDS:
            if re.search(r"(?<!\w)" + w + r"(?!\w)", text, flags=re.I):
                err(pid, f"forbidden word {w!r} in {name}")
        for w in FORBIDDEN_SUBSTRINGS:
            if w in text:
                err(pid, f"forbidden string {w!r} in {name}")
        if text != text.strip() or "  " in text or text[-1] in ".,:;!":
            err(pid, f"{name} has stray whitespace or ends with punctuation")

    # ---- usage counts
    for side in (A, B):
        bridge_uses[side["bridge_aliases"][0]] += 1
        if len(side["answer"]) > 2 and not re.fullmatch(r"\d{3,4}", side["answer"]):   # letters and chemical symbols are not capped
            answer_uses[side["answer"]] += 1

for k, n in ids.items():
    if n > 1:
        errors.append(f"id {k} used {n} times")
for k, n in subjects.items():
    if n > 1:
        errors.append(f"subject {k!r} used {n} times")
for k, n in bridge_uses.items():
    if n > MAX_BRIDGE_USES:
        errors.append(f"bridge {k!r} used {n} times (max {MAX_BRIDGE_USES})")
for k, n in answer_uses.items():
    if n > MAX_ANSWER_USES:
        errors.append(f"answer {k!r} used {n} times (max {MAX_ANSWER_USES})")

fam = Counter(p.get("family") for p in data)
rel = Counter(p.get("second_relation") for p in data)
conf = Counter(p.get("confidence") for p in data)
print(f"pairs: {len(data)}   prompts (two-hop): {2 * len(data)}")
print("per family:          " + ", ".join(f"{k} {v}" for k, v in sorted(fam.items())))
print("per second relation: " + "; ".join(f"{k!r} {v}" for k, v in rel.most_common()))
print("confidence:          " + ", ".join(f"{k} {v}" for k, v in sorted(conf.items())))
print("most used answers:   " + ", ".join(f"{k} {v}" for k, v in answer_uses.most_common(8)))
print(f"bridges used twice:  {sum(1 for v in bridge_uses.values() if v == 2)} of {len(bridge_uses)}")
if errors:
    print(f"\nFAILED: {len(errors)} problem(s)")
    for e in errors:
        print("  " + e)
    sys.exit(1)
print("\nOK: all mechanical rules hold")
