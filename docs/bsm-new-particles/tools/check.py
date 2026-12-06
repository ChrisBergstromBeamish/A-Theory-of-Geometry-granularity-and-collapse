# check.py: the checks of the built page ..\bsm-new-particles.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-bsm-new-particles_work\CHECKS_check.txt).
# Adapted (6 December 2026, build wave 8) from pattern-overview\tools\check.py, itself from
# build-particle-overview's, particle-standing-waves' and doc3's; none of them is changed. Changed here:
# (f) allows no toy box and no WORKED EXAMPLE block (the page carries T = 0, W = 0); (g) also reads the
# author's quotations written "the author, <date>: "...""; (i) names this page's local Lean and the
# checked drafts it cites; (j) checks that no approved prose is carried (the one passage waits on the
# author's yes); (k) may render a source's mathematics by a fixed table before comparing.
#   (a) every link to a public Lean file (class "ll", a release tag, with #Ln): the file at that tag in
#       the local clone holds a declaration at line n, named in the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page;
#   (e) the brief's words in our own sentences (code, pre and the author's quoted words left out);
#       the words that never stand on a page (WORDS.md); "orthogonal" anywhere;
#   (f) no WORKED EXAMPLE block and no TOY CALCULATION box;
#   (g) every quotation of the author is found word for word in his archives;
#   (i) the local Lean names the page calls are at the lines it gives;
#   (j) no approved passage (class "aq") on the page;
#   (k) every quotation of a file the page makes is found word for word in that file.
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
from pagetext import Page  # noqa: E402

PAGE = os.path.join(ART, "bsm-new-particles.html")
WORK = os.path.join(ART, "reviews", "BUILD-bsm-new-particles_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
GH = r"SITES"
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/": os.path.join(GH, "lean-proofs"),
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        os.path.join(GH, "particle-reconstruction-lean-proofs"),
}
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA",
             "appxB", "appxC", "figA", "figB", "figC", "figD", "t3", "t5", "t6", "t7", "t8", "tB", "tC"] +
            ["E%d" % k for k in range(1, 9)] + ["n%d" % k for k in range(1, 6)] +
            ["p2-%d" % k for k in range(1, 12)] + ["p3-%d" % k for k in range(1, 12)] +
            ["p4-%d" % k for k in range(1, 12)] + ["s7-%d" % k for k in range(1, 10)])
WORDS = [
    (r"\bcount(?:s|ed|ing)?\b", "amount, number"),
    (r"\bevent[ -]horizons?\b|\bhorizons?\b", "causal boundary"),
    (r"\bframes? at rest\b|\bheld frames?\b", "an observer on a platform"),
    (r"\bfar away\b", "only at infinity, or where the integral of f · dr is zero"),
    (r"\brules?\b", "axiom, law, relation; or not yet understood"),
    (r"\bmass(?:es|less)?\b", "the amount of energy; rest amount"),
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
    (r"\bshapes?\b", "Geometry; arrangement"),
    (r"\barriv\w*\b|\btravel\w*\b|\blate\b", "changes act at once"),
    (r"\bbookkeeping\b|\bledgers?\b", "the amount of energy"),
    (r"\borthogonal\w*\b", "never, either way (the author, 6 December 2026)"),
    (r"\bcodex\b|\bclaude\b|\bbuilders?\b|\breviewers?\b|\bagents?\b", "never on a page (WORDS.md)"),
    (r"\bv\d+\.\d+(?:\.\d+)?\b", "no version number on a page (WORDS.md)"),
    (r"\bChris\b", "the author"),
]
ALLOWED = []
AX = r"LEAN\patterns\reports\unified\axioms_premises"
PAT = r"LEAN\patterns"
DE = r"RULES"
APP = os.path.join(DE, "PHYSICS_SPRINT_ONE_v0.1", "wp47_four_part_sequence", "appendices", "III-search.md")
README = os.path.join(PAT, "particle-patterns", "README.md")
# (quotation as on the page, source file, rendering of the source's mathematics applied before comparing)
QUOTES = [
    ("Absence from the finite table is a property of the table.", APP, []),
    ("A repeated, independently tagged charge-one double-charm channel and its separate energy or vertex "
     "distribution would test the partner.", APP, []),
    ("A distinct neutral J/ψ n contribution surviving response-folded threshold and continuum tests would "
     "test the partner.", APP, [("\\(J/\\psi n\\)", "J/ψ n")]),
    ("The totals of the readings are kept in every collapse", os.path.join(AX, "A3_AND_P0_v0.6.md"), []),
    ("Measure signed charge on a tagged whole.", README, []),
    ("where that value is IMPORT, the occupancy is by assignment.", README, []),
    ("Move everything else here. We'll use this to build the math, and anything else we need to build.",
     os.path.join(DE, "PHYSICS_SPRINT_ONE_v0.1", "PHYSICS_ARTICLE_TEMPLATE_v0.1.md"), []),
]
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


