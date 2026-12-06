# build.py: assemble Document 3, "The Two Circumstances in Which Einstein's Definition of Conservation Holds", from its parts.
# Adapted from doc6\tools\build.py (3 December 2026), with {{F:}} from doc2\tools\build.py; doc2 and
# doc6 are not changed. This program builds Document 3 only (the three counterexample pages are built
# by their own builder).
#   1. reads cards.json (written by extract_cards.py from the local clone of the public repository);
#   2. writes Appendix C (the Lean cards in full: name, kind, statement, docstring, file and line,
#      each copied character for character and only HTML-escaped), Section 5's table of proofs with
#      their status, and Section 4's list of the Lean statements used;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html), Appendix D (<!--EXHIBIT-->,
#      parts\gen_exhibit.html) and the table of 3.4 (<!--TABLE34-->, parts\gen_table34.html), both
#      written by make_exhibit.py;
#   4. fills the placeholders of the hand-written parts:
#        {{G:name}}   a result of the general Lean files: a link to its file and line in the public
#                     repository, from project/general_links.json (the link's text is the name);
#        {{L:name}}   a result of an older file that has a card in Appendix C: a link to its line;
#        {{GS:name}}, {{LS:name}}  the same link followed by its status word;
#        {{S:name}}   the status word of a cited name (G or L);
#        {{C:name}}   a link to the name's card in Appendix C;
#        {{D:key}}    a Lean proof still to come (project/stubs.json): a link to the address its
#                     file will have;
#        {{A5:n}}     stub n to "Conservation Requires That Changes Are Instantaneous": the words
#                     'proof to come with "Conservation Requires That Changes Are Instantaneous"',
#                     linked to {{D:at-once}}; the stub's number is kept in a data attribute only;
#                     the numbers used must be 1 to N with none missing;
#        {{PW:name|file}}  a Lean statement being written now: the name, linked to the file's address
#                     in the public repository, with the words "Lean proof being written";
#        {{PC:name|file}}  a Lean statement still to come: the same, with "Lean proof to come".
#        {{PR:name|file}}  a Lean statement proved and independently reviewed, in a general file that
#                     is not yet public (PAGES-B, 4 December 2026: LEAN-W1's theorems, reviewed by
#                     REV-13, their corrections applied by LEAN-W3): the same, with the words of
#                     PR_WORDS.
#                     For both the file must be a general file (Proofs/General/...lean), and a name
#                     that is in general_links.json stops the build (write {{GS:name}}). Every one is
#                     listed in PENDING_LINKS.txt;
#        {{F:Fk-n}}   a function of the functions page: a link to FUNCTIONS_v0.1.html#Fk-n with the
#                     label and the name that the page's row gives (as Document 2's build.py);
#        {{CE:n}}     n = 1, 2, 3: a link to counterexample page n with its title (listed in
#                     PENDING_LINKS.txt with whether the page exists now);
#   5. joins the parts into the one HTML file.
# A name used in the text that cannot be resolved stops the build, and so does a placeholder left
# unfilled: that is the check of the names.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
ROOT = os.path.dirname(ART)
PARTS = os.path.join(ART, "parts")
# D3-FINISH, 4 December 2026: the title and file name of specs\TONE_2026-12-04.md (the author's softer tone)
OUT = os.path.join(ROOT, "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html")
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
FUNCTIONS = "FUNCTIONS_v0.1.html"
PR_WORDS = "proved in Lean and reviewed; its file is public with the next release"

ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p02c_figstyle.html",
         "p02_open.html", "p02d_against.html", "p03_intro.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appxA.html",
         "p11_appxB.html", "p12_appxC.html", "p13_appxD.html", "p14_tail.html"]

# The three counterexample pages (built by the other builder), for {{CE:n}}.
CE_PAGES = {
    "1": ("Document_3_Counterexample_1_A_Force_Between_Places.html", "A Force Between Places"),
    "2": ("Document_3_Counterexample_2_Relative_Motion.html", "Relative Motion"),
    "3": ("Document_3_Counterexample_3_A_Change_During_the_Time_Light_Takes.html",
          "A Change During the Time Light Takes"),
}

