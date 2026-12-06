# count_lean.py: a CHECK of the numbers the page lib-lean prints (SPEC T.1 and T.2), by reading only.
# Written by BUILD-lib-lean, 6 December 2026. It is NOT the program P-L1 of the SPEC (T.6: the full index, with
# tags, holders and physics pages, is a task for Codex); it only re-counts what the SPEC counted, so that the page
# says today's numbers. No build, no git command, no file written outside this document's reviews folder.
#
# For each library of the two Lean roots (from each root's lakefile.toml): the module files (<Lib>.lean and every
# .lean file under <srcDir>/<Lib>/, no .lake), each compared with the same path in the public clone, line ends
# ignored: PUBLIC-EQUAL, PUBLIC-CHANGED (the root's copy differs from the published one), or NOT PUBLIC.
# Writes ..\reviews\BUILD-lib-lean_work\lean_counts.json and prints the totals.
# Run: python -I -B -X utf8 count_lean.py
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
WORK = os.path.join(ART, "reviews", "BUILD-lib-lean_work")
CLONES = r"SITES"
ROOTS = {
    "ROOT-G": (r"LEAN\gemini", os.path.join(CLONES, "lean-proofs", "general-relativity")),
    "ROOT-L": (r"LEAN\patterns", os.path.join(CLONES, "particle-reconstruction-lean-proofs")),
}
# where a file's physics proof would stand (R24: the same path, the ending .md); ROOT-L has no folder there yet
PHYS = {"ROOT-G": os.path.join(CLONES, "physics-proofs", "general-relativity"), "ROOT-L": None}


def libs(root):
    with open(os.path.join(root, "lakefile.toml"), encoding="utf-8") as fh:
        t = fh.read()
    out = []
    for block in t.split("[[lean_lib]]")[1:]:
        name = re.search(r'^name\s*=\s*"([^"]+)"', block, re.M).group(1)
        m = re.search(r'^srcDir\s*=\s*"([^"]+)"', block, re.M)
        out.append((name, m.group(1) if m else "."))
    return out


def norm(path):
    with open(path, "rb") as fh:
        b = fh.read()
    return b.replace(b"\r\n", b"\n")


def modules(root, name, src):
    base = os.path.normpath(os.path.join(root, src))
    files = []
    top = os.path.join(base, name + ".lean")
    if os.path.isfile(top):
        files.append(top)
    folder = os.path.join(base, name)
    for dp, dn, fn in os.walk(folder):
        dn[:] = sorted(d for d in dn if d != ".lake")
        for f in sorted(fn):
            if f.endswith(".lean"):
                files.append(os.path.join(dp, f))
    return [os.path.relpath(f, root).replace(os.sep, "/") for f in files]


def main():
    report = {}
    for rid, (root, pub) in ROOTS.items():
        rows = []
        for name, src in libs(root):
            for rel in modules(root, name, src):
                local = os.path.join(root, rel.replace("/", os.sep))
                there = os.path.join(pub, rel.replace("/", os.sep))
                if os.path.isfile(there):
                    state = "PUBLIC-EQUAL" if norm(local) == norm(there) else "PUBLIC-CHANGED"
                else:
                    state = "NOT PUBLIC"
                phys = None
                if PHYS[rid]:
                    phys = os.path.isfile(os.path.join(PHYS[rid], rel[:-5].replace("/", os.sep) + ".md"))
                rows.append({"lib": name, "path": rel, "state": state, "physics_page": phys,
                             "sha256": hashlib.sha256(norm(local)).hexdigest()})
        # public .lean module files of the clone that the root no longer has (same libraries only)
        gone = []
        for name, src in libs(root):
            for rel in modules(pub, name, src) if os.path.isdir(os.path.join(pub, src)) else []:
                if not os.path.isfile(os.path.join(root, rel.replace("/", os.sep))):
                    gone.append(rel)
        tally = {}
        for r in rows:
            tally.setdefault(r["lib"], {}).setdefault(r["state"], 0)
            tally[r["lib"]][r["state"]] += 1
        tot = {}
        for r in rows:
            tot[r["state"]] = tot.get(r["state"], 0) + 1
        report[rid] = {"root": root, "public": pub, "by_library": tally, "total": tot,
                       "public_only": gone, "rows": rows}
        nphys = sum(1 for r in rows if r["physics_page"])
        report[rid]["physics_pages"] = nphys
        print(rid, "total", tot, "| public only (in the clone, not in the root):", len(gone),
              "| with a physics page at the same path:", nphys if PHYS[rid] else "no folder")
        for lib, t in tally.items():
            print("   ", lib, t)
        for r in rows:
            if r["state"] == "PUBLIC-CHANGED":
                print("    changed since its release:", r["path"])
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "lean_counts.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
