# build.py: assemble the working page space-gravitational-coupling.html ("The Gravitational-Coupling
# Space (K_G)") from ..\parts\. Adapted on 6 December 2026 (BUILD-space-gravitational-coupling) from
# docs\force-gravity-overlap\tools\build.py, itself adapted from GR-Dec 3\doc3\tools\build.py; neither
# is changed. What it does:
#   1. reads every cited Lean declaration from its own file AT A PUBLIC RELEASE TAG (git show, read only):
#        PRL  particle-reconstruction-lean-proofs at v1.2.0 (the patterns Lean of the internal spaces);
#        PUB  lean-proofs at gr-site-v2.26.0, folder general-relativity (Part I's general Lean);
#        PAT  the patterns root LEAN\patterns (local only, not public: printed as code);
#        ML   Mathlib (no file here);
#      finds its line (exactly one declaration of that name in that file), and copies its statement
#      (a theorem from its keyword to the ":=" that opens its proof; a definition whole, to the first
#      blank line or docstring) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed: they are
#      the library's narrative and carry nothing) and Section 5's table of the cited Lean with status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}   a cited declaration (its display name): a public one links to its line at the tag;
#                     a patterns-root one is printed as code with "not public"; Mathlib as code;
#        {{LS:name}}  the same, followed by its status word;
#        {{S:name}}   the status word alone;
#        {{C:name}}   a link to its statement in Appendix C;
#        {{T:name}}   a Lean statement of this document still to come (its card in Section 4);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\space-gravitational-coupling
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "space-gravitational-coupling.html")
GH = r"SITES"
ROOTS = {
    "PRL": (os.path.join(GH, "particle-reconstruction-lean-proofs"), "v1.2.0", "",
            "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"),
    "PUB": (os.path.join(GH, "lean-proofs"), "gr-site-v2.26.0", "general-relativity/",
            "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/"),
}
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "vr", "FROZEN": "fz",
        "TO COME": "tc", "MATHLIB": "ml"}

