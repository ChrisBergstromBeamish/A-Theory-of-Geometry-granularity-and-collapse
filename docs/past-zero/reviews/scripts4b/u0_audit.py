# u0_audit.py -- CHECK-PAST-ZERO-4, checker B.
# (1) sha256 of the draft and of checker B's copy; (2) the code block of
# CODEX_REPLY_04_COMPLETE.md equals the draft; (3) no sorry / axiom / opaque
# outside comments; (4) the declarations from line 1944 to the end; (5) the
# compile output of checker B's copy: exit 0, 91 axiom lines, each on the
# three standard axioms; (6) the round-three declarations used in this part,
# compared statement by statement (docstrings and whitespace aside);
# (7) round-three theorem names that round four does not carry.
# Run: python -I -B -X utf8 u0_audit.py
import hashlib, re, pathlib

TR = pathlib.Path(r"TR")
DRAFT = TR / r"docs\past-zero\codex_draft\PastZero4.lean"
DRAFT3 = TR / r"docs\past-zero\codex_draft\PastZero3.lean"
COMPLETE = TR / r"docs\past-zero\codex_draft\CODEX_REPLY_04_COMPLETE.md"
COPY = pathlib.Path(r"LEAN\patterns_codex2\check_past_zero_4b\PastZero4.lean")
CHECK3 = pathlib.Path(r"LEAN\patterns_codex2\check_past_zero_3\CheckAppendix3.lean")
OUT = TR / r"docs\past-zero\reviews\scripts4b\PastZero4_output.txt"

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

src = DRAFT.read_text(encoding="utf-8")
print("(1) draft sha256      :", sha(DRAFT))
print("    begins 102aebcd9337ffa5:", sha(DRAFT).startswith("102aebcd9337ffa5"))
print("    copy == draft      :", sha(COPY) == sha(DRAFT))
print("    size bytes         :", DRAFT.stat().st_size)

comp = COMPLETE.read_text(encoding="utf-8")
m = re.search(r"```lean\n(.*?)\n```", comp, re.S)
block = m.group(1)
print("(2) reply code block == draft (exact, trailing newline aside):",
      block.rstrip("\n") == src.rstrip("\n"))

def strip_comments(t):
    t = re.sub(r"/-.*?-/", "", t, flags=re.S)
    t = re.sub(r"--[^\n]*", "", t)
    return t
code = strip_comments(src)
for word in ["sorry", "admit", "axiom ", "opaque", "native_decide", "implemented_by", "@[extern", "unsafe"]:
    hits = [i for i, l in enumerate(code.splitlines()) if word in l and not l.strip().startswith("#print axioms")]
    print("(3) code (comments removed) contains %-15r:" % word, bool(hits))

lines = src.splitlines()
decl = re.compile(r"^(private )?(theorem|lemma|def|structure|example|abbrev)\b\s*([^\s(:{\[]*)")
mine = []
for i, l in enumerate(lines, start=1):
    mm = decl.match(l)
    if mm and i >= 1933 and i < 3438:
        mine.append((i, mm.group(2), mm.group(3)))
print("(4) declarations from line 1933 (FlatSystem) to Appendix D:")
for i, k, n in mine:
    print("    %5d %-9s %s" % (i, k, n))
named = [n for i, k, n in mine if k in ("theorem", "lemma")]
print("    named theorems and lemmas from line 1944:", len([1 for i, k, n in mine if k in ("theorem", "lemma") and i >= 1944]))
print("    examples:", len([1 for i, k, n in mine if k == "example"]))

out = OUT.read_text(encoding="utf-8-sig")
joined = re.sub(r",\s*\n\s*", ", ", out)
ax = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", joined)
print("(5) axiom lines:", len(ax))
std = all(a.replace(" ", "") == "propext,Classical.choice,Quot.sound" for _, a in ax)
print("    every line exactly [propext, Classical.choice, Quot.sound]:", std)
print("    sorryAx anywhere:", "sorryAx" in out)
print("    exit line:", [l for l in out.splitlines() if l.startswith("EXIT")])
print("    other output lines (warnings, errors):",
      [l for l in out.splitlines() if l.strip() and "depends on axioms" not in l
       and not l.strip().startswith(("Classical.choice", "Quot.sound")) and not l.startswith("EXIT")])
mynames = [n for i, k, n in mine if k in ("theorem", "lemma") and i >= 1944]
names_ax = [n.split(".")[-1] for n, _ in ax]
print("    every named declaration of this part has an axiom line:",
      all(n in names_ax for n in mynames), len(mynames))

def statement(text, name, kind=("theorem", "lemma", "def", "structure")):
    # the declaration's text up to ':= by' or ':=' (the statement), whitespace normalised
    pat = re.compile(r"^(?:private )?(?:%s) %s\b(.*?)(?::= by|:=\s*$|:= *\n|where)" % ("|".join(kind), re.escape(name)), re.S | re.M)
    mm = pat.search(text)
    return None if mm is None else " ".join(mm.group(1).split())

src3 = DRAFT3.read_text(encoding="utf-8")
chk3 = CHECK3.read_text(encoding="utf-8")
for name in ["FlatSystem", "expSource", "expSource_strict_midpoint", "GrainScale"]:
    a, b = statement(src, name), statement(src3, name)
    print("(6) %-28s round 4 statement == round 3:" % name, a is not None and a == b)
stA = statement(src, "flat_witness_one_coordinate")
stC = statement(chk3, "flat_witness_one_coordinate")
print("(6) flat_witness_one_coordinate round 4 statement == CHECKLEAN3 CHECK 3:", stA is not None and stA == stC)

def thm_names(text):
    return set(m.group(1) for m in re.finditer(r"^(?:private )?(?:theorem|lemma) (\S+)", text, re.M))
gone = sorted(thm_names(src3) - thm_names(src))
print("(7) round-three theorem names not carried into round four (%d):" % len(gone))
for g in gone:
    print("    ", g)
