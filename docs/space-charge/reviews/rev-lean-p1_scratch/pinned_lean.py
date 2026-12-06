"""REV-LEAN-P1: which Lean files of the root the quark freeze pins, and which it does not (read only).

    python -I -B -X utf8 pinned_lean.py <root> <freeze.json>
"""
import json
import os
import sys

root, fz = sys.argv[1], sys.argv[2]
d = json.load(open(fz, encoding="utf-8"))
pinned = {p.replace("\\", "/") for p in d["files"]}
allf = []
for top in ("Patterns", "Pilot"):
    for dp, dn, fn in os.walk(os.path.join(root, top)):
        for f in fn:
            if f.endswith(".lean"):
                allf.append(os.path.relpath(os.path.join(dp, f), root).replace("\\", "/"))
for f in ("Patterns.lean", "Pilot.lean"):
    allf.append(f)
allf.sort()
pin = [f for f in allf if f in pinned]
unpin = [f for f in allf if f not in pinned]
print("Lean files under Patterns/ and Pilot/ (with the two root files):", len(allf))
print("pinned by the freeze:", len(pin))
print("not pinned:", len(unpin))
for f in unpin:
    print("  NOT PINNED", f)
for f in ("Patterns/Analysis/Electric.lean", "Patterns/Analysis/Spectra.lean",
          "Patterns/Finite/Algebra.lean", "Pilot/P/Lemmas.lean", "Pilot/P/Constants.lean",
          "Pilot/Pages/InternalSpaces/Electric/E1/Targets.lean"):
    print(f, "pinned" if f in pinned else "NOT pinned")
