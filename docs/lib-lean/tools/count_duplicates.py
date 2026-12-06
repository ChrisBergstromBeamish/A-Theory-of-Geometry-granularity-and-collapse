# count_duplicates.py: a CHECK of the SPEC's T.5 numbers, by reading only. Written by BUILD-lib-lean, 6 December
# 2026. It reads the two Lean dumps of the catalog (TR\catalog\lean_deps_gemini.jsonl, lean_deps_patterns.jsonl;
# 4 December, 19:57 and 20:00) and groups the theorems whose elaborated `type` text is byte-equal in two or more
# modules (the SPEC's reading in T.5). It prints the number of groups and of declarations in each root, and whether
# the groups the page names (G6, L1, L28, L29) are among them. It writes ..\reviews\BUILD-lib-lean_work\dup_groups.json.
# It judges no physics and chooses no holder.
# Run: python -I -B -X utf8 count_duplicates.py
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
WORK = os.path.join(ART, "reviews", "BUILD-lib-lean_work")
DUMPS = {"ROOT-G": os.path.join(TR, "catalog", "lean_deps_gemini.jsonl"),
         "ROOT-L": os.path.join(TR, "catalog", "lean_deps_patterns.jsonl")}
NAMED = {
    "G6": ("Proofs.General.Motion.free_amount_rate_still", "Proofs.General.Scale.free_amount_constant"),
    "L1": ("CollapseFromObservation.sphere_period", "Patterns.Analysis.Spin.chart_curvature_integral"),
    "L28": ("Patterns.Analysis.Colour.exp_mul_I_eq_one_iff", "Patterns.Analysis.Spin.exp_mul_I_eq_one_iff"),
    "L29": ("Patterns.Analysis.Flavour.hasDerivAt_mul_left", "Patterns.Analysis.Spectra.hasDerivAt_mul_left"),
}


def main():
    out = {}
    allgroups = []
    for root, path in DUMPS.items():
        by_type = defaultdict(list)
        with open(path, encoding="utf-8") as fh:
            for ln in fh:
                r = json.loads(ln)
                if r.get("kind") != "theorem":
                    continue
                by_type[r["type"]].append((r["name"], r["module"]))
        groups = []
        for t, members in by_type.items():
            mods = {m for _n, m in members}
            if len(mods) >= 2:
                groups.append(sorted(members))
        nd = sum(len(g) for g in groups)
        out[root] = {"groups": len(groups), "declarations": nd}
        allgroups += [(root, g) for g in groups]
        print(root, "groups", len(groups), "declarations", nd)
    tot_g = sum(v["groups"] for v in out.values())
    tot_d = sum(v["declarations"] for v in out.values())
    print("together: groups", tot_g, "declarations", tot_d)
    names = {}
    for k, (root, g) in enumerate(allgroups):
        for n, _m in g:
            names.setdefault(n, k)
    for gid, (a, b) in NAMED.items():
        ka, kb = names.get(a), names.get(b)
        print(gid, "one group" if ka is not None and ka == kb else "NOT one group (%s, %s)" % (ka, kb))
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "dup_groups.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"totals": out, "groups": [{"root": r, "members": g} for r, g in allgroups]}, fh,
                  ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