def git_show(repo, ref, path):
    r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (ref, path)], capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def read_source(src):
    p = src
    if os.name == "nt" and len(os.path.abspath(p)) >= 250:
        p = "\\\\?\\" + os.path.abspath(p)
    with open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def plain(fragment):
    s = re.sub(r"<[^>]+>", "", fragment)
    return (s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            .replace("&nbsp;", " ").replace("&#x27;", "'"))


def author_quotes(line):
    """The author's quotations on one visible line: after 'The author (' or 'the author, <date>:'."""
    found = []
    for m in re.finditer(r'[Tt]he author(?: \(|, \d{1,2} \w+ \d{4}\s*:)', line):
        seg = line[m.end():]
        q = re.search(r'"(.+?)"(?=\s*(?:$|[.;,)]|\s(?:[A-Z(]|and\b|to\b|is\b|It\b|a\b)))', seg)
        found.append((m.start(), q.group(1) if q else None, seg))
    return found


def main():
    with open(PAGE, encoding="utf-8") as fh:
        html = fh.read()
    pg = Page(html)

    say("(a) links to public Lean files")
    n_ll = 0
    for row in re.findall(r"<tr>.*?</tr>", html, flags=re.S):
        for href in re.findall(r'<a class="ll" href="([^"]+)"', row):
            n_ll += 1
            base = next((b for b in CLONES if href.startswith(b)), None)
            if not base:
                bad("ll link to an unknown repository:", href)
                continue
            rest = href[len(base):]
            ref, _, path = rest.partition("/")
            path, _, anchor = path.partition("#")
            if ref in ("main", "master"):
                bad("ll link not at a release tag:", href)
            src = git_show(CLONES[base], ref, path)
            if src is None:
                bad("file not found at its tag:", href)
                continue
            m = re.match(r"L(\d+)$", anchor)
            if not m:
                bad("ll link without a line:", href)
                continue
            line = src.split("\n")[int(m.group(1)) - 1]
            d = DECL.match(line.strip())
            names = set(re.findall(r"<code>([^<]+)</code>", row))
            short = set(n.split(".")[-1] for n in names)
            if not d:
                bad("no declaration at", href)
            elif d.group(2) not in names and d.group(2).split(".")[-1] not in short:
                bad("declaration %s at %s is not named in its row %s" % (d.group(2), href, sorted(names)))
            else:
                say("  OK", d.group(2), "at", ref, path, anchor)
    say("  ll links:", n_ll)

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
    n_hits = 0
    for start, end, line in pg.lines():
        if not line.strip():
            continue
        spans = []
        for pos, q, seg in author_quotes(line):
            if q:
                a = line.find('"' + q + '"', pos)
                if a >= 0:
                    spans.append((a, a + len(q) + 2))
        for pat, instead in WORDS:
            for m in re.finditer(pat, line, flags=re.I):
                st = pg.stack_at(start + m.start())
                if any(e.tag in ("code", "pre") for e in st):
                    continue
                if any(a <= m.start() < b for a, b in spans):
                    say("  quoted (the author's words):", m.group(0), "|", line[max(0, m.start() - 40):m.end() + 40])
                    continue
                nid = nearest_id(st)
                allowed = [x for x in ALLOWED if re.search(x[0], m.group(0), flags=re.I) and x[1] == nid]
                if allowed:
                    say("  NOTE", m.group(0), "in", nid, "-", allowed[0][2])
                    continue
                n_hits += 1
                bad("word '%s' in %s (say: %s): %s" % (m.group(0), nid, instead,
                                                      line[max(0, m.start() - 60):m.end() + 60]))
    say("  word hits failed:", n_hits)

    say("(f) worked examples and toy boxes")
    if re.search(r"WORKED EXAMPLE", pg.text):
        bad("a WORKED EXAMPLE block is on the page; the page carries W = 0")
    if 'class="toy"' in html or "TOY CALCULATION" in pg.text:
        bad("a toy box is on the page; the page carries T = 0")
    else:
        say("  OK no worked-example block, no toy box")

    say("(g) the author's quotations against his archives")
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                blob.append(norm(read_source(os.path.join(a, name))))
    blob = "\n".join(blob)
    total = 0
    for start, end, line in pg.lines():
        for pos, q, seg in author_quotes(line):
            if q is None:
                bad("a line names the author with no quotation found:", seg[:100])
                continue
            words = norm(q)
            pieces = [p.strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]
            for piece in pieces:
                total += 1
                if piece in blob:
                    say("  FOUND    ", piece[:100])
                else:
                    bad("quotation not found in the archives:", piece[:140])
    say("  quotations checked:", total)

    say("(i) local Lean names at their lines")
    REC = os.path.join(PAT, "particle-patterns", "ParticlePatterns", "Reconciliation.lean")
    COV = os.path.join(PAT, "particle-patterns", "ParticlePatterns", "CensusEd3", "Coverage.lean")
    E1P = os.path.join(PAT, "Pilot", "Pages", "InternalSpaces", "Electric", "E1", "Proofs.lean")
    CAX = os.path.join(PAT, "collapse", "collapse-from-observation", "CollapseFromObservation", "ConservationAxiom.lean")
    P4Y = os.path.join(PAT, "Pilot", "P", "P4Yield.lean")
    D = os.path.join(TR, "docs")
    local = [
        (REC, [(103, "OnWinding"), (214, "CensusRow.readings"), (228, "alarm_iff"), (247, "admitted_every_value"),
               (297, "Candidate")]),
        (COV, [(144, "whole_candidates"), (148, "spin_candidates")]),
        (E1P, [(224, "turnImage_proof")]),
        (CAX, [(90, "collapse_keeps_of_conservation")]),
        (P4Y, [(74, "fits_shift"), (85, "k_X_orth"), (90, "wc_X_ok")]),
        (os.path.join(D, "general-batch-1", "codex_draft", "GeneralBatch1.lean"),
         [(371, "sum_fixes_no_part"), (634, "rest_invariant_superadditive")]),
        (os.path.join(D, "pattern-charge", "codex_draft", "PatternCharge.lean"), [(261, "fractionalSignal")]),
        (os.path.join(D, "collapse-decay", "codex_draft", "CollapseDecay.lean"),
         [(175, "no_outcome_without_totals"), (237, "stable_iff_no_separating_option")]),
    ]
    for path, items in local:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        for n, name in items:
            d = DECL.match(lines[n - 1].strip())
            if d and d.group(2) == name:
                say("  OK", name, "line", n, os.path.basename(path))
            else:
                bad("%s not at line %d of %s: %s" % (name, n, os.path.basename(path), lines[n - 1][:80]))
    for doc, card in (("space-charge", "modal_spectrum_realizable"), ("quark-attributes", "whole_charge_range"),
                      ("bsm-pattern", "sum_fixes_no_part")):
        with open(os.path.join(D, doc, "SPEC.md"), encoding="utf-8") as fh:
            if card in fh.read():
                say("  OK", card, "is named in", doc + "'s specification")
            else:
                bad(card, "not found in", doc + "'s specification")

    say("(j) approved prose")
    n_aq = len(re.findall(r'class="aq"', html))
    if n_aq:
        bad("approved prose on the page (%d passages); the one passage waits on the author's yes" % n_aq)
    else:
        say("  OK none carried (R2)")

    say("(k) quotations of files")
    vis = norm(pg.text)
    for q, src, tex in QUOTES:
        body = read_source(src)
        for a, b in tex:
            body = body.replace(a, b)
        if norm(q) not in norm(body):
            bad("quotation not in its source:", q[:90], "|", src)
            continue
        if norm(q) not in vis:
            bad("quotation not on the page as checked:", q[:90])
            continue
        say("  FOUND", q[:80], "|", os.path.basename(src))

    say("PROBLEMS %d" % PROBLEMS)
    os.makedirs(WORK, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
