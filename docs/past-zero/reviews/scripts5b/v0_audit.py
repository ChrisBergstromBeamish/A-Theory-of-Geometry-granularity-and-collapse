# v0_audit.py: checker B of CHECK-PAST-ZERO-5. File identity, admissions, the declarations of part B,
# replays against round four, the compile output. Run: python -I -B -X utf8 v0_audit.py
import hashlib, re, pathlib

BASE = pathlib.Path(r"TR\docs\past-zero\codex_draft")
DRAFT = BASE / "PastZero5.lean"
R4 = BASE / "PastZero4.lean"
COMPLETE = BASE / "CODEX_REPLY_05_COMPLETE.md"
MYCOPY = pathlib.Path(r"LEAN\patterns_codex2\check_past_zero_5b\PastZero5.lean")
DRAFTS = pathlib.Path(r"LEAN\patterns_codex2\Drafts\PastZero5.lean")
RUN1 = pathlib.Path(r"LEAN\patterns_codex2\check_past_zero_5b\compile_run1.txt")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

out = []
def check(name, cond, extra=""):
    out.append(f"{'True ' if cond else 'FALSE'} {name} {extra}")

h = sha(DRAFT)
check("(1) draft sha256 begins d7dd8d481e50c509", h.startswith("d7dd8d481e50c509"), h)
check("(1) my copy identical to the draft", sha(MYCOPY) == h)
check("(1) Drafts copy identical to the draft", sha(DRAFTS) == h)

text = DRAFT.read_text(encoding="utf-8")
comp = COMPLETE.read_text(encoding="utf-8")
m = re.search(r"```lean\n(.*?)```", comp, re.S)
check("(2) the complete reply's code block equals the draft", m is not None and m.group(1) == text)

# strip comments (block /- -/ with nesting, and line comments) to search code only
def strip_comments(s):
    res, i, depth = [], 0, 0
    while i < len(s):
        if s.startswith("/-", i):
            depth += 1; i += 2; continue
        if depth and s.startswith("-/", i):
            depth -= 1; i += 2; continue
        if depth:
            i += 1; continue
        if s.startswith("--", i):
            j = s.find("\n", i); i = len(s) if j < 0 else j; continue
        res.append(s[i]); i += 1
    return "".join(res)

code = strip_comments(text)
for word in ["sorry", "admit", "axiom ", "opaque", "native_decide", "implemented_by", "extern", "unsafe"]:
    n = len(re.findall(r"\b" + re.escape(word.strip()) + r"\b", code)) if word != "axiom " else len(re.findall(r"^\s*axiom\b", code, re.M))
    check(f"(3) no '{word.strip()}' in the code outside comments", n == 0, f"hits={n}")
n_print = len(re.findall(r"^#print axioms", text, re.M))
check("(3) 76 #print axioms lines in the file", n_print == 76, f"{n_print}")

# declarations of part B: lines 1242 to 2416
lines = text.split("\n")
decl_re = re.compile(r"^(private\s+)?(theorem|lemma|def|noncomputable def|example)\b\s*([^\s{(:]*)")
part = []
for k in range(1241, 2416):
    mm = decl_re.match(lines[k])
    if mm:
        part.append((k + 1, mm.group(2), mm.group(3) or "(example)"))
thm = [p for p in part if p[1] in ("theorem", "lemma")]
dfs = [p for p in part if "def" in p[1]]
exs = [p for p in part if p[1] == "example"]
out.append(f"note (4) part B (lines 1242 to 2416): {len(thm)} theorems and lemmas, {len(dfs)} definitions, {len(exs)} examples")
for p in part:
    out.append(f"      line {p[0]}: {p[1]} {p[2]}")

# replays against round four: extract each named block from its keyword to the next blank line before a top-level keyword
def block(src, name):
    L = src.split("\n")
    for i, ln in enumerate(L):
        if re.match(r"^(private\s+)?theorem\s+" + re.escape(name) + r"\b", ln):
            j = i + 1
            while j < len(L) and not re.match(r"^(/--|/-!|theorem|lemma|def|noncomputable|example|private|section|end|namespace|variable|structure|local|open)", L[j]):
                j += 1
            return "\n".join(x.rstrip() for x in L[i:j]).strip()
    return None

r4 = R4.read_text(encoding="utf-8")
for name in ["velocity_sign_symmetry", "opposite_solution", "regular_zero_of_R", "zero_velocity"]:
    a, b = block(text, name), block(r4, name)
    norm = lambda s: re.sub(r"\s+", " ", s or "")
    check(f"(5) {name} identical to round four (whitespace aside)", a is not None and b is not None and norm(a) == norm(b))

# compile output of my copy
run = RUN1.read_text(encoding="utf-8", errors="replace")
joined = re.sub(r"\n\s+", " ", run)
ax = re.findall(r"depends on axioms: \[(.*?)\]", joined)
check("(6) my compile: exit 0", "exit=0" in run)
check("(6) my compile: 76 axiom lines", len(ax) == 76, f"{len(ax)}")
check("(6) my compile: every axiom line is exactly propext, Classical.choice, Quot.sound",
      all(re.sub(r"\s", "", a) == "propext,Classical.choice,Quot.sound" for a in ax))
check("(6) my compile: no sorryAx, no error, no warning", ("sorryAx" not in run) and ("error" not in run.lower()) and ("warning" not in run.lower()))
names_b = [p[2] for p in thm]
in_out = [n for n in names_b if re.search(r"\.(" + re.escape(n) + r")' depends", joined)]
check("(6) every named declaration of part B has its axiom line", len(in_out) == len(names_b), f"{len(in_out)}/{len(names_b)}")

pathlib.Path(__file__).with_name("v0_audit_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
