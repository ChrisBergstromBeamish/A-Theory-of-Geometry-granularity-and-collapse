# build.py: assemble the working page granularity-the-grain.html ("The Grain") from ..\parts\.
# Adapted from docs\force-gravity-overlap\tools\build.py, itself adapted from GR-Dec 3\doc3\tools\build.py
# (BUILD-granularity-the-grain, 6 December 2026); neither model is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      lean-proofs (general-relativity), the local clone of the public repository
#      particle-reconstruction-lean-proofs at its release tag v1.2.0, the patterns root (local only, not
#      public), or a working copy in the index repository (theory_repo); finds its line; copies its
#      statement (from the keyword to the ":=" that opens the proof, or a definition whole) character for
#      character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed: they are
#      the library's narrative and carry nothing) and Section 5's table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: a public one links to its line in its public repository;
#                      an index working copy links to its file in the index repository; a declaration
#                      of the patterns root is printed as code with a dashed border ("not public");
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
#        {{T:name}}    a Lean statement of this document still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page; the file
#                      must exist;
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\granularity-the-grain
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "granularity-the-grain.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

# The status words, each with its pill class.
PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "PLACED, NOT PUBLIC": "pl", "PROVED IN SCRATCH": "sc",
        "TO COME": "tc"}

R2 = "Patterns/Round2/GranularityTheGrain.lean"
LS = "minimum-scale/MinimumScale/LeastStep.lean"
GPS = "docs/object-granularity/derive/scripts/GrainPremise.lean"
CKG = "docs/object-granularity/reviews/check_derive_grain_premise_scripts/CheckGrain.lean"
CKT = "docs/object-granularity/reviews/check_derive_tick_scripts/CheckTick.lean"
PLACED = ("plan/FROZEN.json row %d, held by this document; placed 6 December 2026 (built, kernel-checked, "
          "standard axioms); independent review to come")
