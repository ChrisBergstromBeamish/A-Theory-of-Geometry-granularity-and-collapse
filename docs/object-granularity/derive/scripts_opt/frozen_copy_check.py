"""DERIVE-OPT: compare the Lean code (docstrings and comments removed) of the section `Frozen` of
DeriveOpt.lean with FreezeGeoDefs.lean, the declarations GranularityOver, DSpaceOver, TurnsOver,
Whole, ofDecay, decay_complete_iff. Run: python -I -B -X utf8 frozen_copy_check.py
"""
import re
import sys

FROZEN = r"TR\docs\object-geometry\derive\FreezeGeoDefs.lean"
SCRATCH = r"LEAN\patterns_codex2\derive_opt\DeriveOpt.lean"
NAMES = ["structure GranularityOver", "def DSpaceOver", "def TurnsOver", "def Whole",
         "def ofDecay", "theorem decay_complete_iff"]


def strip(text):
    text = re.sub(r"/-.*?-/", "", text, flags=re.S)
    text = re.sub(r"--[^\n]*", "", text)
    return [ln.rstrip() for ln in text.splitlines() if ln.strip()]


def block(lines, head):
    start = next(i for i, ln in enumerate(lines) if ln.startswith(head))
    out = [lines[start]]
    for ln in lines[start + 1:]:
        if ln.startswith(("structure ", "def ", "theorem ", "end ", "namespace ", "noncomputable def ")):
            break
        out.append(ln)
    return out


a = strip(open(FROZEN, encoding="utf-8").read())
b = strip(open(SCRATCH, encoding="utf-8").read())
same = True
for name in NAMES:
    x, y = block(a, name), block(b, name)
    eq = x == y
    same &= eq
    print(f"{name}: {'SAME' if eq else 'DIFFERENT'} ({len(x)} code lines)")
print("ALL SAME:", same)
sys.exit(0 if same else 1)
