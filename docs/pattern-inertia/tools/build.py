# build.py: assemble the working page pattern-inertia.html ("The pattern in the inertia space (K_I)")
# from ..\parts\.
# Adapted (BUILD-pattern-inertia, 6 December 2026) from space-inertia's copy (itself from collapse-velocity's
# copy of GR-Dec 3\doc3\tools\build.py); neither is changed. Changes here: the declarations of this page
# (the census Lean of the patterns root's particle-patterns, which is local only; the public statements of
# particle-reconstruction-lean-proofs, checked by STATEMENT against the patterns root; one checked draft in
# the index repository); three pictures drawn from the census itself (figA: every inertia cell of census
# edition 3 on a logarithmic rest-energy axis, by family and by basis; figB: the 1,196 cells as one bar by
# basis; figD: the eleven particle-antiparticle comparisons as the published page prints them).
# What it does:
#   1. reads every cited Lean declaration from its own file and copies its statement (from the keyword
#      to the ":=" that opens the proof; a definition whole) character for character;
#   2. writes Appendix C (the statements, HTML-escaped) and Section 5's table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> drawn here);
#   4. fills the placeholders {{L:name}}, {{LS:name}}, {{S:name}}, {{C:name}}, {{T:name}},
#      {{D6:anchor|text}}, {{R:path[#anchor]|text}} (as in the model build);
#   5. joins the parts into the one HTML file.
# The census numbers drawn are read from the census's own report and checked against the numbers the
# page prints (1,034 / 0 / 162; bases 297, 725, 10, 2; kinds 957, 75, 2); a difference stops the build.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import math
import os
import re
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\pattern-inertia
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "pattern-inertia.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
RECON = os.path.join(PAT, "particle-patterns", "reports", "reconcile_ed3.json")
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "CHECKED DRAFT": "vr", "TO COME": "tc"}