# Status words. Document 6's sets (doc6\tools\build.py, as STATUS-1 left them, 3 December 2026),
# copied unchanged, with these additions for Document 3:
#   - Proofs/General/Circumstances.lean (LEAN-C1, public at aab5122): no review has read it yet. Its
#     theorems read PROVED, REVIEW PENDING; its definitions DEFINITION.
#   - Proofs/Frames/FrameSizeND.lean, Proofs/Frames/GlobalForms.lean: no review record names them
#     (reviews\REV-*.md searched, 3 December 2026; GEN-SWEEP-S4 judged their generality, which is not
#     a review). PROVED, REVIEW PENDING.
#   - Proofs/SR/FromConservation.lean: no review record names balance_kept_in_every_frame (the same
#     search). Every statement of the file reads PROVED, REVIEW PENDING, except energy_function,
#     which REV-10 read as a headline (REVIEWED_BY_NAME, below): PROVED.
#   - Proofs/HiddenStaticConstant/CountFromConservation.lean (not_updated_count_fails): Document 1
#     prints PROVED for it (doc1\tools\build.py: not in its sets; the built page's card). The review
#     on file that read the file: REV-D1 (reviews\REV-D1.md line 5, "The Lean files were ...
#     CountFromConservation ...", read in the public clone; line 268, "`not_updated_count_fails`: any
#     two positive clock rates", under "General"). REV-4 also cites it (line 85: "`not_updated_count_fails`
#     (85)", a published form). REV-7 line 119 names it only in its verdict on ConservationGeneral.lean;
#     REV-7 read three other files (its line 167, "Searched in the three files"). PROVED, with REV-D1.
#   - schwarzschild_holding_acceleration_carries_function: TEXTBOOK CASE, a fourth status word (pill
#     class "tb"), on its card, in Section 5's row and after {{LS:...}}.
#   - STATES-FIX (4 December 2026): Circumstances.lean and CircumstancesCounterexamples.lean were read
#     whole by REV-11B, AtOnce.lean by REV-11, and their corrections are applied: PROVED, with the review
#     in REVIEW_OF. The statements LEAN-FIX-11 copied into them from the reviewers' scratch have no second
#     reader (reviews/LEAN-OPEN.md, 4.2): REVIEW_PENDING_NAMES.
REVIEW_PENDING_FILES = {"Proofs/General/Clock.lean", "Proofs/General/Members.lean",
                        "Proofs/General/Motion.lean", "Proofs/General/CurvatureAlongPaths.lean",
                        "Proofs/General/FieldEquations.lean",
                        # Document 3's additions (Circumstances.lean, CircumstancesCounterexamples.lean and
                        # AtOnce.lean left this set at STATES-FIX, 4 December 2026: REVIEW_OF)
                        "Proofs/Frames/FrameSizeND.lean", "Proofs/Frames/GlobalForms.lean",
                        "Proofs/SR/FromConservation.lean"}
REVIEW_PENDING_NAMES = {
    # Document 6's, unchanged
    "joined_rods_scale_free", "exists_across", "complete_amount_measure",
    "riem_sss0",
    "every_divergence_free_source", "diff_grSource", "exists_clm_ne_zero", "expClock_mem",
    "grSource_symm", "shiftedSource_eq_sourceWith", "t2_member_linear", "t2_members_with_force",
    "withTop_top_add_one_le",
    "joinedRods_inverse", "joined_rods_inverse", "joined_rods_inverse_reference_A",
    "joined_rods_needs_f_le", "shareOf_pos", "shareOf_eq", "joined_rods_member",
    "own_length_surface_equality",
    "clock_one_iff_fdr_integral_to_infinity_zero", "tendsto_fdr_integral_atTop",
    # Document 3's addition (its file is in REVIEW_PENDING_FILES too; named for the record)
    "balance_kept_in_every_frame",
    # STATES-FIX (4 December 2026): copied by LEAN-FIX-11 from the scratch of REV-11 (AtOnce.lean) and
    # REV-11B (Circumstances.lean, CircumstancesCounterexamples.lean); no second reader; none cited now
    "circumstance_one_partner_no_motion", "diffY_of_joint", "diffY_of_cont_partial", "diffY_along",
    "momentum_b_diffY", "noPotentialCoupling_ii_diffY", "fixed_at_infinity_with_platforms",
    "cycle_sign_every", "light_cycles_suffice", "ce_l3_without_A3M", "energies_and_variable_line",
    "energies_and_variable_every_direction", "energies_alike_iff_balance_line", "small_factor",
    "energies_alike_iff_balance_every_direction"}
