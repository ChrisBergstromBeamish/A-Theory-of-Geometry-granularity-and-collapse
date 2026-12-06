"""REV-LEAN-P1: every file the quark freeze pins, against the root as it is now (read only).

    python -I -B -X utf8 freeze_check.py <root> <freeze.json>

Paths inside the root are checked; a path outside the root (an absolute path) is only listed,
not opened (the wall)."""
import hashlib
import json
import os
import sys

root, fz = sys.argv[1], sys.argv[2]
d = json.load(open(fz, encoding="utf-8"))
same = diff = miss = 0
notes = []
for p, h in d["files"].items():
    q = p.replace("\\", "/")
    if q[1:3] == ":/" or q.startswith("/"):
        notes.append(("OUTSIDE ROOT, not opened", p))
        continue
    path = os.path.join(root, q)
    if not os.path.exists(path):
        miss += 1
        notes.append(("MISSING", p))
        continue
    hh = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if hh == h:
        same += 1
    else:
        diff += 1
        notes.append(("DIFFERS", p))
print("freeze edition", d.get("edition"), d.get("date"), "files", len(d["files"]))
print("same", same, "differs", diff, "missing", miss)
for n in notes:
    print(n[0], n[1])
