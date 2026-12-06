"""REV-LEAN-P1: RLP1-S1 as file, old text, new text; applied to a scratch copy only.

    python -I -B -X utf8 s1_apply.py <live Charge.lean> <corrected_Charge.lean> <R2_part.lean> <out copy> <out md>
"""
import io, sys
live, corr, part, out, md = sys.argv[1:6]
p = io.open(part, encoding="utf-8").read().replace("\r\n", "\n").split("\n")
start = next(i for i, l in enumerate(p) if l.startswith("/-- **The energy controls every mode**"))
end = next(i for i, l in enumerate(p) if l.startswith("  · nlinarith [mul_nonneg hμ.le (mul_nonneg"))
block = "\n".join(p[start:end + 1])
E = [("    exact signed_return_iff _ s hs",
      "    exact signed_return_iff _ s hs\n\n" + block),
     ("#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum\n",
      "#print axioms Patterns.Spaces.Charge.formTargets_of_spectrum\n#print axioms Patterns.Spaces.Charge.energy_controls_modes\n")]
L = io.open(live, encoding="utf-8").read().replace("\r\n", "\n")
C = io.open(corr, encoding="utf-8").read().replace("\r\n", "\n")
for old, new in E:
    print("live: found %d; corrected copy: found %d" % (L.count(old), C.count(old)))
    assert L.count(old) == 1 and C.count(old) == 1
    C = C.replace(old, new)
io.open(out, "w", encoding="utf-8", newline="\n").write(C)
lines = ["", "## RLP1-S1 · `Patterns\Spaces\Charge.lean` · after `formTargets_of_spectrum` · STATEMENT, OPTIONAL (adds a theorem; changes none)", "",
         "Why: target T7 of `FormTargets` is called \"the energy is a norm\" and states definiteness only; SEL-01 (section 1, Inputs) asks of the energy \"a conserved norm of the state that controls the displacement\". This adds the control, for every positive inertia and every spectrum with a positive least lowest frequency. Not needed by any verdict; RLP1-08 (a) is enough without it. Compiled by the reviewer in place, inside a copy of the module with every comment correction applied (`rev-lean-p1_scratch\R3.lean`); `#print axioms`: propext, Classical.choice, Quot.sound. Apply after RLP1-01 to RLP1-11. Two replacements.", ""]
for i, (old, new) in enumerate(E, 1):
    lines += ["Old text (%d of 2):" % i, "", "````text", old.rstrip("\n"), "````", "", "New text (%d of 2):" % i, "", "````text", new.rstrip("\n"), "````", ""]
io.open(md, "a", encoding="utf-8", newline="\n").write("\n".join(lines))
print("written", out, "and appended to", md)
