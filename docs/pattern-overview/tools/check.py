# check.py: the checks of the built page ..\pattern-overview.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-pattern-overview_work\CHECKS_check.txt).
# Adapted (6 December 2026, build wave 6) from build-particle-overview\tools\check.py, itself from
# particle-standing-waves' and doc3's; none of them is changed. Changed here: (f) allows exactly one
# toy box with the proof gate's heading and sentence; (i) names this page's local Lean; (j) checks the
# approved prose (class "aq") word for word against The Seven Spaces' Manuscript.md at its release tag,
# with the page's rendering of the manuscript's mathematics made by a fixed table (TEX below).
#   (a) every link to a public Lean file (class "ll", a release tag, with #Ln): the file at that tag in
#       the local clone holds a declaration at line n, named in the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page;
#   (e) the brief's words in our own sentences (code, pre and the author's quoted words left out);
#       the words that never stand on a page (WORDS.md); "orthogonal" anywhere;
#   (f) no WORKED EXAMPLE; exactly one TOY CALCULATION box, headed and opened as the proof gate says;
#   (g) every quotation of the author (a double-quoted span after "The author (" on a visible line)
#       is found word for word in his archives;
#   (i) the local Lean names the page calls are at the lines it gives;
#   (j) the approved prose is found word for word in the published page at its tag;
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

