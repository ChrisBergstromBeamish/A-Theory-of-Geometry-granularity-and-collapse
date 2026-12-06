# build.py: assemble the working page particle-w.html ("The W boson") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes', force-gravity-
# overlap's and GR-Dec 3\doc3's) by BUILD-particle-w, 6 December 2026; the sources are not changed. What it does:
#   1. reads every cited Lean declaration from its own file, in one of four roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0), the local clone of the public
#      repository lean-proofs (its HEAD is gr-site-v2.26.0; Part I's general Lean), the patterns root
#      LEAN\patterns (local only, not public), or a working copy in the index repository (a checked
#      draft of another document, proved in scratch, not frozen); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; a public
#      declaration of particle-reconstruction-lean-proofs is compared with its copy in the patterns root;
#   2. checks that the sixteen census certificates of edition 3 for the W's rows stand, statement for statement and
#      line for line, in editions 1 and 2, and that the rest-energy band of both rows is the same in the three;
#   3. tallies the seven mode certificates of the W+ (charge and baryon balance) and stops if the tally is not the
#      one the page prints; reads the census edition 5 rows CEN-0004 and CEN-0005 and stops if a value the page
#      prints is not the row's; reads the listing's text layer and stops if a value the page prints is not there;
#   4. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's table;
#   5. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   6. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line at its release tag; one of the patterns
#                    root is printed as code with a dashed frame; one of a working copy links to that copy;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{T:cN}}    a card of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   7. joins the parts into the one HTML file; writes the tallies to ..\reviews\BUILD-particle-w_work\census_numbers.txt.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import csv
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\particle-w
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-w.html")
WORK = os.path.join(ART, "reviews", "BUILD-particle-w_work")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRP = r"SITES\lean-proofs"
GRP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/"
PAT = r"LEAN\patterns"
CENSUS = os.path.join(PAT, "quarks", "evidence", "census-ed5", "census.csv")
LISTING = os.path.join(PAT, "quarks", "evidence", "census-ed2", "work", "text", "rpp2026-list-w-boson.pdf.txt")
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", NP: "np", "TO COME": "tc", SC: "sc", GAP: "tc"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
MODES = PP_DIR + "CompositionEd3/Modes01.lean"
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
RE = "internal-wave-speed/InternalWaveSpeed/RestEnergy.lean"
ATONCE = "general-relativity/Proofs/General/AtOnce.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"
COL = "../pattern-colour/codex_draft/PatternMath.lean"
ASW = "../attr-standing-waves/codex_draft/AttrStandingWaves.lean"


def X(key, name, root, rel, word, note, point, cls, goal=None):
    return (key, name, root, rel, word, note, point, cls, goal)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


MODE_IDS = ["1", "2", "5", "7", "8", "10", "12"]


def MODE(n):
    name = "mode_S043_%s" % n
    return X(name, name, "PAT", MODES, NP,
             "a constraint check of collapse-decay D-6 on the listing's mode S043.%s of the W+ (census edition 3)" % n,
             "3.5", "K")