REVIEWED_BY_NAME = {
    "Proofs/General/Clock.lean": {"clockStep_from_conservation", "clock_paths_from_conservation",
                                  "clock_response_symmetric"},
    "Proofs/General/Members.lean": {"member_einstein", "member_einstein_not_multiple",
                                    "members_fail_every_kappa_lambda", "members_refute_kappa_zero"},
    "Proofs/General/Motion.lean": {"free_amount_constant_from_conservation",
                                   "bridge_between_two_places_derived", "carrier_at_place"},
    "Proofs/General/CurvatureAlongPaths.lean": {"clock_along_straightest_path", "clock_curv_from_factor"},
    "Proofs/General/FieldEquations.lean": {"conserved_iff_clock_curvature_totals",
                                           "laplacian_divergence_form", "free_path", "light_path"},
    "Proofs/General/Scale.lean": {"bridge_between_two_places", "bridge_between_two_places_at_rest",
                                  "joined_rods_from_bridge"},
    "Proofs/General/Source.lean": {"law_from_point_amount", "additive_near_zero_linear"},
    "Proofs/General/CausalBoundary.lean": {"length_between_observers",
                                           "registration_edge_of_every_observer",
                                           "own_length_surface_of_every_observer"},
    "Proofs/SR/FromConservation.lean": {"energy_function"},
    "Proofs/FieldEquations/Moving.lean": {"momentum_conserved"},
    # PAGES-B (4 December 2026): added to AtOnce.lean by LEAN-W1 after REV-11, read by REV-13 (its corrections
    # applied by LEAN-W3); public with the next release, linked until then by {{PR:name|file}}
    "Proofs/General/AtOnce.lean": {"rigid_turning_energy_rate_eq_turning_rate"},
}
REV10 = "REV-10, its corrections applied"
REVIEW_OF_NAME = {"bridge_between_two_places": "REV-9, REV-10, its corrections applied",
                  "length_between_observers": "REV-9, REV-10, its corrections applied",
                  "rigid_turning_energy_rate_eq_turning_rate": "REV-13, its corrections applied"}
REVIEW_OF = {
    "Proofs/ConservationGeneral.lean": "REV-7", "Proofs/AnyClock.lean": "REV-7",
    "Proofs/BianchiGeneral.lean": "REV-7", "Proofs/FieldEquations/SameClock.lean": "REV-6, REV-7",
    "Proofs/General/DoesNotImply.lean": "REV-8, its corrections applied",
    "Proofs/General/Source.lean": "REV-9, its corrections applied",
    "Proofs/General/Scale.lean": "REV-9, its corrections applied",
    "Proofs/General/Curvature.lean": "REV-9, its corrections applied",
    "Proofs/General/CausalBoundary.lean": "REV-9, its corrections applied",
    # Document 3's addition
    "Proofs/HiddenStaticConstant/CountFromConservation.lean": "REV-D1",
    # STATES-FIX (4 December 2026): each file read whole by its review (reviews/REV-11.md, REV-11B.md), the
    # corrections applied by LEAN-FIX-11 (reviews/LEAN-FIX-11_HANDBACK.md)
    "Proofs/General/AtOnce.lean": "REV-11, its corrections applied",
    "Proofs/General/Circumstances.lean": "REV-11B, its corrections applied",
    "Proofs/General/CircumstancesCounterexamples.lean": "REV-11B, its corrections applied",
    # PAGES-B (4 December 2026): LEAN-W1's new file, read whole by REV-13, its corrections applied by LEAN-W3;
    # public with the next release, linked until then by {{PR:name|file}}
    "Proofs/General/StillSolutions.lean": "REV-13, its corrections applied",
}
TEXTBOOK_NAMES = {"schwarzschild_holding_acceleration_carries_function"}

