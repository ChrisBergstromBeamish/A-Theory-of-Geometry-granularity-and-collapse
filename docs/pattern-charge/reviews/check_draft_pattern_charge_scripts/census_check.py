"""CHECK-DRAFT-PATTERN-CHARGE: recompute the census numbers the draft states.

Independent of the draft's Lean: parses the generated census modules (the
rows the draft's theorems range over) and the census CSV files, in exact
rational arithmetic (fractions.Fraction). Run as:

    python -I -B -X utf8 census_check.py <patterns root>

Prints every number with the draft's value beside it.
"""
import csv
import math
import re
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(sys.argv[1])
PP = ROOT / "particle-patterns" / "ParticlePatterns"
EV = ROOT / "quarks" / "evidence"

ROW_RE = re.compile(r"^def (r\d{4}) : CensusRow where$", re.M)
STR_FIELD = re.compile(r'^  (censusId|name|origin|familyFlag) := "([^"]*)"$', re.M)
FAMILY = re.compile(r'^  family := ⟨"([^"]*)", "([^"]*)", \(\)⟩$', re.M)
CHARGE = re.compile(r'^  charge := ⟨"([^"]*)", "([^"]*)", (.*)⟩$', re.M)
PROPS = re.compile(r"^  electricProperties := (.*)$", re.M)
PROP_ITEM = re.compile(
    r'⟨"([^"]*)", ⟨"([^"]*)", "([^"]*)", \.(wholeBand|wholeAbsLimit|shareBand) (.*?)⟩⟩')


def rat(text):
    """Exact rational from a Lean literal such as (-2 / 3), 1, (1 / 1000)."""
    t = text.strip()
    while t.startswith("(") and t.endswith(")"):
        t = t[1:-1].strip()
    if "/" in t:
        a, b = t.split("/")
        return Fraction(int(a.strip().strip("()")), int(b.strip().strip("()")))
    return Fraction(int(t))


TOKEN = re.compile(r"\((-?\d+) / (\d+)\)|\((-?\d+)\)|(-?\d+)")


def args(text):
    """The arguments of a constructor: '(14 / 25) (18 / 25)' -> two rationals."""
    out = []
    for a, b, c, d in TOKEN.findall(text):
        if a:
            out.append(Fraction(int(a), int(b)))
        else:
            out.append(Fraction(int(c or d)))
    return out


def parse_module(folder):
    rows = []
    files = sorted((PP / folder).glob("Batch0*.lean"))
    for f in files:
        src = f.read_text(encoding="utf-8")
        starts = [m.start() for m in ROW_RE.finditer(src)] + [len(src)]
        for a, b in zip(starts, starts[1:]):
            block = src[a:b]
            end = block.find("\ntheorem ")
            if end > 0:
                block = block[:end]
            d = dict(STR_FIELD.findall(block))
            fam = FAMILY.search(block)
            ch = CHARGE.search(block)
            pr = PROPS.search(block)
            val = ch.group(3).strip()
            if val == "none":
                q = None
            else:
                q = rat(val[len("(some "):-1]) if val.startswith("(some ") else rat(val)
            props = []
            for node, text, label, kind, rest in PROP_ITEM.findall(pr.group(1)):
                props.append((node, label, kind, args(rest)))
            rows.append({"id": d["censusId"], "name": d["name"], "origin": d["origin"],
                         "flag": d["familyFlag"], "family": fam.group(1), "family_label": fam.group(2),
                         "charge_label": ch.group(2), "q": q, "props": props})
    return rows


def readings(r):
    """CensusRow.electricReadings: (kind, values, first label)."""
    out = []
    if r["q"] is not None:
        out.append(("share" if r["flag"] == "Q" else "whole", [r["q"]], r["charge_label"]))
    for node, label, kind, vals in r["props"]:
        out.append((kind, vals, label))
    return out


def admitted(kind, vals):
    """Reading.Admitted, exactly as Reconciliation.lean defines it."""
    if kind == "whole":
        return vals[0].denominator == 1
    if kind == "share":
        q = vals[0]
        i = abs(q) + abs(1 - q)
        return (1 - i) / 2 <= q <= (1 + i) / 2
    if kind == "wholeBand":
        lo, hi = vals
        return math.ceil(lo) <= hi
    if kind == "wholeAbsLimit":
        return vals[0] > 0
    if kind == "shareBand":
        lo, hi = vals
        return lo <= hi
    raise ValueError(kind)


def basis(r):
    """The basis classes of SPEC 2.3, my own reading of the census labels:
    0 own tag, 1 daughters, 2 attribution (census-made partner), 3 assignment,
    4 search hypothesis, 5 part (no whole reading), 6 anything else."""
    rs = readings(r)
    if not rs:
        return None
    ranks = []
    for kind, vals, label in rs:
        if kind in ("share", "shareBand"):
            continue
        if kind == "wholeAbsLimit" and vals[0] > 1:
            continue
        if r["family"] == "search entry":
            ranks.append(4)
        elif r["origin"] == "census: antiparticle by convention":
            ranks.append(2)
        elif label == "OBSERVED via daughters, on charge conservation (named premise)":
            ranks.append(1)
        elif label in ("OBSERVED", "OBSERVED-as-evaluated where a value is given"):
            ranks.append(0)
        elif label == "IMPORT":
            ranks.append(3)
        else:
            ranks.append(6)
    return min(ranks) if ranks else 5


