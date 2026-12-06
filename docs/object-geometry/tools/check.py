# check.py: the checks of the built page ..\object-geometry.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-object-geometry_work\CHECKS_check.txt).
# Adapted from doc3\tools\check.py by way of geometry-where-when-what's check.py (6 December 2026);
# neither is changed. The checks:
#   (a) every link to a public Lean file (class "ll", a release tag of lean-proofs or of
#       particle-reconstruction-lean-proofs, with #Ln): the file at that tag in the local clone holds
#       a declaration at line n, and its name is one of the code names of the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (e) the words of the brief (BUILD_WAVE_1_MESSAGE.md, "Words never to write", with the series'
#       additions) in our own sentences. Left out and reported apart: code and pre (Lean names and
#       statements), the author's quoted words (after "The author (" on the line), SVG title and
#       desc, and the author's approved text carried word for word (an element of class "approved":
#       reported as a NOTE, each listed for him in 7.8 of the page);
#   (f) no box headed WORKED EXAMPLE or TOY CALCULATION (the page carries none);
#   (g) every quotation of the author (a double-quoted span after "The author (" on a visible line)
#       is found word for word in his archives (white space read as one space);
#   (h) the word "orthogonal" appears nowhere in the page, in any form, visible or not (the author's
#       standing word of 2 December 2026: the angle between two spaces is not yet defined);
#   (i) the Lean names the page calls are found in the files it names (local roots and the
#       working copies), at the lines it gives;
#   (j) the approved texts carried word for word are found in their sources (the compact line and
#       "+", the dimension table, the table of the seven spaces, the expansions).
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