# Roots: PRL particle-reconstruction-lean-proofs (public, 0de9212); PAT the patterns root (local only);
# WC the index repository (TR). Statuses as on file on 6 December 2026: the particle-reconstruction
# repository, public, no independent review on file (plan/PROOFS.json, review: none); the census Lean
# (particle-patterns, RECON-S2): patterns root, not public, one independent review with its disposition
# (particle-patterns/reports/review.json, review_disposition.json); pair_iff: plan/FROZEN.json row 41 (frozen,
# verified, placed in the patterns root, not public); stores_even, rest_even: register R514 (proved, review
# pending, with attr-antiparticle); sum_fixes_no_part: general-batch-1's checked draft (AGREE, not frozen).
UPI = "quarks/Quarks/Up/Inertia.lean"
INE = "Patterns/Analysis/Inertia.lean"
RNK = "Patterns/Finite/Ranks.lean"
NUM = "Patterns/Finite/Numerics.lean"
ALG = "Patterns/Finite/Algebra.lean"
TRC = "collapse/collapse-from-observation/CollapseFromObservation/TripsCycles.lean"
IMG = "particle-patterns/ParticlePatterns/Images.lean"
REC = "particle-patterns/ParticlePatterns/Reconciliation.lean"
REV = "particle-patterns/ParticlePatterns/Reversal.lean"
R2 = "Patterns/Round2/AttrAmountOfEnergy.lean"
GB1 = "docs/general-batch-1/codex_draft/GeneralBatch1.lean"
PRLN = "public; no independent review on file"
CASE = "public, in the up quark's case file (GENERAL in content; to a general module, a2); no independent review on file"
CENS = "the census Lean (RECON-S2), patterns root, not public; one independent review with its disposition"
OVER = CENS + "; pattern-overview 3.2's statement, cited"
DECLS = [
    # 3.1 the readings
    ("CensusRow.inertiaReadings", "PAT", REC, "DEFINITION", CENS, "3.1", True),
    # 3.2 the test of one reading
    ("Reading.Admitted", "PAT", REC, "DEFINITION", CENS, "3.2", True),
    ("inertia_image", "PAT", IMG, "PROVED, NOT PUBLIC", CENS + "; calls standing_wave_closed, which calls inertia_positive_range", "3.2", True),
    ("energy_band", "PAT", IMG, "PROVED, NOT PUBLIC", CENS, "3.2", True),
    ("energy_limit", "PAT", IMG, "PROVED, NOT PUBLIC", CENS, "3.2", True),
    ("energyUpper_admitted", "PAT", IMG, "PROVED, NOT PUBLIC", CENS, "3.2", True),
    ("inertia_positive_range", "PRL", INE, "PROVED, REVIEW PENDING", PRLN + "; space-inertia C4's", "3.2", True),
    ("standing_energy", "PRL", INE, "PROVED, REVIEW PENDING", PRLN + "; space-inertia C2's", "3.2", True),
    ("standing_action", "PRL", INE, "PROVED, REVIEW PENDING", PRLN + "; space-inertia C2's", "3.2", True),
    ("standing_wave_on_wave", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("wave_equation", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("wave_periodic", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    ("wave_mean_zero", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.2", True),
    # 3.3 the census
    ("Certifies", "PAT", REC, "DEFINITION", OVER, "3.3", True),
    ("alarm_iff", "PAT", REC, "PROVED, NOT PUBLIC", OVER, "3.3", True),
    ("admitted_every_value", "PAT", REC, "PROVED, NOT PUBLIC", OVER, "3.3", True),
    ("admitted_every_observed", "PAT", REC, "PROVED, NOT PUBLIC", OVER, "3.3", True),
    ("observed_alarm_iff", "PAT", REC, "PROVED, NOT PUBLIC", OVER, "3.3", True),
    # 3.4 what a passing cell means
    ("sum_fixes_no_part", "WC", GB1, "CHECKED DRAFT",
     "bsm-pattern's c1, in general-batch-1's draft, checked AGREE; not frozen", "3.4", True),
    # 3.5 a whole's total
    ("allocation_freedom", "PRL", UPI, "PROVED, REVIEW PENDING",
     "public, case file; an instance (real stores, N ≥ 2) of sum_fixes_no_part, its centre clause included", "3.5", True),
    ("redistributions_rank", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.5", True),
    ("ownership_data_fixes", "PRL", UPI, "PROVED, REVIEW PENDING", CASE, "3.5", True),
    ("ownership_map", "PRL", UPI, "DEFINITION", "public, case file (Leaf): the missing relationship, n3", "3.5", True),
    ("pair_iff", "PAT", R2, "PROVED, NOT PUBLIC",
     "attr-amount-of-energy's C3 (d); frozen, verified and placed in the patterns root, 6 December 2026; not public", "3.5", True),
    # 3.6 the axiom on K_I
    ("circle_closings", "PRL", TRC, "PROVED, REVIEW PENDING",
     "public; the root's copy differs in docstring labels only; no independent review on file", "3.6", True),
    # 3.7 particle and antiparticle
    ("stores_even", "PAT", REV, "PROVED, NOT PUBLIC", "patterns root, local only; review pending, with attr-antiparticle (R514)", "3.7", True),
    ("rest_even", "PAT", REV, "PROVED, NOT PUBLIC", "patterns root, local only; review pending, with attr-antiparticle (R514)", "3.7", True),
    # 3.8 differences
    ("inertia_difference_freedom", "PRL", ALG, "PROVED, REVIEW PENDING", PRLN, "3.8", True),
    # 3.9 relations
    ("held_out_roots", "PRL", NUM, "PROVED, REVIEW PENDING", PRLN + "; the algebra of the held-out form, general in u and b", "3.9", True),
    # 3.10 candidates
    ("Candidate", "PAT", REC, "DEFINITION", CENS, "3.10", True),
    # 3.11 the constants
    ("nuisance_amplitude_rank", "PRL", RNK, "PROVED, REVIEW PENDING",
     PRLN + "; general in m, SPECIFIC in the four columns (c3 owes every number of columns)", "3.11", True),
    ("nuisance_marginal_rank", "PRL", RNK, "PROVED, REVIEW PENDING",
     PRLN + "; general in m, SPECIFIC in the four columns (c3)", "3.11", True),
    # 3.12 energy against inertia
    ("impulse_residual", "PRL", NUM, "PROVED, REVIEW PENDING", PRLN + "; general in e, W, C, I", "3.12", True),
]

# Cards still to come: this page's c2 and c3, and space-inertia's c1, which this page cites.
TO_COME = {
    "census_on_admitted_image": ("c2", "#card-c2"),
    "nuisance_rank_any": ("c3", "#card-c3"),
    "inertia_admitted_image": ("c1, held by space-inertia", "../space-inertia/space-inertia.html#card-c1"),
}

POINT_TITLES = {
    "3.1": "The readings", "3.2": "The test of one reading", "3.3": "The census, every edition",
    "3.4": "What a passing cell means", "3.5": "A whole's rest energy fixes one total",
    "3.6": "The standing-wave axiom on K_I", "3.7": "Particle and antiparticle", "3.8": "Differences and orderings",
    "3.9": "Relations among energies", "3.10": "The unoccupied energies", "3.11": "The constants",
    "3.12": "Energy against inertia",
}

# The numbers the page prints, checked against the census's own report.
EXPECT_STATUS = {"ADMITTED": 1034, "NO-READING": 162}
EXPECT_BASIS = {"observation": 297, "attribution": 725, "assignment": 10, "no test": 2}
EXPECT_KIND = {"band": 957, "point": 75, "upper": 2}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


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
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")
                      or ln.startswith("instance") or ln.startswith("theorem") or ln.startswith("def ")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(lines, name):
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    return pat, hits


def read_lines(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().replace("\r", "").split("\n")


def load_decls():
    cards = {}
    for name, root, rel, word, note, point, card in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        lines = read_lines(path)
        pat, hits = find_decl(lines, name)
        if len(hits) != 1:
            raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
        k = hits[0]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + name)
        if root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            plines = read_lines(os.path.join(PAT, rel.replace("/", os.sep)))
            ppat, phits = find_decl(plines, name)
            if len(phits) != 1:
                raise SystemExit("the patterns root does not declare %s once in %s" % (name, rel))
            if statement_of(plines, phits[0], kind) != d["statement"]:
                raise SystemExit("the public statement and the patterns root's differ for " + name)
            d["same_file"] = plines == lines
        elif root == "WC":
            d["url"] = os.path.relpath(path, ART).replace(os.sep, "/")
        cards[name] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ("PUB", "PRL"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("PUB", "PRL"):
        repo = "lean-proofs" if d["root"] == "PUB" else "particle-reconstruction-lean-proofs"
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (%s)' % (E(d["url"]), E(d["file"]),
                                                                            d["line"], repo)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ids_of(path):
    with open(path, encoding="utf-8") as fh:
        return set(re.findall(r'\sid="([^"]+)"', fh.read()))


# ---------------------------------------------------------------- the census (read, never changed)
FAMILIES = ["lepton", "quark", "gauge or Higgs boson", "light meson", "heavy meson", "baryon",
            "exotic or candidate", "search entry"]
BASES = ["observation", "attribution", "assignment", "no test"]


def census_cells():
    with open(RECON, encoding="utf-8") as fh:
        d = json.load(fh)
    cells = []
    status, basis, kinds = Counter(), Counter(), Counter()
    blanks = Counter()
    for p in d["particles"]:
        src = p["source"]
        c = p["cells"]["inertia"]
        status[c["status"]] += 1
        fam = src["family"]
        if c["status"] == "NO-READING":
            blanks[fam] += 1
            continue
        basis[c["basis"]] += 1
        (r,) = c["readings"]
        kinds[r["kind"]] += 1
        vals = [Fraction(v) for v in r["values"]]
        cells.append({"id": src["census_id"], "name": src["name"], "family": fam, "basis": c["basis"],
                      "kind": r["kind"], "values": vals})
    for got, want, what in ((status, EXPECT_STATUS, "status"), (basis, EXPECT_BASIS, "basis"),
                            (kinds, EXPECT_KIND, "kind")):
        if dict(got) != want:
            raise SystemExit("the census report gives %s %s, the page prints %s" % (what, dict(got), want))
    return cells, blanks, d["census_json_sha256"]


def fig_census():
    """Figure A: every inertia cell on a logarithmic rest-energy axis, a row per family, coloured by basis."""
    cells, blanks, sha = census_cells()
    X0, X1 = 150, 660                       # the axis, in pixels
    LO, HI = -1.0, 6.0                      # log10 of the rest energy in MeV (0.1 MeV to 1 000 000 MeV)
    ROWH, TOP = 34, 40
    cls = {"observation": "b-obs", "attribution": "b-att", "assignment": "b-asg", "no test": "b-no"}
    fams = [f for f in FAMILIES]
    H = TOP + ROWH * len(fams) + 70
    out = ['<figure class="fig" id="fig1"><svg viewBox="0 0 760 %d" role="img" aria-labelledby="fig1t fig1d">' % H,
           '<title id="fig1t">Every rest-energy reading of the census on one axis</title>',
           '<desc id="fig1d">One row for each family of the census. Each dot is one census row whose rest-energy '
           'cell passes, placed at its listed location or at the middle of its listed band, on a logarithmic axis '
           'from 0.1 MeV to a million MeV. The colour of a dot says what the cell rests on: an observation on the '
           'row\'s own tag, an attribution from another row, or an assignment of the listing. The number of blank '
           'cells of each family is written at the right. Two upper limits are written at the left.</desc>']
    for k in range(0, 7):
        lg = LO + k
        x = X0 + (X1 - X0) * (lg - LO) / (HI - LO)
        out.append('<line class="grid" x1="%.1f" y1="%d" x2="%.1f" y2="%d" style="opacity:.5"/>' % (x, TOP - 8, x, TOP + ROWH * len(fams)))
        lab = ["0.1", "1", "10", "100", "1 000", "10 000", "100 000"][k]
        out.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (x, TOP + ROWH * len(fams) + 16, lab))
    out.append('<text class="t-l" x="%d" y="%d" text-anchor="middle">rest energy, MeV (logarithmic axis)</text>'
               % ((X0 + X1) // 2, TOP + ROWH * len(fams) + 34))
    out.append('<text class="t-h" x="%d" y="22" text-anchor="end">blank</text>' % 750)
    out.append('<text class="t-h" x="%d" y="22">family</text>' % 8)
    uppers = []
    per_row = Counter()
    for j, fam in enumerate(fams):
        y = TOP + ROWH * j + ROWH / 2
        out.append('<text class="t-l" x="8" y="%.1f">%s</text>' % (y + 4, E(fam)))
        out.append('<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%.1f" style="opacity:.25"/>' % (X0, y, X1, y))
        out.append('<text class="t-s" x="750" y="%.1f" text-anchor="end">%d</text>' % (y + 4, blanks.get(fam, 0)))
        mine = [c for c in cells if c["family"] == fam]
        for i, c in enumerate(mine):
            if c["kind"] == "upper":
                uppers.append(c)
                continue
            v = c["values"][0] if c["kind"] == "point" else (c["values"][0] + c["values"][1]) / 2
            lg = math.log10(float(v))
            x = X0 + (X1 - X0) * (lg - LO) / (HI - LO)
            jit = ((i * 37) % 11 - 5) * 2.2
            per_row[fam] += 1
            out.append('<circle class="%s" cx="%.1f" cy="%.1f" r="2.3"/>' % (cls[c["basis"]], x, y + jit))
    yl = TOP + ROWH * len(fams) + 52
    lx = 150
    for b in ("observation", "attribution", "assignment"):
        out.append('<circle class="%s" cx="%d" cy="%d" r="4"/>' % (cls[b], lx, yl - 4))
        out.append('<text class="t-s" x="%d" y="%d">%s</text>' % (lx + 8, yl, b))
        lx += 130
    out.append('<text class="t-s" x="%d" y="%d">upper limits (no test): %s</text>'
               % (lx, yl, E(", ".join(c["name"] for c in uppers))))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 1.</b> Every rest-energy reading of the particle census on one axis: '
               + "{:,}".format(sum(per_row.values())) +
               ' of the 1,034 passing cells as dots (at the listed location, or at the middle of the listed band; %d bands, '
               '%d locations), the other %d, upper limits, written at the foot, and the %d blank cells numbered at the '
               'right, family by family. '
               'Colour: what the cell rests on (an observation on the row\'s own tag, an attribution from another row, '
               'or an assignment of the listing). Drawn by the build from the census report of edition 3 '
               '(<code>reconcile_ed3.json</code>, census file SHA-256 <code>%s…</code>), whose rest-energy columns are '
               'the same, entry by entry, as edition 5\'s. The dots are spread up and down inside a row only so that '
               'they can be seen. The picture carries nothing.</figcaption></figure>'
               % (EXPECT_KIND["band"], EXPECT_KIND["point"], len(uppers), sum(blanks.values()), E(sha[:16])))
    return "\n".join(out)


def fig_bar():
    """Figure B: the 1,196 cells as one bar by basis."""
    parts = [("observation", 297, "b-obs"), ("attribution", 725, "b-att"), ("assignment", 10, "b-asg"),
             ("no test", 2, "b-no"), ("blank (no reading)", 162, "b-blank")]
    tot = sum(p[1] for p in parts)
    if tot != 1196:
        raise SystemExit("the bar does not add to 1,196")
    X0, W, Y, Hh = 20, 720, 40, 34
    out = ['<figure class="fig" id="fig2"><svg viewBox="0 0 760 150" role="img" aria-labelledby="fig2t fig2d">',
           '<title id="fig2t">The 1,196 rest-energy cells by what each rests on</title>',
           '<desc id="fig2d">One bar of 1,196 cells, cut into five parts: 297 rest on an observation on the row\'s '
           'own tag, 725 on an attribution from another row, 10 on an assignment of the listing, 2 are upper limits '
           'with no test, and 162 cells are blank.</desc>']
    x = X0
    labels = []
    for name, n, c in parts:
        w = W * n / tot
        out.append('<rect class="%s" x="%.1f" y="%d" width="%.1f" height="%d"/>' % (c, x, Y, max(w, 0.8), Hh))
        labels.append((x + w / 2, name, n))
        x += w
    for k, (cx, name, n) in enumerate(labels):
        if n >= 100:
            out.append('<text class="t-l" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (cx, Y + Hh / 2 + 5, n))
            out.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (cx, Y - 8, E(name)))
    out.append('<text class="t-s" x="%d" y="%d">observation 297 · attribution 725 · assignment 10 · no test 2 · '
               'blank 162 · of 1,196</text>' % (X0, Y + Hh + 24))
    out.append('<text class="t-s" x="%d" y="%d">the 10 assignments and 2 limits are the thin slices between the '
               'attributions and the blanks</text>' % (X0, Y + Hh + 44))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 2.</b> The census\'s 1,196 rows on K<sub>I</sub>, by what each cell rests on '
               '(editions 2 to 5). Of the 1,034 passing cells only 297 rest on an observation on the row\'s own tag. '
               'The picture carries nothing.</figcaption></figure>')
    return "\n".join(out)


# The eleven signed whole-energy comparisons as the published page prints them (Inertia/Patterns.md,
# "Particle and antiparticle"); the seven point residuals are drawn as residual over printed error.
PAIR_POINTS = [("n, n̄", "(9 ± 5)×10⁻⁵", Fraction(9), Fraction(5)),
               ("Λ, Λ̄", "(−0.1 ± 1.1)×10⁻⁵", Fraction(-1, 10), Fraction(11, 10)),
               ("Ξ⁻, Ξ̄⁺", "(−3 ± 9)×10⁻⁵", Fraction(-3), Fraction(9)),
               ("Ω⁻, Ω̄⁺", "(−1 ± 8)×10⁻⁵", Fraction(-1), Fraction(8)),
               ("π⁺, π⁻", "(2 ± 5)×10⁻⁴", Fraction(2), Fraction(5)),
               ("K⁺, K⁻", "−0.03 ± 0.09 MeV", Fraction(-3, 100), Fraction(9, 100)),
               ("W⁺, W⁻", "−0.029 ± 0.028 GeV", Fraction(-29, 1000), Fraction(28, 1000))]
PAIR_LIMITS = [("e⁺, e⁻", "relative difference < 8×10⁻⁹, 90%"), ("τ⁺, τ⁻", "relative difference < 2.8×10⁻⁴, 90%"),
               ("p, p̄", "absolute relative difference < 7×10⁻¹⁰, 90%"),
               ("K⁰, K̄⁰", "absolute relative difference < 6×10⁻¹⁹, 90%")]


def fig_pairs():
    """Figure D: the seven point residuals over their printed errors, and the four limits."""
    X0, X1, LO, HI = 200, 520, -2.5, 2.5
    TOP, ROW = 40, 26
    H = TOP + ROW * len(PAIR_POINTS) + 40 + 22 * len(PAIR_LIMITS) + 30
    sx = lambda z: X0 + (X1 - X0) * (z - LO) / (HI - LO)
    out = ['<figure class="fig" id="fig3"><svg viewBox="0 0 760 %d" role="img" aria-labelledby="fig3t fig3d">' % H,
           '<title id="fig3t">Particle against antiparticle: eleven signed comparisons</title>',
           '<desc id="fig3d">Seven rows, one per point comparison, each a dot at its residual from zero divided by its '
           'printed error, on an axis from minus 2.5 to plus 2.5, with bands at one and two printed errors. The '
           'neutron and W dots lie outside one printed error and inside two. Below, the four comparisons that print '
           'a limit.</desc>']
    yb = TOP + ROW * len(PAIR_POINTS)
    for z, c in ((2, "band2"), (1, "band1")):
        out.append('<rect class="%s" x="%.1f" y="%d" width="%.1f" height="%d"/>' % (c, sx(-z), TOP - 10, sx(z) - sx(-z), yb - TOP + 4))
    for z in (-2, -1, 0, 1, 2):
        out.append('<line class="ax" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (sx(z), TOP - 10, sx(z), yb - 6))
        out.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (sx(z), yb + 10, ("%+d" % z) if z else "0"))
    out.append('<text class="t-l" x="%.1f" y="%d" text-anchor="middle">residual from zero, in printed errors</text>' % ((X0 + X1) / 2, yb + 28))
    out.append('<text class="t-h" x="8" y="22">pair</text><text class="t-h" x="560" y="22">printed residual</text>')
    for k, (nm, txt, v, s) in enumerate(PAIR_POINTS):
        y = TOP + ROW * k + 4
        z = float(v / s)
        out.append('<text class="t-l" x="8" y="%d">%s</text>' % (y + 4, E(nm)))
        out.append('<circle class="dotp" cx="%.1f" cy="%d" r="4.5"/>' % (sx(z), y))
        out.append('<text class="t-s" x="560" y="%d">%s</text>' % (y + 4, E(txt)))
    y = yb + 52
    out.append('<text class="t-h" x="8" y="%d">four comparisons print a limit</text>' % y)
    for k, (nm, txt) in enumerate(PAIR_LIMITS):
        yy = y + 22 * (k + 1)
        out.append('<text class="t-l" x="8" y="%d">%s</text><text class="t-s" x="200" y="%d">%s</text>' % (yy, E(nm), yy, E(txt)))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 3.</b> The eleven signed whole-energy comparisons of a particle and its '
               'antiparticle, as the published page prints them from the listing. All seven point residuals lie within '
               'two printed errors of zero; the neutron and the W lie outside one. The shaded bands are one and two '
               'printed errors. The picture carries nothing.</figcaption></figure>')
    return "\n".join(out)


def main():
    cards = load_decls()
    d6_ids = ids_of(D6_LOCAL)

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    drawn = {"A": fig_census, "B": fig_bar, "D": fig_pairs}
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        if fig not in drawn:
            raise SystemExit("no drawing for FIG " + fig)
        text = text.replace("<!--FIG %s-->" % fig, drawn[fig]())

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
            raise SystemExit("{{T:%s}}: not a card this page names" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="%s"><code>%s</code></a> %s' % (E(TO_COME[n][1]), E(n), pill("TO COME"))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path_part, _, anchor = rel.partition("#")
        path = os.path.normpath(os.path.join(ART, path_part.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        if anchor and anchor not in ids_of(path):
            raise SystemExit("{{R:%s|...}}: the file has no id %s" % (rel, anchor))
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

    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: [int(x) for x in p.split(".")]):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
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
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(d["note"] or "")))
    tc_rows = []
    for n, (label, href) in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="%s"><code>%s</code></a></td><td>%s</td></tr>'
                       % (E(label), E(href), E(n), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("public copies that differ from the root's file (statements equal):",
          [d["name"] for d in cards.values() if d["root"] == "PRL" and not d.get("same_file", True)])
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
