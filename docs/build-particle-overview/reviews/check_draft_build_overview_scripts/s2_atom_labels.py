"""CHECK-DRAFT-BUILD-OVERVIEW, script 2.
Read the labels claims.json gives to the atoms the draft names, so each label in the draft's
docstrings can be compared with its frozen label. Also print label_notes and the atoms whose
id or text mentions the named strings.
Run: python -I -B -X utf8 s2_atom_labels.py
"""
import json, pathlib

CLAIMS = pathlib.Path(r"C:\physics\user\lean\patterns\quarks\reports\claims.json")
m = json.loads(CLAIMS.read_text(encoding="utf-8"))
atoms = m["atoms"]
print("atom keys:", sorted(atoms[0].keys()))
want = ["I03", "TIME", "EL_P5", "EL-P5", "ANCHOR", "TRIP", "TURN", "CU_P11", "CU-P11", "C_LIFT", "C-LIFT",
        "HIST", "AS_P", "AS-P", "UP_N", "UP-N", "C_DOMAIN", "C-DOMAIN", "IP3", "RP", "OC", "BNC"]
for a in atoms:
    blob = json.dumps(a, ensure_ascii=False)
    if any(w in blob for w in want):
        idv = a.get("id") or a.get("name")
        print(f"- {idv} | label={a.get('label')} | {str(a.get('statement') or a.get('text') or a.get('lean') or '')[:160]}")
print()
print("label_notes:", json.dumps(m.get("label_notes"), ensure_ascii=False)[:3000])
print()
print("reserved_atoms:", json.dumps(m.get("reserved_atoms"), ensure_ascii=False)[:1500])
