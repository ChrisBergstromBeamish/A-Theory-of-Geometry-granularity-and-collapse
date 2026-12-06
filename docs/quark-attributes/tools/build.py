# build.py: assemble the working page quark-attributes.html ("The fundamental attributes of quarks") from
# ..\parts\. Adapted from TR\docs\force-gravity-overlap\tools\build.py (itself from GR-Dec 3\doc3\tools\build.py)
# by BUILD-quark-attributes, 6 December 2026; neither source is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (release v1.2.0, which is its HEAD), or the patterns root
#      LEAN\patterns (local only, not public); finds its line; copies its statement (from the
#      keyword to the ":=" that opens the proof, or a definition whole) character for character; for a public
#      declaration it also checks that the patterns root holds the same statement (drift is reported);
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class in the gate table of the SPEC;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                     one of the patterns root is printed as code with a dashed frame (not public);
#        {{LS:name}}  the same, followed by its status word;   {{S:name}} the status word alone;
#        {{C:name}}   a link to its statement in Appendix C;
#        {{T:cN}}     a card of this document still to come (its card in Section 4);
#        {{F:path|line|text}}  a link to a line of a public file (a namespace or a declaration there);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\quark-attributes
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "quark-attributes.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "TO COME": "tc"}

CP = "particle-patterns/ParticlePatterns/Composition.lean"
QR = "particle-patterns/ParticlePatterns/QuarkReading.lean"
SC = "particle-patterns/ParticlePatterns/SpinComposition.lean"
CF = "particle-patterns/ParticlePatterns/Confinement.lean"
CFT = "particle-patterns/ParticlePatterns/UnifiedTargets/Confinement.lean"
ALG = "Patterns/Finite/Algebra.lean"
ROS = "Patterns/Finite/Roster.lean"
UPS = "quarks/Quarks/Up/Spin.lean"
ADM = "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean"
PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
# name -> (root, file, status, note, point, card in Appendix C?, class in the SPEC's gate table)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only).
#   class: G general held here; G' a second copy of a statement held elsewhere; S specific; I instance;
#   T toy calculation; C constraint check; -> cited at its holder; call: a theorem this page calls (held elsewhere).
DECLS = [
    # 3.3 the decision on a new space
    ("factors_on_fibres", "PUB", ALG, PP, "the statement of attr-standing-waves C5; held there", "3.3", True, "call"),
    # 3.4 the thirds by two routes
    ("two_and_one", "PAT", "quarks/Quarks/Down/Wholes.lean", NP, "quark-down's route A, general in p, n", "3.4", True, "call"),
    ("nucleon_inverse", "PUB", ALG, PP, "an instance of two_and_one at the nucleons' anchors", "3.4", True, "I"),
    ("real_nucleon_inverse", "PAT", CP, NP, "an instance of two_and_one at the nucleons' anchors", "3.4", True, "I"),
    ("delta_share_identity", "PUB", ALG, PP, "the algebra of every position on H-ADD", "3.4", True, "G"),
    ("charge_at_position", "PAT", CP, NP, "every N, k <= N, on H-ADD", "3.4", True, "G"),
    ("delta_exhaustion", "PUB", ALG, PP, "fixed to the Delta quartet's charges; an instance of quark-down's c2", "3.4", True, "S"),
    ("real_delta_inverse", "PAT", CP, NP, "fixed to the Delta quartet's charges; an instance of quark-down's c2", "3.4", True, "S"),
    ("delta_and_tests", "PAT", CP, NP, "fixed to the Delta quartet's charges", "3.4", True, "S"),
    ("share_from_delta", "PAT", CP, NP, "fixed to the Delta quartet's charges", "3.4", True, "S"),
    ("three_share_contents", "PAT", QR, NP, "an instance of charge_at_position at N = 3", "3.4", True, "I"),
    ("reading_charges_consistent", "PAT", QR, NP, "a bundle: its general conjuncts are cited, never the bundle", "3.4", True, "S"),
    ("pion_relations", "PUB", ALG, PP, "every u, d on H-ADD", "3.4", True, "G"),
    ("antiproton_closure", "PUB", ALG, PP, "an instance of c4 at the proton's anchor", "3.4", True, "I"),
    ("difference_alone_counterexample", "PUB", ALG, PP, "a counterexample at a chosen pair; c4 (ii) owes its general form", "3.4", True, "S"),
    ("difference_alone_value", "PUB", ALG, PP, "a toy calculation (listed to the author)", "3.4", True, "T"),
    ("signed_images", "PAT", CP, NP, "an instance of c8 (whole_charge_range) at three choices of (p, q)", "3.4", True, "I"),
    ("bottom_share_family_goal", "PUB", "Patterns/Finite/Targets.lean", DF, "the bottom's general family goal; rho is quark-bottom's", "3.4", True, "call"),
    ("bottomFamily", "PAT", "Pilot/Pages/InternalSpaces/Electric/E1/Targets.lean", DF, "an instance of bottom_share_family_goal", "3.4", True, "I"),
    # 3.5 composition
    ("net_count_integrality", "PAT", CP, NP, "the series' one holder of the triality statement (c2)", "3.5", True, "G"),
    ("net_counts", "PAT", CP, NP, "the inversion of 3Q = 2u - d, 3B = u + d", "3.5", True, "G"),
    ("WholeTurn", "PUB", ADM, DF, "the whole-turn test of the standing-wave axiom", "3.5", True, "call"),
    ("wholeTurn_iff", "PUB", ADM, PP, "", "3.5", True, "call"),
    ("electric_thirds", "PAT", CF, NP, "CONFINE-1; cited", "3.5", True, "call"),
    ("unit_ratio_turns", "PAT", CF, NP, "CONFINE-1; cited", "3.5", True, "call"),
    ("separated_electric", "PAT", CF, NP, "CONFINE-1; cited (its general form: attr-standing-waves C3)", "3.5", True, "call"),
    ("joint_support", "PAT", CF, NP, "CONFINE-1; cited", "3.5", True, "call"),
    ("wholes_close_every_m", "PAT", QR, NP, "every m, every (u, d) with 3 | u + d", "3.5", True, "G"),
    ("lone_share_iff", "PAT", QR, NP, "every m", "3.5", True, "G"),
    ("joint_compensation", "PAT", CP, NP, "a second copy of attr-standing-waves C3 (joint_support)", "3.5", True, "G'"),
    ("compensated_example", "PAT", CP, NP, "a second copy of attr-standing-waves C3 (joint_support)", "3.5", True, "G'"),
    ("neutron_decay_totals", "PAT", QR, NP, "arithmetic on listed contents", "3.5", True, "C"),
    ("triality", "PAT", "quarks/Quarks/Up/Wholes.lean", NP, "quark-up's; an instance of net_count_integrality on natural numbers of shares (c2)", "3.5", False, "->"),
    ("net_turn", "PAT", "quarks/Quarks/Down/Electric.lean", NP, "quark-down's; to call net_count_integrality (c2)", "3.5", False, "->"),
    ("fixed_action_necessity", "PAT", CP, NP, "cited at its holder space-charge", "3.5", False, "->"),
    ("fixed_action_image", "PAT", CP, NP, "cited at its holder space-charge", "3.5", False, "->"),
    ("isolated_charge", "PAT", CP, NP, "cited at its holder space-charge", "3.5", False, "->"),
    # 3.6 spin
    ("shares_reproduce", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("equal_shares", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("share_carries_iff", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("share_pure_of_whole", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("shares_every_sector", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("shares_image_iff", "PAT", SC, NP, "S5, the SHARES image", "3.6", True, "G"),
    ("shares_lower", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("common_label", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("tagsum_no_other_degree", "PAT", SC, NP, "S5", "3.6", True, "G"),
    ("compareShares_admitted", "PAT", SC, NP, "S5; a bridge from the row computation", "3.6", True, "G"),
    ("shares_row_admitted", "PAT", SC, NP, "S5; a bridge from the row computation", "3.6", True, "G"),
    ("delta_shares", "PAT", SC, NP, "an instance of shares_every_sector at the sector (3, 1)", "3.6", True, "I"),
    ("coherent_thirds", "PUB", UPS, PP, "QS-06; the up's; the holder of coherent_readings", "3.6", True, "call"),
    ("whole_wave_no_separate_up_spin", "PUB", UPS, PP, "QS-06; the up's; the holder of tagged_whole_wave", "3.6", True, "call"),
    ("positive_subdivisions", "PUB", UPS, PP, "QS-06: no function of the whole reads the coefficients", "3.6", True, "call"),
    ("coherent_readings", "PAT", CP, NP, "a second copy of the up's coherent_thirds", "3.6", True, "G'"),
    ("no_part_projection", "PAT", CP, NP, "a second copy of the up's no_separate_up_spin", "3.6", True, "G'"),
    ("tagged_whole_wave", "PAT", CP, NP, "a second copy of the up's whole_wave_no_separate_up_spin", "3.6", True, "G'"),
    ("spin_degree_lattice", "PUB", ALG, PP, "the holder of winding_degrees (space-spin)", "3.6", False, "call"),
    ("winding_degrees", "PAT", CP, NP, "cited at its holder space-spin (spin_degree_lattice)", "3.6", False, "->"),
    ("sector_of_measured_parity", "PAT", CP, NP, "cited at its holder pattern-spin", "3.6", False, "->"),
    ("nuclear_magnitudes", "PAT", CP, NP, "cited at its holder pattern-spin", "3.6", False, "->"),
    # 3.8 flavour
    ("flavourCandidate", "PAT", CFT, DF, "the statement of flavour_candidate", "3.8", True, "call"),
    ("flavour_candidate", "PAT", CF, NP, "a statement over the flavour space's waves (space-flavour's by the line)", "3.8", True, "G"),
    ("classified_residual", "PUB", ROS, PP, "the library's; the one holder of the residual's check", "3.8", True, "C"),
    ("roster_distinct", "PUB", ROS, PP, "", "3.8", True, "C"),
]
DECL_ROWS = {d[0]: d for d in DECLS}

# This document's cards, still to come (SPEC list (c)): id -> (short name, Lean name or "")
TO_COME = {
    "c1": ("RE-POINT", ""), "c2": ("ONE HOLDER", ""), "c3": ("THE DELTA INSTANCES", ""),
    "c4": ("WIDEN-ANCHORS", ""), "c5": ("CONSTRAINT LABELS", ""), "c6": ("SPIN-UNITS", ""),
    "c7": ("KERNEL", ""), "c8": ("WHOLE CHARGE RANGE", "whole_charge_range"),
}

POINT_TITLES = {
    "3.3": "Are seven enough? How a new space would be shown needed",
    "3.4": "The electric value of each share: two routes on whole charges",
    "3.5": "Composition: whole charges, baryon number, the closing in threes",
    "3.6": "Spin: shares of one whole wave",
    "3.8": "Flavour: the candidate closing and the residual as a check",
}
GATE_WORD = {"G": "GENERAL, held here", "G'": "GENERAL, second copy (cites its holder)", "S": "SPECIFIC",
             "I": "INSTANCE", "T": "TOY CALCULATION", "C": "CONSTRAINT CHECK", "->": "cited at its holder",
             "call": "called (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    base = PUB if root == "PUB" else PAT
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
    for name, root, rel, word, note, point, card, cls in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card,
             "cls": cls, "line": line, "kind": kind, "statement": st}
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
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
    return '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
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
        return '<a href="#c-%s">its statement</a>' % E(n)

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        short, lean = TO_COME[n]
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        return '<a class="tcl" href="#card-%s">%s (%s)</a> %s' % (n, lab, n, pill("TO COME"))

    def rep_f(m):
        rel, line, label = m.group(1).strip(), int(m.group(2)), m.group(3).strip()
        path = os.path.join(PUB, rel.replace("/", os.sep))
        if not os.path.isfile(path):
            raise SystemExit("{{F:%s}}: not in the public clone" % rel)
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        if not re.match(r"(?:namespace|theorem|lemma|def|abbrev|structure)\s", lines[line - 1]):
            raise SystemExit("{{F:%s|%d}}: no namespace or declaration on that line" % (rel, line))
        return '<a class="ll" href="%s">%s</a>' % (E(PUB_URL + rel + "#L%d" % line), label)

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
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{F:([^}|]+)\|(\d+)\|([^}]+)\}\}", rep_f, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in ["3.3", "3.4", "3.5", "3.6", "3.8"]:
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
    tc_rows = []
    for n, (short, lean) in TO_COME.items():
        lab = ("<code>%s</code>" % E(lean)) if lean else E(short)
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td></tr>'
                       % (E(n), E(n), lab, pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("cards to come cited:", dict(tc_used))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