PAGE = os.path.join(ART, "pattern-overview.html")
WORK = os.path.join(ART, "reviews", "BUILD-pattern-overview_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
GH = r"SITES"
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/": os.path.join(GH, "lean-proofs"),
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        os.path.join(GH, "particle-reconstruction-lean-proofs"),
}
SITE = os.path.join(GH, "general-relativity")
SITE_TAG, SITE_PATH = "v2.18.0", "Internal-Spaces/The-Seven-Spaces/Manuscript.md"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA",
             "appxB", "appxC", "figA", "figB", "figC", "figD", "t5", "t6", "c1", "toy1"] +
            ["E%d" % k for k in range(1, 7)] +
            ["p2-%d" % k for k in range(1, 12)] + ["p3-%d" % k for k in range(1, 12)] +
            ["p4-%d" % k for k in range(1, 12)] + ["s7-%d" % k for k in range(1, 10)])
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
QUOTES = [
    ("Total electric charge balances across a complete particle event",
     os.path.join(PAT, "particle-patterns", "README.md")),
    ("Read-back of census edition k (an observation, not a claim of the theory)",
     os.path.join(ART, "SPEC.md")),
    ("Move everything else here. We'll use this to build the math, and anything else we need to build.",
     os.path.join(DE, "PHYSICS_SPRINT_ONE_v0.1", "PHYSICS_ARTICLE_TEMPLATE_v0.1.md")),
    ("The prose there is perfect.",
     os.path.join(ARCHIVES[1], "msg_1029_2026-12-01_workflow_documents_like_software_lean_functions.txt")),
    ("yes to all 6 questions above.", os.path.join(ARCHIVES[1], "msg_950_2026-12-01_yes_to_all_6.txt")),
    ("This is a toy calculation to help explain the general counterexample above. It is not load bearing "
     "and is not required for the proof.", os.path.join(DE, "PROOF_GATE.md")),
    ("observe a repeatable tagged parent and its separated daughters", (SITE, SITE_TAG, SITE_PATH)),
]
# (j) the approved prose: element id -> the manuscript's text, exactly as it stands at the tag.
AQ = {
    "aq1": "Pick any two particles from the list of those we know, say an electron and a proton. Each has a charge. Each has a spin. Each has a rest energy, and each falls when it is dropped. Now run down the whole list. The values are not scattered at random. The charges of whole particles sit on whole steps of the proton's charge, from −2 to +2. Spins come in halves. A particle and its antiparticle carry opposite charges. Rest energies are all positive. Something is arranging them.",
    "aq2": "The idea behind this manuscript is that each attribute has a space of its own. Besides the three dimensions that say where something is and the one that says when, there are internal dimensions that say what it is. An internal space is a small, closed space with its own Geometry: an interval with two fixed ends, a circle, a circle on which the wave changes sign each time it goes round, the round three-sphere. A wave lives on that space and carries energy. Like a guitar string fixed at both ends, it can only stand in certain ways. The readings those standing waves can give (a charge, a spin label, a frequency, a force) make up the space's **pattern of available values**. The particle list then tells us which of those values have been observed.",
    "aq3": "Seven spaces are built this way: electric charge, colour, flavour, spin, inertia, gravitational coupling and charge coupling. Each has its own publication page, where the whole derivation is written out. This manuscript puts the seven side by side and asks what they say together about the particles.",
    "aq4": "**Geometry.** Each space has a definite Geometry written in mathematics: its points, its metric, its measure, and a wave action from which the wave equation follows by variation. The choice of a space's Geometry and action (together, its *Form*) is a stated premise. It carries the label **UNTRACED**: the step from the three objects to that particular choice has not yet been written out. Everything after the choice follows by the mathematics shown.",
    "aq5": "Not every wave that solves a space's wave equation need occur as a complete physical packet. Granularity constrains which waves are admissible as complete packets. On a space it acts through a comparison made on a complete wave, for example the phase a whole wave returns to after one full turn. On two spaces that comparison is stated, electric charge and spin, each as an **UNTRACED** premise. On the other five, what the comparison is remains not yet understood.",
    "aq6": "**Collapse.** An observation updates the complete correlated configuration at one time, everywhere at once, and separately on each internal space. Correlations are relations between permitted outcomes; separate maps need not have independent draws.",
    "aq7": "On each space the same four questions are asked. What do the existing particles show (the **pattern**)? Which standing waves give those values (the **match**)? Do the observations fix the space's constants (the **numerical definition**)? Which available values does no listed particle show (what the pattern **leaves**)?",
    "aq8": "Projecting one history gives seven witnesses, so the inclusion holds (proved in Lean for every history). The reverse would need a construction of one history from seven separate witnesses, and that is exactly what is missing.",
    "aq9": "The Geometries allow reversing an electric ellipse at fixed spin and changing spin at fixed circulation, so these associations are **constraints** wherever the labels are independently read.",
    "aq10": "Do the readings distinguish every pair of rows? No. Comparing printed signatures (listed charge, spin, the printed energy entry, and the missing-value marker on each unread space) gives 46 unordered pairs in 24 classes with identical signatures. For each class a further reading on the actual preparation is named: a daughter's charge and vertex, a sign-tagged decay chain, a charge-specific resonance line.",
    "aq11": "A demonstrated vacant whole would need a history whose seven readings separate it from every listed whole.",
    "aq12": "There is no additional seven-space whole with demonstrated complete admission and demonstrated absence from the frozen list in these inputs.",
    "aq13": "Two statements must be kept apart.",
    "aq14": "**(b) Not shown either way.** Whether some derivation within the scope of these documents could fix them.",
    "aq15": "Put every frozen row on all seven spaces at once, and the census is plain about what is on file. Each of the 109 rows has zero independently measured electric harmonic indices, circulations, amplitudes and phases; zero signed colour readings; zero pure flavour indices; zero absolute spin actions or frequencies; zero indexed inertia-wave coordinates; zero tagged tidal actions; and zero charge-coupling receiver coefficients. What rows do carry is relative charge readings and daughter sums, external flavour tags, listed spin labels, whole rest energies, and fall comparisons for some kinds. The ten neutral-meson rows share four timing constraints, not ten.",
    "aq16": "Decides which allowed waves are complete physical packets",
    "aq17": "Derive \\(G_s(x_s)\\) on complete packets with its return or action comparison; test a tagged packet at a predicted boundary",
    "aq18": "Decides membership in \\(Y_{\\rm whole}\\), production, binding and lifetime",
    "aq19": "observe a repeatable tagged parent and its separated daughters",
    "aq20": "Decides whether an open place gives a distinguishable particle or a finite exclusion",
    "aq21": "Exact thresholds and yield formula; the exposure results proved",
    "aq22": "A supported production map, and a production-and-decay model with an identified positive detectable rate",
}
# The page's rendering of the manuscript's mathematics and emphasis (applied to the source text only).
TEX = [("\\(Y_{\\rm whole}\\)", "Ywhole"), ("\\(G_s(x_s)\\)", "Gs(xs)"), ("**", ""), ("*", "")]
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
    if isinstance(src, tuple):
        return git_show(*src)
    p = src
    if os.name == "nt" and len(os.path.abspath(p)) >= 250:
        p = "\\\\?\\" + os.path.abspath(p)
    with open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def plain(fragment):
    s = re.sub(r"<[^>]+>", "", fragment)
    return (s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            .replace("&nbsp;", " ").replace("&#x27;", "'"))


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
                nid = nearest_id(st)
                allowed = [a for a in ALLOWED if re.search(a[0], m.group(0), flags=re.I) and a[1] == nid]
                if allowed:
                    say("  NOTE", m.group(0), "in", nid, "-", allowed[0][2])
                    continue
                n_hits += 1
                bad("word '%s' in %s (say: %s): %s" % (m.group(0), nid, instead,
                                                      line[max(0, m.start() - 60):m.end() + 60]))
    say("  word hits failed:", n_hits)

    say("(f) worked examples and the toy box")
    if "WORKED EXAMPLE" in pg.text:
        bad("a WORKED EXAMPLE is on the page; the specification carries none")
    boxes = re.findall(r'<div class="toy" id="(toy\d+)">(.*?)</div>', html, flags=re.S)
    if len(boxes) != 1 or pg.text.count("TOY CALCULATION") != 1:
        bad("expected exactly one toy box, found", len(boxes), "boxes and",
            pg.text.count("TOY CALCULATION"), "headings")
    else:
        body = norm(plain(boxes[0][1]))
        want = ("TOY CALCULATION (not load bearing) This is a toy calculation to help explain the general "
                "counterexample above. It is not load bearing and is not required for the proof.")
        if not body.startswith(want):
            bad("the toy box does not open with the proof gate's heading and sentence:", body[:160])
        else:
            say("  OK one toy box, headed and opened as the proof gate says")

    say("(g) the author's quotations against his archives")
    blob = []
    for a in ARCHIVES:
        for name in sorted(os.listdir(a)):
            if name.lower().endswith(".txt"):
                blob.append(norm(read_source(os.path.join(a, name))))
    blob = "\n".join(blob)
    total = 0
    for start, end, line in pg.lines():
        if "The author (" not in line:
            continue
        for seg in line.split("The author (")[1:]:
            q = re.search(r'"(.+?)"(?=\s*(?:$|[.;,)]|\s(?:[A-Z(]|and\b|to\b|is\b|It\b)))', seg)
            if not q:
                bad("a line names the author with no quotation found:", seg[:100])
                continue
            words = norm(q.group(1))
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
    local = [
        (REC, [(214, "CensusRow.readings"), (228, "alarm_iff"), (236, "Certifies"), (247, "admitted_every_value"),
               (267, "admitted_every_observed"), (270, "observed_alarm_iff"), (297, "Candidate")]),
        (COV, [(56, "population_size"), (60, "counts_electric"), (84, "counts_receiver"), (120, "family_baryon"),
               (144, "whole_candidates"), (148, "spin_candidates")]),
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
    with open(COV, encoding="utf-8") as fh:
        cov = fh.read()
    for name, val in (("counts_electric", "(1195, 0, 1)"), ("counts_spin", "(980, 0, 216)"),
                      ("counts_colour", "(0, 0, 1196)"), ("counts_flavour", "(0, 0, 1196)"),
                      ("counts_inertia", "(1034, 0, 162)"), ("counts_gravity", "(0, 0, 1196)"),
                      ("counts_receiver", "(0, 0, 1196)"), ("counts_sector_BN", "(961, 0, 235)"),
                      ("population_size", "1196")):
        m = re.search(r"theorem %s\b[^\n]*" % name, cov)
        if m and val in m.group(0):
            say("  OK", name, val)
        else:
            bad("read-back differs from the page:", name, val)
    with open(os.path.join(TR, "docs", "pattern-colour", "SPEC.md"), encoding="utf-8") as fh:
        if "unrouted_no_reading" in fh.read():
            say("  OK C1 unrouted_no_reading is pattern-colour's card")
        else:
            bad("C1 not found in pattern-colour's specification")

    say("(j) approved prose against the published page at its tag")
    ms = git_show(SITE, SITE_TAG, SITE_PATH)
    if ms is None:
        bad("the published page is not readable at its tag")
    else:
        n_aq = 0
        for m in re.finditer(r'<(p|td) class="aq" id="(aq\d+)">(.*?)</\1>', html, flags=re.S):
            n_aq += 1
            ident, text = m.group(2), norm(plain(m.group(3)))
            src = AQ.get(ident)
            if src is None:
                bad("approved passage with no source entry:", ident)
                continue
            if src not in ms:
                bad("source text not in the published page:", ident, src[:80])
                continue
            rendered = src
            for a, b in TEX:
                rendered = rendered.replace(a, b)
            if norm(rendered) != text:
                bad("approved prose differs:", ident, "| page:", text[:120], "| source:", norm(rendered)[:120])
            else:
                say("  OK", ident, text[:70])
        if n_aq != len(AQ):
            bad("expected %d approved passages, found %d" % (len(AQ), n_aq))

    say("(k) quotations of files")
    vis = norm(pg.text)
    for q, src in QUOTES:
        body = read_source(src)
        where = src if isinstance(src, str) else "%s@%s:%s" % (os.path.basename(src[0]), src[1], src[2])
        if body is None:
            bad("source not readable:", where)
            continue
        if norm(q) not in norm(body):
            bad("quotation not in its source:", q[:90], "|", where)
            continue
        if norm(q) not in vis:
            bad("quotation not on the page as checked:", q[:90])
            continue
        say("  FOUND", q[:80], "|", os.path.basename(where))

    say("PROBLEMS %d" % PROBLEMS)
    os.makedirs(WORK, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
