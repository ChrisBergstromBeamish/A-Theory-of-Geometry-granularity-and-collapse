# build.py: assemble the working page collapse-velocity.html ("Velocity") from ..\parts\. Adapted
# (BUILD-collapse-velocity, 6 December 2026) from force-gravity-overlap's copy of GR-Dec 3\doc3\tools\
# build.py; neither is changed. Added here: the root PRL (the local clone of the public repository
# particle-reconstruction-lean-proofs) and the placeholders {{D10:...}}, {{D11:...}}. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      (lean-proofs, general-relativity; or particle-reconstruction-lean-proofs), the patterns root
#      (local only, not public), or a working copy in the index repository (theory_repo\freeze_cores\);
#      finds its line; copies its statement (from the keyword to the ":=" that opens the proof, or a
#      definition whole) character for character;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed: they are
#      the library's narrative and carry nothing) and Section 5's table of proofs with their status;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}    a cited declaration: a public one links to its line in the public repository
#                      (the address general_links.json gives where it has the name, and the line must
#                      agree); an index working copy links to its file in the index repository; a
#                      declaration of the patterns root is printed as code with "not public";
#        {{LS:name}}   the same, followed by its status word;
#        {{S:name}}    the status word alone;
#        {{C:name}}    a link to its statement in Appendix C;
#        {{T:name}}    a Lean statement of this document still to come (its card in Section 4);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#        {{D5:text}}   a link to Document 5 (public page);
#        {{D10:anchor|text}}, {{D11:anchor|text}}  links to Documents 10 and 11 (public pages), the
#                      anchor checked on the local copy in GR-Dec 3;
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
ART = os.path.dirname(HERE)                      # TR\docs\collapse-velocity
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "collapse-velocity.html")
PUB = r"SITES\lean-proofs\general-relativity"
PUB_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/main/general-relativity/"
PRL = r"SITES\particle-reconstruction-lean-proofs"
PRL_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/main/"
PAT = r"LEAN\patterns"
SITE = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
        "Conserve-Energy/")
D10_NAME = ("Document_10_One_Causal_Boundary_for_Every_Observer_Holds_Exactly_Where_the_Integral_of_f_dr_"
            "Between_Them_Is_Zero.html")
D11_NAME = ("Document_11_As_Time_Along_a_Body_Has_No_Bound_Where_the_Clock_Rate_Is_Zero_and_Runs_the_Other_"
            "Way_Past_It_in_Every_Continued_Account_of_an_Observer_in_Free_Motion.html")
OTHER_DOCS = {"D10": (SITE + D10_NAME, os.path.join(GR, D10_NAME)),
              "D11": (SITE + D11_NAME, os.path.join(GR, D11_NAME))}
D6_URL = SITE + "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html"
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D5_URL = SITE + "Document_5_Conservation_Requires_That_Changes_Are_Instantaneous.html"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

# The status words, each with its pill class.
PILL = {"DEFINITION": "df", "PROVED": "fixed", "PROVED, REVIEW PENDING": "rp",
        "PROVED, NOT PUBLIC": "np", "VERIFIED, NOT REVIEWED": "vr", "FROZEN": "fz",
        "TO COME": "tc", "MATHLIB": "ml"}