# The cited names, by the result each serves, in the order of the chain. Each name with the file
# whose card it takes (a short name can stand in more than one file).
GROUPS = [
    ("3.1", "Einstein's definition, and what each part does", [
        ("gr_test_passes_every_metric", "Proofs/BianchiGeneral.lean"),
        ("conservedOn_fixed_iff", "Proofs/General/DoesNotImply.lean"),
        ("not_conserved_where_clock_ne_one", "Proofs/General/DoesNotImply.lean"),
        ("gr_test_passes_and_amount_not_conserved", "Proofs/General/DoesNotImply.lean"),
        ("moving_gr_test_passes_and_amount", "Proofs/General/DoesNotImply.lean"),
        ("ConservedOn", "Proofs/ConservationGeneral.lean"),
        ("amountRead", "Proofs/ConservationGeneral.lean"),
        ("conservedOn_iff_law_holds_amountRead", "Proofs/ConservationGeneral.lean"),
        ("static_conserved_only_without_gravity", "Proofs/ConservationGeneral.lean"),
        ("not_updated_count_fails", "Proofs/HiddenStaticConstant/CountFromConservation.lean")]),
    ("3.2", "Circumstance (i): the f · dr requirement", [
        ("ConservedAmong", "Proofs/General/Circumstances.lean"),
        ("conservedAmong_fixed_iff", "Proofs/General/Circumstances.lean"),
        ("obsClock", "Proofs/General/Circumstances.lean"),
        ("fdrBetween", "Proofs/General/Circumstances.lean"),
        ("fdrRequired", "Proofs/General/Circumstances.lean"),
        ("fixed_amount_conserved_iff_fdr_zero", "Proofs/General/Circumstances.lean"),
        ("energyFactor", "Proofs/General/Motion.lean"),
        ("energyFactor_facts", "Proofs/General/Motion.lean"),
        ("moving_observer_reads", "Proofs/General/Motion.lean"),
        ("carrier_at_place", "Proofs/General/Motion.lean"),
        ("fdr_integral_eq_log_ratio", "Proofs/General/Clock.lean"),
        ("clockStep_from_conservation", "Proofs/General/Clock.lean"),
        ("clock_paths_from_conservation", "Proofs/General/Clock.lean"),
        ("length_between_observers", "Proofs/General/CausalBoundary.lean"),
        ("fdrIntegral", "Proofs/General/Scale.lean"),
        ("bridgeFactor", "Proofs/General/Scale.lean"),
        ("clock_eq_exp_neg_fdr_integral_path", "Proofs/AnyClock.lean"),
        ("clock_compare_one_iff_fdr_integral", "Proofs/AnyClock.lean"),
        ("clock_ratio_eq_fdr_integral", "Proofs/FieldEquations/SameClock.lean"),
        ("same_clock_iff_fdr_integral_zero", "Proofs/FieldEquations/SameClock.lean"),
        ("clock_one_iff_fdr_integral_to_infinity_zero", "Proofs/FieldEquations/SameClock.lean"),
        ("zero_work_zero_force_nd", "Proofs/Frames/FrameSizeND.lean"),
        ("surface_patch_not_open", "Proofs/Frames/FrameSizeND.lean"),
        ("same_clock_iff_no_force", "Proofs/Frames/GlobalForms.lean"),
        ("energy_function", "Proofs/SR/FromConservation.lean")]),
    # EDIT-D3 (4 December 2026), REV-D3's B-3: the statements of circumstance (ii), public in
    # AtOnce.lean (lean-proofs f2279e0)
    ("3.3", "Circumstance (ii): nothing changes during the time light takes between the parts", [
        ("circumstance_implies_no_motion", "Proofs/General/AtOnce.lean"),
        ("energy_rate_eq_mismatch_power", "Proofs/General/AtOnce.lean"),
        ("at_once_from_energy", "Proofs/General/AtOnce.lean"),
        ("delayed_law_breaks_energy", "Proofs/General/AtOnce.lean"),
        ("coupling_eq_mixed_deriv", "Proofs/General/AtOnce.lean"),
        ("delayed_law_leaves_no_potential_coupling", "Proofs/General/AtOnce.lean"),
        ("no_coupling_no_action", "Proofs/General/AtOnce.lean"),
        ("delayed_law_breaks_momentum", "Proofs/General/AtOnce.lean")]),
    ("3.5", "What is shown of a solution of his equations", [
        ("ricci_00", "Proofs/General/Curvature.lean"),
        ("schwarzschild_holding_acceleration_carries_function",
         "Proofs/HiddenStaticConstant/AgreementIsNotConfirmation.lean")]),
    ("3.6", "The counterexamples", [
        # EDIT-D3 (4 December 2026), REV-D3's B-3: the two headlines, public in
        # CircumstancesCounterexamples.lean (lean-proofs 7569cad)
        ("constant_runs_a_machine_that_creates_energy", "Proofs/General/CircumstancesCounterexamples.lean"),
        ("fixed_number_balance_kept_iff_nothing_exchanged", "Proofs/General/CircumstancesCounterexamples.lean"),
        ("balance_kept_in_every_frame", "Proofs/SR/FromConservation.lean")]),
]

E = html.escape
KIND = {"theorem": "theorem", "lemma": "theorem", "def": "definition", "abbrev": "definition",
        "structure": "definition (structure)", "instance": "instance", "class": "definition (class)",
        "inductive": "definition (inductive)"}
# The pill of each status word. "tb" (TEXTBOOK CASE) is new on Document 3: the builder gives it its
# style in the style part, for example (a suggestion only; the builder writes the CSS):
#   .pill.tb { background: #f3e8d2; color: #6b4a12; border: 1px solid #c9a35a; }
#   [data-theme="dark"] .pill.tb { background: #3a2d14; color: #f0d9a8; border-color: #8a6a2a; }
PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp", "TEXTBOOK CASE": "tb"}