# key, name, root, file, status, note, point, class, goal or None
#   class: G general; S specific (a read-back of listed data); K an instance by observation (a census certificate or
#   check: a constraint at its labels); I an instance of a general statement; D a definition; call: held elsewhere,
#   called here; GAP a general statement drafted with named gaps.
DECLS = [
    # 3.1 the observed whole and its census rows
    X("Certifies", "Certifies", "PAT", PP_DIR + "Reconciliation.lean", DF,
      "a passing cell needs a reading; an empty list has its own certificate", "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held for the series at pattern-overview 3.2", "3.1", "call"),
    X("admitted_every_observed", "admitted_every_observed", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
] + [CERT(r, s) for r in ("r0004", "r0005")
     for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver", "sector")] + [
    X("unrouted_no_reading_of_empty", "unrouted_no_reading_of_empty", "WC", COL, SC,
      "pattern-colour C1, the general statement: every space whose routing is empty, every row", "3.1", "call"),
    X("unrouted_no_reading", "unrouted_no_reading", "WC", COL, SC,
      "pattern-colour C1 at the four spaces the census routes nothing to", "3.1", "call"),
    X("spin:r0004", "r0004", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "a read-back of the W+ row's spin cell at edition 3's labels", "3.1", "S"),
    X("spin:r0005", "r0005", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "a read-back of the W- row's spin cell at edition 3's labels", "3.1", "S"),
    X("row0004", "row0004", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "a read-back of the W+ row's composition tests", "3.1", "S"),
    X("row0005", "row0005", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "a read-back of the W- row's composition tests", "3.1", "S"),
    X("w0004", "w0004", "PAT", PP_DIR + "CompositionEd3/Values.lean", DF, "the W+ row as an operand", "3.1", "D"),
    X("w0005", "w0005", "PAT", PP_DIR + "CompositionEd3/Values.lean", DF, "the W- row as an operand", "3.1", "D"),
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its joint, inventory and bindings gaps", "3.1", "GAP"),
    # 3.2 electric
    X("lattice_iff", "lattice_iff", "PAT", PP_DIR + "Images.lean", NP, "every rational q", "3.2", "G"),
    X("electric_return", "electric_return", "PAT", PP_DIR + "Images.lean", NP,
      "every rational q: admitted exactly when the electric return multiplier is 1", "3.2", "G"),
    X("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP,
      "a wave on the trips exists exactly when the whole-turn test passes", "3.2", "call"),
    X("wave_exists_iff_int", "wave_exists_iff_int", "PUB", TWT, PP, "for s ≠ 0: exactly when J/s is an integer",
      "3.2", "call"),
    X("electric_energy_bound", "electric_energy_bound", "PUB", "Patterns/Analysis/Electric.lean", PP,
      "every finite-energy modal state: E_Q ≥ ω₁|J_Q|", "3.2", "G"),
    # 3.3 spin
    X("spin_projection", "spin_projection", "PAT", PP_DIR + "Images.lean", NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "G"),
    # 3.4 rest energy, width, survival
    X("signed_binding", "signed_binding", "PUB", RE, PP, "every D and every store energies: one binding b", "3.4", "G"),
    X("zero_mixed_derivative", "zero_mixed_derivative", "PUB", "Patterns/Analysis/Receivers.lean", PP,
      "every index set, every s ≠ t and every point: separate laws (object-geometry 3.5, GEO-X-9)", "3.4", "call"),
    X("survival_product", "survival_product", "WC", DEC, SC,
      "collapse-decay D-1: every real sequence of shares p_k", "3.4", "call"),
    X("rate_anchor", "rate_anchor", "WC", DEC, SC,
      "collapse-decay a5: the Poisson instance (one share at every collapse and a Poisson number of collapses, "
      "both UNTRACED); a mean fixes the product r p only", "3.4", "I"),
    # 3.5 decays
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT)", "3.5", "call"),
    X("decay_totals_of_conservation", "decay_totals_of_conservation", "WC", DEC, SC,
      "collapse-decay D-6: every grouping, every conserved reading, every roll from the parent's own wave", "3.5",
      "call"),
    X("energy_closed", "energy_closed", "WC", DEC, SC,
      "collapse-decay 3.7: a passing option whose daughters' summed reading exceeds the parent's is unoccupied", "3.5",
      "call"),
    X("channel_shares", "channel_shares", "WC", DEC, SC,
      "collapse-decay D-8: every survival sequence and every finite set of channels", "3.5", "call"),
] + [MODE(n) for n in MODE_IDS] + [
    # 3.6 the two signs
    X("reverse", "reverse", "PAT", PP_DIR + "Reversal.lean", DF, "AS-E02's product on the seven spaces (attr-antiparticle C1)",
      "3.6", "D"),
    X("twice", "twice", "PAT", PP_DIR + "Reversal.lean", NP, "every whole, every colour and flavour action: 𝒞 twice is the identity",
      "3.6", "call"),
    X("charge_odd", "charge_odd", "PAT", PP_DIR + "Reversal.lean", NP, "every whole: Q(𝒞w) = −Q(w)", "3.6", "call"),
    X("stores_even", "stores_even", "PAT", PP_DIR + "Reversal.lean", NP, "every whole, every store: its energy kept",
      "3.6", "call"),
    X("pair_0004_0005", "pair_0004_0005", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "the pair comparison of the two rows at edition 3's labels", "3.6", "K"),
    # 3.7 carrier
    X("at_once_from_energy", "at_once_from_energy", "GRP", ATONCE, PP,
      "Document 5, Theorem A (reviewed, REV-11); Part I's general Lean", "3.7", "call"),
    X("delayed_law_breaks_energy", "delayed_law_breaks_energy", "GRP", ATONCE, PP,
      "Document 5, Theorem B on H1 (a HYPOTHESIS) and U (reviewed, REV-11)", "3.7", "call"),
    # 3.8 no new space, the constants
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.8", "call"),
    X("existing_readings_carry_iff", "existing_readings_carry_iff", "WC", ASW, SC,
      "attr-standing-waves C5: every set of preparations, every existing reading R and every new reading Y", "3.8",
      "call"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "w_instance"),
    "c2": ("THE W AND Z REST ENERGIES (held here, a stub)", "wz_rest_energies"),
    "c3": ("HELD ELSEWHERE: X-1, X-2, D-5", None),
}

