"""FIX-DERIVE-COLOUR-C6: text checks of DERIVE-COLOUR-C6.md after the fix.

1. No replaced text remains: every old text of CHECK-COLOUR-C6 section 4 (the strings of
   `check_old_strings.py`) occurs 0 times, except E3, which C19's new text contains (1).
2. Every new text appears once: each "New" text of CHECK-COLOUR-C6 section 4, the corrected
   answers of its section 9 (C32, C33) and its section 10 text for R2 and R3 (and its last
   paragraph), each exactly once. C27 and C29 are applied with the author's full quotation
   (a departure, stated at their places); for them the kept parts are checked, and the
   checker's shortened conclusion is checked to stand only inside a fix note.
3. No listed word appears in our own sentences (code spans, Lean names, file names and the
   author's quoted words are reported apart).
4. Every quotation of the author matches its source exactly (whitespace runs read as one
   space): the full quotations against their own archive file, and every other quotation
   against the archive.

Run:  python -I -B -X utf8 fix_c6_text_checks.py
"""
import glob
import os
import re
import sys

TR = r"TR"
DOC = os.path.join(TR, r"docs\space-colour\derive\DERIVE-COLOUR-C6.md")
CHECK = os.path.join(TR, r"docs\space-colour\reviews\CHECK-COLOUR-C6.md")
OLDPY = os.path.join(TR, r"docs\space-colour\reviews\check_colour_c6_scripts\check_old_strings.py")
ARCH = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
ARCH2 = r"GR\chris_words"

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip()


doc = open(DOC, encoding="utf-8").read()
chk = open(CHECK, encoding="utf-8").read()

# ---------------------------------------------------------------- 1. old texts
src = open(OLDPY, encoding="utf-8").read()
block = src[src.index("OLD = {"): src.index("\n}\n") + 3]
ns = {}
exec(block, ns)  # the dict of old texts, as the checker wrote it
OLD = ns["OLD"]
print("== 1. No replaced text remains (%d old texts)" % len(OLD))
for k, s in OLD.items():
    n = doc.count(s)
    # E3 is the end of C19's new text; T7 is the anchor after which C15 adds a row (not replaced)
    want = 1 if k in ("E3", "T7") else 0
    check("old %s occurs %d time(s)" % (k, want), n == want, "found %d" % n)
deleted = ('The later words lead: "curvature is a function of m3,1 not m3,m1,<internal spaces>" (msg_888) '
           'and "It\'s just the mathematical definition of curvature on m3,1." (msg_1223); with them, no '
           'carrier dimension is forced.')
check("C27's deleted sentence is gone", doc.count(deleted) == 0)

# ---------------------------------------------------------------- 2. new texts
print("== 2. Every new text appears once")
sec4 = chk[chk.index("## 4. Corrections"): chk.index("## 5. No watering down")]
starts = ['New: "', 'New row: "', 'New, inserted before it: "', 'add: "']
ends = ['" Why:', '". Why:', '" And in the law list', '". In the same words', '" (Its next sentence', '" And delete']
NEW = []
for line in sec4.split("\n"):
    m = re.match(r"- \*\*(C\d+[ab]?)\*\*", line)
    if not m:
        continue
    cid = m.group(1)
    pos = 0
    k = 0
    while True:
        found = [(line.find(s, pos), s) for s in starts if line.find(s, pos) >= 0]
        if not found:
            break
        a, s = min(found)
        a += len(s)
        e = min((line.find(t, a), t) for t in ends if line.find(t, a) >= 0)
        NEW.append(("%s.%d" % (cid, k), line[a:e[0]]))
        pos = e[0] + 1
        k += 1
# C30's second part, (ii): "on the circuit with its own return (on TRIP-SIGN when the return is −1)"
NEW.append(("C30.ii", "on the circuit with its own return (on TRIP-SIGN when the return is \u22121)"))
# section 9: corrected answers C33 (objection 5) and C32 (objection 6)
sec9 = chk[chk.index("## 9. The unfounded objections"): chk.index("## 10. For the author")]
for cid, pat in (("C33", r'Corrected answer \(C33, old text R2 id\): "(.*)"$'),
                 ("C32", r'Corrected answer \(T9\): "(.*)"$')):
    for line in sec9.split("\n"):
        mm = re.search(pat, line)
        if mm:
            NEW.append((cid, mm.group(1)))
