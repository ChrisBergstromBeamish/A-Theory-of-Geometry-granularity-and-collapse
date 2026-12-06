# build.py: assemble the working page attr-handedness.html ("Handedness in the weak interaction") from
# ..\parts\. Adapted (BUILD-attr-handedness, 6 December 2026) from attr-standing-waves' copy (itself from
# collapse-velocity's, force-gravity-overlap's and GR-Dec 3\doc3\tools\build.py); none of them is changed.
# Changed here: the list of cited declarations; a fifth root, SCR (a local scratch file of a check, not in
# the index repository and not public: printed as code, never linked); the statuses FROZEN, PROVED IN
# SCRATCH, PROPOSAL, PLACED. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of a public repository
#      (lean-proofs, general-relativity; or particle-reconstruction-lean-proofs), the patterns root
#      (local only, not public), a working copy in the index repository (the drafts and proofs in
#      scratch under docs\), or a local scratch file (SCR); finds its line; copies its statement (from
#      the keyword to the ":=" that opens the proof, or a definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and
#      Section 5's table of the declarations with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders:
#        {{L:key}}     a cited declaration: a public one links to its line in the public repository;
#                      an index working copy links to its file; a patterns-root or scratch one is code;
#        {{LS:key}}    the same, followed by its status word;
#        {{S:key}}     the status word alone;
#        {{C:key}}     a link to its statement in Appendix C;
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; it must exist;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\attr-handedness
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "attr-handedness.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
SCRATCH = r"LEAN\patterns_codex2"
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "vr",
        "FROZEN, PROVED IN SCRATCH": "vr", "PROPOSAL, PROVED IN SCRATCH": "fz", "FALSE AS FIRST WRITTEN": "tc", "GAP": "tc"}

HAND = "particle-patterns/ParticlePatterns/Handedness.lean"
H1R = "HAND-1: built, kernel replay exit 0, one independent review (PASS WITH FINDINGS), one round of edits; patterns root, not public"
GB3 = "docs/general-batch-3/codex_draft/GeneralBatch3.lean"
GB3N = ("the draft of the general cards (general-batch-3), edition FIX-DRAFTS-6 (the check's corrections "
        "applied; compiled, exit 0); its first edition checked by CHECK-DRAFT-GENERAL-BATCH-3")
GB3K = ("the checker's own statement, word for word, added to the draft by FIX-DRAFTS-6 (compiled, exit 0); "
        "proved first in the check's scratch")
R50 = "docs/attr-handedness/reviews/PROVE-ROW-50_work/lean_copy/ProveRow50.lean"
R50A = "docs/attr-handedness/reviews/PROVE-ROW-50_work/lean_copy/Row50Angle.lean"
C4P = "docs/attr-handedness/reviews/check_derive_hand_c4_scripts/C4Proofs.lean"
KB = "check_general_batch_3/k_block.lean"
KBN = "the checker's own statement (CHECK-DRAFT-GENERAL-BATCH-3, section 7), proved in its local scratch; not in the index repository, not public"
CDD = "docs/collapse-decay/codex_draft/CollapseDecay.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
SR1 = "Proofs/SR/FromConservation.lean"
SR1N = "SR-1, certified 1 December 2026 (49 theorems); its review not read here"
ODN = "ODDS-1, certified 1 December 2026; its review not read here; THEORY_COMMON 2a (settled)"

