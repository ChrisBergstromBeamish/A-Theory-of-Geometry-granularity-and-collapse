# build.py: assemble the working page geometry-baryon-constraints.html ("How the Geometry obeys the constraints
# from baryon numbers") from ..\parts\. Adapted from TR\docs\quark-attributes\tools\build.py (itself from
# force-gravity-overlap's copy of GR-Dec 3\doc3\tools\build.py) by BUILD-geometry-baryon-constraints,
# 6 December 2026; no source is changed. What it does:
#   1. reads every cited Lean declaration from its own file: the local clone of the public repository
#      particle-reconstruction-lean-proofs (tag v1.2.0, its HEAD); the patterns root LEAN\patterns
#      (local only, not public); or a working copy in the index repository (TR\docs\<id>\codex_draft\*.lean:
#      drafts compiled and independently checked, not frozen, not placed). It finds the line and copies the
#      statement (from the keyword to the ":=" that opens the proof, or a definition whole) character for
#      character; for a public declaration it also checks that the patterns root holds the same statement;
#   2. writes Appendix C (the statements, each only HTML-escaped; docstrings are not printed) and Section 5's
#      table of the proofs with their status and their class in the SPEC's gate table;
#   3. puts in the figures (<!--FIG name--> from parts\fig_name.html);
#   4. fills the placeholders of the hand-written parts:
#        {{L:name}}   a cited declaration: a public one links to its line in the public repository at v1.2.0;
#                     a working copy links to its file in the index repository (class "wc");
#                     one of the patterns root is printed as code with a dashed frame (not public);
#        {{LS:name}}  the same, followed by its status word;   {{S:name}} the status word alone;
#        {{C:name}}   a link to its statement in Appendix C;
#        {{R:path|text}}  a link to a file of the index repository, relative to this page (must exist);
#   5. joins the parts into the one HTML file.
# A name that cannot be resolved stops the build, and so does a placeholder left unfilled.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)                      # TR\docs\geometry-baryon-constraints
TR = os.path.dirname(os.path.dirname(ART))       # TR
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "geometry-baryon-constraints.html")
PUB = r"SITES\particle-reconstruction-lean-proofs"
PUB_URL = "https://github.com/ChrisBergstromBeamish/particle-reconstruction-lean-proofs/blob/v1.2.0/"
PAT = r"LEAN\patterns"

ORDER = ["p00_head.html", "p01_top.html", "p02_against.html", "p03_s1.html", "p04_s2.html", "p05_s3.html",
         "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html", "p11_tail.html"]

PILL = {"DEFINITION": "df", "PROVED, PUBLIC": "fixed", "PROVED, NOT PUBLIC": "np", "PROVED IN SCRATCH": "sc"}

