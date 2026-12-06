"""Check the draft's `ledger`, `indexSort` and `verdicts` (theorem `edition_inventory`) against their sources.

CHECK-DRAFT-ATTR-STANDING-WAVES, 4 December 2026. Standard library only.
Run: python -I -B -X utf8 ledger_check.py

Sources, read from disk (paths passed in full below; nothing retyped):
- DEFINITIONS_ATTRIBUTES_v0.1.md, Part 9, "Counts" (the table rows Q-1 ... E-1, and "All").
- ATTRIBUTES_BY_SPACE_v0.1.md, section 3 (the seven groups of the 23 rows).
- I-index.md, "The 31 rows at a glance", the Key column (rows 1 to 31).
- The draft AttrStandingWaves.lean (the definitions `ledger`, `indexSort`, `verdicts`).
"""
import re
import sys

AX = r"C:\physics\user\lean\patterns\reports\unified\axioms_premises"
DEF = AX + r"\DEFINITIONS_ATTRIBUTES_v0.1.md"
ABS = AX + r"\ATTRIBUTES_BY_SPACE_v0.1.md"
IDX = r"C:\physics\user\projects\design-engine-round-loop\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices\I-index.md"
DRAFT = (r"C:\physics\user\Desktop\Claude Code Handoff docs\GR-Dec 3\theory_repo\docs"
         r"\attr-standing-waves\codex_draft\AttrStandingWaves.lean")

problems = []


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


# ---- the draft's data -------------------------------------------------------------------------
draft = read(DRAFT)
m = re.search(r"def ledger : List Entry := \[(.*?)\]\n\n", draft, re.S)
entries = re.findall(r"⟨\.(\w+), \"([^\"]+)\", (\d+), \[(.*?)\],\s*\[(.*?)\], \[(.*?)\], \[(.*?)\], (\d+)⟩",
                     m.group(1), re.S)


def ids(s):
    return re.findall(r"\"([^\"]+)\"", s)


ledger = [dict(space=e[0], id=e[1], chars=int(e[2]), proved=ids(e[3]), derived=ids(e[4]),
               outstanding=ids(e[5]), decisions=ids(e[6]), obs=int(e[7])) for e in entries]
print(f"draft ledger: {len(ledger)} entries")

# ---- DEF Part 9 -------------------------------------------------------------------------------
defs = read(DEF)
part9 = defs.split("## Part 9. Counts")[1].split("## Part 10")[0]
rows = [l for l in part9.splitlines() if l.startswith("| ") and not l.startswith("| Entry") and "---" not in l]


def first_int(cell):
    mm = re.match(r"\s*\**(\d+)", cell)
    return int(mm.group(1)) if mm else None


def cell_ids(cell):
    mm = re.search(r"\(([^)]*)\)", cell)
    return [x.strip() for x in mm.group(1).split(",")] if mm else []


src = {}
for l in rows:
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    key = c[0].split()[0].strip("*")
    src[key] = dict(chars=first_int(c[1]), rows=first_int(c[2]), proved=first_int(c[3]),
                    derived=first_int(c[4]), outstanding=first_int(c[5]), decisions=first_int(c[6]),
                    obs=first_int(c[7]), proved_ids=cell_ids(c[3]), derived_ids=cell_ids(c[4]),
                    outstanding_ids=cell_ids(c[5]), decision_ids=cell_ids(c[6]))

for e in ledger:
    s = src.get(e["id"])
    if s is None:
        problems.append(f"{e['id']}: not in DEF Part 9")
        continue
    for k_d, k_s in (("chars", "chars"), ("obs", "obs")):
        if e[k_d] != s[k_s]:
            problems.append(f"{e['id']} {k_d}: draft {e[k_d]} vs DEF {s[k_s]}")
    for k in ("proved", "derived", "outstanding", "decisions"):
        if len(e[k]) != s[k]:
            problems.append(f"{e['id']} {k}: draft {len(e[k])} vs DEF {s[k]}")
        sid = s[{"proved": "proved_ids", "derived": "derived_ids", "outstanding": "outstanding_ids",
                 "decisions": "decision_ids"}[k]]
        if sid and sid != e[k]:
            problems.append(f"{e['id']} {k} ids: draft {e[k]} vs DEF {sid}")
        if not sid and e[k]:
            print(f"  note: {e['id']} {k}: DEF prints a number only ({s[k]}); draft names {e[k]}")
    nrows = sum(len(e[k]) for k in ("proved", "derived", "outstanding", "decisions"))
    if nrows != s["rows"]:
        problems.append(f"{e['id']} rows: draft {nrows} vs DEF {s['rows']}")

