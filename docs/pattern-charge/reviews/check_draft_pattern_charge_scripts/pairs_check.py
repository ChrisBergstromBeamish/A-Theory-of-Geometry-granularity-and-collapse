"""CHECK-DRAFT-PATTERN-CHARGE: recompute the pair numbers of `pairedRows` and the reply's note 2.6.

(1) From the generated PairsEd3.lean (the cases the draft's `pairCases` collects):
    the number of cases, the charge verdicts, the alarms, and the cases whose two
    charge labels both begin with OBSERVED.
(2) From the census CSV of edition 3, my own pairing by entry, by the census-made
    name, by opposite MC number, or by consecutive particle-row id (never by charge),
    and the charge sum of every case, in exact arithmetic.

    python -I -B -X utf8 pairs_check.py <patterns root>
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(sys.argv[1])
src = (ROOT / "particle-patterns" / "ParticlePatterns" / "PairsEd3.lean").read_text(encoding="utf-8")

THM = re.compile(r"theorem (pair_(\d{4})_(\d{4})) :\s*compareRows r\d{4} r\d{4} =\s*⟨([^⟩]*)⟩.*?labels r\d{4} =\s*(\[[^\]]*\]) ∧\s*labels r\d{4} =\s*(\[[^\]]*\])", re.S)
cases = []
for m in THM.finditer(src):
    name, a, b, tup, la, lb = m.groups()
    fields = [x.strip() for x in tup.split(",")]
    first = lambda s: re.findall(r'"([^"]*)"', s)[0]
    cases.append({"name": name, "a": "CEN-" + a, "b": "CEN-" + b, "kind": fields[0],
                  "charge": fields[3], "la": first(la), "lb": first(lb)})
print("cases parsed:", len(cases), "(draft 665)")
st = Counter(c["charge"] for c in cases)
print("charge verdicts:", dict(st), "(draft admitted 663)")
print("charge alarms:", [(c["a"], c["b"]) for c in cases if c["charge"] == ".alarm"],
      "(draft [(CEN-0011,CEN-0011),(CEN-0013,CEN-0013)])")
two = [(c["a"], c["b"]) for c in cases
       if c["a"] != c["b"] and c["la"].startswith("OBSERVED") and c["lb"].startswith("OBSERVED")]
print("both charge labels OBSERVED-prefixed:", two,
      "(draft [(CEN-0011,CEN-0012),(CEN-0015,CEN-0016),(CEN-0477,CEN-0478)])")
print("kinds:", dict(Counter(c["kind"] for c in cases)))

# (2) my own pairing from the CSV
with open(ROOT / "quarks" / "evidence" / "census-ed3" / "census.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
by_entry = defaultdict(list)
for r in rows:
    by_entry[r["entry"]].append(r)
methods = Counter()
mine = []
used = set()
for a in rows:
    if a["cc_type"] != "A":
        continue
    cand = [p for p in by_entry[a["entry"]] if p["cc_type"] in ("P", "S")]
    if "antiparticle by convention" in a["row_origin"]:
        hit = [p for p in cand if a["name"] == "anti(" + p["name"] + ")"]
        meth = "census-made name"
    elif a["mc_number"]:
        hit = [p for p in cand if p["mc_number"] and int(p["mc_number"]) == -int(a["mc_number"])]
        meth = "opposite MC number"
    else:
        hit = [p for p in cand if p["particle_row_id"] and int(p["particle_row_id"]) == int(a["particle_row_id"]) - 1]
        meth = "consecutive particle-row id"
    assert len(hit) == 1 and hit[0]["census_id"] not in used, a["census_id"]
    used.add(hit[0]["census_id"])
    methods[meth] += 1
    mine.append((hit[0], a))
selfs = [(p, p) for p in rows if p["cc_type"] == "S"]
methods["self flag"] = len(selfs)
print("my pairing methods:", dict(methods), "total", sum(methods.values()),
      "(reply: 255 opposite-MC, 245 consecutive row-id, 25 census-made, 140 self flags)")
mine_ids = sorted((p["census_id"], a["census_id"]) for p, a in mine + selfs)
lean_ids = sorted((c["a"], c["b"]) for c in cases)
print("my pair list equals the Lean's:", mine_ids == lean_ids)


def q(r):
    return Fraction(r["charge"]).limit_denominator(3) if r["charge"] else None


sums = Counter()
for p, a in mine + selfs:
    x, y = q(p), q(a)
    if x is None or y is None:
        sums["no reading"] += 1
    elif x + y == 0:
        sums["sum zero"] += 1
    else:
        sums["sum nonzero"] += 1
print("charge sums by my pairing:", dict(sums))