ALG = "Patterns/Finite/Algebra.lean"
ROS = "Patterns/Finite/Roster.lean"
CFO = "collapse/collapse-from-observation/CollapseFromObservation/"
TWT = CFO + "TripsWholeTurn.lean"
TK = CFO + "TotalsKept.lean"
CAX = CFO + "ConservationAxiom.lean"
CA = CFO + "CollapseAxiom.lean"
CMP = "particle-patterns/ParticlePatterns/Composition.lean"
UPW = "quarks/Quarks/Up/Wholes.lean"
UPT = "quarks/Quarks/Up/Targets/Wholes.lean"
GB1 = "docs/general-batch-1/codex_draft/GeneralBatch1.lean"
GB2 = "docs/general-batch-2/codex_draft/GeneralBatch2.lean"
CDD = "docs/collapse-decay/codex_draft/CollapseDecay.lean"
PP, NP, DF, SC = "PROVED, PUBLIC", "PROVED, NOT PUBLIC", "DEFINITION", "PROVED IN SCRATCH"
# name -> (root, file, status, note, point, card in Appendix C?, class in the SPEC's gate table)
#   root PUB: the public repository (v1.2.0); PAT: the patterns root (local only); TRS: the index repository's
#   working copies (relative to TR).
#   class: G general, held here; TEST the card's own test (general); I instance; C constraint check;
#   -> cited at its holder; call: a theorem this page calls (held elsewhere).
DECLS = [
    # 3.2 the hadron identity
    ("classified_residual", "PUB", ROS, PP, "the library's read-back on the 41 names; the one holder of this check (routed here)", "3.2", True, "C"),
    ("roster_residual", "PAT", UPW, NP, "quark-up's; cites classified_residual", "3.2", False, "->"),
    ("multiplet", "PAT", UPW, NP, "quark-up's read-back on three named families", "3.2", False, "C"),
    # 3.3 kept on every history (card C1)
    ("Step", "TRS", GB2, DF, "a phase step or an occurring step", "3.3", True, "G"),
    ("history_total_kept_iff", "TRS", GB2, SC, "card C1, the converse, every N", "3.3", True, "G"),
    ("history_total_kept", "TRS", GB2, SC, "card C1", "3.3", True, "G"),
    ("history_one_roll", "TRS", GB2, SC, "card C1's one-roll test (N = 1)", "3.3", True, "TEST"),
    ("history_mixed_control", "TRS", GB2, SC, "card C1's negative control", "3.3", True, "TEST"),
    ("Conservation", "PAT", CAX, DF, "A3 item 5 as a hypothesis", "3.3", True, "call"),
    ("weightedTotal_phaseMap", "PAT", TK, NP, "general, finite modes: C1's free step", "3.3", True, "call"),
    ("separate_totals_kept", "PAT", TK, NP, "the same, on each space separately", "3.3", True, "call"),
    ("collapse_keeps_of_conservation", "PAT", CAX, NP, "general in n, on Roll; C1 uses the axiom on Occurs instead", "3.3", True, "call"),
    ("mixed_every_whole_outcome_changes", "PAT", CA, NP, "used by C1's negative control", "3.3", False, "call"),
    # 3.4 separate spaces, one constraint (card C2)
    ("residual", "TRS", GB1, DF, "the residual D", "3.4", True, "G"),
    ("separate_readings_match", "TRS", GB1, SC, "card C2", "3.4", True, "G"),
    ("reach_residual", "TRS", GB1, SC, "instance of C2 (1): every residual reached by x alone", "3.4", True, "I"),
    ("roster_parity", "TRS", GB1, SC, "instance of C2 (3) on the 41 names: a constraint check", "3.4", True, "C"),
    # 3.5 where a baryon reading can come from
    ("factors_on_fibres", "PUB", ALG, PP, "general; attr-standing-waves 3.8 holds it, its C5 a call", "3.5", True, "call"),
    ("common_neutral_no_function", "PUB", ALG, PP, "pattern-colour's instance of 3.5 (n, pi0, nbar)", "3.5", True, "I"),
    ("modal_room_general", "TRS", GB1, SC, "attr-antiparticle C3, held there: the room", "3.5", True, "call"),
    # 3.6 whole numbers
    ("wave_exists_iff_wholeTurn", "PUB", TWT, PP, "K1: the whole-turn theorem of the standing-wave axiom", "3.6", True, "call"),
    ("net_count_integrality", "PAT", CMP, NP, "quark-attributes': the one holder of the triality statement", "3.6", True, "call"),
    ("spin_character_parity", "PUB", ALG, PP, "pattern-spin 3.7 holds the statement", "3.6", True, "call"),
    ("spin_degree_lattice", "PUB", ALG, PP, "the ladder 2j = |k| + 2r (space-spin's)", "3.6", True, "call"),
    ("roster_spin_parity", "PUB", ROS, PP, "on the roster's measured spins: a constraint check", "3.6", True, "C"),
    # 3.7 wholes and events
    ("decay_totals_of_conservation", "TRS", CDD, SC, "collapse-decay D-6, held there", "3.7", True, "call"),
    ("decay_totals_kept", "PAT", TK, NP, "D-6 in the phase-map form", "3.7", True, "call"),
    ("capture_balances", "PAT", UPW, NP, "quark-up's class C read-back: an instance of 3.7", "3.7", False, "I"),
    ("encounter_counts", "PAT", UPW, NP, "quark-up's class C read-back: an instance of 3.2 and 3.7", "3.7", False, "I"),
    ("branch_residual", "PAT", UPW, NP, "quark-up's class C read-back: an instance of 3.7", "3.7", False, "I"),
    # 3.8 the proton's endpoints
    ("proton_endpoint_goal", "PAT", UPT, DF, "the statement of proton_endpoint", "3.8", True, "call"),
    ("proton_endpoint", "PAT", UPW, NP, "quark-up 3.8 holds it; general in n", "3.8", True, "call"),
    ("no_outcome_without_totals", "TRS", CDD, SC, "collapse-decay D-2 for any set of options, held there", "3.8", True, "call"),
]
DECL_ROWS = {d[0]: d for d in DECLS}

POINT_TITLES = {
    "3.2": "The hadron identity",
    "3.3": "Kept in every collapse, and on every history (card C1)",
    "3.4": "Separate spaces, one constraint (card C2)",
    "3.5": "Where a baryon reading can come from",
    "3.6": "Whole numbers",
    "3.7": "Wholes and events",
    "3.8": "The proton's endpoints",
}
GATE_WORD = {"G": "GENERAL, held here", "TEST": "the card's test (general)", "I": "INSTANCE",
             "C": "CONSTRAINT CHECK", "->": "cited at its holder", "call": "called (held elsewhere)"}

E = html.escape
DECL_RE = (r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
           r"(theorem|lemma|def|abbrev|structure)\s+%s(?=[\s:({\[])")


def root_path(root, rel):
    base = {"PUB": PUB, "PAT": PAT, "TRS": TR}[root]
    return os.path.join(base, rel.replace("/", os.sep))


def page_rel(rel):
    """A TR-relative path as a link relative to this page (TR\\docs\\<id>\\)."""
    return "../../" + rel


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
        return '<a href="#c-%s">its statement</a>' % E(n)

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
    for point in ["3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8"]:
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
    text = text.replace("<!--APPXC-->", appx).replace("<!--S5TABLE-->", "\n".join(rows))
    words = Counter(d["word"] for d in cards.values())
    classes = Counter(d["cls"] for d in cards.values())
    left = re.findall(r"<!--(?:APPXC|S5TABLE|N[A-Z]+)-->", text)
    if left:
        raise SystemExit("unfilled: " + ", ".join(sorted(set(left))))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    never = [n for n in cards if not used[n]]
    print("wrote", OUT)
    print("bytes", len(text.encode("utf-8")), "declarations", len(cards), dict(words))
    print("classes", dict(classes))
    print("public statements that differ in the patterns root:", drift or "none")
    if never:
        print("NOTE declared but never cited in the text:", ", ".join(never))


if __name__ == "__main__":
    main()