def load_cards():
    with open(os.path.join(ART, "cards.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    by = {}
    for c in data["cards"]:
        by.setdefault((c["name"], c["file"]), []).append(c)
    return by


def is_thm(kind):
    return kind in ("theorem", "lemma")


def status_word(name, file, kind):
    if not is_thm(kind):
        return "DEFINITION"
    if name in TEXTBOOK_NAMES:
        return "TEXTBOOK CASE"
    if name in REVIEWED_BY_NAME.get(file, ()):
        return "PROVED"
    if file in REVIEW_PENDING_FILES or name in REVIEW_PENDING_NAMES:
        return "PROVED, REVIEW PENDING"
    return "PROVED"


def review_of(name, file):
    """The review a PROVED statement carries: by name for REV-10's headlines, else by file."""
    if name in REVIEWED_BY_NAME.get(file, ()):
        return REVIEW_OF_NAME.get(name, REV10)
    return REVIEW_OF.get(file)


def pill_for(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def lean_text(text):
    """Lean source for a <pre>: every character as in the source, only HTML-escaped, and marked up
    as code, line by line (as Document 1's build.py does)."""
    out = []
    for ln in text.replace("\r", "").split("\n"):
        segs = ln.split("`")
        parts = []
        for i, s in enumerate(segs):
            if i % 2 == 0:
                parts.append(("<code>%s</code>" % E(s)) if s else "")
            else:
                parts.append(E(s))
        line = "`".join(parts)
        if len(segs) % 2 == 0:
            line += "<code></code>"
        out.append(line)
    return "\n".join(out)


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s in %s" % (name, PARTS))
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    cards = load_cards()
    proj = os.path.join(ROOT, "project")
    with open(os.path.join(proj, "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    with open(os.path.join(proj, "stubs.json"), encoding="utf-8") as fh:
        stubs = json.load(fh)

    chosen = []          # (point, title, card)
    card_of = {}
    for point, title, names in GROUPS:
        for n, f in names:
            cs = cards.get((n, f), [])
            if len(cs) != 1:
                raise SystemExit("not one card for %s in %s: %d" % (n, f, len(cs)))
            if n in card_of:
                raise SystemExit("listed twice: " + n)
            c = cs[0]
            # a name of a general file must be the name general_links.json holds, at the same line
            if n in general:
                g = general[n]
                if g["file"] != f or g["line"] != c["line"]:
                    raise SystemExit("general_links.json and the public clone differ for %s: %s:%s, %s:%s"
                                     % (n, g["file"], g["line"], f, c["line"]))
            card_of[n] = c
            chosen.append((point, title, c))

    def status_of(n):
        if n in card_of:
            c = card_of[n]
            return status_word(n, c["file"], c["kind"])
        if n in general:
            return status_word(n, general[n]["file"], general[n]["kind"])
        raise SystemExit("no status for " + n)

    def link_card(c):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(c["url"]), E(c["name"]))

    # Docstrings that the project's number test or word test flags are held, as Document 6 does
    # (doc6\tools\build.py, STATUS-1): the card then holds the statement in full and says that its
    # docstring stands at the link; the list is written to DOCSTRINGS_HELD.txt. Document 3 adds one
    # kind: a docstring that holds a message number ("msg_" and digits), which the page may not hold
    # anywhere (check.py (l)).
    sys.path.insert(0, os.path.join(proj, "tools"))
    # read only: the project's own patterns and exemptions
    from check_numbers import APPROX, CHOICE, VALUE, ALLOW, quote_spans
    from check_words import WORDS, CODE_SPAN, IDENT
    held = {}
    for _p, _t, c in chosen:
        for ln in (c["doc"] or "").split("\n"):
            quotes = quote_spans(ln)
            allowed = [(m.start(), m.end()) for m in ALLOW.finditer(ln)]
            transitive = "transitive argument" in ln.lower()
            textbook = "TEXTBOOK CASE" in ln and "general case" in ln
            for kind, pat in (("APPROX", APPROX), ("CHOICE", CHOICE), ("VALUE", VALUE)):
                for m in pat.finditer(ln):
                    a = m.start()
                    if "The author (" in ln[:a] or any(q0 < a < q1 for q0, q1 in quotes):
                        continue
                    if kind != "APPROX" and (transitive or textbook
                                             or any(x0 <= a < x1 for x0, x1 in allowed)):
                        continue
                    held.setdefault(c["name"], []).append((kind, m.group(0), ln.strip()))
            for pat, _instead in WORDS:
                for m in re.finditer(pat, ln, flags=re.I):
                    a = m.start()
                    if any(s.start() <= a < s.end() for s in CODE_SPAN.finditer(ln)):
                        continue
                    if any(s.start() <= a < s.end() for s in IDENT.finditer(ln)) or "The author (" in ln[:a]:
                        continue
                    held.setdefault(c["name"], []).append(("WORD", m.group(0), ln.strip()))
            # Document 3's addition: a message number anywhere in a docstring (check.py (l): no
            # message number on the page, visible or not)
            for m in re.finditer(r"msg_\d+", ln):
                held.setdefault(c["name"], []).append(("MSG", m.group(0), ln.strip()))
    # A message number in a statement cannot be held (the card prints the statement in full): it is
    # reported here, and check.py (l) fails on it until the Lean's comment changes.
    msg_in_statements = [(c["name"], m.group(0)) for _p, _t, c in chosen
                         for m in re.finditer(r"msg_\d+", c["statement"])]

    def gl_line(c, point):
        w = status_word(c["name"], c["file"], c["kind"])
        rev = review_of(c["name"], c["file"])
        revtxt = (" (%s)" % rev) if (w == "PROVED" and rev) else ""
        return ('<p class="gl">%s · %s%s · serves %s · <a class="ll" href="%s"><code>%s</code>, line %d</a></p>'
                % (KIND.get(c["kind"], c["kind"]), pill_for(w), E(revtxt), E(point), E(c["url"]),
                   E(c["file"]), c["line"]))

    def card_html(c, point):
        doc = c["doc"]
        parts = ['<div class="card" id="c-%s">' % E(c["name"]),
                 '<h3><code>%s</code></h3>' % E(c["full"]),
                 gl_line(c, point),
                 '<div class="cp"><b>Statement</b><pre class="src">%s</pre></div>' % lean_text(c["statement"])]
        if doc and c["name"] in held:
            kinds = {k for k, _w, _l in held[c["name"]]}
            msg = "MSG" in kinds
            kinds.discard("MSG")
            why = ("" if not kinds else
                   "number words that this page's number check flags" if "WORD" not in kinds else
                   "words that this page's word check flags" if kinds == {"WORD"} else
                   "number words and words that this page's checks flag")
            if msg:
                why = (why + " and message numbers") if why else "message numbers"
            parts.append('<div class="cp"><b>Docstring</b> at the link, directly above the statement. It is not '
                         "printed here because the library's own words in it hold %s; it carries nothing.</div>" % why)
        elif doc:
            parts.append('<div class="cp"><b>Docstring</b><pre class="src">%s</pre></div>' % lean_text(doc))
        else:
            parts.append('<div class="cp"><b>Docstring</b> none in the source.</div>')
        parts.append("</div>")
        return "\n".join(parts)

    with open(os.path.join(ART, "DOCSTRINGS_HELD.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("Docstrings of cited Lean declarations that check_numbers.py or check_words.py flags, or that hold a\n")
        fh.write("message number (MSG); their cards in Appendix C hold the statement only. Written by\n")
        fh.write("doc3\\tools\\build.py at each build.\n\n")
        for n, hits in sorted(held.items()):
            for kind, word, ln in hits:
                fh.write("%s\t%s\t%s\t%s\n" % (n, kind, word, ln))
        if msg_in_statements:
            fh.write("\nA message number in a STATEMENT (printed in full on its card; check.py (l) fails on it until the\n")
            fh.write("Lean's comment changes, a COMMENT ONLY change for the controller):\n")
            for n, w in msg_in_statements:
                fh.write("%s\tSTATEMENT\t%s\n" % (n, w))

    # Appendix C
    blocks = []
    for point, title, names in GROUPS:
        blocks.append('<h3 id="cg-%s">%s</h3>' % (re.sub(r"[^0-9a-zA-Z]", "", point),
                                                  E("Result %s · %s" % (point, title))))
        blocks.extend(card_html(card_of[n], point) for n, _f in names)
    appx = "\n".join(blocks)
    words_of = Counter(status_word(c["name"], c["file"], c["kind"]) for _p, _t, c in chosen)
    n_thm = sum(1 for _p, _t, c in chosen if is_thm(c["kind"]))
    n_pend = words_of["PROVED, REVIEW PENDING"]
    n_tb = words_of["TEXTBOOK CASE"]
    n_proved = words_of["PROVED"]

    # Section 5: one row per theorem with a card
    rows = []
    for point, _title, names in GROUPS:
        for n, _f in names:
            c = card_of[n]
            if not is_thm(c["kind"]):
                continue
            w = status_word(n, c["file"], c["kind"])
            if w == "PROVED":
                rev = review_of(n, c["file"]) or ""
            elif w == "PROVED, REVIEW PENDING":
                rev = "to come"
            else:
                rev = ""
            rows.append('<tr><td>%s</td><td>%s</td><td><code>%s</code>, line %d</td><td>%s</td><td>%s</td></tr>'
                        % (E(point), link_card(c), E(c["file"].split("Proofs/")[-1]), c["line"],
                           pill_for(w), E(rev)))
    s5 = "\n".join(rows)

    # Section 4: the list of the Lean statements used, in the order of the chain
    lst = []
    for point, title, names in GROUPS:
        items = ", ".join(link_card(card_of[n]) for n, _f in names)
        lst.append('<li id="s4-list-%s"><b>%s</b> %s: %s</li>'
                   % (re.sub(r"[^0-9a-zA-Z]", "", point), E(point), E(title), items))
    leanlist = '<ul class="plain">\n' + "\n".join(lst) + "\n</ul>"

    # the parts, the figures, Appendix D and the table of 3.4
    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))
    text = text.replace("<!--EXHIBIT-->", read_part("gen_exhibit.html"))
    text = text.replace("<!--TABLE34-->", read_part("gen_table34.html"))

    used = set()
    pending = []          # (name, file, kind)
    a5 = []
    ce_used = []
    with open(os.path.join(ROOT, FUNCTIONS), encoding="utf-8") as fh:
        fpage = re.sub(r"(?i)<wbr\s*/?>", "", fh.read())
    funcs_used = []

    def rep_link_general(m):
        n = m.group(2)
        if n not in general:
            raise SystemExit("{{G:%s}} is not in project/general_links.json" % n)
        used.add(n)
        s = '<a class="ll" href="%s"><code>%s</code></a>' % (E(general[n]["url"]), E(n))
        if m.group(1) == "GS":
            s += " " + pill_for(status_of(n))
        return s

    def rep_link_card(m):
        n = m.group(2)
        if n not in card_of or n in general:
            raise SystemExit("{{L:%s}}: not a card of an older file" % n)
        used.add(n)
        s = link_card(card_of[n])
        if m.group(1) == "LS":
            s += " " + pill_for(status_of(n))
        return s

    def rep_status(m):
        return pill_for(status_of(m.group(1)))

    def rep_card(m):
        n = m.group(1)
        if n not in card_of:
            raise SystemExit("{{C:%s}} has no card in Appendix C" % n)
        return '<a href="#c-%s">its card</a>' % E(n)

    def rep_stub(m):
        k = m.group(1)
        if k not in stubs:
            raise SystemExit("{{D:%s}} is not in project/stubs.json" % k)
        return ('<a class="ph" href="%s">Lean proof to come: <code>%s</code></a>'
                % (E(stubs[k]["url"]), E(stubs[k]["file"].split("Proofs/")[-1])))

    def rep_a5(m):
        n = m.group(1)
        if not re.fullmatch(r"[1-9]\d*", n):
            raise SystemExit("{{A5:%s}}: a stub's number is a whole number from 1 up" % n)
        a5.append(int(n))
        return ('<a class="ph5" data-stub="STUB-D5-%s" href="%s">proof to come with "Conservation Requires '
                'That Changes Are Instantaneous"</a>' % (n, E(stubs["at-once"]["url"])))

    def rep_pending(m):
        kind, n, f = m.group(1), m.group(2).strip(), m.group(3).strip()
        if not f.startswith("Proofs/General/") or not f.endswith(".lean"):
            raise SystemExit("{{%s:%s|%s}}: the file must be a general file (Proofs/General/...lean)" % (kind, n, f))
        if n in general:
            raise SystemExit("{{%s:%s}} is in general_links.json now: write {{GS:%s}}" % (kind, n, n))
        pending.append((n, f, kind))
        if kind == "PW":
            return ('<a class="ph pend" href="%s"><code>%s</code>, Lean proof being written</a>'
                    % (E(PUB_URL + f), E(n)))
        if kind == "PR":
            return '<a class="ph pr" href="%s"><code>%s</code>, %s</a>' % (E(PUB_URL + f), E(n), PR_WORDS)
        return '<a class="ph pc" href="%s"><code>%s</code>, Lean proof to come</a>' % (E(PUB_URL + f), E(n))

    def rep_func(m):
        k = m.group(1)
        if not re.fullmatch(r"F\d+-\d+", k):
            raise SystemExit("{{F:%s}}: write {{F:Fk-n}}, as the functions page's anchors" % k)
        row = re.search(r'<tr id="%s">(.*?)</tr>' % re.escape(k), fpage, flags=re.S)
        if not row:
            raise SystemExit("{{F:%s}}: the functions page (%s) has no row #%s" % (k, FUNCTIONS, k))
        lab = re.search(r'<td class="id">(.*?)</td>', row.group(1), flags=re.S)
        nam = re.search(r'<span class="fname">(.*?)</span>', row.group(1), flags=re.S)
        if not lab or not nam:
            raise SystemExit("{{F:%s}}: the functions page's row #%s has no label or no name" % (k, k))
        label = html.unescape(re.sub(r"<[^>]+>", "", lab.group(1))).strip()
        name = html.unescape(re.sub(r"<[^>]+>", "", nam.group(1))).strip()
        if label != k.replace("-", "."):
            raise SystemExit("{{F:%s}}: the row's label is %s" % (k, label))
        funcs_used.append((k, name))
        return '<a class="fn" href="%s#%s">%s <code>%s</code></a>' % (FUNCTIONS, k, E(label), E(name))

    def rep_ce(m):
        n = m.group(1)
        if n not in CE_PAGES:
            raise SystemExit("{{CE:%s}}: there are counterexample pages 1, 2 and 3" % n)
        f, title = CE_PAGES[n]
        ce_used.append(n)
        return '<a class="ce" href="%s">Counterexample %s: %s</a>' % (f, n, E(title))

    text = re.sub(r"\{\{(GS|G):([^}|]+)\}\}", rep_link_general, text)
    text = re.sub(r"\{\{(LS|L):([^}|]+)\}\}", rep_link_card, text)
    text = re.sub(r"\{\{S:([^}|]+)\}\}", rep_status, text)
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_card, text)
    text = re.sub(r"\{\{A5:([^}|]+)\}\}", rep_a5, text)
    text = re.sub(r"\{\{D:([^}|]+)\}\}", rep_stub, text)
    text = re.sub(r"\{\{(PW|PC|PR):([^}|]+)\|([^}]+)\}\}", rep_pending, text)
    text = re.sub(r"\{\{F:([^}|]+)\}\}", rep_func, text)
    text = re.sub(r"\{\{CE:([^}|]+)\}\}", rep_ce, text)
    if a5 and sorted(set(a5)) != list(range(1, max(a5) + 1)):
        missing = [k for k in range(1, max(a5) + 1) if k not in a5]
        raise SystemExit("{{A5:n}}: the numbers used must be 1 to %d; missing: %s"
                         % (max(a5), ", ".join(map(str, missing))))
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--(?:FIG|EXHIBIT|TABLE34)[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # the generated parts go in last, so that the Lean's own text is never read as a placeholder
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", s5).replace("<!--LEANLIST-->", leanlist)
    text = text.replace("<!--NCARDS-->", str(len(chosen))).replace("<!--NTHM-->", str(n_thm))
    text = text.replace("<!--NDEF-->", str(len(chosen) - n_thm)).replace("<!--NPENDING-->", str(n_pend))
    text = text.replace("<!--NPROVED-->", str(n_proved)).replace("<!--NTEXTBOOK-->", str(n_tb))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|LEANLIST|N[A-Z]+)[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # the list of the places that wait on Lean being written or to come, and on the other pages
    cnt = Counter(pending)
    cecnt = Counter(ce_used)
    with open(os.path.join(ART, "PENDING_LINKS.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("PENDING_LINKS.txt, written by doc3\\tools\\build.py at each build.\n")
        fh.write("1. Lean statements not yet public: name, file, kind (PW: {{PW:name|file}}, \"Lean proof being\n")
        fh.write("   written\"; PC: {{PC:name|file}}, \"Lean proof to come\"; PR: {{PR:name|file}}, proved and\n")
        fh.write("   reviewed, its file not yet public), and how many places of the page write it.\n")
        fh.write("   After the push and make_lean_links.py, every {{PW:name|file}}, {{PC:name|file}} and {{PR:name|file}} in\n")
        fh.write("   doc3\\parts\\ whose name is then in general_links.json becomes {{GS:name}}; build.py stops until then.\n\n")
        for (n, f, k), c in sorted(cnt.items()):
            fh.write("%s\t%s\t%s\t%d places\n" % (n, f, k, c))
        if not cnt:
            fh.write("(none)\n")
        fh.write("\n2. The counterexample pages, {{CE:n}}: page, built by the other builder.\n\n")
        for n in sorted(CE_PAGES):
            f, title = CE_PAGES[n]
            exists = os.path.isfile(os.path.join(ROOT, f))
            fh.write("Counterexample %s: %s\t%s\t%d places\t%s\n"
                     % (n, title, f, cecnt.get(n, 0), "exists now" if exists else "NOT YET BUILT"))
        fh.write("\n3. Stubs to \"Conservation Requires That Changes Are Instantaneous\", {{A5:n}}: %d places, numbers 1 to %d.\n"
                 % (len(a5), max(a5) if a5 else 0))
    never = [c["name"] for _p, _t, c in chosen if c["name"] not in used]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "cards", len(chosen), "theorems", n_thm,
          "proved", n_proved, "review pending", n_pend, "textbook case", n_tb,
          "pending links", len(pending), "names", len(cnt), "A5 stubs", len(a5),
          "CE links", len(ce_used), "F links", len(funcs_used))
    if held:
        print("docstrings held (DOCSTRINGS_HELD.txt):", ", ".join(sorted(held)))
    for n, w in msg_in_statements:
        print("NOTE the Lean statement of %s holds %s in a comment; its card prints it, and check.py (l) fails "
              "on it until the Lean's comment changes" % (n, w))
    if never:
        print("names with a card but no link in the hand-written text:", ", ".join(never))


if __name__ == "__main__":
    main()
