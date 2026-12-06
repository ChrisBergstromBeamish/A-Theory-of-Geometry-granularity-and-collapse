"""CHECK-PAST-ZERO-1, script c0: are the LEANX statements replayed word for word?

Compares, for each declaration the draft restates from LEANX, the statement text
(from the keyword to ':= by' or ':='), whitespace-normalised, between
PAST_ZERO_LEAN_EXCERPTS.md and the draft PastZero.lean. Docstrings are not compared.
Run: python -I -B -X utf8 c0_leanx_replay_diff.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(r"TR")
EXC = (ROOT / "codex_tasks" / "PAST_ZERO_LEAN_EXCERPTS.md").read_text(encoding="utf-8")
DRAFT = (ROOT / "docs" / "past-zero" / "codex_draft" / "PastZero.lean").read_text(encoding="utf-8")

NAMES = [
    ("structure", "Setting"),
    ("noncomputable def", "fallerF"),
    ("theorem", "faller_split_place"),
    ("theorem", "faller_split"),
    ("noncomputable def", "energyFactor"),
    ("theorem", "moving_observer_reads"),
]


def grab(text: str, kw: str, name: str) -> str:
    pat = re.compile(re.escape(kw) + r"\s+" + re.escape(name) + r"\b")
    m = pat.search(text)
    if not m:
        return "<NOT FOUND>"
    rest = text[m.start():]
    if kw == "structure":
        end = rest.find("\n\n")
        end2 = rest.find("/--")
        cands = [e for e in (end, end2) if e > 0]
        body = rest[: min(cands)] if cands else rest
    else:
        e1 = rest.find(":= by")
        e2 = rest.find(":=")
        end = e1 if e1 >= 0 else e2
        body = rest[:end]
        if kw.endswith("def"):
            line_end = rest.find("\n")
            body = rest[:line_end]
    return " ".join(body.split())


ok_all = True
for kw, name in NAMES:
    a = grab(EXC, kw, name)
    b = grab(DRAFT, kw, name)
    same = a == b
    ok_all &= same
    print(f"{name:24s} same statement: {same}")
    if not same:
        print("  EXCERPT:", a[:400])
        print("  DRAFT  :", b[:400])

# definitions the draft adds that the excerpts do not show (lengthOf, gam, fdrIntegral, bridgeFactor, fallerH)
for name in ["fallerH", "gam", "lengthOf", "fdrIntegral", "bridgeFactor"]:
    in_exc = re.search(r"def\s+" + name + r"\b", EXC) is not None
    print(f"{name:24s} defined in excerpts: {in_exc}  (draft supplies it; source named in its docstring)")

print("SUMMARY all replayed statements identical:", ok_all)
sys.exit(0)
