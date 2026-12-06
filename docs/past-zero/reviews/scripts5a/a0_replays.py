# CHECK-PAST-ZERO-5A, script a0: hash of the draft; replayed definitions and retained
# statements compared with rounds one and four (docstrings and whitespace removed).
# Run: python -I -B -X utf8 a0_replays.py
import hashlib, re, pathlib
base = pathlib.Path(r"TR\docs\past-zero\codex_draft")
p5 = (base / "PastZero5.lean").read_text(encoding="utf-8")
p4 = (base / "PastZero4.lean").read_text(encoding="utf-8")
p1 = (base / "PastZero.lean").read_text(encoding="utf-8")
print("sha256 PastZero5.lean:", hashlib.sha256((base / "PastZero5.lean").read_bytes()).hexdigest())
comp = pathlib.Path(r"TR\docs\past-zero\codex_draft\CODEX_REPLY_05_COMPLETE.md").read_text(encoding="utf-8")
m = re.search(r"```lean\n(.*?)\n```", comp, re.S)
print("complete reply's code block identical to the draft:", m is not None and m.group(1).strip() == p5.strip())

def strip_doc(s):
    s = re.sub(r"/--.*?-/", "", s, flags=re.S)
    return re.sub(r"\s+", " ", s).strip()

def block(src, header):
    # from the header line to the next top-level declaration or doc comment
    i = src.find(header)
    if i < 0:
        return None
    rest = src[i:]
    stop = re.search(r"\n(?=(/--|/-!|theorem |lemma |def |noncomputable def |structure |abbrev |example|section|end |namespace|private ))", rest[1:])
    return strip_doc(rest[: stop.start() + 1] if stop else rest)

def stmt(src, header):
    # statement only: up to ':= by' or ':=' at the end of the signature
    b = block(src, header)
    if b is None:
        return None
    j = b.find(":= by")
    return b[:j].strip() if j >= 0 else b

ok_all = []
def check(name, cond):
    ok_all.append(bool(cond)); print(f"{name}: {bool(cond)}")

for h in ["abbrev Cov", "abbrev Ruler", "def Euclidean", "def share", "def beta", "def curlV", "def J ", "def div ",
          "def Regions", "def Q ", "def currentTotals", "def familyTotals", "def defect", "def HZAt",
          "structure SliceSystem", "def AllMoments"]:
    check(f"replay of round four: {h.strip()}", block(p5, h) == block(p4, h))
for h in ["structure Setting", "noncomputable def fallerF", "noncomputable def gam ", "noncomputable def energyFactor",
          "def properStep"]:
    check(f"replay of round one: {h.strip()}", block(p5, h) == block(p1, h))
for h in ["theorem native_clock", "theorem two_readings ", "theorem regional_amounts "]:
    check(f"retained statement of round one: {h.strip()}", stmt(p5, h) == stmt(p1, h))
check("retained statement of round four: theorem inward_path ", stmt(p5, "theorem inward_path ") == stmt(p4, "theorem inward_path "))
for h in ["theorem velocity_sign_symmetry", "theorem opposite_solution"]:
    check(f"retained statement of round four: {h}", stmt(p5, h) == stmt(p4, h))
print("ALL a0 checks True:", all(ok_all))
