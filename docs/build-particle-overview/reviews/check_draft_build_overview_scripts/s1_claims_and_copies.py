"""CHECK-DRAFT-BUILD-OVERVIEW, script 1.
(a) Recompute freezeCounts% from claims.json (labels of atoms, number of atoms, number of targets).
(b) Compare the draft .lean with the code block in CODEX_REPLY.md, byte for byte after newline normalisation.
(c) sha256 of the draft, the reply and claims.json.
(d) Count theorems, sorry terms, GAP and STOP comments, #print axioms lines in the draft.
Run: python -I -B -X utf8 s1_claims_and_copies.py
"""
import hashlib, json, re, collections, pathlib

TR = pathlib.Path(r"C:\physics\user\Desktop\Claude Code Handoff docs\GR-Dec 3\theory_repo")
DRAFT = TR / r"docs\build-particle-overview\codex_draft\BuildParticleOverview.lean"
REPLY = TR / r"docs\build-particle-overview\codex_draft\CODEX_REPLY.md"
CLAIMS = pathlib.Path(r"C:\physics\user\lean\patterns\quarks\reports\claims.json")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

print("sha256 draft  ", sha(DRAFT))
print("sha256 reply  ", sha(REPLY))
print("sha256 claims ", sha(CLAIMS))

m = json.loads(CLAIMS.read_text(encoding="utf-8"))
print("top-level keys:", list(m.keys()))
atoms = m["atoms"]
targets = m["targets"]
labels = collections.Counter(a.get("label") for a in atoms)
print("atoms:", len(atoms), "targets:", len(targets))
print("labels:", dict(labels))
print("freezeCounts% recomputed =", (labels["UNTRACED"], labels["IMPORT"], labels["OBSERVED"], len(atoms), len(targets)))
print("draft asserts            = (71, 20, 2, 93, 101)")

draft = DRAFT.read_text(encoding="utf-8").replace("\r\n", "\n")
reply = REPLY.read_text(encoding="utf-8").replace("\r\n", "\n")
blk = re.search(r"```lean\n(.*?)```", reply, re.S).group(1)
print("draft == reply code block:", draft.rstrip("\n") == blk.rstrip("\n"))
if draft.rstrip("\n") != blk.rstrip("\n"):
    import difflib
    for l in difflib.unified_diff(blk.splitlines(), draft.splitlines(), lineterm="", n=0):
        print(l)

thms = re.findall(r"^theorem\s+(\S+)", draft, re.M)
print("theorems:", len(thms), thms)
print("sorry terms:", len(re.findall(r"^\s*sorry\s*$", draft, re.M)))
print("GAP comments:", len(re.findall(r"-- GAP:", draft)))
print("STOP lines:", re.findall(r"^-- STOP:.*$", draft, re.M))
pa = re.findall(r"^#print axioms BuildParticleOverview\.(\S+)", draft, re.M)
print("#print axioms lines:", len(pa), "match theorem list:", pa == thms)
