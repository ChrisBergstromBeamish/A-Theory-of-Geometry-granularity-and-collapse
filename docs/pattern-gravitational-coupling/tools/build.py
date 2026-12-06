# build.py: assemble the working page pattern-gravitational-coupling.html ("The Pattern in the
# Gravitational-Coupling Space (K_G)") from ..\parts\. Adapted on 6 December 2026 (BUILD-pattern-
# gravitational-coupling) from docs\space-gravitational-coupling\tools\build.py, itself adapted from
# docs\force-gravity-overlap\tools and GR-Dec 3\doc3\tools; none of them is changed. What it does:
#   1. reads every cited Lean declaration from its own file AT A PUBLIC RELEASE TAG (git show, read only):
#        PRL  particle-reconstruction-lean-proofs at v1.2.0 (the patterns Lean);
#        PUB  lean-proofs at gr-site-v2.26.0, folder general-relativity (Part I's general Lean);
#        PAT  the patterns root LEAN\patterns (local only, not public: printed as code);
#      finds its line (exactly one declaration of that name in that file) and copies its statement
#      character for character (a theorem to the ":=" that opens its proof; a definition to the first
#      blank line or docstring);
#   2. CARRIES the author's approved prose of the published page "III-pat-gc" (Patterns.html, the
#      published clone, read only) WORD FOR WORD: each item is the HTML between two markers found exactly
#      once; in-page links of the published page and former link labels (DROP) are removed; inline
#      mathematics \( ... \) is turned into Unicode (span class "m", the words around it untouched);
#      the flags of 7.5 (a.lflag, L1 to L14) are put after named phrases, each found exactly once;
#   3. computes Figure A and the table of the 34 comparisons from the Lean list `distinct` itself
#      (Gravity.lean at v1.2.0), in exact rational arithmetic; a width given as a square root of a
#      rational that is not a square is kept as that square root; the stored values go to
#      comparisons_exact.json beside this program, unrounded; the page shows six significant digits;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html; fig_A is generated);
#   5. fills the placeholders: {{L:name}}, {{LS:name}}, {{S:name}}, {{C:name}} (as the space page's);
#      {{H:name}} a Lean statement held by another document and still to come (pill TO COME, link to
#      its holder's SPEC); {{D6:anchor|text}} Document 6; {{R:path|text}} an index-repository file;
#      {{CARRY:id}} a carried block; and the generated inserts <!--APPXC-->, <!--S5TABLE-->,
#      <!--S5DEFS-->, <!--ZTABLE-->, <!--APPXE-->.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import math
import os
import re
import subprocess
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\pattern-gravitational-coupling
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "pattern-gravitational-coupling.html")
GH = r"SITES"
PUBLISHED = os.path.join(GH, "general-relativity", "Internal-Spaces", "Gravitational-Coupling", "Patterns.html")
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
        "TO COME": "tc", "MATHLIB": "ml", "SPECIFIC": "tc"}