# section 10: R2, R3 and the last paragraph (R4 is re-derived by the fix)
sec10 = chk[chk.index("## 10. For the author"): chk.index("## 11. Files")]
body = sec10.split("\n", 1)[1]
r4a = body.index("**R4.")
r4b = body.index("Unreviewed laws and imports these rest on")
for i, line in enumerate((body[:r4a] + body[r4b:]).split("\n")):
    line = line.strip()
    if line and line != "---":
        NEW.append(("S10.%d" % i, line))
DEPART = {"C27.0", "C29.0"}
for cid, s in NEW:
    if cid in DEPART:
        continue
    n = doc.count(s)
    check("new %s once" % cid, n == 1, "found %d: %s" % (n, s[:70]))
print("   (%d new texts checked; C27 and C29 below)" % (len(NEW) - len(DEPART)))
# C27 and C29: the kept parts, and the shortened conclusion only inside fix notes
kept = ['"curvature is a function of m3,1 not m3,m1,<internal spaces>", msg_888',
        '"It\'s just the mathematical definition of curvature on m3,1.", msg_1223',
        "the carrier's own metric curvature, zero on every one-dimensional carrier, is not what his words name",
        "No alarm.",
        "the strong force on file uses Granularity's options and the offset of the odds' centre."]
for s in kept:
    n = doc.count(s) if s != "the carrier's own metric curvature, zero on every one-dimensional carrier, is not what his words name" \
        else doc.count("The carrier's own metric curvature, zero on every one-dimensional carrier, is not what his words name")
    check("C27/C29 kept part present: %s" % s[:60], n >= 1, "found %d" % n)
short = "A colour wave on a one-dimensional carrier has curvature in that sense (its second derivative along the carrier)"
idx = [m.start() for m in re.finditer(re.escape(short), doc)]
inside = all(doc.rfind("*[Fix", 0, i) > doc.rfind("]*", 0, i) for i in idx)
check("C27's shortened conclusion stands only inside a fix note", len(idx) >= 1 and inside, "occurrences %d" % len(idx))
check("msg_490 is quoted with 'in m3,1' wherever its sentence is given as his definition",
      doc.count("the literal cuvature of the wave function in m3,1") >= 3)

# ---------------------------------------------------------------- 3. listed words
print("== 3. Listed words")
WORDS = [r"\bcount(?:s|ed|ing)?\b", r"\bevent[ -]horizons?\b", r"\bhorizons?\b", r"\bframes? at rest\b",
         r"\bfar away\b", r"\brules?\b", r"\bmass(?:es)?\b", r"\bfields?\b", r"\bpull(?:s|ed|ing)?\b",
         r"\bfirst[ -]order\b", r"\blight[ -]cones?\b", r"\bfit(?:s|ted|ting)?\b", r"\btun(?:e|es|ed|ing)\b",
         r"\bprocess(?:es|ed|ing)?\b", r"\bstages?\b", r"\brecord(?:s|ed|ing)?\b", r"\bflux(?:es)?\b",
         r"\bweights?\b", r"\bparameters?\b", r"\bwrong\b", r"\bincorrect\b", r"\bdisproves?\b",
         r"\brefutes?\b", r"\bcontradict\w*"]
