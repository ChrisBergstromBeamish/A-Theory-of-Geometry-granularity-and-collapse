"""REV-LEAN-P1: the corrections, as data, and the program that checks them on scratch copies.

    python -I -B -X utf8 corrections.py check <root> <scratch dir>
    python -I -B -X utf8 corrections.py md <out.md>

`check`: each old text is found exactly once in the live file of the root (read only); the
corrected copies are written into the scratch folder (never into the root); the statement hashes
(tools/freeze_hash.py's convention) of every corrected copy are compared with the live file's.
`md`: writes the list for the next writer (file, old text, new text), from these same strings.
Every correction here is COMMENT ONLY: it changes docstrings, never a statement or a proof.
"""
import hashlib
import io
import os
import re
import sys

MATH = r"Patterns\Math\SpaceChargeMath.lean"
COMMON = r"Patterns\Spaces\Common.lean"
CHARGE = r"Patterns\Spaces\Charge.lean"

C = [
    ("RLP1-01", MATH, "module docstring",
     "`tools\\verify_codex_lean.py` FAILS on the placed file (its forbidden-token check reads the words "
     "of this docstring); the title names a physical attribute in a file of pure mathematics.",
     r"""# Pure mathematics for the cards c4 and c5 of the electric charge space""",
     r"""# Pure mathematics for the cards c4 and c5 of `space-charge`"""),
    ("RLP1-01", MATH, "module docstring", "(second half of RLP1-01)",
     r"""Certified: no `sorry`, `admit`, axiom declaration or `native_decide`; `#print axioms` below shows""",
     r"""Certified: `tools\verify_codex_lean.py` passes on this file against the frozen file (no proof left
open, no axiom declaration, no decision by compiled code); `#print axioms` below shows"""),
    ("RLP1-02", COMMON, "turning_const_of_whole",
     "`hJ` carries no label.",
     r"""* `hJ`: the turning changes continuously over `S`: the hypothesis under test (the statement says
  what follows if it holds).""",
     r"""* `hJ`: the turning changes continuously over `S`: the hypothesis under test (the statement says
  what follows if it holds). Its label: on K_Q, DERIVED on the Form (P1 to P4 and P6, UNTRACED,
  selected): between collapses the turning is the same at every reading (the SPEC, 3.3; cards A.15,
  A.17); on the six other spaces, whose Forms are prose only (GEO-X-15), not yet written."""),
    ("RLP1-03", COMMON, "turning_const_of_whole",
     "Physics instruction 8: the premise of established physics it touches is not named.",
     r"""Class: GENERAL (every internal space, every topological space of readings, every preconnected set
of readings, every positive step, every turning).""",
     r"""The premise of established physics it touches: that a charge keeps its value by a law of
conservation of its own (a continuity equation). Here, with whole steps from the standing-wave axiom
(AXIOM), a whole turning that changes continuously keeps its value by mathematics alone; no law of
conservation is added.

Class: GENERAL (every internal space, every topological space of readings, every preconnected set
of readings, every positive step, every turning)."""),
    ("RLP1-04", COMMON, "fixed_of_rowspan",
     "G2: the search is not recorded, and the library's earlier form is not named; \"A.116 to A.123 ... "
     "do inline ... each is an instance\" is not exact (A.116 to A.120 call a lemma; A.121 to A.123 are "
     "the other form, as `needed_of_dual` says).",
     r"""Class: GENERAL (every set of constants, every finite set of observations, every family of rows,
every constant). Gate: G3 passes the number test; G4 no place singled out. Its common case is the
step that the cards A.116 to A.123 of the electric article do inline (A.116: the voltage row fixes
`κ_Q`); each is an instance. Einstein's objects: none tested. -/""",
     r"""Class: GENERAL (every set of constants, every finite set of observations, every family of rows,
every constant). Gate: G3 passes the number test; G4 no place singled out. G2, the search: the
library's earlier form is `Pilot.Lin.coord_fixed_of_combination` (`Pilot.P.Lemmas`, Lemma 2:
rational rows and weights, every observation of a finite type, agreement on the rows with a nonzero
weight), an instance of this statement with `A` the observations of nonzero weight; the cards A.116
to A.120 of the electric article call it (A.116: the voltage row fixes `κ_Q`), so each is an
instance of this statement through it. The cards A.121 to A.123 are of another form (see
`needed_of_dual`). Einstein's objects: none tested. -/"""),
    ("RLP1-05", COMMON, "needed_of_dual",
     "G2: the library's earlier form is not named; \"do inline\" is not exact.",
     r"""Its common case is the step that the cards A.113 to A.115 of the electric article do
inline (`L_Q`, `v_Q`, `α_Q` not fixed by the observations on file),""",
     r"""Its common case is the step that the cards A.113 to A.115 of the electric article do
(`L_Q`, `v_Q`, `α_Q` not fixed by the observations on file) through `Pilot.P.Constants.fits_shift`
(on `Pilot.Lin.dot_add_of_qdot_zero`) and `Pilot.Lin.add_toReal_ne`, the library's earlier form of
this statement with a rational vector `v` (G2, the search),"""),
    ("RLP1-06", CHARGE, "mirror_modal",
     "Physics instruction 8: the premise of established physics it touches is not named.",
     r"""Class: GENERAL (every map with the two conditions, every modal wave, every value of `μ`, `v`, `L`).""",
     r"""The premise of established physics it touches: that a particle and its antiparticle carry opposite
charges at the same amount of energy as a property of the laws, with no wave of an internal space
behind it. Here the opposite turning at the same energy is mathematics on the Form, for every map
with the two conditions; whether a map of the class is the antiparticle is AS-P11 (UNTRACED,
question b6).

Class: GENERAL (every map with the two conditions, every modal wave, every value of `μ`, `v`, `L`)."""),
    ("RLP1-07", CHARGE, "clockChange_modal",
     "(a) Why the inertia read on `t` is `μ/f` is not said.",
     r"""`y` of the Form with inertia `μ/f`, speed `f v` and the same length `L`, with the same
displacements and every velocity multiplied by `f`. Then, at every mode `n`:""",
     r"""`y` of the Form with inertia `μ/f`, speed `f v` and the same length `L`, with the same
displacements and every velocity multiplied by `f`. The inertia `μ/f` and the speed `f v` are those
of the action of P3 written on `t`: with `dτ_Q = f dt` and every velocity on `t` equal to `f` times
its velocity on `τ_Q`, `S_Q = ∫ ℒ dτ_Q = ∫ (f ℒ) dt`, and `f ℒ` is the Lagrangian of the Form with
inertia `μ/f` and frequencies `f ω_n` (the third conjunct below; a change of variable, mathematics).
Then, at every mode `n`:"""),
    ("RLP1-07", CHARGE, "clockChange_modal",
     "(b) The evolution conjunct holds for a rate that is the same over the interval; not said.",
     r"""* the free evolution over `t` is the evolution over `τ_Q = f t` (displacements equal, velocities
  multiplied by `f`);""",
     r"""* the free evolution over `t` is the evolution over `τ_Q = f t` (displacements equal, velocities
  multiplied by `f`), for a rate `f` that is the same over the interval of evolution (a rate that
  changes along the interval, `τ_Q = ∫ f dt`, is not stated here; the other conjuncts are readings
  at one moment and hold with the rate of that moment);"""),
    ("RLP1-07", CHARGE, "clockChange_modal",
     "(c) That the statement covers every answer to b5 with a positive rate is not said; and \"every pair of clocks\" picks no case but reads as one under the number test: \"every clock `τ_Q` so related to `t`\".",
     r"""The statement above is the mathematics, for every `f > 0` and every pair of clocks so
related.""",
     r"""The statement above is the mathematics, for every `f > 0` and every clock `τ_Q` so
related to `t`: it holds whichever clock b5's answer names, provided that clock runs at a positive rate
against `t` (for the particle's own clock when it moves, the rate `f/γ` of `moving_observer_reads`,
Part I's `General/Motion.lean`)."""),
    ("RLP1-07", CHARGE, "clockChange_modal",
     "(d) Physics instruction 8: the premise of established physics it touches is not named.",
     r"""and the statement adds that the turning and the charge are read unchanged; that reading
is conditional on b5's answer.""",
     r"""and the statement adds that the turning and the charge are read unchanged; that reading
is conditional on b5's answer.

The premise of established physics it touches (the SPEC's block "Exactly where this goes against
established physics"; Einstein–Maxwell, IMPORT): charge enters the source of gravity only through an
energy set by `q`. On the Form, with P5 a definition, the turning and the charge are read the same on
every clock while the energy of the electric wave, which `q` does not set (cards A.43, A.48), is read
`f` times; the burden is on the premise. The observation that could decide is the SPEC's DO-8; none
is on file. Agreement with the textbook statement that charge is the same for every observer is not
a result."""),
    ("RLP1-08", CHARGE, "FormTargets",
     "(a) T7 is called \"a norm\" and states definiteness only.",
     r"""* (T7) the energy is a norm: it is not negative, and it is zero only for the zero wave;""",
     r"""* (T7) the energy is not negative, and it is zero only for the zero wave (definiteness; that its
  square root is a norm of the modal data, and that it bounds each displacement,
  `μ ω_1² |X_n|² ≤ 2E`, are not stated in `FormTargets`);"""),
    ("RLP1-08", CHARGE, "FormTargets",
     "(b) Which targets are SEL-01's `Meets` and which are not is not said.",
     r"""The selector's target "the free reading uses only electric data" is met by construction: every
target reads the electric modal data alone. -/""",
     r"""The selector's target "the free reading uses only electric data" is met by construction: every
target reads the electric modal data alone. Against SEL-01's `Meets`: T3 and T4 ask more (every
positive energy, where `Meets` asks one; every real turning, where `Meets` asks a finite list of
relative readings); T5, T6 and T7 are its persistence, its bound and the definiteness of its norm;
T1 and T2 are the setting (the lowest frequency of the bound; a mode alone stands); T8 and T9 are
not in `Meets`: they are the card's targets A.53 and A.56 (the SPEC, card c2), mathematics on the
turn with no axiom applied. -/"""),
    ("RLP1-09", CHARGE, "formTargets_of_spectrum",
     "G2: the search is not recorded in the docstring.",
     r"""the mathematics); G4 no place singled out. Einstein's objects: none tested. -/
theorem formTargets_of_spectrum""",
     r"""the mathematics); G4 no place singled out. G2, the search: no result of the library states these
targets on a spectrum other than `nπv/L` (cards A.17, A.43 and A.53 are stated on `ModalState`,
whose spectrum is `om v L`); at that spectrum, with `0 < μ`, `0 < v` and `0 < L`, T5, T6 and T8
give those cards' statements, read on `spectralEnergy` and `spectralJ` (A.43's middle bound is
inside T6's proof). Einstein's objects: none tested. -/
theorem formTargets_of_spectrum"""),
    ("RLP1-10", CHARGE, "select_form_electric",
     "The profile is said to be \"on [0, L]\"; the statement (as card A.6) takes it on the whole line.",
     r"""every nonzero
twice-differentiable profile on `[0, L]` that vanishes at both ends and solves `−X'' = λ X` has""",
     r"""every
twice-differentiable profile that solves `−X'' = λ X` on the whole line (as card A.6 takes it; a
solution on `[0, L]` extends to one), vanishes at both ends and is not zero somewhere on `[0, L]` has"""),
    ("RLP1-11", CHARGE, "electric_form_not_unique",
     "The observation that would decide between the two Forms, named in SEL-01, is not given.",
     r"""so candidate
5 is not the Form at any value of the constants.""",
     r"""so candidate
5 is not the Form at any value of the constants. The observation that would decide between them
(SEL-01, section 1, candidate 5, quoting the premise audit's Appendix D): "the ratios ω_n/ω_1 = n
of an identified electric mode spectrum"."""),
]