RP = "PROVED, REVIEW PENDING"
NP = "PROVED, NOT PUBLIC"
NOREV = "public at v1.2.0; no independent review yet"
LOCAL = "patterns root, local only"
GRAV = "Patterns/Finite/Gravity.lean"
REC = "particle-patterns/ParticlePatterns/Reconciliation.lean"
IMG = "particle-patterns/ParticlePatterns/Images.lean"
COV3 = "particle-patterns/ParticlePatterns/CensusEd3/Coverage.lean"
CONST = "Pilot/P/Constants.lean"
# (display name, declaration name, root, file, status word, note, point, statement in Appendix C?)
DECLS = [
    # 3.1 the census against K_G
    ("Reading", "Reading", "PAT", REC, "DEFINITION", LOCAL + "; the two gravity readings", "3.1", True),
    ("Reading.Admitted", "Reading.Admitted", "PAT", REC, "DEFINITION", LOCAL, "3.1", True),
    ("CensusRow.readings", "CensusRow.readings", "PAT", REC, "DEFINITION",
     LOCAL + "; at .gravity the list is []", "3.1", True),
    ("Certifies", "Certifies", "PAT", REC, "DEFINITION", LOCAL + "; pattern-overview's", "3.1", True),
    ("Alarm", "Alarm", "PAT", REC, "DEFINITION", LOCAL + "; pattern-overview's", "3.1", True),
    ("alarm_iff", "alarm_iff", "PAT", REC, NP, LOCAL + "; pattern-overview's", "3.1", True),
    ("counts_gravity", "counts_gravity", "PAT", COV3, NP,
     LOCAL + "; Lean census edition 3 (the same statement in editions 1 and 2)", "3.1", True),
    # 3.2 the test of one comparison
    ("Gravity.outside", "outside", "PRL", GRAV, "DEFINITION", "", "3.2", True),
    ("Gravity.outside_iff", "outside_iff", "PRL", GRAV, RP, NOREV, "3.2", True),
    # 3.3 the fall (Part I)
    ("clockStep_from_conservation", "clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED",
     "REV-10, its corrections applied", "3.3", True),
    ("balanceOn_iff_clockStepOn", "balanceOn_iff_clockStepOn", "PUB", "Proofs/General/Clock.lean", "PROVED",
     "REV-12, its corrections applied", "3.3", True),
    ("force_on_every_carrier", "force_on_every_carrier", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-13, its corrections applied", "3.3", True),
    ("free_path", "free_path", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-10, its corrections applied", "3.3", True),
    ("light_path", "light_path", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-10; free_path's instance by substitution", "3.3", True),
    ("free_amount_constant_from_conservation", "free_amount_constant_from_conservation", "PUB",
     "Proofs/General/Motion.lean", RP, "Document 6, 3.3 (iv); review pending (central insights v0.3, 1)", "3.3", True),
    ("release_balance", "release_balance", "PAT", IMG, NP, LOCAL + "; the census image of the fall", "3.3", True),
    # 3.4 the comparisons
    ("Gravity.block_count", "block_count", "PRL", GRAV, RP, NOREV + "; a read-back of listed data", "3.4", True),
    ("Gravity.blocks_classified", "blocks_classified", "PRL", GRAV, RP, NOREV + "; a read-back", "3.4", True),
    ("Gravity.distinct_count", "distinct_count", "PRL", GRAV, RP, NOREV + "; a read-back", "3.4", True),
    ("Gravity.fall_width_counts", "fall_width_counts", "PRL", GRAV, RP, NOREV + "; a read-back", "3.4", True),
    ("Gravity.width_one_discrepancy", "width_one_discrepancy", "PRL", GRAV, RP, NOREV + "; a read-back", "3.4", True),
    ("Gravity.ramsey_residual", "ramsey_residual", "PRL", GRAV, RP,
     NOREV + "; a bracket of 3.944; the exact value is 71/18 (a3)", "3.4", True),
    ("Gravity.labelled_ratios", "labelled_ratios", "PRL", GRAV, RP, NOREV + "; brackets of the printed ratios", "3.4", True),
    ("gaussian_expectations_goal", "gaussian_expectations_goal", "PRL", "Patterns/Finite/Targets.lean", "DEFINITION",
     "a goal: brackets of 10.8, 1.5, 0.09", "3.4", True),
    ("Pilot.Closed.gaussian_expectations_goal_closed", "Pilot.Closed.gaussian_expectations_goal_closed", "PRL",
     "Pilot/MF/Gaussian.lean", RP, NOREV + "; closes the goal's brackets, not the full-precision values (a3)", "3.4", True),
    # 3.5 the measured kinds
    ("Census.row_counts", "row_counts", "PRL", "Patterns/Finite/Census.lean", RP, NOREV + "; a read-back", "3.5", True),
    ("Census.frozen_join", "frozen_join", "PRL", "Patterns/Finite/Census.lean", RP, NOREV + "; a read-back", "3.5", True),
    # 3.6 the rows awaiting
    ("counts_inertia", "counts_inertia", "PAT", COV3, NP, LOCAL + "; pattern-inertia's statement, cited (a6)", "3.6", True),
    # 3.7 the tidal reading
    ("tidal_image", "tidal_image", "PAT", IMG, NP, LOCAL + "; the census image of the tidal ratio", "3.7", True),
    ("unit_tidal_ratio_iff", "unit_tidal_ratio_iff", "PAT", IMG, NP, LOCAL, "3.7", True),
    ("gc_orientation_ratios", "gc_orientation_ratios", "PRL", "Patterns/Finite/Algebra.lean", RP,
     NOREV + "; space-gravitational-coupling's (one-axis instance)", "3.7", False),
    # 3.8 the constants
    ("Pilot.Unfixed.Constants.aG", "aG", "PRL", CONST, RP, NOREV + "; space-gravitational-coupling's", "3.8", True),
    ("Pilot.Unfixed.Constants.vG", "vG", "PRL", CONST, RP, NOREV + "; space-gravitational-coupling's", "3.8", True),
    ("Pilot.Unfixed.Constants.κG", "κG", "PRL", CONST, RP, NOREV + "; space-gravitational-coupling's", "3.8", True),
    ("Pilot.Unfixed.Constants.lamG", "lamG", "PRL", CONST, RP, NOREV + "; space-gravitational-coupling's", "3.8", True),
    ("Pilot.Fixes.Constants.lamG_by_candidates", "lamG_by_candidates", "PRL", CONST, RP,
     NOREV + "; space-gravitational-coupling's", "3.8", True),
    ("Pilot.Needed.Constants.cG_tide", "cG_tide", "PRL", CONST, RP, NOREV + "; space-gravitational-coupling's", "3.8", True),
    ("Pilot.P.Constants.nonempty", "nonempty", "PRL", CONST, RP, NOREV + "; lib-anchors'", "3.8", True),
    ("Ranks.rank_no_rows", "rank_no_rows", "PRL", "Patterns/Finite/Ranks.lean", RP,
     NOREV + "; lib-anchors' (one lemma for every space)", "3.8", True),
    ("Ranks.g_eligible_ranks", "g_eligible_ranks", "PRL", "Patterns/Finite/Ranks.lean", RP,
     NOREV + "; a read-back (the typing of V)", "3.8", True),
    ("Pilot.Leaf.P5.H_forms", "H_forms", "PRL", "Pilot/P/ManualLeaves.lean", "DEFINITION",
     "the Forms as a hypothesis, UNTRACED", "3.8", True),
    # 3.9 what would read lambda_G
    ("carried_residual", "carried_residual", "PRL", "Patterns/Analysis/Receivers.lean", RP,
     NOREV + "; space-gravitational-coupling's; algebra only, its force input waits on c4", "3.9", True),
    # 3.10 the searches
    ("Receivers.empty_signal", "empty_signal", "PRL", "Patterns/Analysis/Receivers.lean", RP, NOREV, "3.10", True),
    # SPECIFIC statements of the earlier fall, which leave (Section 5)
    ("Receivers.monopole_release", "monopole_release", "PRL", "Patterns/Analysis/Receivers.lean", "SPECIFIC",
     NOREV + "; on spin G1 and G2, one ruler line: replaced by 3.3", "3.3", True),
    ("Receivers.centre_momentum_force", "centre_momentum_force", "PRL", "Patterns/Analysis/Receivers.lean", "SPECIFIC",
     NOREV + "; on spin G1 and G2: replaced by 3.3", "3.3", True),
    ("Receivers.proper_time_derivative", "proper_time_derivative", "PRL", "Patterns/Analysis/Receivers.lean",
     "SPECIFIC", NOREV + "; on spin G2: replaced by 3.3", "3.3", True),
]

# Lean statements this page waits on that ANOTHER document holds (none is this page's own: SPEC, list (c)).
HELD = {
    "unrouted_no_reading": ("../pattern-colour/SPEC.md", "pattern-colour, card C1"),
}

POINT_TITLES = {
    "3.1": "The census against K_G", "3.2": "The test of one comparison",
    "3.3": "Equal fall from the clocks of M3,1 (Part I)", "3.4": "The 34 distinct comparisons",
    "3.5": "The measured kinds", "3.6": "The rows awaiting a fall observation",
    "3.7": "The receiver's tidal reading", "3.8": "The four constants",
    "3.9": "What would read lambda_G", "3.10": "The searches",
}
POINTS = ["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "3.10"]

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|inductive)\s+%s(?=[\s:({\[])")
_CACHE = {}


def file_lines(root, rel):
    key = (root, rel)
    if key in _CACHE:
        return _CACHE[key]
    if root in ROOTS:
        repo, tag, prefix, _url = ROOTS[root]
        r = subprocess.run(["git", "-C", repo, "show", "%s:%s%s" % (tag, prefix, rel)], capture_output=True)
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
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ROOTS:
        repo = "particle-reconstruction-lean-proofs" if d["root"] == "PRL" else "lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s, %s)' % (
            E(d["url"]), E(d["file"]), d["line"], repo, ROOTS[d["root"]][1])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


# ---------------------------------------------------------------- inline mathematics of the published page
GREEK = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "eta": "η", "theta": "θ",
         "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ", "sigma": "σ",
         "tau": "τ", "phi": "φ", "chi": "χ", "psi": "ψ", "omega": "ω", "Delta": "Δ", "Lambda": "Λ",
         "Omega": "Ω", "Sigma": "Σ", "Upsilon": "Υ", "Xi": "Ξ", "Phi": "Φ", "Psi": "Ψ", "Gamma": "Γ"}
SYM = {"pm": "±", "mp": "∓", "le": "≤", "ge": "≥", "gtrsim": "≳", "lesssim": "≲", "to": "→", "lvert": "|",
       "rvert": "|", "nabla": "∇", "ln": "ln ", "ldots": "…", "cdots": "⋯", "setminus": "∖", "approx": "≈",
       "infty": "∞", "times": "×", "cdot": "·", "varnothing": "∅", "subseteq": "⊆", "in": "∈", "partial": "∂",
       "ne": "≠", "neq": "≠", "lt": "&lt;", "gt": "&gt;", "quad": " ", "qquad": "  ", "cap": "∩", "cup": "∪",
       "perp": "⊥", "parallel": "∥", "circ": "°", "int": "∫", "oint": "∮", "sum": "Σ", "prime": "′"}
CAL = {"T": "𝒯", "Q": "𝒬", "A": "𝒜", "S": "𝒮", "M": "ℳ", "X": "𝒳", "C": "𝒞", "O": "𝒪"}
ESC = {",": "\u2009", " ": " ", "%": "%", ";": " ", "{": "{", "}": "}", "!": ""}


def tex_tokens(s):
    """Tokens: ('c', name) a command, ('g', [tokens]) a group, ('t', text) one character or one entity."""
    toks, i = [], 0
    stack = [toks]
    while i < len(s):
        ch = s[i]
        if ch == "\\":
            m = re.match(r"\\([A-Za-z]+)", s[i:])
            if m:
                stack[-1].append(("c", m.group(1)))
                i += len(m.group(0))
            else:
                stack[-1].append(("e", s[i + 1]))
                i += 2
            continue
        if ch == "{":
            g = []
            stack[-1].append(("g", g))
            stack.append(g)
            i += 1
            continue
        if ch == "}":
            stack.pop()
            i += 1
            continue
        if ch == "&":
            m = re.match(r"&[A-Za-z#0-9]+;", s[i:])
            if m:
                stack[-1].append(("t", m.group(0)))
                i += len(m.group(0))
                continue
        stack[-1].append(("t", ch))
        i += 1
    if len(stack) != 1:
        raise SystemExit("unbalanced braces in mathematics: " + s)
    return toks


def tex_render(toks):
    out, i = [], 0

    def atom(j):
        """Render the single argument starting at token j; return (html, next index)."""
        while j < len(toks) and toks[j] == ("t", " "):
            j += 1
        if j >= len(toks):
            return "", j
        t = toks[j]
        if t[0] == "g":
            return tex_render(t[1]), j + 1
        if t[0] == "c":
            r, j2 = one(j)
            return r, j2
        return tex_render([t]), j + 1

    def one(j):
        t = toks[j]
        if t[0] == "c":
            n = t[1]
            if n in GREEK:
                return GREEK[n], j + 1
            if n in SYM:
                return SYM[n], j + 1
            if n in ("rm", "mathrm_switch", "displaystyle", "left", "right", "big", "Big"):
                return "", j + 1
            if n in ("mathrm", "text", "operatorname", "mathit"):
                a, j2 = atom(j + 1)
                return a, j2
            if n == "mathbf":
                a, j2 = atom(j + 1)
                return "<b>%s</b>" % a, j2
            if n == "mathcal":
                a, j2 = atom(j + 1)
                return "".join(CAL.get(c, c) for c in a), j2
            if n == "bar":
                a, j2 = atom(j + 1)
                return a + "\u0304", j2
            if n == "dot":
                a, j2 = atom(j + 1)
                return a + "\u0307", j2
            if n == "sqrt":
                a, j2 = atom(j + 1)
                plain = re.sub(r"<[^>]+>", "", a)
                return ("√" + a) if len(plain) <= 1 else ("√(" + a + ")"), j2
            if n == "frac":
                a, j2 = atom(j + 1)
                b, j3 = atom(j2)
                return "(%s)/(%s)" % (a, b), j3
            if n == "boxed":
                a, j2 = atom(j + 1)
                return a, j2
            raise SystemExit("no rendering for \\" + n)
        if t[0] == "e":
            if t[1] not in ESC:
                raise SystemExit("no rendering for \\" + t[1])
            return ESC[t[1]], j + 1
        if t[0] == "g":
            return tex_render(t[1]), j + 1
        c = t[1]
        if c == " ":
            return "", j + 1
        if c == "-":
            return "−", j + 1
        if c == "^":
            a, j2 = atom(j + 1)
            return "<sup>%s</sup>" % a.replace("−", "−"), j2
        if c == "_":
            a, j2 = atom(j + 1)
            return "<sub>%s</sub>" % a, j2
        return c, j + 1

    while i < len(toks):
        r, i = one(i)
        out.append(r)
    return "".join(out)


def tex_to_html(s):
    return tex_render(tex_tokens(s))


def convert_math(h):
    def rep(m):
        return '<span class="m">%s</span>' % tex_to_html(m.group(1))
    h = re.sub(r"\\\((.*?)\\\)", rep, h, flags=re.S)
    if "\\(" in h or "\\[" in h:
        raise SystemExit("mathematics left unconverted in a carried block")
    return h


# ---------------------------------------------------------------- the carried blocks
# (id, start marker, end marker (exclusive; None: the start's own element end "</p>"), drops, flags, kind)
# Each marker is found exactly once in Patterns.html. A drop is a string removed, found exactly once in the
# block. A flag (phrase, L-number) puts a link to the list of 7.5 after the phrase (found exactly once).
CARRY = [
    ("pattern-rows", None, None, [], [], "rows"),       # built from four rows below
    ("summaries", "<p><strong>For a child.</strong>", "</section>",
     [], [("if two starting ideas about clocks hold", "L1"), ("conditional on G1 and G2", "L1"),
          ("monopole gravitational force", "L1"), ("by <span class=\"m\">3.944</span> quoted widths", "L3"),
          ("On spin G1/G2", "L1"), ("separate far-source normalization", "L9")], "block"),
    ("composite", "<h3>Which rows a composite measurement bounds</h3>", "<h3>Counts in the wider population</h3>",
     ["Gravity evidence §§1, 3, 4 · Physical ownership"], [], "block"),
    ("placement", "<p><strong>Placement of the measured kinds.</strong>", "</p>",
     [], [("monopole part of each body’s motion", "L1"), ("for matched monopole releases", "L1")], "block"),
    ("awaiting", "<p><strong>Rows awaiting a fall observation.</strong>", "</p>",
     ["Charged-lepton tilts · Whole reversal · Hadronic whole and its shares"],
     [("with a positive carried store on G1/G2", "L1"), ("preserves both monopole fall", "L1")], "block"),
    ("domains", "<li><strong>Neutrinos and gluon.</strong>", "</ul>",
     ["Neutral preparations · Gluon construction",
      "Up construction · Down construction · Seven-space joint image"],
     [("enters the monopole calculation", "L1")], "list"),
    ("p-premises", "<p><strong>Premises of the interval comparisons.</strong>", "</p>",
     [], [("Spin G1 is <strong>IMPORT</strong>", "L1")], "block"),
    ("p-predicate", "<p>Let \\(W_j\\)", "<p>Thus the observations bound",
     [], [("or <span class=\"m\">3.944</span> quoted widths", "L3"),
          ("gives <span class=\"m\">10.8</span>, <span class=\"m\">1.5</span> and <span class=\"m\">0.09</span> on average", "L3"),
          ("the width is <span class=\"m\">0.2062</span>", "L3")],
     "block"),
    ("p-thus", "<p>Thus the observations bound", "</p>", [], [("fewer than the 10.8", "L3")], "block"),
    ("m-outcomes", "<div class=\"tablewrap\"><table class=\"mdtab\"><tr><th>Reading submitted for placement</th>",
     "<p><strong>Rows awaiting a fall observation.</strong>", [],
     [("conditional on G1 and G2, with no adjustment", "L1"), ("<strong>3 · Alarm on that reduced number.</strong>", "L1"),
      ("(<span class=\"m\">3.944</span> widths)", "L3"), ("on G1 and G2. The publication itself", "L1")], "block"),
    ("n4-n6", "<h3>N4 · Values</h3>", "<p>For actual data the relevant differentials", [],
     [("Including the far-source normalization", "L9"), ("Torsion balance, angular readout", "L2")], "block"),
    ("l-table", "<table class=\"mdtab\"><tr><th>Reading to carry to the seven-space document</th>", "</table>",
     [], [], "cols13"),
    ("searches", "<p><strong>Search coverage.</strong>", "</section>",
     ["G033M and note 1 · ", "Frozen search sections · Detectable-yield calculation"], [], "block"),
    ("gc-o1", "<tr><td><strong>gc-O1.</strong>", "<tr><td><strong>gc-O2.</strong>", [],
     [("<strong>DERIVED</strong> on G1/G2", "L1")], "rows4"),
    ("gc-o4", "<tr><td><strong>gc-O4.</strong>", "</table>", [], [], "rows4"),
    ("not-required", "<p><strong>Obligations that we are not required to follow.</strong>", "</p>", [],
     [("Requiring a material observer held at each mathematical comparison point", "L6")], "block"),
    ("method", "<p>Work backward from the instrument.", "</p>", [],
     [("Vary the centre action for the first reading", "L1")], "block"),
    ("tests", "<table class=\"mdtab\"><tr><th>Finite test</th><th>Result</th></tr>", "</table>", [],
     [("lies at <span class=\"m\">3.944</span>", "L3")], "table"),
    ("values", "<h2>V · The values</h2>", "<section class=\"cc mathjax\" id=\"s-p-the-pattern\">",
     ["Frozen rows · Gravity measurements · Evidence editions and meanings",
      "Hadron roster · Closed accounts", "Primary-experiment register",
      "Baryon entries S016CMR and S017T · Boson entries", "Gravity evidence §§1, 3, 4 · Physical ownership",
      "Wider population"], [], "values"),
]
PATTERN_ROWS = ["What the existing particles show", "The pattern", "What the particles fix",
                "What is not yet understood"]
PATTERN_FLAGS = [("Equal monopole fall of the measured kinds", "L1"), ("3.944 widths from its local reference", "L3"),
                 ("Cavendish deflections have a separate inverse", "L2")]


def one_index(text, marker, what):
    n = text.count(marker)
    if n != 1:
        raise SystemExit("%s: the marker occurs %d times: %s" % (what, n, marker[:80]))
    return text.index(marker)


def strip_inpage_links(h):
    # in-page links of the published page (they point to its own sections), with the separators between them
    h = re.sub(r"\s*<a href=\"#[^\"]*\">[^<]*</a>(?:\s*·\s*<a href=\"#[^\"]*\">[^<]*</a>)*", "", h)
    return h


def put_flags(h, flags, what):
    for phrase, lab in flags:
        n = h.count(phrase)
        if n != 1:
            raise SystemExit("%s: the flag phrase occurs %d times: %s" % (what, n, phrase))
        h = h.replace(phrase, phrase + '<a class="lflag" href="#%s">%s</a>' % (lab, lab))
    return h


def tidy_tables(h):
    h = h.replace('<div class="tablewrap">', '<div class="tw">').replace('<table class="mdtab">', "<table>")
    return h


def carry_blocks():
    with open(PUBLISHED, encoding="utf-8") as fh:
        pub = fh.read()
    out = {}
    for cid, start, end, drops, flags, kind in CARRY:
        if kind == "rows":
            rows = []
            for r in PATTERN_ROWS:
                a = one_index(pub, "<tr><td>%s</td>" % r, cid)
                b = pub.index("</tr>", a) + len("</tr>")
                rows.append(pub[a:b])
            h = '<table class="pat"><tr><th>Question</th><th>Result</th></tr>%s</table>' % "".join(rows)
            h = convert_math(h)
            h = put_flags(h, PATTERN_FLAGS, cid)
            out[cid] = h
            continue
        a = one_index(pub, start, cid)
        b = pub.index(end, a + len(start)) if end != "</p>" else pub.index("</p>", a) + len("</p>")
        if kind in ("block", "values", "table") and end in ("</table>",):
            b = pub.index("</table>", a) + len("</table>")
        h = pub[a:b]
        if kind == "list":
            h = "<ul>" + h[:h.rindex("</ul>")] + "</ul>" if h.endswith("</ul>") else "<ul>" + h + "</ul>"
        if kind == "rows4":
            if not h.rstrip().endswith("</tr>"):
                h = h[:h.rindex("</tr>") + len("</tr>")]
            h = ('<table><tr><th>Exact obligation</th><th>Proof from the framework and its locator</th>'
                 '<th>One closing relationship</th><th>State</th></tr>%s</table>' % h)
        if kind == "table" and not h.endswith("</table>"):
            h = h + "</table>"
        if kind == "cols13":
            if not h.endswith("</table>"):
                h = h[:h.index("</table>") + len("</table>")] if "</table>" in h else h + "</table>"
            rows = re.findall(r"<tr>(.*?)</tr>", h, flags=re.S)
            new = []
            for r in rows:
                cells = re.findall(r"<t([hd])[^>]*>(.*?)</t[hd]>", r, flags=re.S)
                if len(cells) != 3:
                    raise SystemExit("l-table: a row without three cells")
                new.append("<tr>%s</tr>" % "".join("<t%s>%s</t%s>" % (c[0], c[1], c[0]) for c in (cells[0], cells[2])))
            h = "<table>%s</table>" % "".join(new)
        if kind == "values":
            h = h.replace("<h2>V · The values</h2>", "").replace('<a id="gc-values"></a>', "")
            h = h.replace('<a id="gc-instruments"></a>', "").replace("</section>", "")
        h = h.replace("<h3>", '<h4 class="carried-h">').replace("</h3>", "</h4>")
        for d in drops:
            n = h.count(d)
            if n != 1:
                raise SystemExit("%s: the drop occurs %d times: %s" % (cid, n, d))
            h = h.replace(d, "")
        h = strip_inpage_links(h)
        h = tidy_tables(h)
        h = convert_math(h)
        h = put_flags(h, flags, cid)
        h = re.sub(r"<a href=\"(https?://[^\"]+)\">", r'<a class="ext" href="\1">', h)
        if "<h2" in h or "<section" in h:
            raise SystemExit("%s: a section boundary inside a carried block" % cid)
        out[cid] = h
    return out


# ---------------------------------------------------------------- the 34 comparisons, exactly
LABELS34 = [
    ("1.1", "Ti/Pt alloys, 2022", "comp"), ("1.1", "Pt/Pt control", "comp"), ("1.2", "Ti/Pt, 2017", "comp"),
    ("1.3", "Be/Ti, north", "comp"), ("1.3", "Be/Ti, west", "comp"), ("1.4", "Be/Ti, Sun", "comp"),
    ("1.4", "Be/Ti, galactic", "comp"), ("1.4", "Be/Al, north", "comp"), ("1.4", "Be/Al, west", "comp"),
    ("1.4", "Be/Al, Sun (η)", "comp"), ("1.4", "Be/Al, galactic", "comp"),
    ("1.5", "Earth/Moon, EPM21", "orbit"), ("1.6", "Earth/Moon", "orbit"), ("1.7", "Earth/Moon", "orbit"),
    ("2.3", "neutron, Koester", "neut"), ("2.4", "neutron, carbon alone", "neut"),
    ("2.8", "neutron mirror, against 2.7's 9.805", "neut"), ("2.10", "neutron Ramsey, against its own g_c", "neut"),
    ("3.2", "Rb isotopes", "atom"), ("3.2", "Rb internal states", "atom"), ("3.3", "Rb/K", "atom"),
    ("3.4", "Rb isotopes", "atom"), ("3.5", "Rb isotopes, 2 s of fall", "atom"), ("3.6", "Sr isotopes", "atom"),
    ("3.6", "Sr nuclear spin", "atom"), ("3.7", "Rb, m_F = +1, −1", "atom"), ("3.8", "Rb, first 1−2", "atom"),
    ("3.8", "Rb, first 1−s", "atom"), ("3.8", "Rb, corrected 1−2", "atom"), ("3.9", "Rb (2,1)", "atom"),
    ("3.9", "Rb (2,2)", "atom"), ("3.9", "Rb (3,1)", "atom"), ("3.9", "Rb (3,2)", "atom"),
    ("4.1", "antihydrogen, quadrature", "anti"),
]
KINDS = [("comp", "Bulk composition (1.1 to 1.4)"), ("orbit", "Earth and Moon (1.5 to 1.7)"),
         ("neut", "Free neutron (2.3 to 2.10)"), ("atom", "Atoms (3.2 to 3.9)"), ("anti", "Antihydrogen (4.1)")]


def read_distinct():
    lines = file_lines("PRL", GRAV)
    text = "\n".join(lines)
    a = text.index("def distinct : List (ℚ × ℚ × ℚ) := [")
    b = text.index("\n]", a)
    rows = re.findall(r"\(\s*(-?\d+(?:/\d+)?),\s*(-?\d+(?:/\d+)?),\s*(-?\d+(?:/\d+)?)\)", text[a:b])
    vals = [tuple(Fraction(x) for x in r) for r in rows]
    if len(vals) != 34 or len(LABELS34) != 34:
        raise SystemExit("not 34 comparisons")
    return vals


def sqrt_fraction(q):
    """The exact square root of a nonnegative rational if it is rational, else None."""
    n, d = q.numerator, q.denominator
    rn, rd = math.isqrt(n), math.isqrt(d)
    if rn * rn == n and rd * rd == d:
        return Fraction(rn, rd)
    return None


def sig6(x):
    if x == 0:
        return "0"
    s = "%.6g" % x
    if "e" in s:
        raise SystemExit("unexpected exponent in a display value")
    return s.replace("-", "−")


def frac_str(q):
    s = str(q.numerator) if q.denominator == 1 else "%d/%d" % (q.numerator, q.denominator)
    return s.replace("-", "−")


def comparisons():
    vals = read_distinct()
    rows = []
    for (x, r, w2), (blk, lab, kind) in zip(vals, LABELS34):
        d = x - r
        w = sqrt_fraction(w2)
        if w is not None:
            z = d / w
            exact = frac_str(z)
            zf = float(z)
            wtxt = frac_str(w)
        else:
            # z is irrational: z^2 = d^2/w^2 exactly, and z has the sign of d
            z2 = d * d / w2
            p, q = z2.numerator, z2.denominator
            sign = "−" if d < 0 else ""
            rp = math.isqrt(p)
            exact = ("%s%d/√%d" % (sign, rp, q)) if rp * rp == p else ("%s√(%d/%d)" % (sign, p, q))
            zf = float(d) / math.sqrt(float(w2))
            wtxt = "√(%s)" % frac_str(w2)
        k = 3 if abs(zf) > 3 else 2 if abs(zf) > 2 else 1 if abs(zf) > 1 else 0
        # the exact squared test of outside_iff: k^2 w^2 < d^2, decided in rationals
        for kk in (1, 2, 3):
            if (kk * kk * w2 < d * d) != (abs(zf) > kk):
                raise SystemExit("the decimal and the exact test disagree")
        rows.append({"block": blk, "label": lab, "kind": kind, "x": frac_str(x), "ref": frac_str(r),
                     "width": wtxt, "width2": frac_str(w2), "z_exact": exact, "z_float": zf, "beyond": k})
    n = Counter(r["beyond"] for r in rows)
    beyond = (sum(v for k, v in n.items() if k >= 1), sum(v for k, v in n.items() if k >= 2),
              sum(v for k, v in n.items() if k >= 3))
    if beyond != (5, 1, 1):
        raise SystemExit("the counts are not 5, 1, 1: %s" % (beyond,))
    with open(os.path.join(HERE, "comparisons_exact.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"source": "particle-reconstruction-lean-proofs v1.2.0, Patterns/Finite/Gravity.lean, distinct",
                   "note": "z = (x - ref)/width, exact; z_float is double precision, for the figure only",
                   "rows": rows}, fh, ensure_ascii=False, indent=1)
    return rows


def ztable(rows):
    out = []
    for i, r in enumerate(rows, 1):
        cls = ' class="far"' if r["beyond"] >= 2 else (' class="out"' if r["beyond"] == 1 else "")
        out.append("<tr%s><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                   % (cls, i, E(r["block"]), E(r["label"]), r["x"], r["ref"], r["width"], r["z_exact"],
                      sig6(r["z_float"])))
    return "\n".join(out)


def fig_a(rows):
    W, X0, X1 = 760, 190, 740
    zmin, zmax = -3.5, 4.5

    def X(z):
        return X0 + (z - zmin) / (zmax - zmin) * (X1 - X0)

    top, rowh = 46, 54
    H = top + rowh * len(KINDS) + 64
    s = ['<figure class="fig" id="figA">',
         '<p class="figtitle">Figure A · The 34 distinct quoted fall comparisons, each at its signed difference '
         'in quoted widths</p>',
         '<svg viewBox="0 0 %d %d" role="img" aria-label="A horizontal axis of z from minus 3.5 to 4.5 with shaded '
         'bands at one, two and three widths. Five rows: bulk composition, Earth and Moon, the free neutron, atoms, '
         'antihydrogen. Thirty-three dots lie within two widths; five lie beyond one; one dot, the neutron Ramsey number '
         'of block 2.10, lies at 71/18, beyond three.">' % (W, H)]
    for k, cls in ((3, "zb3"), (2, "zb2"), (1, "zb1")):
        s.append('<rect class="%s" x="%.1f" y="%d" width="%.1f" height="%d"/>'
                 % (cls, X(-k), top - 14, X(k) - X(-k), rowh * len(KINDS) + 8))
    for z in range(-3, 5):
        s.append('<line class="ztick" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (X(z), top - 14, X(z), top + rowh * len(KINDS) - 6))
        s.append('<text class="sv-txt sv-mut" x="%.1f" y="%d" text-anchor="middle">%s</text>'
                 % (X(z), top + rowh * len(KINDS) + 14, ("%d" % z).replace("-", "−")))
    s.append('<text class="sv-txt sv-mut" x="%.1f" y="%d" text-anchor="middle">z, in quoted widths (the bands: within 1, 2 and 3 widths)</text>'
             % ((X0 + X1) / 2, top + rowh * len(KINDS) + 34))
    for i, (kind, title) in enumerate(KINDS):
        y = top + i * rowh + 14
        s.append('<text class="sv-txt" x="10" y="%d">%s</text>' % (y + 4, E(title)))
        pts = sorted((r["z_float"], r) for r in rows if r["kind"] == kind)
        placed = []
        for zf, r in pts:
            lvl = 0
            while any(abs(X(zf) - X(p)) < 9 and l == lvl for p, l in placed):
                lvl += 1
            placed.append((zf, lvl))
            yy = y - 8 + 9 * lvl
            cls = "zdot far" if r["beyond"] >= 2 else ("zdot out" if r["beyond"] == 1 else "zdot")
            s.append('<circle class="%s" cx="%.1f" cy="%.1f" r="4.2"><title>%s %s: z = %s</title></circle>'
                     % (cls, X(zf), yy, E(r["block"]), E(r["label"]), E(r["z_exact"])))
    far = [r for r in rows if r["beyond"] >= 3][0]
    fx = X(far["z_float"])
    fy = top + 2 * rowh + 6
    s.append('<line class="sv-link sv-dash" x1="%.1f" y1="%.1f" x2="%.1f" y2="%d"/>' % (fx, fy, fx - 70, top - 22))
    s.append('<text class="sv-txt sv-open" x="%.1f" y="%d" text-anchor="end">2.10: z = 71/18; its publication: '
             '“a systematic shift of δg≈3.9σ”</text>' % (fx - 4, top - 26))
    s.append("</svg>")
    s.append('<figcaption>Each dot is one comparison, at z = (x − r)/s, of the list in the Lean statement <code>distinct</code> '
             '(Gravity.lean, particle-reconstruction-lean-proofs v1.2.0), at its exact z (<a href="#s7-2">7.2</a>); '
             'the row of each is read from the published table of values by its numbers. Within one width: 29; '
             'within two: 33; beyond three: one, the reduced neutron Ramsey number of block 2.10. The derived value '
             'r is the one Document 6 gives every carrier whose rest amount is the same along its path (<a href="#p3-3">3.3</a>). '
             'The picture adds no claim.</figcaption></figure>')
    return "\n".join(s)


def main():
    cards = load_decls()
    carried = carry_blocks()
    rows = comparisons()
    with open(D6_LOCAL, encoding="utf-8") as fh:
        d6_ids = set(re.findall(r'\sid="([^"]+)"', fh.read()))

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        body = fig_a(rows) if fig == "A" else read_part("fig_%s.html" % fig)
        text = text.replace("<!--FIG %s-->" % fig, body)

    used = Counter()

    def rep_carry(m):
        cid = m.group(1).strip()
        if cid not in carried:
            raise SystemExit("{{CARRY:%s}}: no such block" % cid)
        used["CARRY:" + cid] += 1
        return carried[cid]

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

    def rep_h(m):
        n = m.group(1).strip()
        if n not in HELD:
            raise SystemExit("{{H:%s}}: not a held statement" % n)
        path, who = HELD[n]
        if not os.path.isfile(os.path.normpath(os.path.join(ART, path.replace("/", os.sep)))):
            raise SystemExit("{{H:%s}}: its holder's file is missing" % n)
        return '<code>%s</code> %s (<a class="wc" href="%s">%s</a>)' % (E(n), pill("TO COME"), E(path), E(who))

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

    text = re.sub(r"\{\{CARRY:([^}|]+)\}\}", rep_carry, text)
    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{H:([^}|]+)\}\}", rep_h, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in POINTS:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", "-"),
                                                   E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure", "inductive") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"].replace(".", "-")), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    rows5 = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure", "inductive"):
            continue
        rows5.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                     % (E(d["point"]), link(d), where(d), pill(d["word"]), E(d["note"])))
    defs = ['%s (%s)' % (link(d), E(d["point"])) for d in cards.values()
            if d.get("kind") in ("def", "abbrev", "structure", "inductive")]
    values = ('<div class="approved carriedpub" id="values-carried"><p class="glance-h">Carried word for word: '
              'the published page, section "V · The values" (29 November 2026)</p>%s</div>' % carried["values"])
    used["CARRY:values"] += 1
    text = text.replace("<!--APPXC-->", "\n".join(blocks)).replace("<!--S5TABLE-->", "\n".join(rows5))
    text = text.replace("<!--S5DEFS-->", "; ".join(defs)).replace("<!--ZTABLE-->", ztable(rows))
    text = text.replace("<!--APPXE-->", values)
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5DEFS|ZTABLE|APPXE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    words = Counter(d["word"] for d in cards.values())
    never = [n for n in cards if not used[n]]
    nocarry = [c[0] for c in CARRY if not used["CARRY:" + c[0]]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))
    if nocarry:
        print("NOTE carried blocks not placed:", ", ".join(nocarry))


if __name__ == "__main__":
    main()
