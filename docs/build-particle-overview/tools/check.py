# check.py: the checks of the built page ..\build-particle-overview.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-build-particle-overview_work\CHECKS_check.txt).
# Adapted (6 December 2026, build wave 5) from particle-standing-waves\tools\check.py, itself from
# geometry-where-when-what's and doc3's; none of them is changed. Check (j) of the model (approved
# prose) is replaced: this page carries no approved prose, and (j) checks that none is marked. The
# words that never stand on a page (WORDS.md, "On a page, never") are added to (e). The checks:
#   (a) every link to a public Lean file (class "ll", a release tag of lean-proofs or of
#       particle-reconstruction-lean-proofs, with #Ln): the file at that tag in the local clone holds
#       a declaration at line n, and its name is one of the code names of the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (e) the words of the brief (BUILD_WAVE_1_MESSAGE.md, "Words never to write", with the series'
#       additions) in our own sentences. Left out and reported apart: code and pre (Lean names and
#       statements), the author's quoted words (after "The author (" on the line), SVG title and
#       desc. Reported as NOTE, not failed, where a listed reason applies (ALLOWED below);
#   (f) no box headed WORKED EXAMPLE or TOY CALCULATION (the page carries none, d2);
#   (g) every quotation of the author (a double-quoted span after "The author (" on a visible line)
#       is found word for word in his archives (white space read as one space);
#   (h) the word "orthogonal" appears nowhere (the author's standing word of 2 December 2026);
#   (i) the Lean names the page calls are found in the files it names (local roots and the
#       working copies), at the lines it gives;
#   (j) the approved prose (elements of class "aq") is found word for word in The Seven Spaces'
#       Manuscript.md at the release tag the page names (v2.18.0);
#   (k) every quotation of a file the page makes (QUOTES below) is found word for word in that file.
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

PAGE = os.path.join(ART, "build-particle-overview.html")
WORK = os.path.join(ART, "reviews", "BUILD-build-particle-overview_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
GH = r"SITES"
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/": os.path.join(GH, "lean-proofs"),
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        os.path.join(GH, "particle-reconstruction-lean-proofs"),
}
SITE = os.path.join(GH, "general-relativity")
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
REGISTERS = [r"RULES\PHYSICS_SPRINT_ONE_v0.1\root\IDEA_HINTS_v0.1.md"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA",
             "appxB", "appxC", "fig1", "fig2", "fig3", "t5", "t6", "E1", "E2"] +
            ["p2-%d" % k for k in range(1, 12)] + ["p3-%d" % k for k in range(1, 12)] +
            ["p4-%d" % k for k in range(1, 12)] + ["s7-%d" % k for k in range(1, 11)])