SCR = "scratch Lean in the index repository (%s); standard axioms; not placed in a library"
# Every cited declaration: name -> (root, file, status word, note, point, card?, frozen text or "")
#   root PUB: lean-proofs, general-relativity folder; PRL: particle-reconstruction-lean-proofs v1.2.0;
#   PAT: the patterns root (local only); WC: the index repository (TR).
# Statuses: plan\PROOFS.json and plan\FROZEN.json as read on 6 December 2026; the SPEC's F.3 for the four
# LeastStep statements (built, local only, not in release 1.2.0).
DECLS = [
    # 3.1 the whole values (U-i), called from object-granularity 3.2; A1 through calibrated_packet
    ("wave_exists_iff_wholeTurn", "PRL", "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean",
     "PROVED, REVIEW PENDING", "the standing-wave axiom's equivalence", "3.1", True, ""),
    ("wholeTurn_iff", "PRL", "collapse/collapse-from-observation/CollapseFromObservation/Admission.lean",
     "PROVED, REVIEW PENDING", "", "3.1", True, ""),
    ("least_sector", "PRL", "minimum-scale/MinimumScale/Action.lean", "PROVED, REVIEW PENDING", "", "3.1", True, ""),
    ("action_difference", "PRL", "minimum-scale/MinimumScale/Action.lean", "PROVED, REVIEW PENDING", "", "3.1", True, ""),
    ("calibrated_packet", "PRL", "minimum-scale/MinimumScale/Action.lean", "PROVED, REVIEW PENDING",
     "A1 for a packet; its hypothesis hcycle is K-X.7 (UNTRACED)", "3.1", True, ""),
    # 3.2 the grain in time (U-ii)
    ("phase_estimate", "PRL", "minimum-scale/MinimumScale/Pairing.lean", "PROVED, REVIEW PENDING", "", "3.2", True, ""),
    ("pure_time", "PRL", "minimum-scale/MinimumScale/Pairing.lean", "PROVED, REVIEW PENDING",
     "no successor hypothesis; no read-inside premise", "3.2", True, ""),
    ("grain_sites", "PUB", "Proofs/General/PastZero2.lean", "PROVED",
     "independently checked (plan/PROOFS.json); part (ii) is called", "3.2", True, ""),
    ("distinguishable_times", "WC", GPS, "PROVED IN SCRATCH", SCR % "call chain g3", "3.2", True, ""),
    ("common_frequency", "PRL", "minimum-scale/MinimumScale/Pairing.lean", "PROVED, REVIEW PENDING",
     "a common specific case (Section 7.4)", "3.2", True, ""),
    # 3.3 the grain in space and time (U-iii)
    ("ovl", "PAT", R2, "DEFINITION", "the overlap of a displaced configuration (the frozen definition)", "3.3", True,
     "freeze_cores/Round2_GrainTheGrainCore.lean"),
    ("distinguishable_finite_action", "PAT", R2, "PLACED, NOT PUBLIC", PLACED % 56, "3.3", True,
     "reviews/CHECK-FREEZE-ROUND2_work/lean/Replacements_Patterns.lean"),
    ("least_step_exists", "PAT", LS, "PROVED, NOT PUBLIC",
     "built, local only, not in release 1.2.0 (kernel replay exit 0)", "3.3", True, ""),
    ("packet_step", "PRL", "minimum-scale/MinimumScale/Pairing.lean", "PROVED, REVIEW PENDING", "", "3.3", True, ""),
    ("ms25_strict", "PAT", LS, "PROVED, NOT PUBLIC",
     "built, local only, not in release 1.2.0; no successor hypothesis", "3.3", True, ""),
    ("d_le_dist", "WC", GPS, "PROVED IN SCRATCH", SCR % "a step of g3", "3.3", True, ""),
    ("distinguishable_placements", "WC", GPS, "PROVED IN SCRATCH", SCR % "call chain g3", "3.3", True, ""),
    # 3.4 the grain on each internal space (U-iv)
    ("partOn", "PAT", R2, "DEFINITION", "the part of a wave on a finite set of modes (the frozen definition)", "3.4",
     True, "freeze_cores/Round2_GrainCore.lean"),
    ("distinguishable_waves_finite", "PAT", R2, "PLACED, NOT PUBLIC", PLACED % 55, "3.4", True,
     "reviews/CHECK-FREEZE-ROUND2_work/lean/Replacements_Mathlib.lean"),
    ("unit_sep", "WC", GPS, "PROVED IN SCRATCH", SCR % "a step of GP-3", "3.4", True, ""),
    ("tail_share_le", "WC", GPS, "PROVED IN SCRATCH", SCR % "a step of GP-3", "3.4", True, ""),
    ("finite_of_near_finite_dim", "WC", GPS, "PROVED IN SCRATCH", SCR % "a step of GP-3", "3.4", True, ""),
    ("truncated_mean_core", "WC", CKG, "PROVED IN SCRATCH", SCR % "the check's Lean", "3.4", True, ""),
    # 3.5 Theorem 4.4
    ("scale", "PAT", R2, "DEFINITION", "the scaled packet (the frozen definition)", "3.5", True,
     "freeze_cores/Round2_GrainTheGrainCore.lean"),
    ("packet_scaling", "PAT", R2, "PLACED, NOT PUBLIC", PLACED % 57, "3.5", True,
     "reviews/CHECK-FREEZE-ROUND2_work/lean/Replacements_Patterns.lean"),
    ("no_class_floor_without_action_floor", "WC", CKG, "PROVED IN SCRATCH", SCR % "L2, an instance of g2", "3.5", True, ""),
    ("no_space_floor_without_inside", "WC", CKG, "PROVED IN SCRATCH", SCR % "L3, an instance of g2", "3.5", True, ""),
    ("rescaled_comparison", "PRL", "minimum-scale/MinimumScale/Pairing.lean", "PROVED, REVIEW PENDING",
     "an instance of g2 (the coefficients only)", "3.5", True, ""),
    ("smaller_action_same_pairing", "PRL", "minimum-scale/MinimumScale/Pairing.lean", "PROVED, REVIEW PENDING",
     "keeps every overlap and Q/E; not the carrier of A1's need", "3.5", True, ""),
    ("class_floor_strict", "WC", CKT, "PROVED IN SCRATCH", SCR % "CHECK-DERIVE-TICK's Lean", "3.5", True, ""),
    # 3.6 N patterns, every observer, every history
    ("clockStep_from_conservation", "PUB", "Proofs/General/Clock.lean", "PROVED", "REV-10, its corrections applied",
     "3.6", True, ""),
    ("bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED", "REV-9, REV-10, its corrections applied",
     "3.6", True, ""),
    ("same_clock_iff_fdr_integral_zero", "PUB", "Proofs/FieldEquations/SameClock.lean", "PROVED",
     "GR_PROMPT.md section 2: proved, reviewed", "3.6", True, ""),
    ("moving_observer_reads", "PUB", "Proofs/General/Motion.lean", "PROVED, REVIEW PENDING",
     "GR_PROMPT.md section 2: proved, review pending", "3.6", True, ""),
    ("least_step_bound", "PAT", LS, "PROVED, NOT PUBLIC", "built, local only, not in release 1.2.0", "3.6", True, ""),
    ("least_step", "PAT", LS, "PROVED, NOT PUBLIC", "built, local only, not in release 1.2.0; on NEAREST", "3.6", True, ""),
    ("dt10", "WC", CKG, "PROVED IN SCRATCH", SCR % "the check's Lean", "3.6", True, ""),
    # 3.7 what the grain does not carry (U-v)
    ("whole_value_leaves_modes_unbounded", "WC", GPS, "PROVED IN SCRATCH", SCR % "c3 (i); not frozen", "3.7", True, ""),
    ("modes_unbounded_near_one_mode", "PAT", R2, "PLACED, NOT PUBLIC", PLACED % 53 + " (c3, output (ii))", "3.7",
     True, "freeze_cores/Round2_GrainCore.lean"),
    ("finite_modes_under_band_trips", "PAT", R2, "PLACED, NOT PUBLIC", PLACED % 54 + " (c4)", "3.7", True,
     "freeze_cores/Round2_GrainCore.lean"),
]

