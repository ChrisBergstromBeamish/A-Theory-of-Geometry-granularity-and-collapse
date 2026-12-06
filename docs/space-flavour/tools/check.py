# check.py: the checks of the built page ..\space-flavour.html that a program can make.
# Read only (it writes its own output to ..\reviews\BUILD-space-flavour_work\CHECKS_check.txt).
# Adapted from doc3\tools\check.py by way of object-geometry's check.py (6 December 2026); neither is
# changed. The checks:
#   (a) every link to a public Lean file (class "ll", a release tag of lean-proofs or of
#       particle-reconstruction-lean-proofs, with #Ln): the file at that tag in the local clone holds a
#       declaration at line n, and its name is one of the code names of the same table row;
#   (b) no placeholder "{{" left;
#   (c) ids unique; every in-page link "#id" resolves; the required ids exist;
#   (d) no message number ("msg_" and digits) anywhere in the page, visible or not;
#   (e) the words of the brief (BUILD_WAVE_1_MESSAGE.md, "Words never to write") in our own sentences.
#       Left out and reported apart: code and pre (Lean names and statements), the author's quoted words
#       (after "The author (" on the line), and the author's approved summary carried word for word (an
#       element of class "approved": a NOTE, each listed for him in 7.7 of the page);
#   (f) no box headed WORKED EXAMPLE or TOY CALCULATION (the page carries none);
#   (g) every quotation of the author (a double-quoted span after "The author (" on a visible line) is
#       found word for word in his archives (white space read as one space);
#   (h) the word "orthogonal" appears nowhere in the page, in any form, visible or not (THEORY_COMMON
#       section 3's standing exception; the angle between two spaces is not yet determined);
#   (i) the Lean names the page gives by line (in Section 5's gaps, in the working copy and in the
#       patterns root) are declared at those lines;
#   (j) the approved summary is carried word for word: every text line of the published summary's main
#       part is found in the page's summary block, the L1 phrases out and the marked changes out;
#   (k) the numbers shown at 40 significant digits are recomputed (mpmath, 60 digits) and agree.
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
import make_summary_part as MS  # noqa: E402

PAGE = os.path.join(ART, "space-flavour.html")
WORK = os.path.join(ART, "reviews", "BUILD-space-flavour_work")
OUTFILE = os.path.join(WORK, "CHECKS_check.txt")
CLONES = {
    "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/":
        r"SITES\lean-proofs",
    "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/":
        r"SITES\particle-reconstruction-lean-proofs",
}
PRL_CLONE = CLONES["https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/"]
ROOT = r"LEAN\patterns"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)")
REQUIRED = (["title", "claim", "header", "against", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "appxA", "appxB",
             "appxC", "appxD", "summary", "s5-gaps", "s1-figs"] + ["E%d" % k for k in range(1, 5)] +
            ["p2-%d" % k for k in range(1, 16)] + ["p3-%d" % k for k in range(1, 16)] +
            ["p4-%d" % k for k in range(1, 16)] + ["s7-%d" % k for k in range(1, 11)] +
            ["fig1", "fig2", "fig3", "figA", "figB", "figC"] +
            ["card-%s" % c for c in ("c1", "c2", "c3", "c4", "c5", "f1", "f2", "f3")])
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
    (r"\bshapes?\b", "Geometry; mode profile"),
    (r"\barriv\w*\b|\btravel\w*\b|\blate\b", "changes act at once"),
    (r"\bbookkeeping\b|\bledgers?\b", "the amount of energy"),
    (r"\borthogonal\w*\b", "the angle between two spaces is not yet determined"),
]
# (i): names the page gives by line outside Section 5's links
UP = "quarks/Quarks/Up/Flavour.lean"
LOCAL = [
    ("GB4", os.path.join(TR, "docs", "general-batch-4", "codex_draft", "GeneralBatch4.lean"),
     [(67, "modal_totals_kept"), (93, "phase_evolution_keeps_summable_totals"), (105, "clock_change_canonical"),
      (338, "fixed_end_interval_spectrum"), (409, "fixed_end_interval_fields"), (460, "degree_one_least_energy"),
      (478, "interval_least_energy")]),
    ("ROOT", os.path.join(ROOT, "particle-patterns", "ParticlePatterns", "Reversal.lean"),
     [(194, "flavour_phase"), (216, "flavour_signs_phase")]),
    ("ROOT", os.path.join(ROOT, "particle-patterns", "ParticlePatterns", "AntiParityDecide.lean"),
     [(548, "flavour_pair_alternatives")]),
    ("PRL", UP, [(362, "free_equation"), (381, "wave_ends"), (454, "transform"), (538, "least_energy"),
                 (1132, "no_least_action"), (1174, "candidate_cycles"), (884, "port_work"),
                 (925, "port_energy_account"), (968, "unaddressed_mode"), (801, "constant_source"),
                 (687, "drive_projection"), (713, "interaction_energy_integral"), (741, "drive_force")]),
    ("PRL", "Patterns/Analysis/Flavour.lean", [(161, "shortest_return"), (202, "two_line_witness"),
                                               (238, "balanced_products"), (364, "reflection_reverses_witness"),
                                               (626, "flight_inverse"), (642, "flight_high_speed")]),
    ("PRL", "Pilot/P/Constants.lean", [(151, "fits_shift"), (720, "vF"), (725, "IF"), (1096, "vF_by_candidates"),
                                       (1128, "IF_by_candidates"), (1704, "cF_mode"), (1708, "cF_energy")]),
    ("PRL", "Pilot/P/Lemmas.lean", [(90, "row_needed")]),
    ("PRL", "Patterns/Finite/Ranks.lean", [(108, "f_frequency_row_same")]),
]
NUMBERS = [("1.929767083082534679037683428112237299430", "sqrt((4*pi**2+1)/(pi**2+1))"),
           ("1.686710823975982443867316050574959499311", "mpf(5087)/(960*pi)"),
           ("0.5928698540291333809561898266067078373952", "960*pi/mpf(5087)")]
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


