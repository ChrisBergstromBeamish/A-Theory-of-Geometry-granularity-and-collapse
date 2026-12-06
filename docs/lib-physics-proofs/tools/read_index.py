# read_index.py: the reading of the two public repositories that lib-physics-proofs.html cites. Read only on
# every source; it writes one file, ..\reviews\BUILD-lib-physics-proofs_INDEX_READING.json.
# Written by BUILD-lib-physics-proofs, 6 December 2026. It is NOT card P-P1 (tools\make_physics_index.py of the
# SPEC, T.5, still owed): it reads no named result's docstring and writes no README table. It reads, at one
# release tag on each repository (git ls-tree and git show, never the working tree):
#   1. every .lean file of lean-proofs/general-relativity (the two root files that only import the rest are
#      listed apart);
#   2. every page of physics-proofs/general-relativity, its state in the folder's README table, its Lean file
#      at the same path, its sections headed by a Lean name, the sections that open "This result covered a
#      specific case", the rows of a MOVED page's table, and its "Lean proof to come" links with their targets;
#   3. the Lean files with no page, by folder;
#   4. the six GENERAL statements of the SPEC's T.4: their line, their callers in the Lean (the theorem around
#      each use), and the sections of the pages that cite them;
#   5. the public Lean files of particle-reconstruction-lean-proofs at its tag, and the pages beside them;
#   6. plan\PROOFS.json's physics_derivation marks by root (its sha256 and its _state line).
# Run: python -I -B -X utf8 read_index.py   (a second run on unchanged inputs writes the same bytes)
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GH = r"SITES"
LP, PP, PR = (os.path.join(GH, n) for n in ("lean-proofs", "physics-proofs", "particle-reconstruction-lean-proofs"))
TAG = "gr-site-v2.26.0"
TAG_L = "v1.2.0"
PROJ = "general-relativity/"
OUT = os.path.join(ART, "reviews", "BUILD-lib-physics-proofs_INDEX_READING.json")
PROOFS = os.path.join(TR, "plan", "PROOFS.json")
SIX = ["covDiv_zero", "lower_zero", "einstein_zero_of_ricci_zero", "grSource_zero_of_ricci_zero",
       "one_scale_loophole", "static_constant_missing_share"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(theorem|lemma)\s+([^\s:({\[]+)")


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, "-c", "core.longpaths=true"] + list(args), capture_output=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit("git failed in %s: %s" % (repo, r.stderr.strip()))
    return r.stdout


def show(repo, tag, path):
    return git(repo, "show", "%s:%s" % (tag, path))


def tag_commit(repo, tag):
    return git(repo, "rev-list", "-n", "1", tag).strip()[:7]


def main():
    lean_all = [p for p in git(LP, "ls-tree", "-r", "--name-only", TAG, PROJ).split("\n") if p.endswith(".lean")]
    lean_rel = sorted(p[len(PROJ):] for p in lean_all)
    roots = [p for p in lean_rel if "/" not in p]
    lean_files = [p for p in lean_rel if "/" in p]
    pp_all = [p for p in git(PP, "ls-tree", "-r", "--name-only", TAG, PROJ).split("\n") if p.endswith(".md")]
    pages = sorted(p[len(PROJ):] for p in pp_all if not p.endswith("README.md"))
    readmes = sorted(p[len(PROJ):] for p in pp_all if p.endswith("README.md"))
    readme = show(PP, TAG, PROJ + "README.md")
    state = {}
    for m in re.finditer(r"^\| \[(Proofs/[^\]]+\.md)\]\([^)]*\) \| ([^|]+) \|", readme, re.M):
        s = m.group(2).strip()
        state[m.group(1)] = "MOVED" if s.startswith("MOVED") else ("INSTANCE" if s.startswith("INSTANCE") else "GENERAL")
    nums = re.search(r"(\d+) general physics proofs stand, in (\d+) pages\. (\d+) worked examples stand, in (\d+) "
                     r"pages of instances.*?(\d+) pages explained", readme, re.S)
    lean_set = set(lean_files)
    rows = []
    to_come = Counter()
    to_come_pages = Counter()
    for p in pages:
        t = show(PP, TAG, PROJ + p)
        lean = p[:-3] + ".lean"
        heads = re.findall(r"^## `([^`]+)`", t, re.M)
        spec = len(re.findall(r"This result covered a specific case", t))
        moved_rows = len(re.findall(r"^\| `[^`]+` \|", t, re.M)) if state.get(p) == "MOVED" else 0
        links = re.findall(r"Lean proof to come[^\[]{0,40}\[([^\]]+\.lean)\]", t)
        for target in links:
            to_come[target] += 1
            to_come_pages[p] += 1
        rows.append(OrderedDict([("page", p), ("state", state.get(p, "NOT IN THE README TABLE")),
                                 ("lean", lean), ("lean_exists", lean in lean_set), ("sections", len(heads)),
                                 ("sections_on_a_specific_case", spec), ("moved_table_rows", moved_rows),
                                 ("lean_proof_to_come_links", len(links))]))
    without = [f for f in lean_files if f[:-5] + ".md" not in set(pages)]
    by_folder = OrderedDict()
    for f in without:
        top = f.split("/")[0]
        sub = "/".join(f.split("/")[:-1])
        by_folder.setdefault(top, OrderedDict()).setdefault(sub, []).append(f)
    targets = OrderedDict((k, OrderedDict([("links", v), ("file_exists_at_tag", k in lean_set)]))
                          for k, v in sorted(to_come.items(), key=lambda kv: (-kv[1], kv[0])))
    # the six statements of T.4
    six = []
    texts = {f: show(LP, TAG, PROJ + f) for f in lean_files}
    for name in SIX:
        where, line = None, None
        callers, cited = [], []
        for f, t in texts.items():
            cur = None
            for n, ln in enumerate(t.split("\n"), 1):
                d = DECL.match(ln)
                if d:
                    cur = d.group(2)
                    if cur == name:
                        where, line = f, n
                        continue
                if re.search(r"(?<![\w.])%s(?![\w])" % re.escape(name), ln) and not ln.lstrip().startswith(("#print", "*", "-", "/-", "T", "4.")) and cur and cur != name:
                    callers.append("%s:%d in %s" % (f, n, cur))
        for p in pages:
            t = show(PP, TAG, PROJ + p)
            head = None
            for ln in t.split("\n"):
                h = re.match(r"^## `([^`]+)`", ln)
                if h:
                    head = h.group(1)
                if re.search(r"`%s`" % re.escape(name), ln):
                    kind = "table row" if ln.startswith("| `%s`" % name) else ("step of section %s" % head if head else "text")
                    cited.append("%s (%s)" % (p, kind))
        six.append(OrderedDict([("name", name), ("file", where), ("line", line),
                                ("lean_callers", sorted(set(callers))), ("pages", sorted(set(cited)))]))
    # ROOT-L
    pr_lean = [p for p in git(PR, "ls-tree", "-r", "--name-only", TAG_L).split("\n") if p.endswith(".lean")]
    pp_projects = sorted({p.split("/")[0] for p in git(PP, "ls-tree", "-r", "--name-only", TAG).split("\n")
                          if "/" in p})
    # PROOFS.json
    raw = open(PROOFS, "rb").read()
    pj = json.loads(raw.decode("utf-8"))
    marks = Counter()
    for r in pj["rows"]:
        pd = r.get("physics_derivation") or {}
        if r.get("kind") in ("theorem", "lemma", "goal"):
            marks["%s %s" % (r.get("root"), "present" if pd.get("exists") else "absent")] += 1
    st = Counter(r["state"] for r in rows)
    out = OrderedDict([
        ("written_by", "tools/read_index.py (BUILD-lib-physics-proofs); a reading, not card P-P1"),
        ("inputs", OrderedDict([
            ("lean-proofs", "%s (commit %s)" % (TAG, tag_commit(LP, TAG))),
            ("physics-proofs", "%s (commit %s)" % (TAG, tag_commit(PP, TAG))),
            ("particle-reconstruction-lean-proofs", "%s (commit %s)" % (TAG_L, tag_commit(PR, TAG_L))),
            ("plan/PROOFS.json", OrderedDict([("sha256", hashlib.sha256(raw).hexdigest()),
                                              ("_state", pj.get("_state", ""))]))])),
        ("lean_files", len(lean_files)),
        ("root_import_files", roots),
        ("pages", len(pages)),
        ("pages_by_state", OrderedDict(sorted(st.items()))),
        ("pages_without_a_lean_file", [r["page"] for r in rows if not r["lean_exists"]]),
        ("lean_files_without_a_page", len(without)),
        ("without_page_by_top_folder", OrderedDict((k, sum(len(v) for v in d.values())) for k, d in by_folder.items())),
        ("without_page", by_folder),
        ("sections_by_state", OrderedDict(sorted(Counter({s: sum(r["sections"] for r in rows if r["state"] == s)
                                                         for s in st}).items()))),
        ("sections_on_a_specific_case", sum(r["sections_on_a_specific_case"] for r in rows)),
        ("readme_numbers", OrderedDict(zip(("general_proofs", "general_pages", "worked_examples", "instance_pages",
                                            "moved_pages"), (int(x) for x in nums.groups()))) if nums else None),
        ("readme_files", readmes),
        ("lean_proof_to_come", OrderedDict([("links", sum(to_come.values())), ("pages", len(to_come_pages)),
                                            ("by_target", targets),
                                            ("by_page", OrderedDict(sorted(to_come_pages.items())))])),
        ("six", six),
        ("root_l", OrderedDict([("public_lean_files", len(pr_lean)), ("tag", TAG_L),
                                ("pages", 0 if "particle-reconstruction" not in pp_projects else None)])),
        ("physics_proofs_project_folders", pp_projects),
        ("proofs_json_physics_marks", OrderedDict(sorted(marks.items()))),
        ("rows", rows),
    ])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("lean files %d (+ %d root import files); pages %d %s; without a page %d %s"
          % (len(lean_files), len(roots), len(pages), dict(st), len(without), dict(out["without_page_by_top_folder"])))
    print("to come: %d links in %d pages; targets %s" % (sum(to_come.values()), len(to_come_pages), dict(to_come)))
    print("sections by state %s; on a specific case %d; README %s" % (dict(out["sections_by_state"]),
                                                                      out["sections_on_a_specific_case"], out["readme_numbers"]))
    print("ROOT-L public lean files %d; physics-proofs project folders %s" % (len(pr_lean), pp_projects))
    print("PROOFS.json marks", dict(marks))
    for s in six:
        print(s["name"], s["file"], s["line"], s["lean_callers"], s["pages"])
    print("wrote", OUT)


if __name__ == "__main__":
    main()