# This document's own Lean statements still to come (SPEC list (c); 3.R).
TO_COME = {
    "granular_premise": "R",
}

POINT_TITLES = {
    "3.1": "The task in mathematics: GRAIN-U, and the whole values it starts from",
    "3.2": "The grain in time",
    "3.3": "The grain in space and time",
    "3.4": "The grain on each internal space",
    "3.5": "A continuous universe is impossible: Theorem 4.4",
    "3.6": "N patterns, every observer, every history",
    "3.7": "What the grain does not carry",
}

E = html.escape
DECL_RE = r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])"


def root_path(root, rel):
    base = {"PUB": PUB, "PRL": PRL, "PAT": PAT, "WC": TR}.get(root)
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
                      or ln.lstrip().startswith("--")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load_decls(general):
    cards = {}
    for name, root, rel, word, note, point, card, frozen in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card,
             "frozen": frozen}
        path = root_path(root, rel)
        if not os.path.isfile(path):
            raise SystemExit("no file for %s: %s" % (name, path))
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().replace("\r", "").split("\n")
        pat = re.compile(DECL_RE % re.escape(name))
        hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
        if len(hits) != 1:
            raise SystemExit("not one declaration of %s in %s: %d" % (name, rel, len(hits)))
        k = hits[0]
        kind = pat.match(lines[k]).group(1)
        d["line"] = k + 1
        d["kind"] = kind
        d["statement"] = statement_of(lines, k, kind)
        if "msg_" in d["statement"]:
            raise SystemExit("a message number in the statement of " + name)
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % (k + 1)
            if name in general:
                g = general[name]
                if g["file"] != rel or g["line"] != k + 1:
                    raise SystemExit("general_links.json and the public clone differ for %s: %s:%s, %s:%s"
                                     % (name, g["file"], g["line"], rel, k + 1))
        elif root == "PRL":
            d["url"] = PRL_URL + rel + "#L%d" % (k + 1)
        elif root == "WC":
            d["url"] = "../../" + rel
        if frozen:
            fp = os.path.join(TR, frozen.replace("/", os.sep))
            if not os.path.isfile(fp):
                raise SystemExit("no frozen file for %s: %s" % (name, fp))
            with open(fp, encoding="utf-8") as fh:
                body = fh.read()
            if not re.search(r"(?m)^(?:noncomputable\s+)?(?:theorem|lemma|def)\s+%s\b" % re.escape(name), body):
                raise SystemExit("the frozen file of %s does not declare it" % name)
            d["frozen_url"] = "../../" + frozen
        cards[name] = d
    return cards


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "PRL":
        return '<a class="lp" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] == "PUB":
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a> (lean-proofs)' % (
            E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "PRL":
        return '<a class="lp" href="%s"><code>%s</code>, line %d</a> (particle-reconstruction-lean-proofs v1.2.0)' % (
            E(d["url"]), E(d["file"]), d["line"])
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>, line %d (index repository, working copy)' % (
            E(d["url"]), E(d["file"]), d["line"])
    s = '<code>%s</code>, line %d (patterns root, local only, not public)' % (E(d["file"]), d["line"])
    if d.get("frozen_url"):
        s += '; the frozen text: <a class="wc" href="%s">%s</a>' % (E(d["frozen_url"]), E(os.path.basename(d["frozen"])))
    return s


def read_part(name):
    path = os.path.join(PARTS, name)
    if not os.path.isfile(path):
        raise SystemExit("no part %s" % path)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards = load_decls(general)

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
        used[n] += 1
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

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
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
    blocks = []
    for point in sorted(POINT_TITLES):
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

    # Section 5's table: every cited theorem, then this document's statements to come
    rows = []
    for d in cards.values():
        if d.get("kind") in ("def", "abbrev", "structure"):
            continue
        note = E(d["note"]) if d["note"] else ""
        rows.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                    % (E(d["point"]), link(d), where(d), pill(d["word"]), note))
    tc_rows = []
    for n, cardid in TO_COME.items():
        tc_rows.append('<tr><td>%s</td><td><a class="tcl" href="#card-%s"><code>%s</code></a></td><td>%s</td></tr>'
                       % (E(cardid), E(cardid), E(n), pill("TO COME")))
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
    print("to come cited:", dict(tc_used))
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
