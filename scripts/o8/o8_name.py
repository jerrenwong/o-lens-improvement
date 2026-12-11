"""o8 naming rule (runs/o8/SPEC.md), stdlib only. normal_form = auto/filters.py normal_form (copied verbatim)."""
import re
import unicodedata

MARKERS = ("_", "▁", "Ġ")


def normal_form(s):
    s = s.strip()
    if s[:1] in MARKERS:
        s = s[1:]
    s = s.lower()
    if s.endswith("s") and sum(c.isalpha() for c in s[:-1]) >= 3:
        s = s[:-1]
    return s


def _nonlatin(s):
    return any(c.isalpha() and not unicodedata.name(c, "").startswith(("LATIN", "GREEK", "CYRILLIC")) for c in s)


def word_forms(text):
    return {normal_form(w) for w in re.findall(r"[^\W_]+", text)}


def names(text, forms, wf=None):
    """True if text names a concept whose word-group forms are `forms` (SPEC rule a or b)."""
    wf = word_forms(text) if wf is None else wf
    low = text.lower()
    for f in forms:
        if not f:
            continue
        if f in wf:
            return True
        if _nonlatin(f) and f in low:
            return True
    return False
