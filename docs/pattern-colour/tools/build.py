# build.py: assemble the working page pattern-colour.html ("The Pattern in the Colour Space (K_C)") from
# ..\parts\. Adapted from docs\space-colour\tools\build.py (itself from GR-Dec 3\doc3\tools\build.py through
# force-gravity-overlap), BUILD-pattern-colour, 6 December 2026; neither is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the patterns root (local only, not public) or a
#      working copy in the index repository (theory_repo); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html) and the approved prose carried by
#      carry.py (<!--CARRY name--> from parts\carry_name.html);
#   4. fills the placeholders of the hand-written parts: {{L:name}} a cited declaration; {{LS:name}} the same
#      with its status word; {{S:name}} the status word; {{C:name}} a link to its statement in Appendix C;
#      {{R:path|text}} a link to a file of the index repository, relative to this page (the file must exist);
#   5. joins the parts into the one HTML file;
#   6. writes the audit of this document's own Lean (BUILD_COMMON_v2, addition 1) as a markdown table,
#      ..\reviews\BUILD-pattern-colour_work\lean_audit.md.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\pattern-colour
TR = os.path.dirname(os.path.dirname(ART))       # TR
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "pattern-colour.html")
AUDIT = os.path.join(ART, "reviews", "BUILD-pattern-colour_work", "lean_audit.md")
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "pl",
        "PROVED IN SCRATCH": "sc", "TO COME": "tc", "GOAL": "df", "PROVED, PUBLIC (v1.2.0)": "pb"}

# The public repository whose tagged copy holds many of the patterns root's files (BUILD-pattern-colour's
# finding): a patterns-root declaration outside particle-patterns is linked there only when the tag holds
# the same statement, character for character, at the same line (checked here with git; the clone is local).
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_TAG = "v1.2.0"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PUB = "PROVED, PUBLIC (v1.2.0)"

# Short paths (patterns root)
A = "Patterns/Analysis/Colour.lean"
AL = "Patterns/Finite/Algebra.lean"
RK = "Patterns/Finite/Ranks.lean"
RC = "Patterns/Analysis/Receivers.lean"
CEN = "Patterns/Finite/Census.lean"
TGT = "Patterns/Finite/Targets.lean"
R2 = "Patterns/Round2/SpaceColour.lean"
PC = "Pilot/P/Constants.lean"
DCL = "Pilot/MF/DataClosures.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
TC = CFO + "TripsColour.lean"
TT = CFO + "TripsTargets.lean"
CA = CFO + "ConservationAxiom.lean"
PP = "particle-patterns/ParticlePatterns/"
RECON = PP + "Reconciliation.lean"
CONF = PP + "Confinement.lean"
COV1 = PP + "Census/Coverage.lean"
COV2 = PP + "CensusEd2/Coverage.lean"
COV3 = PP + "CensusEd3/Coverage.lean"
# working copies in the index repository
PM = "docs/pattern-colour/codex_draft/PatternMath.lean"
GB2 = "docs/general-batch-2/codex_draft/GeneralBatch2.lean"
CK6 = "docs/space-colour/reviews/check_colour_c6_scripts/CheckColourC6.lean"

NP = "PROVED, NOT PUBLIC"
PL = "PLACED, NOT PUBLIC"
SC = "PROVED IN SCRATCH"
DF = "DEFINITION"
PATN = "patterns root, certified module; no independent review"
PPN = "particle-patterns, the census Lean (edition 3 the last with Lean); one independent review with its disposition; not public"
PMN = ("Codex draft of card C1 in this folder, checked (CHECK-DRAFT-PATTERN-MATH: AGREE; its correction D1, the "
       "routing's label, applied in the file); not frozen, not placed")
GB2N = "Codex draft of General Batch 2, checked (CHECK-DRAFT-GENERAL-BATCH-2), corrections applied; not frozen"
CK6N = "the checker's scratch Lean (CHECK-COLOUR-C6), compiled, three standard axioms; on no freeze list yet"
R2N = "frozen (plan/FROZEN.json), placed, verified; no independent review of the placed file yet"
RBK = "a read-back of listed data: a check of observations, not a claim of the theory"