RP = "PROVED, REVIEW PENDING"
NOREV = "public at v1.2.0; no independent review yet (SPEC a6)"
# (display name, declaration name, root, file, status word, note, point, card in Appendix C?)
DECLS = [
    # 3.1 the space and its Form
    ("receiverAction", "receiverAction", "PRL", "Patterns/Analysis/Variation.lean", "DEFINITION", "", "3.1", True),
    ("receiver_variation", "receiver_variation", "PRL", "Patterns/Analysis/Variation.lean", RP, NOREV, "3.1", True),
    ("receiver_euler", "receiver_euler", "PRL", "Patterns/Analysis/Variation.lean", RP, NOREV, "3.1", True),
    ("axisQuadratic", "axisQuadratic", "PRL", "Patterns/Analysis/Receivers.lean", "DEFINITION", "", "3.1", True),
    # 3.2 the standing waves
    ("periodic_spectrum", "periodic_spectrum", "PRL", "Patterns/Analysis/Spectra.lean", RP,
     NOREV + "; shared by K_I, K_G and K_E", "3.2", True),
    # 3.3 the work balance
    ("receiverEnergy", "receiverEnergy", "PRL", "Patterns/Analysis/Variation.lean", "DEFINITION", "", "3.3", True),
    ("waveEnergy_hasDerivAt", "waveEnergy_hasDerivAt", "PRL", "Patterns/Analysis/Variation.lean", RP,
     NOREV + "; a step of receiver_energy_power", "3.3", True),
    ("receiver_energy_power", "receiver_energy_power", "PRL", "Patterns/Analysis/Variation.lean", RP, NOREV, "3.3", True),
    # 3.4 the tidal response
    ("receiverEnergyAt", "receiverEnergyAt", "PRL", "Patterns/Analysis/Receivers.lean", "DEFINITION", "", "3.4", True),
    ("tidal_differential", "tidal_differential", "PRL", "Patterns/Analysis/Receivers.lean", RP, NOREV, "3.4", True),
    ("gc_tide_reading_zero", "gc_tide_reading_zero", "PRL", "Patterns/Finite/Algebra.lean", RP,
     NOREV + "; the reading of one mode", "3.4", True),
    ("cycle_mean", "cycle_mean", "PRL", "Patterns/Analysis/Receivers.lean", RP,
     NOREV + "; one mode: the general form is c2 (vii)", "3.4", True),
    ("tide_reading", "tide_reading", "PRL", "Patterns/Finite/Numerics.lean", RP,
     NOREV + "; one mode: the general form is c2 (vii)", "3.4", True),
    ("tide_cycle_mean", "tide_cycle_mean", "PRL", "Patterns/Finite/Numerics.lean", RP,
     NOREV + "; one mode: the general form is c2 (vii)", "3.4", True),
    # 3.5 the orientation ratio
    ("gc_orientation_ratios", "gc_orientation_ratios", "PRL", "Patterns/Finite/Algebra.lean", RP,
     NOREV + "; an instance of c1 (held here)", "3.5", True),
    # 3.7 every degree at every energy; the closing
    ("R_closing", "R_closing", "PRL", "Pilot/P/ManualLeaves.lean", "DEFINITION",
     "one for every space; held by object-geometry, row G-i", "3.7", True),
    ("local_on_complete", "local_on_complete", "PRL", "Pilot/P/ManualLeaves.lean", RP,
     NOREV + "; held by object-geometry, row G-i", "3.7", True),
    ("Spin.chart_connection_forms", "chart_connection_forms", "PRL", "Patterns/Analysis/Spin.lean", RP,
     NOREV + "; space-spin's, cited", "3.7", False),
    ("Spin.chart_curvature_integral", "chart_curvature_integral", "PRL", "Patterns/Analysis/Spin.lean", RP,
     NOREV + "; space-spin's, cited", "3.7", False),
    # 3.8 and 3.6 the tide, the clock rate, the bridge (Part I)
    ("clockStep_from_conservation", "clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED",
     "REV-10, its corrections applied", "3.8", True),
    ("bridge_between_two_places", "bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED",
     "REV-9, REV-10, their corrections applied", "3.8", True),
    ("free_path", "free_path", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-10, its corrections applied", "3.8", True),
    # 3.9 the external reading; 2.13 the loop
    ("complete_amount", "complete_amount", "PUB", "Proofs/General/Source.lean", "PROVED", "Document 6's status", "3.9", True),
    ("conserved_iff_clock_curvature_totals", "conserved_iff_clock_curvature_totals", "PUB",
     "Proofs/General/FieldEquations.lean", "PROVED", "REV-10, its corrections applied", "3.9", True),
    ("law_from_point_amount", "law_from_point_amount", "PUB", "Proofs/General/Source.lean", "PROVED",
     "REV-10, its corrections applied", "3.9", True),
    # 3.10 the fall and the release
    ("free_amount_constant_from_conservation", "free_amount_constant_from_conservation", "PUB",
     "Proofs/General/Motion.lean", "PROVED", "Document 6, 3.3 (iv)", "3.10", True),
    ("force_on_every_carrier", "force_on_every_carrier", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-13, its corrections applied", "3.10", True),
    ("carried_residual", "carried_residual", "PRL", "Patterns/Analysis/Receivers.lean", RP,
     NOREV + "; algebra only: its force input waits on c4", "3.10", True),
    # 3.11 the clocks
    ("moving_observer_reads", "moving_observer_reads", "PUB", "Proofs/General/Motion.lean", RP,
     "review pending (GR_PROMPT.md section 2)", "3.11", True),
    # 3.12 the constants
    ("Pilot.Unfixed.Constants.aG", "aG", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Unfixed.Constants.vG", "vG", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Unfixed.Constants.κG", "κG", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Unfixed.Constants.lamG", "lamG", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Fixes.Constants.aG_by_candidates", "aG_by_candidates", "PRL", "Pilot/P/Constants.lean", RP,
     NOREV + "; held here", "3.12", True),
    ("Pilot.Fixes.Constants.vG_by_candidates", "vG_by_candidates", "PRL", "Pilot/P/Constants.lean", RP,
     NOREV + "; held here", "3.12", True),
    ("Pilot.Fixes.Constants.κG_by_candidates", "κG_by_candidates", "PRL", "Pilot/P/Constants.lean", RP,
     NOREV + "; held here", "3.12", True),
    ("Pilot.Fixes.Constants.lamG_by_candidates", "lamG_by_candidates", "PRL", "Pilot/P/Constants.lean", RP,
     NOREV + "; held here", "3.12", True),
    ("Pilot.Needed.Constants.cG_len", "cG_len", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Needed.Constants.cG_mode", "cG_mode", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Needed.Constants.cG_energy", "cG_energy", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.Needed.Constants.cG_tide", "cG_tide", "PRL", "Pilot/P/Constants.lean", RP, NOREV + "; held here", "3.12", True),
    ("Pilot.P.Constants.fits_shift", "fits_shift", "PRL", "Pilot/P/Constants.lean", RP,
     NOREV + "; lib-anchors' (the joint register)", "3.12", True),
    ("coord_fixed_of_combination", "coord_fixed_of_combination", "PRL", "Pilot/P/Lemmas.lean", RP, NOREV, "3.12", True),
    ("row_needed", "row_needed", "PRL", "Pilot/P/Lemmas.lean", RP, NOREV, "3.12", True),
    ("gc_frequency_families", "gc_frequency_families", "PRL", "Patterns/Finite/Algebra.lean", RP, NOREV, "3.12", True),
    ("Pilot.Leaf.P7.O_oblique", "O_oblique", "PRL", "Pilot/P/ManualLeaves.lean", "DEFINITION",
     "the oblique test's observation predicate (DO-6)", "3.12", True),
    ("Pilot.Leaf.P7.O_moments_tide", "O_moments_tide", "PRL", "Pilot/P/ManualLeaves.lean", "DEFINITION",
     "the moment-subtracted tide reading's observation predicate (DO-6)", "3.12", True),
    # 2.14 the decision test
    ("factors_on_fibres", "factors_on_fibres", "PRL", "Patterns/Finite/Algebra.lean", RP,
     NOREV + "; attr-standing-waves' C5 rests on it", "3.12", True),
    # the census zero branch (pattern-gravitational-coupling's), local only
    ("unit_tidal_ratio_iff", "unit_tidal_ratio_iff", "PAT", "particle-patterns/ParticlePatterns/Images.lean",
     "PROVED, NOT PUBLIC", "patterns root, local only; pattern-gravitational-coupling's", "3.5", False),
]

# This document's own Lean statements, still to come (SPEC Part T, function cards; list (c)).
TO_COME = {
    "receiver_frequency_ratio_general": "c1",
    "receiver_circle_modes_general": "c2",
    "tide_of_each_observer": "c3",
    "release_of_a_tide_dependent_store": "c4",
    "select_form_gc": "c5",
}

POINT_TITLES = {
    "3.1": "The space and its Form", "3.2": "The standing waves at a frozen tide",
    "3.3": "Between collapses, and in a collapse", "3.4": "The tidal response, G-2",
    "3.5": "Turning a receiver in a tide", "3.7": "Every degree at every energy; the closing",
    "3.8": "The tide, the clock rate and the bridge (Part I)", "3.9": "The amount of energy and the curvature (Part I)",
    "3.10": "The fall and the release", "3.11": "The clocks", "3.12": "The constants, and the decision test",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"
_CACHE = {}


def file_lines(root, rel):
    key = (root, rel)
    if key in _CACHE:
        return _CACHE[key]
    if root in ROOTS:
        repo, tag, prefix, _url = ROOTS[root]
        r = subprocess.run(["git", "-C", repo, "show", "%s:%s%s" % (tag, prefix, rel)],
                           capture_output=True)
        if r.returncode != 0:
            raise SystemExit("no file %s at %s in %s" % (rel, tag, repo))
        text = r.stdout.decode("utf-8")
    elif root == "PAT":
        path = os.path.join(PAT, rel.replace("/", os.sep))
        if not os.path.isfile(path):
            raise SystemExit("no file " + path)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    else:
        raise SystemExit("unknown root " + root)
    lines = text.replace("\r", "").split("\n")
    _CACHE[key] = lines
    return lines


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    to the first blank line or docstring after it."""
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            while j < len(ln):
                ch = ln[j]
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth -= 1
                elif ln.startswith(":=", j) and depth == 0:
                    cut = j
                    break
                j += 1
            if cut is not None:
                out.append(ln[:cut].rstrip())
                break
            out.append(ln.rstrip())
        return "\n".join(out).rstrip()
    for k, ln in enumerate(lines[i:]):
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load_decls():
    cards = {}
    for disp, decl, root, rel, word, note, point, card in DECLS:
        if disp in cards:
            raise SystemExit("listed twice: " + disp)
        if word not in PILL:
            raise SystemExit("no pill for " + word)
        d = {"name": disp, "decl": decl, "root": root, "file": rel, "word": word, "note": note,
             "point": point, "card": card}
        if root != "ML":
            lines = file_lines(root, rel)
            pat = re.compile(DECL_RE % re.escape(decl))
            hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
            if len(hits) != 1:
                raise SystemExit("not one declaration of %s in %s: %d" % (decl, rel, len(hits)))
            k = hits[0]
            kind = pat.match(lines[k]).group(1)
            d["line"] = k + 1
            d["kind"] = kind
            d["statement"] = statement_of(lines, k, kind)
            if "msg_" in d["statement"]:
                raise SystemExit("a message number in the statement of " + disp)
            if root in ROOTS:
                d["url"] = ROOTS[root][3] + rel + "#L%d" % (k + 1)
        cards[disp] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ROOTS:
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "PAT":
        return '<code class="np">%s</code>' % n
    return '<code class="ml">%s</code>' % n


def where(d):
    if d["root"] in ROOTS:
        repo = "particle-reconstruction-lean-proofs" if d["root"] == "PRL" else "lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s, %s)' % (
            E(d["url"]), E(d["file"]), d["line"], repo, ROOTS[d["root"]][1])
    if d["root"] == "PAT":
        return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])
    return "Mathlib, <code>%s</code>" % E(d["note"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards = load_decls()
    with open(D6_LOCAL, encoding="utf-8") as fh:
        d6_ids = set(re.findall(r'\sid="([^"]+)"', fh.read()))

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

    used = Counter()
    tc_used = Counter()

    def rep_l(m):
        kind, n = m.group(1), m.group(2).strip()
        if n not in cards:
            raise SystemExit("{{%s:%s}}: not a cited declaration (DECLS)" % (kind, n))
        used[n] += 1
        s = link(cards[n])
        if kind == "LS":
            s += " " + pill(cards[n]["word"])
        return s

    def rep_s(m):
        n = m.group(1).strip()
        if n not in cards:
            raise SystemExit("{{S:%s}}: not a cited declaration" % n)
        return pill(cards[n]["word"])

    def rep_c(m):
        n = m.group(1).strip()
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in ["3.1", "3.2", "3.3", "3.4", "3.5", "3.7", "3.8", "3.9", "3.10", "3.11", "3.12"]:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", "-"),
                                                   E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"].replace(".", "-")), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure"):
            continue
        note = E(d["note"]) if d["note"] else ""
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), note))
    defs = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure"):
            defs.append('%s (%s)' % (link(d), E(d["point"])))
    tc_rows = []
    for n, cardid in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td></tr>'
                       % (E(cardid), E(cardid), E(n), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5DEFS-->", "; ".join(defs))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5DEFS|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