def report_module(folder, draft_basis):
    rows = parse_module(folder)
    inv = Counter()
    empty = []
    for r in rows:
        rs = readings(r)
        if not rs:
            inv["noReading"] += 1
            empty.append((r["id"], r["name"]))
        elif all(admitted(k, v) for k, v, _ in rs):
            inv["admitted"] += 1
        else:
            inv["alarm"] += 1
    b = Counter(basis(r) for r in rows)
    counts = [b.get(i, 0) for i in range(7)]
    print(f"[{folder}] rows {len(rows)}; admitted {inv['admitted']}, alarm {inv['alarm']}, "
          f"noReading {inv['noReading']}; empty rows {empty}")
    print(f"[{folder}] basis [own, daughters, attribution, assignment, search, part, other] = {counts}"
          f"; draft {draft_basis}; {'AGREE' if counts == draft_basis else 'DIFFER'}")
    return rows


def main():
    ed1 = report_module("Census", [2, 0, 25, 1154, 2, 12, 0])
    ed2 = report_module("CensusEd2", [8, 247, 25, 901, 2, 12, 0])
    ed3 = report_module("CensusEd3", [8, 247, 25, 901, 2, 12, 0])

    # whole sectors (CensusEd3.wholeSector: listed subject, not a quark)
    listed = lambda r: r["family"] != "search entry" and r["origin"] != "census: antiparticle by convention"
    ws = [r["q"] for r in ed3 if listed(r) and r["flag"] != "Q" and r["q"] is not None]
    order = []
    for q in ws:
        if q not in order:
            order.append(q)
    c = Counter(ws)
    print("whole sectors in order of first occurrence:", [str(x) for x in order], "(draft [0,1,-1,2,-2])")
    print("whole-sector counts at -2,-1,0,1,2:", [c[Fraction(k)] for k in (-2, -1, 0, 1, 2)],
          "(draft (26,259,563,282,26))")
    print("every whole sector an integer:", all(q.denominator == 1 for q in ws))

    # quark rows
    qc = [r["q"] for r in ed3 if r["flag"] == "Q" and r["q"] is not None]
    print("quark charges:", len(qc), sorted(set(str(x) for x in qc)))
    thirds = {Fraction(1, 3), Fraction(-1, 3), Fraction(2, 3), Fraction(-2, 3)}
    print("all quark charges in the thirds:", all(q in thirds for q in qc))
    for q in sorted(thirds):
        print(f"  {q}: share admitted {admitted('share', [q])}, whole admitted {admitted('whole', [q])}")
    bad = [r["id"] for r in ed3 if r["flag"] != "Q" and any(k in ("share", "shareBand") for k, _, _ in readings(r))]
    print("non-quark rows with a share reading:", bad)

    # the property cells
    for r in ed3:
        for node, label, kind, vals in r["props"]:
            print(f"property {r['id']} {r['name']} {node} [{label}] {kind} {[str(v) for v in vals]}")
    top = [r for r in ed3 if r["id"] == "CEN-0031"][0]
    lo, hi = top["props"][0][3]
    print("top window", lo, hi, "= [0.64-0.08, 0.64+0.08]:", (lo, hi) == (Fraction(56, 100), Fraction(72, 100)),
          "; 2/3 inside:", lo <= Fraction(2, 3) <= hi, "; t charge", top["q"])
    for rid in ("CEN-0001", "CEN-0015", "CEN-0016", "CEN-0479", "CEN-0010", "CEN-0012", "CEN-0477", "CEN-0478"):
        r = [x for x in ed3 if x["id"] == rid][0]
        print(f"label {rid} {r['name']}: charge {r['q']} [{r['charge_label']}] basis {basis(r)}")

    # editions 3, 4, 5 on the draft's 22 electric source fields (CSV; census.json is not on this laptop)
    fields = ["census_id", "row_origin", "entry", "family_db_flag", "family_db", "family", "family_label",
              "name", "cc_type", "charge", "charge_text", "charge_label", "mc_charge_check",
              "charge_property_nodes", "spin_property_nodes", "property_nodes_label", "charge_status",
              "charge_status_strength", "charge_status_quote", "charge_status_source", "charge_status_note",
              "charge_class"]

    def load(ed):
        with open(EV / ed / "census.csv", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    eds = {e: load(e) for e in ("census", "census-ed2", "census-ed3", "census-ed4", "census-ed5")}
    proj = {e: [[row.get(k) for k in fields] for row in rs] for e, rs in eds.items()}
    for e in ("census-ed4", "census-ed5"):
        print(f"{e} equals census-ed3 on the 22 electric fields: {proj[e] == proj['census-ed3']}")
    print("census-ed2 equals census-ed3 on the 22 electric fields:", proj["census-ed2"] == proj["census-ed3"])
    diff = Counter()
    cells = 0
    for a, b in zip(eds["census"], eds["census-ed2"]):
        if a["charge_label"] != b["charge_label"]:
            cells += 1
            diff[(a["charge_label"], b["charge_label"])] += 1
    print("edition 1 -> 2 charge_label changes:", cells, dict(diff))
    present = [k for k in fields if k not in eds["census"][0]]
    print("fields absent from the edition 1 CSV:", present)


if __name__ == "__main__":
    main()