# (key, Lean name, root, file, status word, note, point, card in Appendix C?)
DECLS = [
    # 3.1 the reading
    ("handed_reading", "handed_reading", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; card C1", "3.1", True),
    ("doublet_vector_square", "doublet_vector_square", "PRL", "Patterns/Finite/Algebra.lean", "PROVED, REVIEW PENDING",
     "public; no independent review on file", "3.1", True),
    ("spin_projection", "spin_projection", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.1", True),
    # 3.2 the mirror
    ("handed_orientations", "handed_orientations", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; C1's test, every orthogonal R", "3.2", True),
    # 3.3 the clock
    ("one_phase_on_any_clock", "one_phase_on_any_clock", "WC", GB3, "PROVED IN SCRATCH",
     GB3N + ": AGREE AFTER CORRECTION (D11, the class in words); card C2", "3.3", True),
    ("moving_observer_reads", "moving_observer_reads", "PUB", "Proofs/General/Motion.lean", "PROVED, REVIEW PENDING",
     "public; GR_PROMPT section 2: proved, review pending", "3.3", True),
    ("clock_one_iff_fdr_integral_to_infinity_zero", "clock_one_iff_fdr_integral_to_infinity_zero", "PUB",
     "Proofs/FieldEquations/SameClock.lean", "PROVED", "public; reviewed (GR_PROMPT section 5)", "3.3", True),
    ("same_clock_iff_fdr_integral_zero", "same_clock_iff_fdr_integral_zero", "PUB",
     "Proofs/FieldEquations/SameClock.lean", "PROVED", "public; reviewed (GR_PROMPT section 2)", "3.3", True),
    # 3.4 the change of observer and the two boost actions
    ("change_of_frame_every_direction", "change_of_frame_every_direction", "WC", R50, "FROZEN, PROVED IN SCRATCH",
     "plan/FROZEN.json row 50 (index 49), statement byte for byte as frozen; proved by PROVE-ROW-50; not yet checked by a second party; card C4", "3.4", True),
    ("det_alongLine", "det_alongLine", "WC", R50, "PROVED IN SCRATCH", "a step inside row 50's proof (PROVE-ROW-50)", "3.4", True),
    ("addVel_line", "addVel_line", "WC", R50, "PROVED IN SCRATCH",
     "plan/FROZEN.json row 51; a step inside row 50's proof (gate point 7; the project manager's decision of 6 December 2026)", "3.4", True),
    ("c4_hypotheses_met_every_kappa", "c4_hypotheses_met_every_kappa", "PAT", "Patterns/Round2/AttrHandedness.lean",
     "PLACED, NOT PUBLIC", "plan/FROZEN.json row 52; placed by LEAN-WRITER-2 (lake build and leanchecker exit 0); no independent review on file", "3.4", True),
    ("row50_witness", "row50_witness", "WC", R50, "PROVED IN SCRATCH", "an instance of the guard at three distance coordinates, every κ ≥ 0", "3.4", True),
    ("rest_vel_iff_inside", "rest_vel_iff_inside", "WC", C4P, "PROVED IN SCRATCH",
     "CHECK-DERIVE-HAND-C4: given hSR1, hturn and hcomp, hrest ∧ hvel ⟺ every member is a turn after a change along a line", "3.4", True),
    ("turn_angle_every_direction", "turn_angle_every_direction", "WC", R50A, "PROPOSAL, PROVED IN SCRATCH",
     "the angle (2.4) with its sense: frozen in words only (row 50's obligation_in_words); this Lean text is PROVE-ROW-50's proposal for the next freeze round", "3.4", True),
    ("two_boost_actions", "two_boost_actions", "WC", GB3, "PROVED IN SCRATCH",
     GB3N + ": AGREE AFTER CORRECTION (D3, D4); card C3", "3.4", True),
    ("exp_involution", "exp_involution", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; card C5a", "3.4", True),
    ("K2_overtake_reverses", "K2_overtake_reverses", "SCR", KB, "PROVED IN SCRATCH", KBN + "; the SPEC's C3 (iii), queue B3-3", "3.4", True),
    ("compose_inside", "compose_inside", "PUB", SR1, "PROVED, REVIEW PENDING", SR1N, "3.4", True),
    ("gam_compose", "gam_compose", "PUB", SR1, "PROVED, REVIEW PENDING", SR1N, "3.4", True),
    ("no_negative_kappa", "no_negative_kappa", "PUB", SR1, "PROVED, REVIEW PENDING", SR1N, "3.4", True),
    ("galilean_excluded", "galilean_excluded", "PUB", SR1, "PROVED, REVIEW PENDING", SR1N, "3.4", True),
    # 3.5 the shares
    ("boosted_norm_eigen", "boosted_norm_eigen", "WC", GB3, "PROVED IN SCRATCH",
     GB3K + " (its K1b); the strongest form of C5 (i) (the SPEC, queue B3-2)", "3.5", True),
    ("boosted_norm_first_form_iff_unit", "boosted_norm_first_form_iff_unit", "WC", GB3, "PROVED IN SCRATCH",
     GB3K + " (its K1c): the first wording holds exactly at unit eigenvectors", "3.5", True),
    ("boost_norm", "boost_norm", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; C5 (i) for every involution and eigenvector", "3.5", True),
    ("boosted_shares", "boosted_shares", "WC", GB3, "PROVED IN SCRATCH",
     GB3N + ": AGREE AFTER CORRECTION (D1: clause (i) holds alone for every involution); card C5", "3.5", True),
    ("boosted_norm_false_at_zero", "boosted_norm_false_at_zero", "WC", GB3, "FALSE AS FIRST WRITTEN",
     GB3N + ": proves that C5 (i) as first written fails (at u = 0; K1c: at every eigenvector of norm other than 1)", "3.5", True),
    ("family_rigidity", "family_rigidity", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; C5 (ii)", "3.5", True),
    ("wu_from_polarization", "wu_from_polarization", "WC", GB3, "PROVED IN SCRATCH",
     GB3N + ": AGREE AFTER CORRECTION (D8: the abstract multiplet rests on an identification not yet formalized); card C9", "3.5", True),
    ("wu_abstract_multiplet", "wu_abstract_multiplet", "WC", GB3, "GAP",
     "C9 on the abstract J multiplet: a named GAP of FIX-DRAFTS-6 (sorry; no theorem uses it); tested numerically on 220 random matrices there", "3.5", True),
    ("odds_eq_share_of_physical_volume", "odds_eq_share_of_physical_volume", "PUB", "Proofs/Odds/CurvedOdds.lean",
     "PROVED, REVIEW PENDING", ODN, "3.5", True),
    # 3.6 the decay
    ("one_or_several", "one_or_several", "PAT", CFO + "Decay.lean", "PROVED, NOT PUBLIC",
     "PR6 result 10 (DECAY-C, DECAY-C2); patterns root, not public; collapse-decay's SPEC: GENERAL", "3.6", True),
    ("mirror_form", "mirror_form", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.6", True),
    ("mirror_form_general", "mirror_form_general", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; card C8 (every type with an involution)", "3.6", True),
    ("mirror_contrast", "mirror_contrast", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.6", True),
    ("pure_helicity", "pure_helicity", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.6", True),
    ("odds_contrast", "odds_contrast", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.6", True),
    ("separation_share", "separation_share", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.6", True),
    ("separation_test", "separation_test", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.6", True),
    ("split_share_curved", "split_share_curved", "WC", CDD, "PROVED IN SCRATCH",
     "collapse-decay's card D-3 in its draft, checked by CHECK-DRAFT-COLLAPSE-DECAY: AGREE; not frozen", "3.6", True),
    ("odds_gt_flat_iff", "odds_gt_flat_iff", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", ODN, "3.6", True),
    ("curved_odds_strictMono", "curved_odds_strictMono", "PUB", "Proofs/Odds/CurvedOdds.lean", "PROVED, REVIEW PENDING", ODN, "3.6", True),
    # 3.7 the sign tests
    ("product_action", "product_action", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("sign_classification", "sign_classification", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("cpt_test", "cpt_test", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("duplicate_branch", "duplicate_branch", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("helicity_bins", "helicity_bins", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("sketch_characters", "sketch_characters", "PAT", HAND, "PROVED, NOT PUBLIC", H1R + "; an instance of sign_classification", "3.7", True),
    ("clock_rephase", "clock_rephase", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("accepted_rephase", "accepted_rephase", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("accepted_successor", "accepted_successor", "PAT", HAND, "PROVED, NOT PUBLIC", H1R, "3.7", True),
    ("projected_event_clock", "projected_event_clock", "PAT", HAND, "PROVED, NOT PUBLIC", H1R + "; an instance of Ownership.one_clock", "3.7", True),
    ("one_clock", "one_clock", "PAT", CFO + "Ownership.lean", "PROVED, NOT PUBLIC", "patterns root, not public; review state not read here", "3.7", True),
    ("time_lifts_general", "time_lifts_general", "WC", GB3, "PROVED IN SCRATCH", GB3N + ": AGREE; card C6", "3.7", True),
]

POINT_TITLES = {
    "3.1": "The reading: the spin's projection on the motion",
    "3.2": "Both signs in one doublet, and the mirror",
    "3.3": "One phase on every clock",
    "3.4": "The change of observer and the two boost actions",
    "3.5": "The shares, at every speed",
    "3.6": "Where a decay's hand enters",
    "3.7": "The sign tests",
    "3.8": "A store with no rest energy, and a small one",
}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure|opaque)\s+%s(?=[\s:({\[]|$)")


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR, "SCR": SCRATCH}.get(root)
    return os.path.join(base, rel.replace("/", os.sep)) if base else None


def statement_of(lines, i, kind):
    """From line i (0-based): a theorem to the ':=' that opens its proof at bracket depth 0; a definition
    or structure to the first blank line or docstring after it."""
    out = []
    if kind in ("theorem", "lemma"):
        depth = 0
        for ln in lines[i:]:
            cut = None
            j = 0
            if re.match(r"\s*let\s", ln):
                # the ":=" of a "let" inside the statement does not open the proof (added here)
                out.append(ln.rstrip())
                continue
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
    in_doc = False
    for k, ln in enumerate(lines[i:]):
        s = ln.lstrip()
        if kind == "structure" and k > 0 and ln[:1] in (" ", "\t"):
            # a field's docstring inside a structure is left out; the fields are kept
            if in_doc or s.startswith("/--"):
                in_doc = not s.rstrip().endswith("-/")
                continue
        if k > 0 and (not ln.strip() or s.startswith("/--") or s.startswith("/-!") or s.startswith("--")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_decl(lines, name, rel):
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
    k = hits[0]
    return k, pat.match(lines[k]).group(1)


def load_decls(general):
    cards = {}
    differs = set()
    for key, name, root, rel, word, note, point, card in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        if word not in PILL:
            raise SystemExit("no pill for the status " + word)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "card": card}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (key, path))
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        k, kind = find_decl(lines, name, rel)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + key)
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % (k + 1)
            if name in general:
                g = general[name]
                if g["file"] != rel or g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s" % name)
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
            with open(os.path.join(PAT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
                plines = fh.read().replace("\r", "").split("\n")
            pk, pkind = find_decl(plines, name, rel)
            if pk != k or statement_of(plines, pk, pkind) != d["statement"]:
                raise SystemExit("the public copy and the patterns root differ at %s in %s" % (name, rel))
            if plines != lines:
                differs.add(rel)
        elif root == "WC":
            d["url"] = "../../" + rel
        cards[key] = d
    return cards, differs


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
        return ('<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)'
                % (E(d["url"]), E(d["file"]), d["line"]))
    if d["root"] == "SCR":
        return "<code>%s</code>, line %d (a check's local scratch, not public)" % (E(d["file"]), d["line"])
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


def anchor_of(d):
    return "c-" + d["key"].replace(".", "-")


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards, differs = load_decls(general)
    d6_ids = ids_of(D6_LOCAL)

    text = ""
    for name in ORDER:
        t = read_part(name)
        text += t if t.endswith("\n") else t + "\n"
    for fig in sorted(set(re.findall(r"<!--FIG ([A-Za-z0-9_-]+)-->", text))):
        text = text.replace("<!--FIG %s-->" % fig, read_part("fig_%s.html" % fig))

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
        return '<a href="#%s">its statement</a>' % E(anchor_of(cards[n]))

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
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES, key=lambda p: (p == "E", p)):
        ds = [d for d in cards.values() if d["point"] == point and d["card"]]
        if not ds:
            continue
        head = ("Point %s · %s" % (point, POINT_TITLES[point])) if point != "E" else POINT_TITLES[point]
        blocks.append('<h3 id="cg-%s">%s</h3>' % (point.replace(".", ""), E(head)))
        for d in ds:
            kindw = "definition" if d["kind"] in ("def", "abbrev", "structure", "opaque") else "theorem"
            note = (" · " + E(d["note"])) if d["note"] else ""
            blocks.append('<div class="card" id="%s"><h4><code>%s</code></h4>'
                          '<p class="gl">%s · %s%s · %s</p><pre class="src">%s</pre></div>'
                          % (E(anchor_of(d)), E(d["name"]), kindw, pill(d["word"]), note,
                             where(d), E(d["statement"])))
    appx = "\n".join(blocks)

    # Section 5's table
    rows = []
    for d in cards.values():
        note = E(d["note"]) if d["note"] else ""
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), note))
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    words = Counter(d["word"] for d in cards.values())
    text = text.replace("<!--NDECLS-->", str(len(cards)))
    summary = ", ".join("%d %s" % (v, k) for k, v in sorted(words.items(), key=lambda kv: -kv[1]))
    text = text.replace("<!--NWORDS-->", E(summary))
    left = re.findall(r"<!--(?:APPXC|S5TABLE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    if differs:
        print("NOTE public copy differs from the patterns root outside the cited statements:", ", ".join(sorted(differs)))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
