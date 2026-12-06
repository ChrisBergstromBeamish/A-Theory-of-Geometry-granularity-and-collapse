# build.py: assemble the working page unify-strong.html ("The complete quantum theory of the strong nuclear
# force") from ..\parts\. Adapted by BUILD-unify-strong (wave 5, 6 December 2026) from
# TR\docs\geometry-baryon-constraints\tools\build.py (itself from quark-attributes' and force-gravity-overlap's
# copies of GR-Dec 3\doc3\tools\build.py); no source is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (tag v1.2.0, its HEAD); the patterns root LEAN\patterns
#      (local only, not public); or a file of the index repository (TR\...: drafts compiled and independently
#      checked, a derivation's scratch Lean, or a frozen core). It finds the line and copies the statement
#      (from the keyword to the ":=" that opens the proof; a "let x :=" line inside a statement is kept) character
#      for character; for a public declaration it also checks that the patterns root holds the same statement;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status, their class and their verdict for the Lean audit;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                     an index-repository file links to that file (class "wc");
#                     one of the patterns root is printed as code with a dashed frame (not public);
#        {{LS:name}}  the same, followed by its status word;   {{S:name}} the status word alone;
#        {{C:name}}   a link to its statement in Appendix C;
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import datetime
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\unify-strong
TR = os.path.dirname(os.path.dirname(ART))       # TR
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "unify-strong.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "sc",
        "PLACED, NOT PUBLIC": "pl", "FROZEN, PROOF TO PLACE": "fz"}

CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
CONF = "particle-patterns/ParticlePatterns/Confinement.lean"
ALG = "Patterns/Finite/Algebra.lean"
ROS = "Patterns/Finite/Roster.lean"
UPC = "quarks/Quarks/Up/Colour.lean"
CDD = "docs/collapse-decay/codex_draft/CollapseDecay.lean"
ASW = "docs/attr-standing-waves/codex_draft/AttrStandingWaves.lean"
APT = "docs/geometry-where-when-what/derive/scripts/DeriveApart.lean"
PP, NP, SC, PL, FZ = ("PROVED, PUBLIC", "PROVED, NOT PUBLIC", "PROVED IN SCRATCH", "PLACED, NOT PUBLIC",
                      "FROZEN, PROOF TO PLACE")
