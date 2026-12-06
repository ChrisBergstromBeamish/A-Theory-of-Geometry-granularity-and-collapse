# build.py: assemble the working page gr-compared-our-definition.html ("Einstein's field equations beside ours,
# with the conservation laws' definition of conservation on both sides") from ..\parts\.
# Adapted from TR\docs\particle-photon\tools\build.py (itself from particle-electron's, quark-up's and the
# relativity series') by BUILD-gr-compared-our-definition, 6 December 2026; the source is not changed. Changes:
# one Lean root only (every declaration this page cites is public in lean-proofs at gr-site-v2.26.0), compared
# with its local build root LEAN\gemini; links to the published Documents 3, 6, 7, 8 and 10 (anchors
# checked on the published clone); links to the public physics proofs (physics-proofs at gr-site-v2.26.0, the
# file checked in the clone). What it does:
#   1. reads every cited Lean declaration from its own file in the public clone, finds its line, copies its
#      statement (from the keyword to the ":=" that opens the proof, or a definition whole) character for
#      character, and compares it with the same declaration in the local build root (drift reported);
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration, linked to its line at its release tag;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{T:cN}}    a card still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D3:anchor|text}}, {{D6:..}}, {{D7:..}}, {{D8:..}}, {{D10:..}}  links to the published Documents (each
#                    anchor checked on the published clone);
#        {{PP:path|text}}  a link to a public physics proof (the file checked in the clone);
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\gr-compared-our-definition
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "gr-compared-our-definition.html")
LP = r"SITES\lean-proofs\general-relativity"
LP_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/gr-site-v2.26.0/general-relativity/"
LP_LOCAL = r"LEAN\gemini"
PPR = r"SITES\physics-proofs\general-relativity"
PP_URL = "https://github.com/ChrisBergstromBeamish/physics-proofs/blob/gr-site-v2.26.0/general-relativity/"
SITE_DIR = (r"SITES\general-relativity\Relativity"
            r"\Textbook-Solution-Does-Not-Conserve-Energy")
SITE = "https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-Conserve-Energy/"
DOCS = {
    "D3": "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html",
    "D6": "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html",
    "D7": "Document_7_Einsteins_Field_Equations_Beside_Ours_with_One_Definition_of_Conservation_on_Both_Sides.html",
    "D8": "Document_8_Schwarzschilds_Solution_Beside_Ours_with_One_Definition_of_Conservation_on_Both_Sides.html",
    "D10": ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_Between_"
            "Them_Is_Zero.html"),
    "D12": ("Document_12_None_of_Nine_Real_Systems_Meets_the_Two_Requirements_and_with_Every_Rulers_Computed_"
            "Mercury_and_Cassini_Exclude_the_One_Fixed_Number_in_Every_Observers_Law.html"),
}


def long_path(p):
    """Windows paths over 260 characters need the extended prefix."""
    return "\\\\?\\" + p if os.name == "nt" and len(p) >= 250 else p

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, DF = "PROVED, PUBLIC", "DEFINITION"
PILL = {DF: "df", PP: "fixed", "TO COME": "tc"}

FE = "Proofs/General/FieldEquations.lean"
CU = "Proofs/General/Curvature.lean"
SO = "Proofs/General/Source.lean"
CL = "Proofs/General/Clock.lean"
FEC = "Proofs/General/FieldEquationsCompared.lean"
DNI = "Proofs/General/DoesNotImply.lean"
BG = "Proofs/BianchiGeneral.lean"
SS = "Proofs/General/StillSolutions.lean"
CG = "Proofs/ConservationGeneral.lean"
SC = "Proofs/General/Scale.lean"
CB = "Proofs/General/CausalBoundary.lean"
MG = "Proofs/General/Merge.lean"
SAME = "Proofs/FieldEquations/SameClock.lean"
CI = "Proofs/General/Circumstances.lean"
ISW = "Proofs/Instances/Schwarzschild.lean"
IFEC = "Proofs/Instances/FieldEquationsCompared.lean"
HSC = "Proofs/HiddenStaticConstant/Basic.lean"