# Every cited declaration: (name, root, file, status word, review or note, point, card?)
#   root PUB: lean-proofs, general-relativity (public); PRL: particle-reconstruction-lean-proofs
#   (public; the same file as the patterns root's, compared on 6 December 2026); PAT: the patterns root
#   (local only); WC: the index repository (TR).
# Statuses as on file on 6 December 2026: the README of Proofs/General (REV-9, REV-10, REV-13, REV-14,
# REV-15); GR_PROMPT.md (moving_observer_reads: proved, review pending); SR-1, SpeedCeiling and the
# particle-reconstruction repository: public, no independent review on file (plan/PROOFS.json); the
# patterns root: proved, local only; the index working copies as plan/FROZEN.json gives them.
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
SU = "internal-wave-speed/InternalWaveSpeed/SpeedUnit.lean"
SR = "Proofs/SR/FromConservation.lean"
BEY = "Proofs/General/Beyond.lean"
MOM = "freeze_cores/proved/MomCore_codex.lean"
R910 = "REV-9, REV-10, its corrections applied"
SRN = "SR-1, %s; public, no independent review on file"
SUN = "SpeedUnit; public, no independent review on file; the gate not yet applied"
VER = "%s; plan/FROZEN.json: verified 4 December 2026, 18:03 PST"
DECLS = [
    # 3.1 at once, at every moment
    ("Event", "PAT", CFO + "Ownership.lean", "DEFINITION", "patterns root, local only", "3.1", True),
    ("shiftHistory", "PAT", CFO + "DefinedOptions.lean", "DEFINITION", "patterns root, local only", "3.1", True),
    ("accepted_successor", "PAT", "particle-patterns/ParticlePatterns/Handedness.lean", "PROVED, NOT PUBLIC",
     "patterns root; no independent review (a6)", "3.1", True),
    ("own_length_surface_of_every_observer", "PUB", "Proofs/General/CausalBoundary.lean", "PROVED", R910,
     "3.1", True),
    # 3.3 one event
    ("mean_after_zero_one_reweight", "WC", MOM, "VERIFIED, NOT REVIEWED", VER % "momentum's M-2 core", "3.3", True),
    ("deriv_mean_after_zero_one_reweight", "WC", MOM, "VERIFIED, NOT REVIEWED", VER % "momentum's M-5 core",
     "3.3", True),
    ("filtered_mean", "PAT", CFO + "Momentum.lean", "PROVED, NOT PUBLIC",
     "patterns root, certified module; no independent review (a6)", "3.3", True),
    # 3.4 the target
    ("force_on_every_carrier", "PUB", "Proofs/General/FieldEquations.lean", "PROVED",
     "REV-13, its corrections applied", "3.4", True),
    # 3.5 speed in the unit C
    ("speed_coordinate", "PRL", SU, "PROVED, REVIEW PENDING", SUN, "3.5", True),
    ("zero_in_frame", "PRL", SU, "PROVED, REVIEW PENDING", SUN, "3.5", True),
    ("ClockEnergy", "PRL", SU, "DEFINITION", "SpeedUnit; its clock clause is the imported clock IP3", "3.5", True),
    ("finite_energy_domain", "PRL", SU, "PROVED, REVIEW PENDING", SUN, "3.5", True),
    ("finite_speed_supremum", "PRL", SU, "PROVED, REVIEW PENDING", SUN, "3.5", True),
    ("energy_tendsto_at_edge", "PRL", SU, "PROVED, REVIEW PENDING", SUN, "3.5", True),
    ("coeff_eq_gam", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L5", "3.5", True),
    ("no_negative_kappa_line", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L6", "3.5", True),
    ("galilean_excluded", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L11", "3.5", True),
    ("compose_inside", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L7", "3.5", True),
    ("gam_compose", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L7", "3.5", True),
    ("moving_clock", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L8", "3.5", True),
    ("energy_function", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L12", "3.5", True),
    ("invariant_speed_only", "PUB", SR, "PROVED, REVIEW PENDING", SRN % "SR-L17", "3.5", True),
    ("bridge_between_two_places_at_rest", "PUB", "Proofs/General/Scale.lean", "PROVED", R910, "3.5", True),
    ("read_speed", "PUB", "Proofs/CausalBoundary/SpeedCeiling.lean", "PROVED, REVIEW PENDING",
     "CB-3; no independent review on file", "3.5", True),
    ("speed_below_iff", "PUB", "Proofs/CausalBoundary/SpeedCeiling.lean", "PROVED, REVIEW PENDING",
     "CB-4; no independent review on file", "3.5", True),
    # 3.6 whose velocity
    ("moving_observer_reads", "PUB", "Proofs/General/Motion.lean", "PROVED, REVIEW PENDING",
     "GR_PROMPT.md: proved, review pending (a6)", "3.6", True),
    ("bridge_between_two_places", "PUB", "Proofs/General/Scale.lean", "PROVED", R910, "3.6", True),
    # 3.7 at and past the causal boundary
    ("time_without_bound_before", "PUB", BEY, "PROVED", "REV-14, its corrections applied", "3.7", True),
    ("energy_factor_constant_straightest", "PUB", BEY, "PROVED", "REV-15, its corrections applied", "3.7", True),
    ("signed_crossings", "PUB", BEY, "PROVED", "REV-14, its corrections applied", "3.7", True),
    ("rate_sign", "PUB", BEY, "PROVED", "REV-14, its corrections applied", "3.7", True),
]

# This document's own Lean statements, still to come (SPEC Part T, function cards; list (c)).
TO_COME = {
    "carried_velocity_successive_events": "V-1",
    "speed_below_C_from_conservation": "V-2",
    "velocity_read_by_observer": "V-3",
}

POINT_TITLES = {
    "3.1": "At once, at every moment",
    "3.3": "One event",
    "3.4": "From one collapse to the next: the target",
    "3.5": "Speed in the unit C",
    "3.6": "Whose velocity",
    "3.7": "At and past the causal boundary",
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
        if k > 0 and (not ln.strip() or ln.lstrip().startswith("/--") or ln.lstrip().startswith("/-!")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def load_decls(general):
    cards = {}
    for name, root, rel, word, note, point, card in DECLS:
        if name in cards:
            raise SystemExit("listed twice: " + name)
        d = {"name": name, "root": root, "file": rel, "word": word, "note": note, "point": point, "card": card}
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
            with open(os.path.join(PAT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
                if fh.read().replace("\r", "").split("\n") != lines:
                    raise SystemExit("the public copy and the patterns root differ for " + rel)
        elif root == "WC":
            d["url"] = "../../" + rel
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


def main():
    with open(os.path.join(GR, "project", "general_links.json"), encoding="utf-8") as fh:
        general = json.load(fh)
    cards = load_decls(general)
    d6_ids = ids_of(D6_LOCAL)
    other_ids = {k: ids_of(v[1]) for k, v in OTHER_DOCS.items()}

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
        return '<a href="#c-%s">its statement</a>' % E(n.replace(".", "-"))

    def rep_t(m):
        n = m.group(1).strip()
        if n not in TO_COME:
            raise SystemExit("{{T:%s}}: not a card of this document" % n)
        tc_used[n] += 1
        return '<a class="tcl" href="#card-%s"><code>%s</code></a> %s' % (TO_COME[n], E(n), pill("TO COME"))

    def rep_d6(m):
        anchor, label = m.group(1).strip(), m.group(2).strip()
        if anchor and anchor not in d6_ids:
            raise SystemExit("{{D6:%s|...}}: Document 6 has no id %s" % (anchor, anchor))
        href = D6_URL + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_other(m):
        key, anchor, label = m.group(1), m.group(2).strip(), m.group(3).strip()
        if anchor and anchor not in other_ids[key]:
            raise SystemExit("{{%s:%s|...}}: the page has no id %s" % (key, anchor, anchor))
        href = OTHER_DOCS[key][0] + ("#" + anchor if anchor else "")
        return '<a class="d6" href="%s">%s</a>' % (E(href), label)

    def rep_d5(m):
        return '<a class="d6" href="%s">%s</a>' % (E(D5_URL), m.group(1).strip())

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
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    text = re.sub(r"\{\{(D10|D11):([^}|]*)\|([^}]+)\}\}", rep_other, text)
    text = re.sub(r"\{\{D5:([^}|]+)\}\}", rep_d5, text)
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

    # Section 5's table: every cited declaration, then this document's statements to come
    rows = []
    for d in cards.values():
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