tot = src["All"]
calc = dict(chars=sum(e["chars"] for e in ledger),
            rows=sum(len(e[k]) for e in ledger for k in ("proved", "derived", "outstanding", "decisions")),
            proved=sum(len(e["proved"]) for e in ledger), derived=sum(len(e["derived"]) for e in ledger),
            outstanding=sum(len(e["outstanding"]) for e in ledger),
            decisions=sum(len(e["decisions"]) for e in ledger), obs=sum(e["obs"] for e in ledger))
for k, v in calc.items():
    print(f"  total {k:11s}: draft {v:3d}   DEF 'All' {tot[k]:3d}   {'MATCH' if v == tot[k] else 'DIFFERS'}")
    if v != tot[k]:
        problems.append(f"total {k}: {v} vs {tot[k]}")
allids = [x for e in ledger for k in ("proved", "derived", "outstanding", "decisions") for x in e[k]]
print(f"  row ids distinct: {len(allids) == len(set(allids))} ({len(allids)} ids)")
print(f"  spaces: {sorted(set(e['space'] for e in ledger))} ({len(set(e['space'] for e in ledger))})")

# ---- ATTRIBUTES_BY_SPACE section 3 ----------------------------------------------------------
m2 = re.search(r"def indexSort : List \(List Nat\) :=\s*\[(.*?)\]\n\n", draft, re.S)
draft_sort = [list(map(int, re.findall(r"\d+", g))) for g in re.findall(r"\[([\d,\s]*)\]", m2.group(1))]
abs_ = read(ABS)
sec3 = abs_.split("## 3. The 23 index rows")[1].split("## 4.")[0]
groups = []
for l in sec3.splitlines():
    if l.startswith("| ") and not l.startswith("| Where") and "---" not in l:
        cell = l.strip().strip("|").split("|")[1]
        # a row number is a number that starts an item: at the cell start or after " · "
        nums = [int(x) for x in re.findall(r"(?:^|·)\s*(\d+)\s+[a-zA-Z]", cell)]
        groups.append(nums)
print("ATTRIBUTES_BY_SPACE section 3 groups:", groups)
print("draft indexSort                      :", draft_sort)
if groups != draft_sort:
    problems.append(f"indexSort differs: {groups} vs {draft_sort}")
flat = [x for g in draft_sort for x in g]
rest = sorted(set(range(1, 32)) - set(flat))
print(f"  23 rows: {len(flat)}, distinct {len(set(flat)) == len(flat)}; the other rows: {rest}")
if rest != [1, 2, 3, 4, 5, 18, 25, 26]:
    problems.append(f"complement {rest}")

# ---- I-index key column -----------------------------------------------------------------------
idx = read(IDX)
glance = idx.split("## The 31 rows at a glance")[1].split("**Counts.**")[0]
key = {}
for l in glance.splitlines():
    mm = re.match(r"\|\s*(\d+)\s*\|[^|]*\|[^|]*\|\s*([^|]+?)\s*\|", l)
    if mm:
        key[int(mm.group(1))] = mm.group(2)
classes = {"2": [], "1 + 2": [], "1": [], r"\(M^{3,1}\)": [], "3": []}
for r, k in sorted(key.items()):
    classes.setdefault(k, []).append(r)
src_verdicts = [classes["2"], classes["1 + 2"], classes["1"], classes[r"\(M^{3,1}\)"], classes["3"]]
m3 = re.search(r"def verdicts : List \(List Nat\) :=\s*\[(.*?)\]\n\n", draft, re.S)
draft_verdicts = [list(map(int, re.findall(r"\d+", g))) for g in re.findall(r"\[([\d,\s]*)\]", m3.group(1))]
print("I-index keys (2 | 1+2 | 1 | M3,1 | 3):", src_verdicts)
print("draft verdicts                       :", draft_verdicts)
if src_verdicts != draft_verdicts:
    problems.append("verdicts differ")
print(f"  rows read from the table: {len(key)}")

print()
print("PROBLEMS:" if problems else "NO DIFFERENCE between the draft's data and its three sources.")
for p in problems:
    print("  -", p)
sys.exit(1 if problems else 0)