CODE = re.compile(r"`[^`]*`")
IDENT = re.compile(r"[A-Za-z0-9_.'\\-]*_[A-Za-z0-9_.'\\-]*|\b\w+\.(?:lean|md|py|txt|json)\b")
ALLOWED = {"structure field": "C7's words, the checker's: a member of a Lean `structure`"}
own, lean, quoted, allowed = [], [], [], []
lines = doc.split("\n")
for n, line in enumerate(lines, 1):
    for pat in WORDS:
        for m in re.finditer(pat, line, flags=re.I):
            a = m.start()
            ctx = line[max(0, a - 50): m.end() + 40]
            if any(c.start() <= a < c.end() for c in CODE.finditer(line)) or \
               any(c.start() <= a < c.end() for c in IDENT.finditer(line)):
                lean.append((n, m.group(0), ctx))
                continue
            if line.startswith(">"):
                quoted.append((n, m.group(0), ctx))
                continue
            # inside a double-quoted stretch on this line that is the author's (msg_ marker nearby)
            in_q = False
            for q in re.finditer(r'"[^"]*"', line):
                if q.start() < a < q.end():
                    near = line[max(0, q.start() - 160): q.end() + 40]
                    if re.search(r"msg_\d+|The author|the author", near):
                        in_q = True
            if in_q:
                quoted.append((n, m.group(0), ctx))
                continue
            hit = [k for k in ALLOWED if k in line[max(0, a - 12): m.end() + 1].lower()]
            if hit:
                allowed.append((n, m.group(0), ctx, ALLOWED[hit[0]]))
                continue
            own.append((n, m.group(0), ctx))
for n, w, ctx in own:
    print("   OWN   line %d: %r in ...%s..." % (n, w, ctx))
for n, w, ctx in quoted:
    print("   AUTHOR line %d: %r in ...%s..." % (n, w, ctx))
for n, w, ctx, why in allowed:
    print("   READ  line %d: %r (%s)" % (n, w, why))
print("   in Lean names, code or file names: %d" % len(lean))
check("no listed word in our own sentences", len(own) == 0, "%d hit(s)" % len(own))

# ---------------------------------------------------------------- 4. the author's quotations
print("== 4. The author's quotations")


def src_text(msg):
    files = glob.glob(os.path.join(ARCH, "msg_%s_*" % msg))
    files = [f for f in files if re.search(r"msg_%s_\d" % msg, os.path.basename(f))]
    assert len(files) == 1, (msg, files)
    return norm(open(files[0], encoding="utf-8").read())


# 4a. the full quotations of section 1 (blockquotes), each against its own file
blocks = {}
cur = None
for line in lines:
    m = re.match(r"The author \(([^)]*?)msg_(\d+)\)", line)
    if m:
        cur = m.group(2)
        continue
    if line.startswith(">") and cur:
        blocks.setdefault(cur, []).append(line[1:].strip())
    elif line.strip() and not line.startswith(">"):
        cur = None if not line.startswith("The author") else cur
for msg, ls in blocks.items():
    s = src_text(msg)
    for piece in ls:
        for part in [p.strip() for p in piece.split("\u2026") if p.strip()]:
            check("msg_%s blockquote matches its file: %s" % (msg, part[:50]), norm(part) in s)
check("full quotations found for msg_490, 697, 887, 888, 1223",
      all(k in blocks for k in ("490", "697", "887", "888", "1223")), str(sorted(blocks)))
