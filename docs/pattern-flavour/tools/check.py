# check.py: the checks of the built page ..\pattern-flavour.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-pattern-flavour_work\CHECKS_check.txt).
# Adapted from doc3\tools\check.py by way of space-flavour's check.py (6 December 2026, build wave 6);
# neither is changed. The checks:
#   (a) every link to a public Lean file (class "ll", particle-reconstruction-lean-proofs at a release tag,
#       with #Ln): the file at that tag in the local clone holds a declaration at line n, and its name is one
#       of the code names of the same table row; the Appendix D links each at a declaration;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (e) the words of the brief (BUILD_WAVE_1_MESSAGE.md, "Words never to write") in our own sentences.
#       Left out and reported apart: code and pre (Lean names and statements), the author's quoted words
#       (after "The author (" on the line), and the earlier page's approved prose carried word for word (an
#       element of class "approved": a NOTE, each listed for the author in 7.7 of the page);
#   (f) no box headed WORKED EXAMPLE or TOY CALCULATION (the page carries none);
#   (g) every quotation of the author (a double-quoted span after "The author (" on a visible line) is
#       found word for word in his archives (white space read as one space);
#   (h) the word "orthogonal" appears nowhere in the page, in any form, visible or not;
#   (i) every Lean name of lean_rows.ROWS (and the extra lines below) is declared at the line given
#       (the public file at v1.2.0, or the patterns root);
#   (j) the approved prose is carried word for word: the abstract, the six rows of "The pattern of this space"
#       and the three summaries of section 8 with their "See the math" lines, read from the earlier page's
#       source with its mathematics left out, are found in the page's block with its mathematics
#       (class "mx") left out;
#   (k) the numbers shown at 40 and at 30 significant digits are recomputed (mpmath, 60 digits) and agree.
# Prints PROBLEMS n and exits 1 when n > 0.
# Run: python -I -B -X utf8 check.py
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
TR = os.path.dirname(os.path.dirname(ART))
GR = os.path.dirname(TR)
sys.path.insert(0, HERE)
from pagetext import Page, element_by_id  # noqa: E402
import lean_rows as LR  # noqa: E402

PAGE = os.path.join(ART, "pattern-flavour.html")
WORK = os.path.join(ART, "reviews", "BUILD-pattern-flavour_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
PRL_BASE = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/"
PRL_CLONE = r"SITES\particle-reconstruction-lean-proofs"
EARLIER = r"SITES\general-relativity\Internal-Spaces\Flavor\Patterns.md"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB",
             "appxC", "appxD", "earlier", "s5-gaps", "s1-figs", "alarm"] + ["E%d" % k for k in range(1, 6)] +
            ["p2-%d" % k for k in range(1, 12)] + ["p3-%d" % k for k in range(1, 12)] +
            ["p4-%d" % k for k in range(1, 12)] + ["s7-%d" % k for k in range(1, 12)] +
            ["figA", "figB", "figC", "figD"] + ["card-c%d" % k for k in (1, 2, 3)] +
            ["appxC-c%d" % k for k in (1, 2, 3)])
