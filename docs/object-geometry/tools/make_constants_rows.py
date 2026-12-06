# make_constants_rows.py: reads the Layer 3 tables of the Geometry's library file (read only) and
# writes constants_rows.json beside this script: one row per constant item, with its term, its row
# id, its item (as the file words it) and its state, with the changes that object-geometry's SPEC
# 3.7 applies (S-b FREE BY RESULT by amplitude_symmetry; X-j a pointer to AN-4). Pointer rows (held
# elsewhere) are kept with state POINTER and are not counted. Picture 5 and the tallies of 3.10 are
# drawn from the output; nothing on the page is computed from it as a result.
# Run: python -I -B -X utf8 make_constants_rows.py
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"LEAN\patterns\reports\unified\axioms_premises\OBJECT_GEOMETRY_v0.1.md"
OUT = os.path.join(HERE, "constants_rows.json")
TERMS = {"M3": "M³", "time (1)": "M¹", "electric charge": "K_Q", "spin": "K_S", "colour": "K_C",
         "flavour": "K_F", "inertia": "K_I", "gravitational coupling": "K_G", "charge coupling": "K_E",
         "no single space": "across the spaces"}
APPLIED = {"S-b": ("FREE BY RESULT", "SPEC 3.7: amplitude_symmetry (GENERAL); space-spin H3"),
           "X-j": ("POINTER", "SPEC 3.7: a pointer to AN-4 (lib-anchors), G as CODATA 2022 prints it")}


def state_of(raw):
    s = raw.strip()
    if s.startswith("held by"):
        return "POINTER"
    if s.startswith("NOT FIXED"):
        return "NOT FIXED"
    if s.startswith("FREE BY RESULT"):
        return "FREE BY RESULT"
    if s.startswith("FIXED") or s.startswith("DEFINED"):
        return "FIXED"
    raise SystemExit("unknown state: " + s)


def main():
    with open(SRC, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    rows, term = [], None
    for n, line in enumerate(lines, start=1):
        if line.startswith("## Layer 3. Constants of "):
            term = TERMS[line[len("## Layer 3. Constants of "):].strip()]
            continue
        if line.startswith("## ") and not line.startswith("## Layer 3."):
            term = None
        if term is None:
            continue
        m = re.match(r"\| ([A-Z0-9]+-[a-z]) \| ([^|]+) \| ([^|]+) \|", line)
        if not m:
            continue
        rid, item, raw = m.group(1), m.group(2).strip(), m.group(3)
        st = state_of(raw)
        row = {"term": term, "row": rid, "item": item, "state_on_file": st, "state": st, "line": n}
        if rid in APPLIED:
            row["state"], row["applied"] = APPLIED[rid]
        rows.append(row)
    tally = {}
    for r in rows:
        t = tally.setdefault(r["term"], {"items": 0, "FIXED": 0, "NOT FIXED": 0, "FREE BY RESULT": 0})
        if r["state"] == "POINTER":
            continue
        t["items"] += 1
        t[r["state"]] += 1
    total = {k: sum(t[k] for t in tally.values()) for k in ("items", "FIXED", "NOT FIXED", "FREE BY RESULT")}
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"_about": "From the Layer 3 tables of OBJECT_GEOMETRY_v0.1.md (read only), with the "
                   "changes of object-geometry SPEC 3.7 applied (S-b, X-j). Written by "
                   "make_constants_rows.py.", "source": SRC, "rows": rows, "tally": tally, "total": total},
                  fh, ensure_ascii=False, indent=1)
    for k, t in tally.items():
        print(k, t)
    print("total", total)


if __name__ == "__main__":
    main()