POINT_TITLES = {
    "3.1": "What is observed, and the census rows",
    "3.2": "Electric charge",
    "3.3": "Spin",
    "3.4": "Rest energy, width, survival",
    "3.5": "Decays",
    "3.6": "The two signs",
    "3.7": "Carrier",
    "3.8": "No other cells; no new space",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC (a read-back of listed data)",
             "K": "INSTANCE (a census certificate or check: a constraint at its labels)",
             "I": "INSTANCE of a general statement (the Poisson instance)", "D": "DEFINITION",
             "call": "called (held elsewhere)", "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

# Values the page prints from census edition 5, each read from its row by this build (row, field).
CENSUS_ON_PAGE = [
    ("CEN-0004", "name"), ("CEN-0005", "name"),
    ("CEN-0004", "charge_label"), ("CEN-0005", "charge_label"),
    ("CEN-0004", "charge_status_quote"),
    ("CEN-0004", "J_label"), ("CEN-0004", "J_label_ed4"), ("CEN-0004", "J_status_note"),
    ("CEN-0004", "J_ew_free_route"), ("CEN-0005", "J_ew_free_route"),
    ("CEN-0004", "J_source_decision"),
    ("CEN-0004", "rest_energy_value"), ("CEN-0004", "rest_energy_error_plus"), ("CEN-0004", "rest_energy_unit"),
    ("CEN-0004", "rest_energy_value_type_meaning"), ("CEN-0004", "rest_energy_comment"),
    ("CEN-0004", "rest_energy_label"), ("CEN-0004", "rest_energy_node_measurements"),
    ("CEN-0004", "width_value"), ("CEN-0004", "width_error_plus"), ("CEN-0004", "width_scale_factor"),
    ("CEN-0004", "width_value_type_meaning"), ("CEN-0004", "width_node_measurements"),
    ("CEN-0004", "lifetime_class"), ("CEN-0004", "rest_energy_selection"),
    ("CEN-0004", "baryon_number_source"), ("CEN-0004", "flavour_source"),
    ("CEN-0004", "rest_energy_node"), ("CEN-0004", "width_node"),
]
# Values the page prints from the listing's text layer (each a pattern that must be found there).
LISTING_ON_PAGE = [
    r"80\.3625 ±\s+0\.0077 OUR EVALUATION",
    r"80\.4335± 0\.0064 ± 0\.0069",
    r"− 0\.029± 0\.028 OUR AVERAGE",
    r"− 0\.029± 0\.013 ± 0\.025",
    r"− 0\.19 ± 0\.58",
    r"2\.14 ± 0\.05 OUR AVERAGE Error includes scale factor of 1\.7",
    r"2\.195 ± 0\.083 GeV",
    r"2\.046 ± 0\.049 GeV",
    r"2\.202± 0\.032 ± 0\.034",
    r"\[a\] \(10\.86± 0\.09\) %",
    r"\(10\.71± 0\.16\) %",
    r"\(10\.63± 0\.15\) %",
    r"\(11\.38± 0\.21\) %",
    r"\(67\.41± 0\.27\) %",
    r"1\.000 ± 0\.004 OUR AVERAGE",
    r"1\.003± 0\.020 OUR AVERAGE\s+Error includes scale factor of 1\.5",
    r"1\.002± 0\.020 OUR AVERAGE\s+Error includes scale\s+factor of 2\.0",
    r"3\.23M W −",
    r"2\.49M W − → e− νe",
]

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
    base = {"PUB": PUB, "GRP": GRP, "PAT": PAT}[root]
    return os.path.join(base, rel.replace("/", os.sep))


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
                    if re.match(r"\s*let\s", ln) and ":=" not in ln[:j]:
                        j += 2
                        continue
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
                      or re.match(r"(?:instance|theorem|lemma|def|abbrev|structure|noncomputable|end)\b", ln)):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(path, name):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, path, len(hits)))
    k = hits[0]
    kind = pat.match(lines[k]).group(1)
    return k + 1, kind, statement_of(lines, k, kind)