WORDS = [
    (r"\bcount(?:s|ed|ing)?\b", "amount, number"),
    (r"\bevent[ -]horizons?\b|\bhorizons?\b", "causal boundary"),
    (r"\bframes? at rest\b|\bheld frames?\b", "an observer on a platform"),
    (r"\bfar away\b", "only at infinity, or where the integral of f · dr is zero"),
    (r"\brules?\b", "axiom, law, relation; or not yet understood"),
    (r"\bmass(?:es)?\b", "the amount of energy; rest amount"),
    (r"\bfields?\b", "no field as a thing"),
    (r"\bpull(?:s|ed|ing)?\b", "gravity acts through clocks and rulers"),
    (r"\bfirst[ -]order\b|\bsecond[ -]order\b|\bapproximat\w*\b", "the general calculation"),
    (r"\blight[ -]cones?\b", "the causal boundary"),
    (r"\bfit(?:s|ted|ting)?\b|\btun(?:e|es|ed|ing)\b", "fix"),
    (r"\bprocess(?:es)?\b", "collapse"),
    (r"\bstages?\b", "step"),
    (r"\brecords?\b|\brecorded\b", "observation"),
    (r"\bflux(?:es)?\b", "the amount of energy as each observer reads it"),
    (r"\bweights?\b", "the amount of energy"),
    (r"\bparameters?\b", "constants"),
    (r"\bwrong\b|\bincorrect\b|\bdisprov\w*\b|\brefut\w*\b|\bcontradict\w*\b", "say what the mathematics shows"),
    (r"no finite value", "each observer's own surface"),
    (r"\bshapes?\b", "Geometry; mode profile"),
    (r"\barriv\w*\b|\btravel\w*\b|\blate\b", "changes act at once"),
    (r"\bbookkeeping\b|\bledgers?\b", "the amount of energy"),
    (r"\borthogonal\w*\b", "say nothing of the angle"),
    (r"\btimelike\b", "a whole moving slower than C"),
]
EXTRA_LOCAL = [("ROOT", "particle-patterns/ParticlePatterns/CensusEd2/Coverage.lean", [(72, "counts_flavour")]),
               ("ROOT", "particle-patterns/ParticlePatterns/CensusEd3/Coverage.lean", [(72, "counts_flavour")]),
               ("PRL", "Pilot/P/ManualLeaves.lean", [(229, "alias_nonempty")]),
               ("PRL", "Patterns/Finite/Flavour.lean", [(361, "flavour_display_endpoint"), (365, "literalSet"),
                                                       (371, "literal_set_omits"), (387, "endpoint_rounding"),
                                                       (400, "literal_speed_bound_fails"), (269, "four_gap_witness"),
                                                       (279, "witness_residuals"), (287, "witness_interval"),
                                                       (320, "witness_interval_display")]),
               ("PRL", "Patterns/Analysis/Flavour.lean", [(252, "two_line_fringe"), (758, "two_mode_exchange")])]
NUMBERS = [("1.686710823975982443867316050574959499311", "mpf(5087)/(960*pi)", 40),
           ("35.0552486187845303867403314917", "mpf(6345)/181", 30),
           ("34.9125221151955966188323176725", "mpf(177600)/5087", 30),
           ("35.1990493166963755199049316696", "mpf(59240)/1683", 30),
           ("32.1710526315789473684210526316", "mpf(2445)/76", 30),
           ("33.1578947368421052631578947368", "mpf(630)/19", 30),
           ("31.1711711711711711711711711712", "mpf(3460)/111", 30),
           ("33.2166890982503364737550471063", "mpf(24680)/743", 30),
           ("31.9176319176319176319176319176", "mpf(24800)/777", 30),
           ("34.4549125168236877523553162853", "mpf(25600)/743", 30)]
OUT = []
PROBLEMS = 0


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def bad(*a):
    global PROBLEMS
    PROBLEMS += 1
    say("PROBLEM", *a)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def nearest_id(stack):
    for e in reversed(stack):
        if e.id:
            return e.id
    return "(no id)"