PAGE = os.path.join(ART, "object-geometry.html")
WORK = os.path.join(ART, "reviews", "BUILD-object-geometry_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
AX = r"LEAN\patterns\reports\unified\axioms_premises"
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/":
        r"SITES\lean-proofs",
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        r"SITES\particle-reconstruction-lean-proofs",
}
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB",
             "appxC", "appxD", "line", "dims", "seven", "s7-6", "s7-8"] + ["E%d" % k for k in range(1, 6)] +
            ["p2-%d" % k for k in range(1, 13)] + ["p3-%d" % k for k in range(1, 13)] +
            ["p4-%d" % k for k in range(1, 13)] + ["fig%d" % k for k in range(1, 6)])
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

    # (e) words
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
                    say("  NOTE approved text, word for word (listed in 7.8):", m.group(0), "|",
                        line[max(0, m.start() - 50):m.end() + 40])
                    continue
                n_hits += 1
                bad("word '%s' in %s (say: %s): %s" % (m.group(0), nearest_id(st), instead,
                                                      line[max(0, m.start() - 60):m.end() + 60]))
    say("  word hits failed:", n_hits, "; notes in approved text:", n_notes)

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
            pieces = [p.strip() for p in re.split(r"\.\.\.|…", words) if p.strip()]
            for piece in pieces:
                total += 1
                if piece in blob:
                    say("  FOUND    ", piece[:100])
                else:
                    bad("quotation not found in the archives:", piece[:140])
    say("  quotations checked:", total)

    # (h) orthogonal, anywhere
    say("(h) the word 'orthogonal' anywhere in the page")
    for m in re.finditer(r"orthogonal", html, flags=re.I):
        bad("'orthogonal' at character", m.start(), html[max(0, m.start() - 60):m.end() + 30])

    # (i) the local Lean names at the lines given
    say("(i) local Lean names at their lines")
    local = [
        (os.path.join(ART, "derive", "FreezeGeoDefs.lean"),
         [(185, "InternalForm"), (215, "QuadraticForm"), (259, "IsSpectral"), (273, "ModesComplete"),
          (279, "IsMember"), (312, "intervalForm"), (388, "circleForm"), (482, "sphereForm"),
          (548, "formQ"), (556, "formS"), (564, "formC"), (570, "formF"), (576, "formI"), (583, "formG"),
          (591, "formE"), (608, "Geometry"), (668, "volumeSq"), (672, "UnitAtInfinity"),
          (677, "Quadratic"), (687, "ClockOnPlatform"), (803, "approvedLine"), (902, "selectionsOnFile")]),
        (os.path.join(TR, "docs", "general-batch-4", "codex_draft", "GeneralBatch4.lean"),
         [(67, "modal_totals_kept"), (93, "phase_evolution_keeps_summable_totals"),
          (105, "clock_change_canonical"), (178, "form_modal_sum"), (252, "modal_energy_sum"),
          (338, "fixed_end_interval_spectrum"), (409, "fixed_end_interval_fields"),
          (460, "degree_one_least_energy"), (478, "interval_least_energy"),
          (530, "circle_modes_general_spectrum"), (597, "circle_profiles_any_phase"),
          (648, "circle_profile_zeros"), (694, "circle_least_energy"), (709, "circle_form_pairing"),
          (754, "circle_scaling")]),
        (r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\Ownership.lean",
         [(60, "pathRate"), (116, "internal_change_preserves_clock")]),
        (r"LEAN\patterns\collapse\collapse-from-observation\CollapseFromObservation\TotalsKept.lean",
         [(165, "weightedTotal_phaseMap"), (173, "all_totals_iff_shares")]),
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
    # the public one-body stubs named in a row without links
    for ref, path, n, name in [("gr-site-v2.26.0", "general-relativity/Proofs/FieldEquations/OneBody.lean", 439, "oneBody_clock"),
                               ("gr-site-v2.26.0", "general-relativity/Proofs/FieldEquations/OneBody.lean", 603, "fdr_curvatures"),
                               ("gr-site-v2.26.0", "general-relativity/Proofs/FieldEquations/OneBody.lean", 649, "oneBody_ricci_zero"),
                               ("gr-site-v2.26.0", "general-relativity/Proofs/Odds/CurvedOdds.lean", 139, "held_volume_factor")]:
        src = git_show(CLONES["https://github.com/ChrisBergstromBeamish/lean-proofs/blob/"], ref, path)
        d = DECL.match(src.split("\n")[n - 1].strip()) if src else None
        if d and d.group(2) == name:
            say("  OK", name, "line", n, path)
        else:
            bad("%s not at line %d of %s" % (name, n, path))

    # (j) approved texts against their sources
    say("(j) approved texts word for word")
    with open(os.path.join(AX, "GEOMETRY_TERMS_EXPANDED_v0.1.md"), encoding="utf-8") as fh:
        terms = fh.read()
    with open(os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md"), encoding="utf-8") as fh:
        geo = fh.read()
    with open(os.path.join(AX, "ATTRIBUTES_BY_SPACE_v0.1.md"), encoding="utf-8") as fh:
        attrs = fh.read()
    pre_blocks = re.findall(r"<pre>(.*?)</pre>", html, flags=re.S)
    terms_blocks = re.findall(r"```\n(.*?)```", terms, flags=re.S)
    nd = 0
    for b in pre_blocks:
        b2 = b.replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&")
        if b2.rstrip("\n") + "\n" in terms_blocks or b2 + "\n" in terms_blocks:
            nd += 1
    say("  expansion blocks found word for word:", nd, "of", len(terms_blocks) - 1)
    if nd != len(terms_blocks) - 1:
        bad("an expansion block differs from the terms page")
    for para in re.findall(r"^(Not yet defined: .*|Not fixed: .*|On file \"3,1\".*|This is the one internal.*|Every line below is taken.*)$", terms, flags=re.M):
        flat = norm(re.sub(r"`([^`]*)`", r"\1", para))
        if flat not in norm(pg.text):
            bad("expansion prose not found on the page:", flat[:100])
    plus = norm(re.sub(r"\*\*", "", "the Geometry has both terms, each as its own space. It claims no product of spaces, no shared metric and no coupling. It is not a sum of vector spaces and not a product."))
    if plus not in norm(geo) or plus not in norm(pg.text):
        bad("the '+' text differs")
    for rowm in re.finditer(r"^\| (Electric charge|Colour|Flavour|Spin|Inertia|Gravitational coupling|Charge coupling) \|(.*)\|$", attrs, flags=re.M):
        cells = [norm(c) for c in rowm.group(2).split("|")]
        for c in cells:
            if c and c not in norm(pg.text):
                bad("seven-spaces cell not found word for word:", c[:90])
    for rowm in re.finditer(r"^\| (M³|M¹|K_[QSCFIGE]|Count) \|(.*)\|$", geo[:6000], flags=re.M):
        cells = [norm(c) for c in rowm.group(2).split("|")]
        for c in cells:
            if c and c not in norm(pg.text):
                bad("dimension-table cell not found:", rowm.group(1), c)

    say("PROBLEMS %d" % PROBLEMS)
    os.makedirs(WORK, exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