R7 = "reviewed (REV-7)"
R8 = "reviewed (REV-8), its corrections applied"
R9 = "reviewed (REV-9), its corrections applied"
R10 = "reviewed (REV-10), its corrections applied"
R910 = "reviewed (REV-9, REV-10), its corrections applied"
R11B = "reviewed (REV-11B), its corrections applied"
R12 = "reviewed (REV-12), its corrections applied"
R13 = "reviewed (REV-13), its corrections applied"
R14 = "reviewed (REV-14: GENERAL, AGREE AFTER CORRECTION), its corrections applied"
R15 = "reviewed (REV-15), its corrections applied"
R15I = "reviewed (REV-15: INSTANCE), its corrections applied"
R67 = "reviewed (REV-6, REV-7)"
NYP = "; the published Documents 7 and 8 still read 'Lean proof built, not yet public' (the list of the next published version)"


def X(key, name, rel, word, note, point, cls):
    return (key, name, rel, word, note, point, cls)


# key, name, file, status, note, point, class
#   class: G general; I an instance (its general form named in the note); D a definition; call: held by another
#   document, called here.
DECLS = [
    # 3.1 the time-time equation
    X("StillArrangement", "StillArrangement", CU, DF,
      "the still class: every clock rate f > 0 and every rulers h, symmetric and positive definite, with three "
      "continuous derivatives on an open set of places; nothing changes in time; no term joins the time and a "
      "place", "3.1", "D"),
    X("conserved_iff_ricci_totals", "conserved_iff_ricci_totals", FE, PP,
      "Document 7, 3.3 (i): A3.3 on every region exactly when the time-time Ricci totals are the amounts; " + R12,
      "3.1", "call"),
    X("conserved_iff_clock_curvature_totals", "conserved_iff_clock_curvature_totals", FE, PP,
      "Document 6, F6.12; " + R10, "3.1", "call"),
    X("ricci_00", "ricci_00", CU, PP, "R00 = C^2 f Delta_h f for every clock rate and every rulers; " + R9, "3.1",
      "call"),
    X("clock_curv_sum", "clock_curv_sum", CU, PP, "the clock curvatures add to Delta_h f / f; " + R9, "3.1", "call"),
    X("complete_amount", "complete_amount", SO, PP, "A3.1: every entry added in once; " + R9, "3.1", "call"),
    X("law_from_point_amount", "law_from_point_amount", SO, PP, "law (T), one G for every observer; " + R10, "3.1",
      "call"),
    X("clockStep_from_conservation", "clockStep_from_conservation", CL, PP,
      "the clock step from A3.1 and A3.2; " + R10, "3.1", "call"),
    # 3.2 the time-place equations; his equations in our variables
    X("still_metric_curvature", "still_metric_curvature", CU, PP,
      "R00, R0i = 0, Rij for every still metric; " + R9, "3.2", "call"),
    X("einstein_still_components", "einstein_still_components", FEC, PP,
      "F7.1 of Document 7: Einstein's tensor of every still metric; " + R14 + NYP, "3.2", "G"),
    X("einstein_convention_minus_ricci", "einstein_convention_minus_ricci", FEC, PP,
      "F7.3 of Document 7: his G_im of 1915 (1), (1a), (1b) is minus the Ricci tensor, for every metric of its "
      "class; " + R14 + NYP, "3.2", "G"),
    X("delayed_law_breaks_energy", "delayed_law_breaks_energy", "Proofs/General/AtOnce.lean", PP,
      "Theorem B of Document 5, with its hypothesis H1 (only the bodies and light hold energy) and its condition "
      "'by more than one common acceleration'; " + "reviewed (REV-11), its corrections applied", "3.2", "call"),
    # 3.3 the six space-space equations
    X("gr_test_passes_every_metric", "gr_test_passes_every_metric", BG, PP,
      "his test passes for every metric; " + R7, "3.3", "call"),
    X("conservation_and_bianchi_do_not_give_einstein", "conservation_and_bianchi_do_not_give_einstein", DNI, PP,
      "his test with the Bianchi identity gives his equations for no kappa and no Lambda; " + R8, "3.3", "call"),
    X("every_divergence_free_source", "every_divergence_free_source", DNI, PP,
      "every source of zero divergence passes his test; his equations exactly where kappa S = Lambda g^-1; " + R12,
      "3.3", "call"),
    X("still_source_fails_only_space_space", "still_source_fails_only_space_space", FEC, PP,
      "F7.4 with Einstein's tensor: an instance of every_divergence_free_source with its hypotheses discharged, "
      "stating which components fail; " + R14 + NYP, "3.3", "G"),
    X("printed_source_fails_only_space_space", "printed_source_fails_only_space_space", FEC, PP,
      "F7.4 in the form (2a) as printed; " + R15 + NYP, "3.3", "G"),
    X("c_source_in_printed_form", "c_source_in_printed_form", FEC, PP,
      "a step of 3.4 (i) of Document 7: the source (c/f)h^-1 in the printed form; " + R15 + NYP, "3.3", "G"),
    X("einstein_along_direction", "einstein_along_direction", FEC, PP,
      "F7.2 of Document 7: his equation along every own unit direction; the round difference kappa r^2 T^r_r is "
      "its instance (W7, Lean instance not written); " + R14 + NYP, "3.3", "G"),
    # 3.4 every still solution of his equation for empty space
    X("still_solution_amount_over_clock", "still_solution_amount_over_clock", SS, PP,
      "Document 3, 3.5 (iv), in Lean for every box of labels whose interior holds the source, with (N) a "
      "hypothesis (OBSERVED); every closed surface: GO-3, held by gr-definition; " + R13, "3.4", "call"),
    X("readings_same_around_source", "readings_same_around_source", SS, PP,
      "its step: every two such boxes have the same readings; " + R13, "3.4", "call"),
    X("conservedOn_iff_law_holds_amountRead", "conservedOn_iff_law_holds_amountRead", CG, PP,
      "A3.3: conservation exactly when every observer's law holds the amount it reads; " + R7, "3.4", "call"),
    # 3.5 Schwarzschild's equations with A3.3 (Document 8's worked example)
    X("laplacian_divergence_form", "laplacian_divergence_form", FE, PP, "the divergence form of Delta_h; " + R10,
      "3.5", "call"),
    X("joined_rods_from_bridge", "joined_rods_from_bridge", SC, PP,
      "the joined rulers from the bridge (Y = f outside the content); " + R10, "3.5", "call"),
    X("schwarzschild_exterior_empty", "schwarzschild_exterior_empty", ISW, PP,
      "INSTANCE of ricci_00 with laplacian_divergence_form: his (14) in our variables is a still arrangement "
      "at the labels with area radius above L, and R00 = 0 there; there is no difference between inside and "
      "outside L (those labels are named only as the labels at which this clock rate is not positive); "
      + R15I + NYP, "3.5", "I"),
    X("schwarzschild_exterior_totals_converge", "schwarzschild_exterior_totals_converge", ISW, PP,
      "INSTANCE of readings_same_around_source: the case meets (N); " + R15I + NYP, "3.5", "I"),
    X("schwarzschild_exterior_amount_over_clock", "schwarzschild_exterior_amount_over_clock", ISW, PP,
      "INSTANCE of still_solution_amount_over_clock: every observer of his solution reads M/f_p in every box "
      "around those labels, with (N) a hypothesis; " + R15I + NYP, "3.5", "I"),
    X("round_variable_conserved", "round_variable_conserved", ISW, PP,
      "SI-2, INSTANCE of conservedOn_iff_law_holds_amountRead: f /= 0 at every place outside the content; it "
      "does not state that his solution's observers hold M/f (the row above does, for boxes); " + R15I + NYP,
      "3.5", "I"),
    X("round_variable_empty", "round_variable_empty", IFEC, PP,
      "W6 of Document 7, INSTANCE of ricci_00 with laplacian_divergence_form: with ours, R00 = 0 outside the "
      "content for every rulers Y; " + R15I + NYP, "3.5", "I"),
    # 3.6 what alpha is taken to say; each observer's own surface
    X("bridge_between_two_places", "bridge_between_two_places", SC, PP,
      "Gamma(P, Q) = f_P/f_Q = exp(-W/C^2) between any places; " + R910, "3.6", "call"),
    X("length_between_observers", "length_between_observers", CB, PP, "f Lambda = L for every observer; " + R910,
      "3.6", "call"),
    X("own_length_surface_of_every_observer", "own_length_surface_of_every_observer", CB, PP,
      "each observer's own surface at a finite value of the integral of f . dr; " + R10, "3.6", "call"),
    X("merge_of_own_surfaces", "merge_of_own_surfaces", MG, PP,
      "Document 10, 3.2, (M1) to (M5); " + R14 + "; the published Document 10 still reads 'not yet public'",
      "3.6", "call"),
    X("own_surfaces_one_iff_fdr_zero", "own_surfaces_one_iff_fdr_zero", MG, PP,
      "Document 10, 3.2 (vii), (M6); " + R14 + "; the published Document 10 still reads 'not yet public'", "3.6",
      "call"),
    X("same_clock_iff_fdr_integral_zero", "same_clock_iff_fdr_integral_zero", SAME, PP,
      "two clock rates agree exactly when the integral of f . dr between them is zero; " + R67, "3.6", "call"),
    # 3.7 the author's hypothesis; where his definition holds
    X("fixed_amount_conserved_iff_fdr_zero", "fixed_amount_conserved_iff_fdr_zero", CI, PP,
      "Document 3: one fixed number is the amount in every observer's law exactly when the integral of f . dr "
      "between every two of them, the work that changes their motion included, is zero; " + R11B, "3.7", "call"),
    X("conservedOn_fixed_iff", "conservedOn_fixed_iff", DNI, PP,
      "the one fixed number is conserved exactly where f = 1; " + R8, "3.7", "call"),
    X("Setting", "Setting", HSC, DF,
      "the structure the general files take from Proofs/HiddenStaticConstant/ (namespace "
      "Proofs.KnownFalse.HiddenStaticConstant): card c4 of this page, a move with no new statement", "3.7", "D"),
]