# name -> (root, file, status, holder and note, point, card in Appendix C?, class, verdict for the Lean audit)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only); TRS: the index repository.
#   class: call (held elsewhere, called), I (an instance of a general statement), C (a constraint check).
#   verdict (BUILD_COMMON_v2, addition 1, by reading): ON CHAIN, STEP, DUPLICATE, SPECIFIC, UNUSED; this page
#   holds none of them, so each verdict is said of the statement's use on this page, with its holder named.
DECLS = [
    # 3.1 the force inside one particle (Part A, held by force-strong-overlap; cited)
    ("positive_odds_iff", "PAT", CFO + "DefinedOptions.lean", NP, "the one odds (settled); force-strong-overlap 3.4 (iii)", "3.1", True, "call", "ON CHAIN (2.1, 2.3, 2.5)"),
    ("surviving_odds_sum_one", "PAT", CFO + "DefinedOptions.lean", NP, "the passing options' odds add to one", "3.1", True, "call", "ON CHAIN (2.1)"),
    ("separated_electric", "PAT", CONF, NP, "force-strong-overlap 3.4 (i); general form: domain_tests_general's first equivalence", "3.1", True, "I", "SPECIFIC (Fin 7, the thirds, s = 1); general form domain_tests_general"),
    ("centre_smul", "TRS", APT, SC, "geometry-where-when-what's DERIVE-APART 3.3 (b), checked AGREE; force-strong-overlap 3.5", "3.1", True, "call", "ON CHAIN (2.1, 2.6)"),
    ("distinct_own", "TRS", "freeze_cores/Round3_ApartCore.lean", FZ, "AP-1 (b), frozen in round 3; centre_smul's contrapositive", "3.1", True, "call", "ON CHAIN (2.6, the distance branch)"),
    ("free_colour", "PAT", "forces/Forces/ElectricDistance.lean", NP, "its proof is hasDerivAt_const: it states only what the C-loop premise gives", "3.1", True, "call", "DUPLICATE (free_separation_work carries the same at the same strength)"),
    ("free_separation_work", "PUB", UPC, PP, "on the C-loop premise (UNTRACED); force-strong-overlap 3.4 (iv)", "3.1", True, "call", "ON CHAIN (2.1, 2.8)"),
    ("free_separation_closed", "PUB", UPC, PP, "the target closed by free_separation_work", "3.1", True, "call", "DUPLICATE (free_separation_work)"),
    # 3.2 the hadron as one standing wave
    ("wave_exists_iff_wholeTurn", "PUB", CFO + "TripsWholeTurn.lean", PP, "the standing-wave axiom's theorem (K1)", "3.2", True, "call", "ON CHAIN (2.2, 2.3)"),
    ("eps_add", "PUB", ALG, PP, "the electric instance of S-3; reviewed", "3.2", True, "I", "SPECIFIC (K_Q); an instance of S-3 (Mathlib, R403)"),
    ("complete_cancellation", "PUB", UPC, PP, "the colour instance of S-3", "3.2", True, "I", "SPECIFIC (K_C); an instance of S-3 (Mathlib, R403)"),
    ("spin_sectors", "PAT", CONF, NP, "CONFINE-1's spin row: a share keeps its whole's sectors", "3.2", True, "call", "ON CHAIN (2.2)"),
    ("spin_third", "PAT", CONF, NP, "the thirds of one spin wave", "3.2", True, "I", "SPECIFIC (r = 1/3); instance of spin_action and of S-3"),
    ("classified_residual", "PUB", ROS, PP, "a kernel check on the 41 classified names; held by geometry-baryon-constraints", "3.2", True, "C", "SPECIFIC (a constraint check on listed assignments; no claim rests on it)"),
    # 3.3 which combinations stand alone
    ("wholeTurn_iff", "PUB", CFO + "Admission.lean", PP, "Granularity's whole values Q = n s", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("electric_thirds", "PAT", CONF, NP, "an instance of wholeTurn_iff at s = 1 with net_count_integrality", "3.3", True, "I", "SPECIFIC (the thirds, s = 1); one line from wholeTurn_iff with net_count_integrality"),
    ("net_count_integrality", "PAT", "particle-patterns/ParticlePatterns/Composition.lean", NP, "quark-attributes': the one holder of the triality statement", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("lone_share_iff", "PAT", "particle-patterns/ParticlePatterns/QuarkReading.lean", NP, "quark-attributes C3", "3.3", True, "I", "DUPLICATE (electric_thirds' first part at n = 2m)"),
    ("domain_tests_general", "TRS", ASW, SC, "attr-standing-waves C3, held there (register R264)", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("seven_returns", "PAT", CONF, NP, "CONFINE-1", "3.3", True, "I", "SPECIFIC (Fin 7); general form domain_tests_general"),
    ("joint_support", "PAT", CONF, NP, "CONFINE-1", "3.3", True, "I", "SPECIFIC (Fin 7, the thirds); general form domain_tests_general's joint-only part"),
    ("colour_line_sign", "PUB", CFO + "DomainWaves.lean", PP, "every real line m", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("electric_colour_joint_only", "PUB", CFO + "DomainWaves.lean", PP, "an instance of domain_tests_general", "3.3", True, "I", "SPECIFIC (Fin 7); instance of domain_tests_general"),
    ("spin_action", "PAT", CONF, NP, "CONFINE-1's spin row", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("scalar_branch", "PAT", CONF, NP, "CONFINE-1's spin row: the bounded scalar", "3.3", True, "call", "ON CHAIN (2.3, the spin row)"),
    ("scaled_cycle", "PAT", CONF, NP, "CONFINE-1: a local cycle after amplitude scaling", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("circle_candidates", "PAT", CONF, NP, "CONFINE-1: inertia, gravitational coupling, charge coupling rows", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("flavour_candidate", "PAT", CONF, NP, "CONFINE-1's flavour row; quark-attributes C5", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("colour_candidates", "PAT", CONF, NP, "CONFINE-1's colour row", "3.3", True, "call", "DUPLICATE candidate (its first part: colour_closings with the cycle actions; to confirm in the minimum-chain audit)"),
    ("colour_closings", "PUB", CFO + "TripsColour.lean", PP, "space-colour 3.8", "3.3", True, "call", "ON CHAIN (2.3)"),
    ("neutral_pair_closings", "PUB", CFO + "TripsColour.lean", PP, "one occupied neutral pair: a control", "3.3", True, "I", "SPECIFIC (one neutral pair)"),
    ("select_form_colour", "PAT", "Patterns/Round2/SpaceColour.lean", PL, "space-colour c6 (i), (ii): card B-2's holder", "3.3", True, "call", "ON CHAIN (2.3, via B-2 at space-colour)"),
    ("colour_J_power", "PUB", "Patterns/Analysis/Variation.lean", PP, "space-colour 3.4: the colour reading with no drive", "3.3", True, "call", "STEP (space-colour's chain; used here only for 2.3's kept reading)"),
    ("search_yield", "PAT", CONF, NP, "CONFINE-1: what an empty search channel shows", "3.3", True, "call", "ON CHAIN (2.3, reading OC-6)"),
    # 3.5 formation, scattering and breakup
    ("one_or_several", "PAT", CFO + "Decay.lean", NP, "central result 10's types; geometry-where-when-what 3.4", "3.5", True, "call", "ON CHAIN (2.5)"),
    ("collapse_keeps_of_conservation", "PAT", CFO + "ConservationAxiom.lean", NP, "A3 item 5 in every collapse", "3.5", True, "call", "ON CHAIN (2.5)"),
    ("decay_totals_of_conservation", "TRS", CDD, SC, "collapse-decay D-6, held there", "3.5", True, "call", "ON CHAIN (2.5)"),
    ("stable_iff_no_separating_option", "TRS", CDD, SC, "collapse-decay D-2 (ii), held there", "3.5", True, "call", "ON CHAIN (2.5)"),
    ("survival_product", "TRS", CDD, SC, "collapse-decay D-1, held there", "3.5", True, "call", "ON CHAIN (2.5)"),
    # 3.7 colour exchanges
    ("no_overlap_no_force", "PAT", "forces/Forces/Shared/CollapseOffset.lean", NP, "F-9's carrier (a symmetric wave, a uniform factor)", "3.7", True, "call", "SPECIFIC (a symmetric wave); general form: offset zero exactly where the factor is constant (register R229, at force-gravity-overlap)"),
]
# The CONFINE-1 theorems state named targets; their statements are these definitions (printed in Appendix C).
CT = "particle-patterns/ParticlePatterns/UnifiedTargets/Confinement.lean"
DF = "DEFINITION"
for _name, _point in [("separatedElectric", "3.1"), ("spinSectors", "3.2"), ("spinThird", "3.2"),
                      ("electricThirds", "3.3"), ("sevenReturns", "3.3"), ("jointSupport", "3.3"),
                      ("packetTest", "3.3"), ("spinAction", "3.3"), ("scalarBranch", "3.3"),
                      ("scaledCycle", "3.3"), ("circleCandidates", "3.3"), ("flavourCandidate", "3.3"),
                      ("colourCandidates", "3.3"), ("searchYield", "3.3")]:
    DECLS.append((_name, "PAT", CT, DF, "the statement of the CONFINE-1 theorem of that name", _point, True,
                  "call", ""))
DECL_ROWS = {d[0]: d for d in DECLS}

POINT_TITLES = {
    "3.1": "The force inside one particle (cited from force-strong-overlap)",
    "3.2": "The hadron as one standing wave",
    "3.3": "Which combinations stand alone",
    "3.5": "Formation, scattering and breakup",
    "3.7": "Colour exchanges",
}
GATE_WORD = {"I": "INSTANCE", "C": "CONSTRAINT CHECK", "call": "called (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    base = {"PUB": PUB, "PAT": PAT, "TRS": TR}[root]
    return os.path.join(base, rel.replace("/", os.sep))


def page_rel(rel):
    """A TR-relative path as a link relative to this page (TR\\docs\\unify-strong\\)."""
    return "../../" + rel


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0 (a line that
    starts with 'let ' keeps its ':='); a definition to the first blank line or docstring after it."""
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            is_let = ln.lstrip().startswith("let ")
            while j < len(ln):
                ch = ln[j]
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth -= 1
                elif ln.startswith(":=", j) and depth == 0 and not is_let:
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
    for name, root, rel, word, note, point, card, cls, verdict in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card,
             "cls": cls, "verdict": verdict, "line": line, "kind": kind, "statement": st}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local):
                _l2, _k2, st2 = find_decl(local, name)
                if st2 != st:
                    drift.append(name)
        cards[name] = d
    return cards, drift


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "TRS":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(page_rel(d["file"])), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "TRS":
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)'
                % (E(page_rel(d["file"])), E(d["file"]), d["line"]))
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

    built = datetime.datetime.now().strftime("%A %d %B %Y, %H:%M PST").replace(" 0", " ")
    text = text.replace("{{BUILT}}", built)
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
        used[n] += 1
        return pill(cards[n]["word"])

    def rep_c(m):
        n = m.group(1).strip()
        if n not in cards or not cards[n]["card"]:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        return '<a href="#c-%s">the statement <code>%s</code></a>' % (E(n), E(n))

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
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in ["3.1", "3.2", "3.3", "3.5", "3.7"]:
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(d["name"]), E(d["name"]), kindw, pill(d["word"]), E(GATE_WORD[d["cls"]]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    rows = []
    for d in cards.values():
        if d["kind"] in ("def", "abbrev", "structure"):
            continue
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), E(GATE_WORD[d["cls"]]),
                       E(d["note"]) if d["note"] else ""))
    audit = []
    for d in cards.values():
        if d["kind"] in ("def", "abbrev", "structure"):
            continue
        audit.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                     % (E(d["point"]), link(d), pill(d["word"]), E(d["verdict"])))
    text = (text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
            .replace("<!--AUDITTABLE-->", "\n".join(audit)))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    thms = [d for d in cards.values() if d["kind"] not in ("def", "abbrev", "structure")]
    verdicts = Counter(d["verdict"].split(" (")[0].replace(" candidate", "") for d in thms)
    text = text.replace("<!--NDECL-->", str(len(thms)))
    text = text.replace("<!--NVERDICTS-->", "; ".join("%s %d" % (k, v) for k, v in sorted(verdicts.items())))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|AUDITTABLE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("verdicts", dict(verdicts))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