def load_decls():
    cards, drift = {}, []
    for key, name, root, rel, word, note, point, cls, goal in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "cls": cls, "line": line, "kind": kind, "statement": st, "goal": None}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local) and find_decl(local, name)[2] != st:
                drift.append(key)
        if root == "GRP":
            d["url"] = GRP_URL + rel + "#L%d" % line
        cards[key] = d
    return cards, drift


def census_same(cards):
    """The sixteen certificates of edition 3 against editions 1 and 2: same statement, same line; the band too."""
    bad = []
    for d in cards.values():
        if d["cls"] != "K" or not d["name"].startswith("r000"):
            continue
        for rel in EDS_OTHER:
            line, _k, st = find_decl(os.path.join(PAT, rel.replace("/", os.sep)), d["name"])
            if st != d["statement"] or line != d["line"]:
                bad.append("%s in %s" % (d["name"], rel))
    for rel in [ED3] + EDS_OTHER:
        with open(os.path.join(PAT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
            n = fh.read().count(".band (401774 / 5) (401851 / 5)")
        if n != 2:
            bad.append("the W's band in %s: %d rows" % (rel, n))
    return bad


def mode_tally(cards):
    """Charge and baryon balance of the seven mode certificates, read from their statements."""
    charge, baryon = Counter(), Counter()
    for n in MODE_IDS:
        st = cards["mode_S043_%s" % n]["statement"]
        m = re.search(r"v0 = ⟨\.(\w+), \.(\w+),", st)
        if not m:
            raise SystemExit("cannot read the balance of mode_S043_%s" % n)
        charge[m.group(1)] += 1
        baryon[m.group(2)] += 1
        if "alarm" in st.split("v0 =")[1].split(":=")[0]:
            raise SystemExit("an alarm in mode_S043_%s" % n)
    want_c, want_b = {"noReading": 7}, {"admitted": 3, "noReading": 4}
    if dict(charge) != want_c or dict(baryon) != want_b:
        raise SystemExit("mode tally differs from the page: charge %s, baryon %s" % (dict(charge), dict(baryon)))
    return charge, baryon


def census_values(page_text):
    with open(CENSUS, encoding="utf-8", newline="") as fh:
        rows = {r["census_id"]: r for r in csv.DictReader(fh)}
    missing = []
    for rid, field in CENSUS_ON_PAGE:
        v = rows[rid][field]
        if not v or v not in page_text:
            missing.append("%s %s = %r" % (rid, field, v))
    return missing


def listing_values():
    with open(LISTING, encoding="utf-8") as fh:
        t = fh.read()
    return [p for p in LISTING_ON_PAGE if not re.search(p, t)]


def lines_code(st):
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "GRP":
        return '<a class="llg" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "GRP":
        return ('<a class="llg" href="%s"><code>%s</code>, line %d</a> (lean-proofs at gr-site-v2.26.0)'
                % (E(d["url"]), E(d["file"]), d["line"]))
    if d["root"] == "WC":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (a checked draft in the index repository, '
                'proved in scratch, not frozen)' % (E(d["file"]), E(d["file"][3:]), d["line"]))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
    csame = census_same(cards)
    if csame:
        raise SystemExit("census certificates differ between editions: " + ", ".join(csame))
    charge, baryon = mode_tally(cards)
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

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        short, lean = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        return '<a class="tcl" href="#card-%s">%s (%s)</a> %s' % (n, lab, n, pill("TO COME"))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        return '<a class="d6" href="%s">%s</a>' % (E(D6_URL + ("#" + anchor if anchor else "")), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            body = '<pre class="src">%s</pre>' % lines_code(d["statement"])
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p>%s</div>'
                          % (E(d["key"].replace(":", "-")), E(d["name"]), kindw, pill(d["word"]),
                             E(GATE_WORD[d["cls"]]), note, where(d), body))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d["kind"] in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(GATE_WORD[d["cls"]]),
                       E(d["note"]) if d["note"] else ""))
    tc_rows = []
    for n, (short, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td><td>%s</td></tr>'
                       % (E(n), E(n), lab, E(short), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    text = text.replace("<!--NDEFS-->", str(sum(1 for d in cards.values() if d["kind"] in ("def", "abbrev", "structure"))))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    plain = html.unescape(re.sub(r"<[^>]+>", " ", text))
    plain = re.sub(r"\s+", " ", plain)
    miss = census_values(plain)
    if miss:
        raise SystemExit("census values printed on the page not found there:\n  " + "\n  ".join(miss))
    lmiss = listing_values()
    if lmiss:
        raise SystemExit("listing values not found in the text layer: " + ", ".join(lmiss))

    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.makedirs(WORK, exist_ok=True)
    with open(os.path.join(WORK, "census_numbers.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("Tallied by tools/build.py from CompositionEd3/Modes01.lean (the W+'s seven mode certificates):\n")
        for n in MODE_IDS:
            st = cards["mode_S043_%s" % n]["statement"]
            m = re.search(r"v0 = ⟨\.(\w+), \.(\w+),", st)
            fh.write("  mode_S043_%s line %d: charge %s, baryon %s\n" % (n, cards["mode_S043_%s" % n]["line"],
                                                                      m.group(1), m.group(2)))
        fh.write("charge balance: %s; baryon balance: %s; alarms: 0\n" % (dict(charge), dict(baryon)))
        fh.write("census edition 5 values printed on the page, each found in its row: %d\n" % len(CENSUS_ON_PAGE))
        fh.write("listing values printed on the page, each found in the text layer: %d\n" % len(LISTING_ON_PAGE))
        fh.write("the W's rest-energy band [401774/5, 401851/5] MeV in editions 1, 2 and 3: both rows\n")
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("census certificates: edition 3's sixteen stand unchanged in editions 1 and 2; the band in all three")
    print("mode certificates: charge", dict(charge), "baryon", dict(baryon))
    print("census values found:", len(CENSUS_ON_PAGE), "listing values found:", len(LISTING_ON_PAGE))
    print("cards to come cited:", dict(tc_used))
    print("statements that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