TO_COME = {
    "c1": ("a derivation first (this document; T.2.1)", "placed_stresses_against_potential_energies"),
    "c2": ("a derivation first (this document; T.2.2)", "amount_inside_ball_inside_round_body"),
    "c3": ("the exhibit first, then a derivation (this document; T.2.3)", "inside_against_printed_inside"),
    "c4": ("a move, no new statement (this document; T.2.4)", "Setting in a general file"),
}

POINT_TITLES = {
    "3.1": "The time–time equation",
    "3.2": "His equations in our variables; the time–place equations",
    "3.3": "His six space–space equations",
    "3.4": "Every still solution of his equation for empty space",
    "3.5": "Schwarzschild's equations with the conservation laws' definition",
    "3.6": "What α is taken to say; each observer's own surface",
    "3.7": "The author's hypothesis; where his one number is every observer's amount",
}
GATE_WORD = {"G": "GENERAL", "I": "INSTANCE (its general form named in the note)", "D": "DEFINITION",
             "call": "GENERAL, called (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[]|$)")


def url_of(rel, line):
    return LP_URL + rel + "#L%d" % line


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
                      or ln.startswith("instance") or ln.startswith("theorem") or ln.startswith("namespace")):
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
    for key, name, rel, word, note, point, cls in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        path = os.path.join(LP, rel.replace("/", os.sep))
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "file": rel, "word": word, "note": note, "point": point, "cls": cls,
             "line": line, "kind": kind, "statement": st, "url": url_of(rel, line)}
        local = os.path.join(LP_LOCAL, rel.replace("/", os.sep))
        if os.path.isfile(local):
            try:
                if find_decl(local, name)[2] != st:
                    drift.append(key)
            except SystemExit as exc:
                drift.append("%s (%s)" % (key, exc))
        else:
            drift.append("%s (no local file)" % key)
        cards[key] = d
    return cards, drift