def git_show(path):
    r = subprocess.run(["git", "-C", PRL_CLONE, "show", "v1.2.0:%s" % path], capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def source(where, path):
    if where == "PRL":
        return git_show(path)
    with open(os.path.join(LR.ROOT, path.replace("/", os.sep)), encoding="utf-8") as fh:
        return fh.read()


def md_plain(s):
    s = re.sub(r"\\\((.*?)\\\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "")
    return norm(s)


def page_plain(block):
    block = re.sub(r'<span class="mx">.*?</span>', "", block, flags=re.S)
    return norm(Page(block).text)


def main():
    with open(PAGE, encoding="utf-8") as fh:
        html = fh.read()
    pg = Page(html)

    say("(a) links to public Lean files")
    n_ll = 0
    for row in re.findall(r"<tr>.*?</tr>", html, flags=re.S):
        for href in re.findall(r'<a class="ll" href="([^"]+)"', row):
            n_ll += 1
            if not href.startswith(PRL_BASE):
                bad("ll link to an unknown repository:", href)
                continue
            ref, _, path = href[len(PRL_BASE):].partition("/")
            path, _, anchor = path.partition("#")
            if ref in ("main", "master"):
                bad("ll link not at a release tag:", href)
            src = git_show(path) if ref == "v1.2.0" else None
            if src is None:
                bad("file not found at its tag:", href)
                continue
            m = re.match(r"L(\d+)$", anchor)
            d = DECL.match(src.split("\n")[int(m.group(1)) - 1].strip()) if m else None
            names = set(re.findall(r"<code>([^<]+)</code>", row))
            short = set(n.split(".")[-1] for n in names)
            if not d:
                bad("no declaration at", href)
            elif d.group(2) not in names and d.group(2).split(".")[-1] not in short:
                bad("declaration %s at %s is not named in its row %s" % (d.group(2), href, sorted(names)))
            else:
                say("  OK", d.group(2), "at", path, anchor)
    say("  ll links:", n_ll)
    n_d = 0
    for href in re.findall(r'<p class="tag">[^<]*<a href="(https://github.com/[^"]+)"', html):
        n_d += 1
        ref, _, path = href[len(PRL_BASE):].partition("/")
        path, _, anchor = path.partition("#")
        src = git_show(path)
        d = DECL.match(src.split("\n")[int(anchor[1:]) - 1].strip()) if src else None
        if not d:
            bad("Appendix D link not at a declaration:", href)
    say("  Appendix D public links checked:", n_d)

    say("(b) placeholders")
    if "{{" in html:
        bad("placeholder left")

    say("(c) ids and in-page links")
    ids = re.findall(r'\bid="([^"]+)"', html)
    seen = set()
    for i in ids:
        if i in seen:
            bad("duplicate id", i)
        seen.add(i)
    for h in re.findall(r'href="#([^"]+)"', html):
        if h not in seen:
            bad("in-page link to a missing id:", h)
    for r in REQUIRED:
        if r not in seen:
            bad("required id missing:", r)
    say("  ids:", len(ids), "in-page links:", len(re.findall(r'href="#', html)))

    say("(d) message numbers")
    for m in re.finditer(r"msg_\d+", html):
        bad("message number in the page:", m.group(0))

    say("(e) words in our own sentences")
    n_hits, n_notes = 0, 0
    for start, end, line in pg.lines():
        if not line.strip():
            continue
        cut = line.find("The author (")
        for pat, instead in WORDS:
            for m in re.finditer(pat, line, flags=re.I):
                st = pg.stack_at(start + m.start())
                if any(e.tag in ("code", "pre") for e in st):
                    continue
                if cut >= 0 and m.start() > cut:
                    seg = line[cut:]
                    pos = m.start() - cut
                    if any(q.start() <= pos < q.end() for q in re.finditer(r'"[^"]*"', seg)):
                        say("  quoted (the author's words):", m.group(0), "|", line[max(0, m.start() - 40):m.end() + 40])
                        continue
                if any("approved" in e.cls for e in st):
                    n_notes += 1
                    say("  NOTE approved text, word for word (listed in 7.7):", m.group(0), "|",
                        line[max(0, m.start() - 50):m.end() + 40])
                    continue
                n_hits += 1
                bad("word '%s' in %s (say: %s): %s" % (m.group(0), nearest_id(st), instead,
                                                      line[max(0, m.start() - 60):m.end() + 60]))
    say("  word hits failed:", n_hits, "; notes in approved text:", n_notes)

    say("(f) worked examples and toy calculations")
    for w in ("WORKED EXAMPLE", "TOY CALCULATION"):
        if w in pg.text:
            bad("box or heading found:", w)

    say("(g) the author's quotations against his archives")
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                p = os.path.join(a, name)
                if os.name == "nt" and len(os.path.abspath(p)) >= 250:
                    p = "\\\\?\\" + os.path.abspath(p)
                with open(p, encoding="utf-8", errors="replace") as fh:
                    blob.append(norm(fh.read()))
    blob = "\n".join(blob)
    total = 0
    for start, end, line in pg.lines():
        if "The author (" not in line:
            continue
        for seg in line.split("The author (")[1:]:
            q = re.search(r'"(.+?)"(?=\s*(?:$|[.;,)]|\s(?:[A-Z(]|and\b|to\b|is\b|It\b)))', seg)
            if not q:
                continue
            words = norm(q.group(1))
            for piece in [p.strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]:
                total += 1
                if piece in blob:
                    say("  FOUND    ", piece[:100])
                else:
                    bad("quotation not found in the archives:", piece[:140])
    say("  quotations checked:", total)

    say("(h) the word 'orthogonal' anywhere in the page")
    for m in re.finditer(r"orthogonal", html, flags=re.I):
        bad("'orthogonal' at character", m.start(), html[max(0, m.start() - 60):m.end() + 30])

    say("(i) Lean names at the lines the page gives")
    items = []
    for k, names, where, path, status, gap in LR.ROWS:
        if where:
            items.append((where, path, [(ln, nm) for nm, ln in names if ln]))
    items += EXTRA_LOCAL
    cache = {}
    for where, path, pairs in items:
        key = (where, path)
        if key not in cache:
            cache[key] = source(where, path)
        lines = cache[key].split("\n")
        for n, name in pairs:
            d = DECL.match(lines[n - 1].strip())
            if d and d.group(2).split(".")[-1] == name.split(".")[-1]:
                say("  OK", name, "line", n, path.split("/")[-1])
            else:
                bad("%s not at line %d of %s: %s" % (name, n, path, lines[n - 1][:80]))
    for where, path, line, label in LR.APPX_D:
        src = source(where, path)
        if not DECL.match(src.split("\n")[line - 1].strip()):
            bad("Appendix D: no declaration at line %d of %s" % (line, path))

    say("(j) the approved prose, word for word")
    with open(EARLIER, encoding="utf-8") as fh:
        md = fh.read().split("\n")
    block = element_by_id(html, "earlier")
    got = page_plain(block)
    pieces = []
    for ln in md:
        s = ln.strip()
        if s.startswith("**Abstract.**"):
            pieces.append(("abstract", s))
        elif s.startswith("**For a child.**") or s.startswith("**For a physics teacher.**") or \
                s.startswith("**For a theoretical physicist.**"):
            pieces.append(("summary", s))
    i0 = md.index("## The pattern of this space")
    for ln in md[i0 + 1:i0 + 12]:
        if ln.startswith("| ") and not ln.startswith("| Question") and not ln.startswith("|---"):
            q, r = [c.strip() for c in ln.strip().strip("|").split(" | ", 1)]
            pieces.append(("row", q))
            pieces.append(("row", r))
    i8 = md.index("## 8. A summary of the seven sections above for a child, physics teacher, and theoretical physicist")
    for ln in md[i8:]:
        if ln.startswith("The four successful gap counts") or ln.startswith("The [two-mode comparison]") or \
                ln.startswith("The [feasibility inequality]"):
            pieces.append(("math", ln.strip()))
    n_found = 0
    for kind, s in pieces:
        t = md_plain(s)
        if t in got:
            n_found += 1
        else:
            bad("approved %s not found word for word: %s" % (kind, t[:140]))
    say("  approved pieces found:", n_found, "of", len(pieces))
    if len(pieces) != 19:
        bad("expected 19 approved pieces (the abstract, 12 table cells, 3 summaries, 3 lines of mathematics), read",
            len(pieces))

    say("(k) the numbers shown at 40 and 30 significant digits")
    try:
        import mpmath as mp
        mp.mp.dps = 60
        env = {"pi": mp.pi, "mpf": mp.mpf}
        for shown, expr, n in NUMBERS:
            val = eval(expr, env)  # noqa: S307 (a fixed expression of this file)
            want = mp.nstr(val, n, strip_zeros=False)
            if want != shown:
                bad("number differs:", shown, "recomputed", want)
            elif shown not in html:
                bad("number not on the page:", shown)
            else:
                say("  OK", shown, "=", expr)
    except ImportError:
        bad("mpmath not available")

    say("PROBLEMS %d" % PROBLEMS)
    os.makedirs(WORK, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