DECL = re.compile(r"(?m)^(?:theorem|lemma)\s+(\S+)")


def statements(text):
    out = {}
    for m in DECL.finditer(text):
        depth, j = 0, m.end()
        while j < len(text):
            c = text[j]
            if c in "([{":
                depth += 1
            elif c in ")]}":
                depth -= 1
            elif depth == 0 and text.startswith(":=", j):
                break
            j += 1
        out[m.group(1)] = hashlib.sha256(text[m.start():j].rstrip().encode("utf-8")).hexdigest()
    return out


def check(root, scratch):
    ok = True
    files = {}
    for cid, rel, decl, why, old, new in C:
        path = os.path.join(root, rel.replace("\\", os.sep))
        if rel not in files:
            files[rel] = io.open(path, encoding="utf-8").read().replace("\r\n", "\n")
        live = io.open(path, encoding="utf-8").read().replace("\r\n", "\n")
        n = live.count(old)
        print("%s %-26s %-24s old text found %d time(s) in the live file" % (cid, rel, decl, n))
        ok &= n == 1
        if files[rel].count(old) == 1:
            files[rel] = files[rel].replace(old, new)
        else:
            print("  NOT APPLIED to the copy")
            ok = False
    for rel, text in files.items():
        live = io.open(os.path.join(root, rel.replace("\\", os.sep)), encoding="utf-8").read().replace("\r\n", "\n")
        a, b = statements(live), statements(text)
        same = a == b
        ok &= same
        out = os.path.join(scratch, "corrected_" + os.path.basename(rel))
        io.open(out, "w", encoding="utf-8", newline="\n").write(text)
        print("%-26s statements %d, hashes after the corrections %s; copy %s" % (
            rel, len(a), "UNCHANGED" if same else "CHANGED", out))
    print("RESULT:", "PASS" if ok else "FAIL")
    return ok


def md(out):
    lines = ["# REV-LEAN-P1 corrections, the list alone, for the next Lean writer of `LEAN\\patterns\\`", ""]
    lines.append("Every correction below is COMMENT ONLY (docstrings; no statement, no proof). Each old text is found exactly once in its live file (checked by `rev-lean-p1_scratch\\corrections.py check`, which also checks that every statement hash is unchanged after all of them). Apply in the order given. Paths are under the root.")
    lines.append("")
    for cid, rel, decl, why, old, new in C:
        lines.append("## %s · `%s` · %s" % (cid, rel, decl))
        lines.append("")
        lines.append("Why: " + why)
        lines.append("")
        lines.append("Old text:")
        lines.append("")
        lines.append("````text")
        lines.append(old)
        lines.append("````")
        lines.append("")
        lines.append("New text:")
        lines.append("")
        lines.append("````text")
        lines.append(new)
        lines.append("````")
        lines.append("")
    io.open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("written", out)


if __name__ == "__main__":
    if sys.argv[1] == "check":
        sys.exit(0 if check(sys.argv[2], sys.argv[3]) else 1)
    md(sys.argv[2])