# 4b. the quotations this fix wrote or touched, each against its own file
STRICT = [
    ("490", "Also, the curvature really is just the literal cuvature of the wave function in m3,1."),
    ("490", "We can show that we can calculate the curvature of space, and do GR calculations, by just integrating the curvature of m3,1 between to points."),
    ("490", "the literal cuvature of the wave function in m3,1"),
    ("490", "the literal cuvature of the wave function"),
    ("697", "Show how the strong and weak nuclear force arise form the overlap (curvature in the internal dimensions)."),
    ("697", "it's hapenning on curved space which means there's a greater change that it will happen in an area a curved space. This is the reason the probability density function is the square of the wave funtion."),
    ("697", "(curvature in the internal dimensions)"),
    ("887", "GR just effects curvature on m3,1. I don't think the internal spaces are effected the same way. Most of GR talks about overlaps in m3,1. I think the internal dimensions are largely uneffected by GR."),
    ("888", "I don't thibk so, because curvature is a function of m3,1 not m3,m1,<internal spaces>"),
    ("888", "curvature is a function of m3,1 not m3,m1,<internal spaces>"),
    ("888", "a function of m3,1 not m3,m1,<internal spaces>"),
    ("1223", "you can find the curvature from our previous conversations. It's just the mathematical definition of curvature on m3,1. Ask if you have questions. You'll be able to find this discussion somewhere."),
    ("1223", "It's just the mathematical definition of curvature on m3,1."),
    ("84", "Also, if there is a contradiction, we should check what the math says, but also the more recent comment is probably right. My understanding has improved over the last few weeks and months."),
    ("1047", "Only standing waves exist. A wave that makes trips round a closed turn of its Geometry exists only if its trips add in step. Otherwise it interferes with itself and cancels."),
    ("1047", "one trip multiplies the wave by e^(iA/s), with no loss. A is the trip's action (2\u03c0J for a turn with reading J), and s is the unit fixed by Planck's action. The wave exists \u27fa e^(2\u03c0iJ/s) = 1 \u27fa J = n\u00b7s."),
]
for msg, q in STRICT:
    in_doc = norm(q) in norm(doc)
    in_src = norm(q) in src_text(msg)
    check("msg_%s quotation exact in its file and in the document: %s" % (msg, q[:50]), in_doc and in_src,
          "doc %s, source %s" % (in_doc, in_src))
# 4c. every other quotation near an author marker, against the two archives (as check_quotations.py)
blob = []
for folder in (ARCH, ARCH2):
    for name in sorted(os.listdir(folder)):
        p = os.path.join(folder, name)
        if os.path.isfile(p) and name.lower().endswith(".txt"):
            blob.append(norm(open(p, encoding="utf-8", errors="replace").read()))
blob = "\n".join(blob)
MARK = re.compile(r"The author|the author|msg_\d+|Chris\b|his words|His words|your words|Your words")
QUOTE = re.compile(r'"([^"\n]{18,}?)"')
# stretches between quotation marks that are not the author's words, each read (FIX-DERIVE-COLOUR-C6):
# the pairing of two marks across our own sentence, or the checker's words quoted in a fix note
NOT_HIS = {
    "confirms the session's sentence he quoted first": "our sentence between \"Correct.\" and \"\u2026\" (pairing)",
    "A colour wave on a one-dimensional carrier has curvature in that sense": "the checker's C27 words, quoted in the fix note",
    "; with it, his curvature is the wave function's in M3,1": "our sentence between two quoted stretches (pairing)",
    ". Kept from C27: his quotations of msg_888 and msg_1223": "our sentence between two quoted stretches (pairing)",
    "the wave function's own": "the checker's C29 words, quoted in the fix note",
    "which a wave on a one-dimensional carrier has": "the checker's C29 words, quoted in the fix note",
    "(2 December, msg_1047):": "the check's R2 sentence between \"yes\" and the quotation (pairing)",
    "Its math, in the same message:": "the check's R2 sentence between two quotations (pairing)",
}
marks = [m.end() for m in MARK.finditer(doc)]
total = missing = explained = 0
for q in QUOTE.finditer(doc):
    if not any(0 <= q.start() - e <= 400 for e in marks):
        continue
    words = norm(q.group(1))
    for piece in [p.strip() for p in re.split(r"\.\.\.|\u2026", words) if len(p.strip()) >= 18]:
        total += 1
        if piece not in blob:
            why = [v for k, v in NOT_HIS.items() if piece.startswith(k)]
            where = doc.count("\n", 0, q.start()) + 1
            if why:
                explained += 1
                print("   read, not his words: line %d: %s  [%s]" % (where, piece[:70], why[0]))
            else:
                missing += 1
                print("   NOT FOUND: line %d: %s" % (where, piece[:110]))
print("   quotations near an author marker: %d; not his words, each read: %d; not found: %d"
      % (total, explained, missing))
check("every quotation of the author near a marker is in the archive", missing == 0)

n_fail = sum(1 for _, ok in RESULTS if not ok)
print("RESULT: %d checks, %s" % (len(RESULTS), "ALL PASS" if n_fail == 0 else "%d FAIL" % n_fail))
sys.exit(0 if n_fail == 0 else 1)