def lines_code(st):
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), E(d["name"]))


def where(d):
    return ('<a class="ll" href="%s"><code>%s</code>, line %d</a> (lean-proofs, gr-site-v2.26.0)'
            % (E(d["url"]), E(d["file"]), d["line"]))


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards, drift = load_decls()
    doc_ids = {}
    for k, fn in DOCS.items():
        with open(long_path(os.path.join(SITE_DIR, fn)), encoding="utf-8") as fh:
            doc_ids[k] = set(re.findall(r'\sid="([^"]+)"', fh.read()))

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
        used[n] += 1
        return pill(cards[n]["word"])

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this page" % n)
        tc_used[n] += 1
        _short, lean = TO_COME[n]
        return '<a class="tcl" href="#card-%s">card %s (%s)</a> %s' % (n, n, E(lean), pill("TO COME"))

    def rep_r(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        path = os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
        if not os.path.isfile(path):
            raise SystemExit("{{R:%s|...}}: no such file in the index repository" % rel)
        return '<a class="wc" href="%s">%s</a>' % (E(rel), label)

    def rep_doc(m):
        k, anchor, label = m.group(1), m.group(2).strip(), m.group(3).strip()
        if anchor and anchor not in doc_ids[k]:
            raise SystemExit("{{%s:%s|...}}: no id %s on the published page" % (k, anchor, anchor))
        return '<a class="d6" href="%s">%s</a>' % (E(SITE + DOCS[k] + ("#" + anchor if anchor else "")), label)

    def rep_pp(m):
        rel, label = m.group(1).strip(), m.group(2).strip()
        if not os.path.isfile(os.path.join(PPR, rel.replace("/", os.sep))):
            raise SystemExit("{{PP:%s|...}}: no such physics proof in the clone" % rel)
        return '<a class="pp" href="%s">%s</a>' % (E(PP_URL + rel), label)

    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_l, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_s, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{(D3|D6|D7|D8|D10|D12):([^}|]*)\|([^}]+)\}\}", rep_doc, text)
    text = re.sub(r"\{\{PP:([^}|]+)\|([^}]+)\}\}", rep_pp, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: int(p.split(".")[1])):
        ds = [d for d in cards.values() if d["point"] == point]
        if not ds:
            continue
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""),
                                                  E("Point %s · %s" % (point, POINT_TITLES[point]))))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            body = '<pre class="src">%s</pre>' % lines_code(d["statement"])
            blocks.append('<div class="card" id="c-%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s · class: %s%s · %s</p>%s</div>'
                          % (E(d["key"]), E(d["name"]), kindw, pill(d["word"]), E(GATE_WORD[d["cls"]]), note,
                             where(d), body))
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
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s">%s</a></td><td>%s</td>'
                       '<td>%s</td></tr>' % (E(n), E(n), E(lean), E(short), pill("TO COME")))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    text = text.replace("<!--S5TOCOME-->", "\n".join(tc_rows))
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    nthm = sum(1 for d in cards.values() if d["kind"] not in ("def", "abbrev", "structure"))
    text = text.replace("<!--NTHM-->", str(nthm))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), "theorems", nthm, dict(words))
    print("classes", dict(classes))
    print("cards to come cited:", dict(tc_used))
    print("statements that differ between the public clone and the local build root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