def punct(s):
    return re.sub(r"\s+([;,:.])", r"\1", norm(s))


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

    say("(a) links to public Lean files")
    n_ll = 0
    for row in re.findall(r"<tr>.*?</tr>", html, flags=re.S):
        for href in re.findall(r'<a class="ll" href="([^"]+)"', row):
            n_ll += 1
            base = next((b for b in CLONES if href.startswith(b)), None)
            if not base:
                bad("ll link to an unknown repository:", href)
                continue
            ref, _, path = href[len(base):].partition("/")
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
            d = DECL.match(src.split("\n")[int(m.group(1)) - 1].strip())
            names = set(re.findall(r"<code>([^<]+)</code>", row))
            short = set(n.split(".")[-1] for n in names)
            if not d:
                bad("no declaration at", href)
            elif d.group(2) not in names and d.group(2).split(".")[-1] not in short:
                bad("declaration %s at %s is not named in its row %s" % (d.group(2), href, sorted(names)))
            else:
                say("  OK", d.group(2), "at", ref, path, anchor)
    say("  ll links:", n_ll)
    # the Appendix D links (class-less, inside p.tag): each at a declaration
    for href in re.findall(r'<p class="tag">[^<]*<a href="(https://github.com/[^"]+)"', html):
        base = next((b for b in CLONES if href.startswith(b)), None)
        ref, _, path = href[len(base):].partition("/")
        path, _, anchor = path.partition("#")
        src = git_show(CLONES[base], ref, path)
        d = DECL.match(src.split("\n")[int(anchor[1:]) - 1].strip()) if src else None
        if not d:
            bad("Appendix D link not at a declaration:", href)
    say("  Appendix D links checked")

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
    for where, path, items in LOCAL:
        if where == "PRL":
            src = git_show(PRL_CLONE, "v1.2.0", path)
        else:
            with open(path, encoding="utf-8") as fh:
                src = fh.read()
        lines = src.split("\n")
        for n, name in items:
            d = DECL.match(lines[n - 1].strip())
            if d and d.group(2).split(".")[-1] == name:
                say("  OK", name, "line", n, os.path.basename(path))
            else:
                bad("%s not at line %d of %s: %s" % (name, n, path, lines[n - 1][:80]))

    say("(j) the approved summary, word for word")
    with open(MS.SRC, encoding="utf-8") as fh:
        src = fh.read()
    main_src = src[src.index("<main>"):src.index("</main>") + 7]
    block = element_by_id(html, "summary")
    block = re.sub(r'<span class="chg">.*?</span>', "", block, flags=re.S)
    got = punct(Page(block).text)
    removed = [MS.L1A_OLD, "It's orthogonal to space and time, and to all the other internal dimensions",
               ", at right angles to them", ", also at right angles"]
    n_lines, n_found = 0, 0
    for s, e, line in Page(main_src).lines():
        t = norm(line)
        if not t or t in ("Internal spaces · the standard summary", "Flavour",
                          "The internal space at a glance, 29 November 2026"):
            continue
        for r_ in removed:
            t = t.replace(r_, "")
        t = punct(t)
        n_lines += 1
        if t in got:
            n_found += 1
        else:
            bad("summary line not found word for word:", t[:120])
    say("  summary lines found:", n_found, "of", n_lines)
    if "orthogonal" in got:
        bad("an L1 phrase left in the carried summary")

    say("(k) the numbers shown at 40 significant digits")
    try:
        import mpmath as mp
        mp.mp.dps = 60
        env = {"sqrt": mp.sqrt, "pi": mp.pi, "mpf": mp.mpf}
        for shown, expr in NUMBERS:
            val = eval(expr, env)  # noqa: S307 (a fixed expression of this file)
            want = mp.nstr(val, 40, strip_zeros=False)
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
