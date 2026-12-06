"""CHECK-DRAFT-PATTERN-CHARGE: the STOP on 2.8 against the S027 listing on file.

Reads evidence/UNI-05/frac/S027_free_quark_searches_listing.md and
evidence/UNI-05/frac/lee_2002_primary.json (the files the draft's run_cmd reads)
and prints, section by section:
  - the number of measurement lines (the listing prints its own count);
  - every line whose events field is not 0;
  - every line whose quoted value is not a limit (no '<' and no 'upper limit');
  - every note that mentions a candidate, a found charge or tracks;
  - the four entries the draft's run_cmd checks, with their events fields.

    python -I -B -X utf8 s027_check.py <patterns root>
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
FRAC = ROOT / "evidence" / "UNI-05" / "frac"
lines = (FRAC / "S027_free_quark_searches_listing.md").read_text(encoding="utf-8").split("\n")

sections, cur = {}, None
for ln in lines:
    if ln.startswith("#### "):
        cur = ln[5:].split(" · ")[0]
        sections[cur] = {"printed": None, "entries": [], "notes": {}}
    elif cur and ln.startswith("Measurements in the listing:"):
        sections[cur]["printed"] = int(re.findall(r"\d+", ln)[0])
    elif cur and ln.startswith("- "):
        sections[cur]["entries"].append(ln[2:])
    elif cur and ln.strip().startswith("Note "):
        k, v = ln.strip().split(":", 1)
        sections[cur]["notes"][k.replace("Note", "").strip()] = v.strip()

total_nonzero = 0
for name, s in sections.items():
    n = len(s["entries"])
    print(f"\n== {name}: {n} lines (listing prints {s['printed']})")
    for e in s["entries"]:
        parts = e.split(" · ")
        who = parts[0]
        ev = [p for p in parts if p.startswith("events ")]
        evtxt = ev[0][7:] if ev else "(no events field)"
        nums = [int(x) for x in re.findall(r"\d+", evtxt)] if ev else []
        val = [p for p in parts if re.match(r"(X-SECT|FLUX|QUARKS/ NUCLEON)", p)]
        valtxt = val[0] if val else ""
        head = valtxt.split("[")[0].strip()
        is_limit = ("<" in head) or ("upper limit" in valtxt.split(";")[0])
        notes = re.findall(r"note (\d+)", e)
        chg = re.findall(r"CHG ([^\[]*)\[", e)
        flag = []
        if nums and any(nums):
            flag.append(f"events {evtxt}")
            total_nonzero += 1
        if not is_limit:
            flag.append(f"value not a limit: '{head}'")
        for k in notes:
            t = s["notes"].get(k, "")
            if re.search(r"(?i)candidate|consistent with charge|charge \+-0|found|anisotropic|No events", t):
                flag.append(f"note {k}: {t}")
        if flag:
            print(f"  {who} | CHG {chg[0].strip() if chg else ''} | " + " | ".join(flag))
print("\nlines with a nonzero events field:", total_nonzero)

print("\nThe run_cmd's four entries:")
rho = sections["S027RHO"]["entries"] + sections["S027FR"]["entries"] + sections["S027C"]["entries"]
for paper in ("CHATRCHYAN 2013AR", "AKERS 1995R", "LEE 2002", "HALYO 2000"):
    hits = [e for e in rho if e.startswith(paper + " ·")]
    print(" ", paper, [re.findall(r"events [^·]*", h)[0].strip() for h in hits])

lee = json.loads((FRAC / "lee_2002_primary.json").read_text(encoding="utf-8"))
for r in lee["readings"]:
    t = r.get("text_verbatim", "") + " " + r.get("caption_verbatim", "")
    if re.search(r"Halyo|LaRue|null results|did not find", t):
        print("\nLee 2002 record:", r["quantity"], "::", t.strip())
