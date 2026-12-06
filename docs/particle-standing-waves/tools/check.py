# check.py: the checks of the built page ..\particle-standing-waves.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-particle-standing-waves_work\CHECKS_check.txt).
# Adapted from geometry-where-when-what\tools\check.py, itself from doc3\tools\check.py (6 December
# 2026); neither is changed. The checks:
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

PAGE = os.path.join(ART, "particle-standing-waves.html")
WORK = os.path.join(ART, "reviews", "BUILD-particle-standing-waves_work")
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
             "appxB", "appxC", "fig1", "fig2", "p1f", "p1out", "t5"] + ["E%d" % k for k in range(1, 4)] +
            ["p2-%d" % k for k in range(1, 6)] + ["p3-%d" % k for k in range(1, 6)] +
            ["p4-%d" % k for k in range(1, 6)] + ["s7-%d" % k for k in range(1, 12)] +
            ["p3-1-" + r for r in ("i", "ii", "iii", "iv", "v", "vi", "vii", "viii")] +
            ["h%d%d" % (c, k) for c in range(3) for k in range(7)])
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
]
# (pattern, id of the nearest element, reason): reported as NOTE, not failed.
ALLOWED = [
    (r"\bfields?\b", "E1", "the premise of quantum field theory stated in its own term (comparison only)"),
    (r"\bfields?\b", "E2", "the premise of quantum field theory in its own term, with 'here no field is a thing'"),
]
# (k) quotations of files: (the words as the page quotes them, the file, or (repository, tag, path)).
AX = r"LEAN\patterns\reports\unified\axioms_premises"
GEOFILE = os.path.join(TR, "library", "objects_candidate", "OBJECT_GEOMETRY_v0.3_candidate.md")
DECAY = r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\Decay.lean"
QUOTES = [
    ("Dimension values include the external coordinates.", DECAY),
    ("equations DEFINITION", GEOFILE),
    ("the shared clock conditional on G2 and IP3", GEOFILE),
    ("at fixed **P**, two stores on one clock give ∂(kω_S)/∂E_I = ω_S c²P²/(E₀² + c²P²)^{3/2}", GEOFILE),
    ("Derive the restrictions, shared trajectory, clock changes and independently owned energy terms for "
     "the same prepared whole. Compare selective loading and recoil at more than one velocity with an "
     "independently read internal change", GEOFILE),
    ("observe a repeatable tagged parent and its separated daughters",
     (SITE, "v2.18.0", "Internal-Spaces/The-Seven-Spaces/Manuscript.md")),
    ("For every one of the 31 attributes on the list, no new internal space is shown to be needed",
     (SITE, "v2.10.0", "Attributes/Attributes.md")),
    ("for most of them the documents show that none is needed: they exhibit the existing reading that "
     "carries the attribute", (SITE, "v2.10.0", "Attributes/Attributes.md")),
    ("a found fractional charge whose opposite phase is carried by another internal space would select "
     "D-JOINT", os.path.join(TR, "docs", "attr-standing-waves", "SPEC.md")),
    ("no whole particle has yet been given its state on all seven spaces",
     os.path.join(TR, "docs", "attr-standing-waves", "SPEC.md")),
    ("construct one common preparation on sufficient Forms for the observed whole and every eligible row",
     os.path.join(TR, "docs", "build-particle-overview", "codex_draft", "BuildParticleOverview.lean")),
    ("The second relation follows by differentiating the first.",
     os.path.join(TR, "docs", "particle-standing-waves", "SPEC.md")),
    ("A particular case is never proved on its own; it is an instance of a general result",
     os.path.join(TR, "specs", "SERIES_WAVE_1_MESSAGES.md")),
    ("This is a curvature-to-metric calculation, not a derivation of source curvature from conservation alone.",
     r"LEAN\gemini\Gemini\B\Reconstruction.lean"),
    ("A worked example shows the inclusion is strict.",
     (SITE, "v2.18.0", "Internal-Spaces/The-Seven-Spaces/Manuscript.md")),
    ("The prose there is perfect", os.path.join(ARCHIVES[1], "msg_1029_2026-12-01_workflow_documents_like_software_lean_functions.txt")),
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
    local = [
        (DECAY, [(57, "DomainTest"), (59, "Turns"), (64, "Complete"), (178, "one_or_several")]),
        (r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\Ownership.lean",
         [(346, "History")]),
        (os.path.join(TR, "docs", "object-geometry", "derive", "FreezeGeoDefs.lean"),
         [(185, "InternalForm"), (608, "Geometry"), (687, "ClockOnPlatform"), (698, "Block"), (711, "place"),
          (921, "GranularityOver"), (946, "Whole"), (983, "decay_complete_iff")]),
        (os.path.join(TR, "docs", "build-particle-overview", "codex_draft", "BuildParticleOverview.lean"),
         [(438, "build_particle")]),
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
    gap = os.path.join(TR, "docs", "build-particle-overview", "codex_draft", "BuildParticleOverview.lean")
    with open(gap, encoding="utf-8") as fh:
        gl = fh.read().split("\n")
    if "GAP: construct one common preparation" not in gl[445]:
        bad("the joint GAP is not at line 446 of the draft:", gl[445][:80])
    else:
        say("  OK the joint GAP at line 446 of the draft")

    # (j) the approved prose against The Seven Spaces at its tag
    say("(j) approved prose against The Seven Spaces, v2.18.0")
    ms = git_show(SITE, "v2.18.0", "Internal-Spaces/The-Seven-Spaces/Manuscript.md")
    if ms is None:
        bad("Manuscript.md not found at v2.18.0")
    else:
        msn = norm(ms)
        n_aq = 0
        for m in re.finditer(r'<p class="aq" id="(aq\d+)">(.*?)</p>', html, flags=re.S):
            n_aq += 1
            text = norm(re.sub(r"<[^>]+>", "", m.group(2)))
            if text in msn:
                say("  FOUND", m.group(1), text[:90])
            else:
                bad("approved prose not found word for word:", m.group(1), text[:120])
        if n_aq != 2:
            bad("expected two approved passages, found", n_aq)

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