# (display name, name in its file, root, file, status word, note, point, in Appendix C?, audit verdict, which hit)
DECLS = [
    # 3.1 the census and its routing
    ("CensusRow.readings", None, "PAT", RECON, DF, PPN, "3.1", True,
     "DEFINITION (the census routing; its colour branch, .colour to [], is this page's 3.1)", 0),
    ("AllAdmitted", None, "PAT", RECON, DF, PPN, "3.1", True, "DEFINITION (pattern-overview 3.2's)", 0),
    ("Alarm", None, "PAT", RECON, DF, PPN, "3.1", True, "DEFINITION (pattern-overview 3.2's)", 0),
    ("Certifies", None, "PAT", RECON, DF, PPN, "3.1", True, "DEFINITION (pattern-overview 3.2's)", 0),
    # 3.2 the test of one reading
    ("Reading.Admitted", None, "PAT", RECON, DF, PPN, "3.2", True,
     "DEFINITION (the census test; its colour branch is the cone of space-colour 3.3)", 0),
    ("colour_cone", None, "PAT", AL, NP, PATN, "3.2", True, "CITED (space-colour 3.3)", 0),
    ("colour_wave_cone", None, "WC", GB2, SC, GB2N, "3.2", True, "CITED (space-colour c1)", 0),
    ("colour_closings", None, "PAT", TC, NP, PATN, "3.2", True, "CITED (space-colour 3.8)", 0),
    ("circuit_closing_excludes_zero", None, "PAT", TC, NP, PATN, "3.2", True, "CITED (space-colour 3.8)", 0),
    ("closed_cycle_lattice_loop", None, "PAT", R2, PL, R2N, "3.2", True, "CITED (space-colour c6 (ii))", 0),
    ("chart_return_iff", None, "PAT", A, NP, PATN, "3.2", True, "CITED (space-colour 3.8)", 0),
    ("leaf_reading_range", None, "PAT", A, NP, PATN, "3.2", True, "CITED (space-colour 3.8)", 0),
    ("trip_readings", None, "WC", CK6, SC, CK6N, "3.2", True, "CITED (space-colour 3.8)", 0),
    ("ColourTurn_goal", None, "PAT", TT, "GOAL", "a statement of what is open, not a theorem", "3.2", True,
     "CITED (space-colour 3.8: a goal, to restate on READ-TURN or widen to the lattice)", 0),
    ("colour_candidates", None, "PAT", CONF, NP, PPN, "3.2", True,
     "DUPLICATE (part 1 is colour_closings at the four cycles, in the census Lean's terms; part 2 is neutral_pair_closings; the SPEC routes it to space-colour, whose page does not cite it)", 0),
    ("neutral_pair_closings", None, "PAT", TC, NP, PATN, "3.2", True,
     "SPECIFIC (the occupied pair in the lowest opposite bands at s = 1; the general forms are colour_closings and circuit_closing_excludes_zero)", 0),
    # 3.3 the census verdict on K_C (card C1)
    ("UnroutedVerdict", None, "WC", PM, DF, PMN, "3.3", True, "STEP (the definition of the verdict)", 0),
    ("unrouted_no_reading_of_empty", None, "WC", PM, SC, PMN, "3.3", True,
     "ON CHAIN (2.3; the general NO-READING statement: every space with empty routing, every row, every population, the three editions)", 0),
    ("unrouted_no_reading", None, "WC", PM, SC, PMN, "3.3", True,
     "ON CHAIN (the card's form: the general statement at the four spaces the routing leaves empty; cited by pattern-flavour, pattern-gravitational-coupling, pattern-charge-coupling)", 0),
    ("colour_no_reading", None, "WC", PM, SC, PMN, "3.3", True,
     "SPECIFIC (sigma = colour: Instance of unrouted_no_reading; a call at the use site would do)", 0),
    ("alarm_iff", None, "PAT", RECON, NP, PPN, "3.3", True, "CITED (pattern-overview 3.2)", 0),
    ("CensusEd3.inventoryCounts", "inventoryCounts", "PAT", COV3, DF, PPN, "3.3", True,
     "DEFINITION (the census's numbers of ADMITTED, ALARM and NO-READING cells)", 0),
    ("CensusEd3.population_size", "population_size", "PAT", COV3, NP, PPN, "3.3", True,
     "SPECIFIC (" + RBK + ": the 1,196 rows)", 0),
    ("Census.counts_colour", "counts_colour", "PAT", COV1, NP, PPN + "; edition 1", "3.3", True,
     "SPECIFIC (unrouted_no_reading_of_empty at sigma = colour on edition 1's rows; a1: docstring 'Instance of')", 0),
    ("CensusEd2.counts_colour", "counts_colour", "PAT", COV2, NP, PPN + "; edition 2", "3.3", True,
     "SPECIFIC (the same on edition 2)", 0),
    ("CensusEd3.counts_colour", "counts_colour", "PAT", COV3, NP, PPN + "; edition 3", "3.3", True,
     "SPECIFIC (the same on edition 3)", 0),
    # 3.4 the inventory and the placement test
    ("row_counts", None, "PAT", CEN, NP, PATN + "; " + RBK, "3.4", True,
     "SPECIFIC (" + RBK + ": 110, 1,170, 109; stays with the published page)", 0),
    ("row_25_is_Q123", None, "PAT", CEN, NP, PATN + "; " + RBK, "3.4", True,
     "SPECIFIC (" + RBK + "; stays with the published page)", 0),
    # 3.5 what the observations read
    ("empty_signal", None, "PAT", RC, NP, PATN, "3.5", True, "CITED (pattern-charge 3.8)", 0),
    ("alternating_three_count", None, "PAT", AL, NP, PATN + "; the comparison's arithmetic (IMPORT side)", "3.5",
     True, "CITED (DEF C-1, CL4: comparison side; carries nothing for the theory)", 0),
    ("colour_census_goal", None, "PAT", TGT, DF, PATN, "3.5", True, "DEFINITION (the read-back's target)", 0),
    ("Pilot.Closed.colour_census_goal_closed", None, "PAT", DCL, NP, PATN + "; " + RBK, "3.5", True,
     "SPECIFIC (" + RBK + ": 1,400 points, 45 series, 876, 16, 9, 218; space-charge A.95 comes here)", 0),
    ("Pilot.MF.Check.colour_peak_points", None, "PAT", DCL, NP, PATN + "; " + RBK, "3.5", True,
     "SPECIFIC (" + RBK + ": the 16 peak points, 3455.58 to 3540.10)", 0),
    # 3.6 the room the Form has
    ("colour_fibre", None, "PAT", A, NP, PATN, "3.6", True, "CITED (space-colour 3.6)", 0),
    ("line_count_iff", None, "WC", GB2, SC, GB2N, "3.6", True, "CITED (space-colour c3)", 0),
    ("band_signed_action", None, "PAT", AL, NP, PATN, "3.6", True, "CITED (space-colour 3.6)", 0),
    ("three_harmonics", None, "PAT", AL, NP, PATN, "3.6", True,
     "CITED (space-colour; SPECIFIC there: line_count_iff at k = 3; the toy box here)", 0),
    ("k_harmonics", None, "PAT", AL, NP, PATN, "3.6", True,
     "CITED (space-colour; SPECIFIC there: line_count_iff at one reading; the toy box here)", 0),
    # 3.7 the common-neutral test
    ("factors_on_fibres", None, "PAT", AL, NP, PATN + "; its one holder is attr-standing-waves 3.8, C5", "3.7",
     True, "CITED (attr-standing-waves C5)", 0),
    ("common_neutral_no_function", None, "PAT", AL, NP, PATN, "3.7", True,
     "SPECIFIC (the n, pi0, anti-n assignment, CC-P05 UNTRACED; the general form is factors_on_fibres)", 0),
    ("collapse_keeps_of_conservation", None, "PAT", CA, NP, PATN + "; held by object-collapse", "3.7", True,
     "CITED (object-collapse; A3 item 5)", 0),
    # 3.8 the searches
    ("electric_thirds", None, "PAT", CONF, NP, PPN, "3.8", True, "CITED (CONFINE-1; space-colour 3.9)", 0),
    ("separated_electric", None, "PAT", CONF, NP, PPN, "3.8", True, "CITED (CONFINE-1; space-colour 3.9)", 0),
    # 3.9 the constants
    ("fits_shift", None, "PAT", PC, NP, PATN, "3.9", True, "CITED (space-charge 3.11; lib-anchors)", 0),
    ("Pilot.Unfixed.Constants.aC", "aC", "PAT", PC, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("Pilot.Unfixed.Constants.νC", "νC", "PAT", PC, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("Pilot.Unfixed.Constants.MC", "MC", "PAT", PC, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("Pilot.Fixes.Constants.aC_by_candidates", "aC_by_candidates", "PAT", PC, NP, PATN, "3.9", True,
     "CITED (space-colour 3.10)", 0),
    ("Pilot.Fixes.Constants.νC_by_candidates", "νC_by_candidates", "PAT", PC, NP, PATN, "3.9", True,
     "CITED (space-colour 3.10)", 0),
    ("Pilot.Fixes.Constants.MC_by_candidates", "MC_by_candidates", "PAT", PC, NP, PATN, "3.9", True,
     "CITED (space-colour 3.10)", 0),
    ("Pilot.Needed.Constants.cC_len", "cC_len", "PAT", PC, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("Pilot.Needed.Constants.cC_mode", "cC_mode", "PAT", PC, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("Pilot.Needed.Constants.cC_energy", "cC_energy", "PAT", PC, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("colour_forward_rows", None, "WC", GB2, SC, GB2N, "3.9", True, "CITED (space-colour c4)", 0),
    ("c_ranks", None, "PAT", RK, NP, PATN, "3.9", True, "CITED (space-colour 3.10)", 0),
    ("rank_no_rows", None, "PAT", RK, NP, PATN + "; its one holder is lib-anchors", "3.9", True,
     "CITED (lib-anchors)", 0),
]

POINT_TITLES = {
    "3.1": "The census and its routing",
    "3.2": "The test of one colour reading",
    "3.3": "The census verdict on K_C",
    "3.4": "The inventory and the placement test",
    "3.5": "What the observations on file read",
    "3.6": "The room the Form has",
    "3.7": "The common-neutral test",
    "3.8": "The searches",
    "3.9": "No colour constant is fixed",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[]|$)"


def root_path(root, rel):
    if root == "PAT":
        return os.path.join(PAT, rel.replace("/", os.sep))
    if root == "WC":
        return os.path.join(TR, rel.replace("/", os.sep))
    return None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0 (a ':=' of a
    'let' inside the statement is skipped); a definition or structure to the first blank line or
    docstring after it."""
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
                    if not re.match(r"\s*let\s", ln[:j]):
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
    for disp, look, root, rel, word, note, point, card, audit, which in DECLS:
        if disp in cards:
            raise SystemExit("listed twice: " + disp)
        name = look or disp
        d = {"name": disp, "look": name, "root": root, "file": rel, "word": word, "note": note,
             "point": point, "card": card, "audit": audit}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (disp, path))
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        pat = re.compile(DECL_RE % re.escape(name))
        hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
        if not hits or which >= len(hits) or (len(hits) > 1 and which is None):
            raise SystemExit("declarations of %s in %s: %d (which = %s)" % (name, rel, len(hits), which))
        if len(hits) > 1:
            print("NOTE %s: %d declarations in %s, hit %d taken (line %d)" % (name, len(hits), rel, which,
                                                                             hits[which] + 1))
        k = hits[which]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + disp)
        if root == "WC":
            d["url"] = "../../" + rel
        if root == "PAT" and not rel.startswith("particle-patterns/"):
            pub = public_copy(rel, name, kind, d["statement"], k + 1, which)
            if pub:
                d["url"] = pub
                if word == NP:
                    d["word"] = PUB
        cards[disp] = d
    return cards


_TAG_FILES = {}


def public_copy(rel, name, kind, statement, line, which):
    """The tagged public copy's address of a declaration, if the tag holds the same statement at the same
    line; otherwise None."""
    import subprocess
    if rel not in _TAG_FILES:
        r = subprocess.run(["git", "-C", PRL, "show", "%s:%s" % (PRL_TAG, rel)], capture_output=True)
        _TAG_FILES[rel] = r.stdout.decode("utf-8").replace("\r", "").split("\n") if r.returncode == 0 else None
    lines = _TAG_FILES[rel]
    if lines is None:
        return None
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) <= which:
        return None
    k = hits[which]
    if k + 1 != line or statement_of(lines, k, kind) != statement:
        return None
    return PRL_URL + rel + "#L%d" % line


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d.get("url"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
    if d.get("url"):
        return ('<a class="ll" href="%s"><code>%s</code></a>, line %d (patterns root; the same statement at the '
                'same line in the public particle-reconstruction repository, tag %s)' % (
                    E(d["url"]), E(d["file"]), d["line"], PRL_TAG))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def cid(n):
    return re.sub(r"[^A-Za-z0-9_-]", "-", n)


def main():
    cards = load_decls()
    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))
    carried = sorted(set(re.findall(r"<!--CARRY ([A-Za-z0-9_-]+)-->", text)))
    for c in carried:
        if text.count("<!--CARRY %s-->" % c) != 1:
            raise SystemExit("carried passage placed more than once: " + c)
        text = text.replace("<!--CARRY %s-->" % c, read_part("carry_%s.html" % c))
    on_disk = sorted(f[6:-5] for f in os.listdir(PARTS) if f.startswith("carry_") and f.endswith(".html"))
    if on_disk != carried:
        raise SystemExit("carried passages written but not placed: %s" % sorted(set(on_disk) - set(carried)))

    used = Counter()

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
        used[n] += 1
        return '<a href="#c-%s">its statement</a>' % E(cid(n))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->|<!--CARRY[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(cid(d["name"])), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure") and d["word"] != "GOAL":
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), pill(d["word"]), E(d["audit"])))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    os.makedirs(os.path.dirname(AUDIT), exist_ok=True)
    lines = ["| Point | Lean | Where | Status | Verdict |", "|---|---|---|---|---|"]
    verdicts = Counter()
    for d in cards.values():
        v = re.split(r" \(|;", d["audit"])[0].strip()
        verdicts[v] += 1
        lines.append("| %s | `%s` | %s:%d | %s | %s |" % (d["point"], d["name"], d["file"], d["line"], d["word"], d["audit"]))
    lines.append("")
    lines.append("Verdicts: " + ", ".join("%s %d" % kv for kv in sorted(verdicts.items())))
    with open(AUDIT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("audit verdicts:", dict(verdicts))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