WORDS = [
    (r"\bcount(?:s|ed|ing)?\b", "amount, number"),
    (r"\bevent[ -]horizons?\b|\bhorizons?\b", "causal boundary"),
    (r"\bframes? at rest\b|\bheld frames?\b", "an observer on a platform"),
    (r"\bfar away\b", "only at infinity, or where the integral of f · dr is zero"),
    (r"\brules?\b", "axiom, law, relation; or not yet understood"),
    (r"\bmass(?:es)?\b", "the amount of energy"),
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
    (r"\borthogonal\w*\b", "the angle between two spaces is not yet defined"),
    # WORDS.md, "On a page, never"
    (r"\bcodex\b|\bclaude\b|\bbuilders?\b|\breviewers?\b|\bagents?\b", "never on a page (WORDS.md)"),
    (r"\bv\d+\.\d+(?:\.\d+)?\b", "no version number on a page (WORDS.md)"),
    (r"\bChris\b", "the author"),
]
# (pattern, id of the nearest element, reason): reported as NOTE, not failed.
ALLOWED = []
# (k) quotations of files: (the words as the page quotes them, the file, or (repository, tag, path)).
AX = r"LEAN\patterns\reports\unified\axioms_premises"
PAT = r"LEAN\patterns"
DRAFT = os.path.join(ART, "codex_draft", "BuildParticleOverview.lean")
PRL = os.path.join(GH, "particle-reconstruction-lean-proofs")
QUOTES = [
    ("the conclusion QS-18 is not on disk", os.path.join(TR, "surveys", "SURVEY_E.md")),
    ("This release holds units QS-02A to QS-07.", (PRL, "v1.2.0", "quarks/README.md")),
    ("construct one common preparation on sufficient Forms for the observed whole and every eligible row", DRAFT),
    ("Computing which branch Collapse chooses would supply its workings at registry 2.1.", DRAFT),
    ("Giving an independently occupied extra direction a readout would change the approved Geometry.", DRAFT),
    ("A particular case is never proved on its own; it is an instance of a general result",
     os.path.join(TR, "specs", "SERIES_WAVE_1_MESSAGES.md")),
    ("Each space owns its wave, measure, clock, units and action.",
     os.path.join(PAT, "reports", "quarks", "QS-01_plan.md")),
    ("unique among the two closed turns on file, on the domain D-SPACE", os.path.join(AX, "SELECTORS_v0.1.md")),
    ("the least-energy proton has no fractional share", os.path.join(TR, "docs", "quark-up", "SPEC.md")),
    ("yes to all 6 questions above.",
     os.path.join(ARCHIVES[1], "msg_950_2026-12-01_yes_to_all_6.txt")),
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
    if isinstance(src, tuple):
        return git_show(*src)
    with open(src, encoding="utf-8", errors="replace") as fh:
        body = fh.read()
    if src.endswith(".lean"):
        # a comment that runs over several lines is read as one sentence
        body = re.sub(r"\n\s*--\s*", " ", body)
    return body


def main():
    with open(PAGE, encoding="utf-8") as fh:
        html = fh.read()
    pg = Page(html)

    # (a) public Lean links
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

    # (b) placeholders
    say("(b) placeholders")
    if "{{" in html:
        bad("placeholder left")

    # (c) ids and in-page links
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

    # (d) message numbers
    say("(d) message numbers")
    for m in re.finditer(r"msg_\d+", html):
        bad("message number in the page:", m.group(0))

    # (e) words, and (h) orthogonal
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
                    inq = any(q.start() <= pos < q.end() for q in re.finditer(r'"[^"]*"', seg))
                    if inq:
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

    # (f) worked examples and toy calculations
    say("(f) worked examples and toy calculations")
    for w in ("WORKED EXAMPLE", "TOY CALCULATION"):
        if w in pg.text:
            bad("box or heading found:", w)

    # (g) the author's quotations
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
    for r in REGISTERS:
        with open(r, encoding="utf-8", errors="replace") as fh:
            blob.append(norm(fh.read()))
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

    # (i) the local Lean names at the lines given
    say("(i) local Lean names at their lines")
    CFO = os.path.join(PAT, "collapse", "collapse-from-observation", "CollapseFromObservation")
    local = [
        (DRAFT, [(66, "receipt_coverage"), (94, "edition_details"), (114, "discharge"), (127, "decoupled_read"),
                 (152, "per_space_readout"), (169, "admission"), (177, "candidate_comparisons"),
                 (189, "whole_checks"), (208, "constants_procedure"), (234, "historical_constants"),
                 (268, "reversal_readings"), (363, "december"), (374, "select_form"),
                 (384, "packet_comparison"), (406, "Export"), (438, "build_particle"),
                 (471, "edition_one_constants"), (477, "up_electric"), (483, "electric_packet"),
                 (493, "up_exports"), (508, "up_card")]),
        (os.path.join(PAT, "Patterns", "Round2", "SpaceColour.lean"), [(160, "select_form_colour")]),
        (os.path.join(PAT, "Patterns", "Spaces", "Charge.lean"), [(362, "formTargets_of_spectrum")]),
        (os.path.join(PAT, "quarks", "Quarks", "Up", "Wholes.lean"), [(82, "roster_residual")]),
        (os.path.join(PAT, "quarks", "Quarks", "Up", "Constants.lean"),
         [(400, "baseline"), (428, "electric_action"), (452, "full_rank")]),
        (os.path.join(PAT, "quarks", "Quarks", "Up", "Export.lean"), [(100, "up_verdict"), (111, "anti_up_verdict")]),
        (os.path.join(CFO, "DefinedOptions.lean"), [(221, "surviving_odds_sum_one"), (230, "exists_positive_choice")]),
        (os.path.join(CFO, "OddsJoin.lean"), [(149, "c3_odds_eq_f1_odds_iff")]),
        (os.path.join(CFO, "ConservationAxiom.lean"), [(90, "collapse_keeps_of_conservation")]),
        (os.path.join(PAT, "particle-patterns", "ParticlePatterns", "Confinement.lean"),
         [(195, "circle_candidates"), (209, "colour_candidates"), (223, "flavour_candidate"), (250, "joint_support")]),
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
    with open(DRAFT, encoding="utf-8") as fh:
        gl = fh.read().split("\n")
    for n, words in ((446, "GAP: construct one common preparation"), (458, "GAP: establish the forward/fixing")):
        if words not in gl[n - 1]:
            bad("a GAP is not at line %d of the draft:" % n, gl[n - 1][:80])
        else:
            say("  OK the GAP at line %d of the draft" % n)
    # the five flavours' imports of case files, as 3.10 lists them
    want = {"Down": {"Quarks.Up.Anti", "Quarks.Up.Constants", "Quarks.Up.Export"},
            "Strange": {"Quarks.Up.Constants", "Quarks.Up.Electric", "Quarks.Up.Export", "Quarks.Up.Flavour",
                        "Quarks.Down.Anti", "Quarks.Down.Wholes"},
            "Charm": {"Quarks.Up.Constants", "Quarks.Up.Export", "Quarks.Down.Anti", "Quarks.Strange.Wholes"},
            "Bottom": {"Quarks.Up.Constants", "Quarks.Up.Electric", "Quarks.Down.Anti"},
            "Top": {"Quarks.Up.Constants", "Quarks.Up.Electric", "Quarks.Down.Anti"}}
    for fl, exp in want.items():
        folder = os.path.join(PAT, "quarks", "Quarks", fl)
        got = set()
        for name in os.listdir(folder):
            if name.endswith(".lean"):
                with open(os.path.join(folder, name), encoding="utf-8") as fh:
                    for ln in fh:
                        m = re.match(r"import (Quarks\.(?:Up|Down|Strange|Charm|Bottom|Top)\.[A-Za-z]+)\s*$", ln)
                        if m and not m.group(1).startswith("Quarks.%s." % fl):
                            got.add(m.group(1))
        if got != exp:
            bad("case-file imports of %s differ from 3.10: %s" % (fl, sorted(got ^ exp)))
        else:
            say("  OK case-file imports of", fl, sorted(got))
    if os.path.isdir(os.path.join(PAT, "quarks", "Quarks", "All")):
        bad("Quarks/All exists: 3.11 says the join's modules are not written")
    else:
        say("  OK no Quarks/All folder (3.11)")

    # (i2) the words that never stand on a page, inside code and pre too (the copied Lean statements)
    say("(i2) never-on-a-page words inside code and pre")
    for m in re.finditer(r"<(code|pre)\b[^>]*>(.*?)</\1>", html, flags=re.S):
        for w in re.finditer(r"\bcodex\b|\bclaude\b|\bChris\b", m.group(2), flags=re.I):
            bad("never-on-a-page word inside code:", w.group(0), "|", m.group(2)[:80])

    # (j) this page carries no approved prose of the author's
    say("(j) no passage marked as approved prose")
    if re.search(r'class="aq"|class="approved"', html):
        bad("a passage is marked as approved prose; the specification names none")

    # (k) quotations of files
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
        pq = norm(q.replace("**P**", "P"))
        if pq not in vis and norm(q) not in vis:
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
