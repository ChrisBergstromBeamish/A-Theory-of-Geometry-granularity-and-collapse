# build.py: assemble the working page particle-muon-neutrino.html ("The muon neutrino") from ..\parts\.
# Adapted from TR\docs\particle-electron\tools\build.py (itself from quark-up's, quark-attributes',
# force-gravity-overlap's and GR-Dec 3\doc3's) by BUILD-particle-muon-neutrino, 6 December 2026; the sources are
# not changed. What it does:
#   1. reads every cited Lean declaration from its own file, in one of four roots: the local clone of the public
#      repository particle-reconstruction-lean-proofs (its HEAD is v1.2.0); the local clone of the public
#      repository lean-proofs, read at its tag gr-site-v2.26.0 (git show, so a change in the working tree is not
#      read); the patterns root LEAN\patterns (local only, not public); or a working copy in the
#      index repository (a checked draft of another document, proved in scratch, not frozen); finds its line;
#      copies its statement (from the keyword to the ":=" that opens the proof, or a definition whole) character
#      for character; a public declaration of the first clone is compared with its copy in the patterns root
#      (drift is reported);
#   2. checks that the sixteen census certificates of edition 3 for the rows r0017 and r0018 stand, statement for
#      statement and line for line, in editions 1 and 2;
#   3. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class;
#   4. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   5. fills the placeholders of the hand-written parts:
#        {{L:key}}   a cited declaration: a public one links to its line in its public repository at its tag;
#                    one of the patterns root is printed as code with a dashed frame; one of a working copy links
#                    to that copy in the index repository;
#        {{LS:key}}  the same, followed by its status word;   {{S:key}} the status word alone;
#        {{C:key}}   a link to its statement in Appendix C;
#        {{T:cN}}    a card still to come (its card in Section 4);
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#        {{D6:anchor|text}}  a link to Document 6 (public page), the anchor checked on the local copy;
#   6. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import subprocess
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\particle-muon-neutrino
TR = os.path.dirname(os.path.dirname(ART))       # TR
GR = os.path.dirname(TR)                         # GR-Dec 3
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "particle-muon-neutrino.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
GRL = r"SITES\lean-proofs"
GRL_TAG = "gr-site-v2.26.0"
GRL_URL = "https://github.com/ChrisBergstromBeamish/lean-proofs/blob/%s/" % GRL_TAG
PAT = r"LEAN\patterns"
D6_URL = ("https://chrisbergstrombeamish.github.io/general-relativity/Relativity/Textbook-Solution-Does-Not-"
          "Conserve-Energy/Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D6_LOCAL = os.path.join(GR, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PP, NP, DF = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION"
PR = "PROVED, PUBLIC, REVIEWED"
VU = "VERIFIED UNDER STATED PREMISES, PUBLIC"
SC, GAP = "PROVED IN SCRATCH, CHECKED", "TO COME (DRAFTED WITH GAPS)"
PILL = {DF: "df", PP: "fixed", PR: "fixed", VU: "fixed", NP: "np", "TO COME": "tc", SC: "sc", GAP: "tc"}

PP_DIR = "particle-patterns/ParticlePatterns/"
ED3 = PP_DIR + "CensusEd3/Batch01.lean"
EDS_OTHER = [PP_DIR + "Census/Batch01.lean", PP_DIR + "CensusEd2/Batch01.lean"]
TWT = "collapse/collapse-from-observation/CollapseFromObservation/TripsWholeTurn.lean"
CAX = "collapse/collapse-from-observation/CollapseFromObservation/ConservationAxiom.lean"
FLV = "Patterns/Analysis/Flavour.lean"
MOT = "general-relativity/Proofs/General/Motion.lean"
BPO = "../build-particle-overview/codex_draft/BuildParticleOverview.lean"
DEC = "../collapse-decay/codex_draft/CollapseDecay.lean"
GB2 = "../general-batch-2/codex_draft/GeneralBatch2.lean"


def X(key, name, root, rel, word, note, point, cls):
    return (key, name, root, rel, word, note, point, cls)


def CERT(row, space):
    name = "%s_%s" % (row, space)
    return X("ed3:" + name, name, "PAT", ED3, NP,
             "edition 3; the same statement at the same line in editions 1 and 2 (checked by this build)", "3.1", "K")


# key, name, root, file, status, note, point, class
#   class: G general; S specific; K an instance by observation (a census certificate or a census row result: a
#   constraint at its labels); D a definition; call: held elsewhere, called here; GAP a general statement drafted
#   with named gaps (held elsewhere).
DECLS = [
    # 3.1 the tag and its census rows
    X("Certifies", "Certifies", "PAT", PP_DIR + "Reconciliation.lean", DF,
      "a passing cell needs a reading; an empty list has its own certificate", "3.1", "D"),
    X("admitted_every_value", "admitted_every_value", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held for the series at pattern-overview 3.2", "3.1", "call"),
    X("admitted_every_observed", "admitted_every_observed", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
    X("alarm_iff", "alarm_iff", "PAT", PP_DIR + "Reconciliation.lean", NP,
      "every row, every space; held at pattern-overview 3.2", "3.1", "call"),
] + [CERT(r, s) for r in ("r0017", "r0018")
     for s in ("electric", "spin", "colour", "flavour", "inertia", "gravity", "receiver", "sector")] + [
    X("spin:r0017", "r0017", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "the row result for nu_mu on edition 3's spin catalogue; holder quark-attributes (pattern-spin S5)", "3.1", "K"),
    X("spin:r0018", "r0018", "PAT", PP_DIR + "SpinCompositionEd3/Rows01.lean", NP,
      "the row result for nubar_mu on edition 3's spin catalogue", "3.1", "K"),
    X("pair_0017_0018", "pair_0017_0018", "PAT", PP_DIR + "PairsEd3.lean", NP,
      "the pair comparison of the two rows, with their labels; holder pattern-charge 3.7", "3.1", "K"),
    X("row0017", "row0017", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "the composition row result for nu_mu", "3.1", "K"),
    X("row0018", "row0018", "PAT", PP_DIR + "CompositionEd3/Rows01.lean", NP,
      "the composition row result for nubar_mu", "3.1", "K"),
    X("build_particle", "build_particle", "WC", BPO, GAP,
      "the one general construction (build-particle-overview c1); its joint, inventory and bindings gaps", "3.1", "GAP"),
    # 3.2 charge
    X("lattice_iff", "lattice_iff", "PAT", PP_DIR + "Images.lean", NP, "every rational q", "3.2", "G"),
    X("electric_return", "electric_return", "PAT", PP_DIR + "Images.lean", NP,
      "every rational q: admitted exactly when the electric return multiplier is 1", "3.2", "G"),
    X("neutral_window", "neutral_window", "PAT", PP_DIR + "Images.lean", NP,
      "every rational bound u: a limit |q| < u is admitted exactly when some whole m has |m| < u", "3.2", "G"),
    X("only_zero_under_one_step", "only_zero_under_one_step", "PAT", PP_DIR + "Images.lean", NP,
      "every rational u with 0 < u <= 1 and every integer z: |z| < u exactly when z = 0", "3.2", "G"),
    X("wave_exists_iff_wholeTurn", "wave_exists_iff_wholeTurn", "PUB", TWT, PP,
      "a wave on the trips exists exactly when the whole-turn test passes", "3.2", "call"),
    # 3.3 spin
    X("spin_projection", "spin_projection", "PAT", PP_DIR + "Images.lean", NP,
      "every rational j: admitted exactly when 2j is a natural number on a winding", "3.3", "G"),
    # 3.4 rest energy; 3.7 the phase
    X("carried_flavour_clock", "carried_flavour_clock", "PUB", FLV, VU,
      "held at space-flavour 3.11 (iii): from MX-P06 to the own clock (the direction proved; the converse owed)",
      "3.4", "call"),
    X("flight_phase", "flight_phase", "PUB", FLV, VU,
      "held at space-flavour 3.11 (iii): on the branch, every flight with 0 < V < C and E_* > 0", "3.4", "call"),
    X("moving_observer_reads", "moving_observer_reads", "GRL", MOT, PR,
      "Part I (reviewed, REV-12); the clock rate f/gamma of an observer in any motion", "3.7", "call"),
    # 3.6 oscillation
    X("flavour_period_iff", "flavour_period_iff", "PUB", FLV, PP,
      "held at attr-mixing 3.1: every free flavour state returns exactly at whole multiples of its period", "3.6",
      "call"),
    X("single_line_constant", "single_line_constant", "PUB", FLV, VU,
      "held at attr-mixing 3.1: one shared line gives a constant share", "3.6", "call"),
    # 3.8 handedness
    X("helicity_bins", "helicity_bins", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1 T1: the negative bin on every surviving product; audited at attr-handedness", "3.8", "call"),
    X("mirror_contrast", "mirror_contrast", "PAT", PP_DIR + "Handedness.lean", NP,
      "HAND-1 T4: one-bin support needs a zero opposite bin; audited at attr-handedness", "3.8", "call"),
    # 3.9 the partner
    X("reversal_readings", "reversal_readings", "WC", BPO, SC,
      "the six readings (readings 1 to 5; the sixth stopped at its readout); held by attr-antiparticle", "3.9",
      "call"),
    # 3.10 stability, channels, detection
    X("collapse_keeps_of_conservation", "collapse_keeps_of_conservation", "PAT", CAX, NP,
      "A3 with ROLLS-OCCUR at the input that collapses (reviewed, CHECK-LIB-ROLLS-OCCUR-AT)", "3.10", "call"),
    X("stable_iff_no_separating_option", "stable_iff_no_separating_option", "WC", DEC, SC,
      "collapse-decay D-2 (ii): every event, on OCCUPY (UNTRACED) and ROLLS-OCCUR at the parent's own wave", "3.10",
      "call"),
    X("history_total_kept", "history_total_kept", "WC", GB2, SC,
      "geometry-baryon-constraints C1 (R214): every history of phase steps and occurring steps keeps every conserved "
      "total", "3.10", "call"),
    # 3.11 constants
    X("constants_procedure", "constants_procedure", "WC", BPO, SC,
      "every allowed set with an agreeing point, every constant, every finite eligible set", "3.11", "call"),
]

TO_COME = {
    "c1": ("THE INSTANCE", "muon_neutrino_instance"),
    "c2": ("THE PHASE READ BY EVERY OBSERVER (held by space-flavour, its c5)", "flavour_phase_read_by_observer"),
    "c3": ("THE OPPOSITE BIN, A CALL CHAIN (held by attr-handedness, its C10)", "opposite_bin_of_changing_tag"),
    "c4": ("THE FAMILY, m = 0 INCLUDED (held by pattern-flavour, its c3)", "charged_family"),
    "c5": ("SURVIVAL READ BY EVERY OBSERVER (held by collapse-decay, its D-5)", "survival_read_by_observer"),
}

POINT_TITLES = {
    "3.1": "The tag and its census rows",
    "3.2": "Charge",
    "3.3": "Spin",
    "3.4": "Rest energy",
    "3.6": "Oscillation",
    "3.7": "The phase on every path",
    "3.8": "Handedness",
    "3.9": "The partner",
    "3.10": "Stability, the channels, detection",
    "3.11": "The constants",
}
GATE_WORD = {"G": "GENERAL", "S": "SPECIFIC", "K": "INSTANCE (a census row result: a constraint at its labels)",
             "D": "DEFINITION", "call": "called (held elsewhere)",
             "GAP": "GENERAL, drafted with named gaps (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    if root == "WC":
        return os.path.normpath(os.path.join(ART, rel.replace("/", os.sep)))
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
                      or ln.startswith("instance") or ln.startswith("theorem")):
            break
        out.append(ln.rstrip())
    return "\n".join(out).rstrip()


def find_in_text(text, name, where):
    lines = text.replace("\r", "").split("\n")
    pat = re.compile(DECL_RE % re.escape(name))
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("not one declaration of %s in %s: %d" % (name, where, len(hits)))
    k = hits[0]
    kind = pat.match(lines[k]).group(1)
    return k + 1, kind, statement_of(lines, k, kind)


def find_decl(path, name):
    with open(path, encoding="utf-8") as fh:
        return find_in_text(fh.read(), name, path)


def git_show(rel):
    r = subprocess.run(["git", "-C", GRL, "show", "%s:%s" % (GRL_TAG, rel)], capture_output=True)
    if r.returncode:
        raise SystemExit("git show failed: %s at %s" % (rel, GRL_TAG))
    return r.stdout.decode("utf-8")


def load_decls():
    cards, drift = {}, []
    for key, name, root, rel, word, note, point, cls in DECLS:
        if key in cards:
            raise SystemExit("listed twice: " + key)
        if root == "GRL":
            line, kind, st = find_in_text(git_show(rel), name, GRL_TAG + ":" + rel)
        else:
            path = root_path(root, rel)
            if not os.path.isfile(path):
                raise SystemExit("no file for %s: %s" % (key, path))
            line, kind, st = find_decl(path, name)
        if "msg_" in st:
            raise SystemExit("a message number in the statement of " + key)
        d = {"key": key, "name": name, "root": root, "file": rel, "word": word, "note": note, "point": point,
             "cls": cls, "line": line, "kind": kind, "statement": st}
        if root == "PUB":
            d["url"] = PUB_URL + rel + "#L%d" % line
            local = os.path.join(PAT, rel.replace("/", os.sep))
            if os.path.isfile(local) and find_decl(local, name)[2] != st:
                drift.append(key)
        if root == "GRL":
            d["url"] = GRL_URL + rel + "#L%d" % line
        cards[key] = d
    return cards, drift


def census_same(cards):
    """The sixteen certificates of edition 3 against editions 1 and 2: same statement, same line."""
    bad = []
    for d in cards.values():
        if d["cls"] != "K" or not d["key"].startswith("ed3:"):
            continue
        for rel in EDS_OTHER:
            line, _k, st = find_decl(os.path.join(PAT, rel.replace("/", os.sep)), d["name"])
            if st != d["statement"] or line != d["line"]:
                bad.append("%s in %s" % (d["name"], rel))
    return bad


def lines_code(st):
    """Each line of a Lean statement in its own code element, so that every line reads as code."""
    return "\n".join("<code>%s</code>" % E(ln) for ln in st.split("\n"))


def pill(word):
    return '<span class="pill %s">%s</span>' % (PILL[word], word)


def link(d):
    n = E(d["name"])
    if d["root"] in ("PUB", "GRL"):
        return '<a class="ll" href="%s"><code>%s</code></a>' % (E(d["url"]), n)
    if d["root"] == "WC":
        return '<a class="wc" href="%s"><code>%s</code></a>' % (E(d["file"]), n)
    return '<code class="np">%s</code>' % n


def where(d):
    if d["root"] in ("PUB", "GRL"):
        return '<a class="ll" href="%s"><code>%s</code>, line %d</a>' % (E(d["url"]), E(d["file"]), d["line"])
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
        if n not in cards:
            raise SystemExit("{{C:%s}}: no statement in Appendix C" % n)
        used[n] += 1
        return '<a href="#c-%s">its statement</a>' % E(n.replace(":", "-"))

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
    text = re.sub(r"\{\{C:([^}|]+)\}\}", rep_c, text)
    text = re.sub(r"\{\{T:([^}|]+)\}\}", rep_t, text)
    text = re.sub(r"\{\{R:([^}|]+)\|([^}]+)\}\}", rep_r, text)
    text = re.sub(r"\{\{D6:([^}|]*)\|([^}]+)\}\}", rep_d6, text)
    left = re.findall(r"\{\{[^}]*\}\}|\{\{|<!--FIG[^>]*-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))

    # Appendix C: the statements, by point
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
    left = re.findall(r"<!--(?:APPXC|S5TABLE|S5TOCOME|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("census certificates: edition 3's sixteen for r0017 and r0018 stand unchanged in editions 1 and 2")
    print("cards to come cited:", dict(tc_used))
    print("statements that differ between the public clone and the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
