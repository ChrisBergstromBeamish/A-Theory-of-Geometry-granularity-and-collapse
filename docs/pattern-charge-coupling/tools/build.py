# build.py: joins ..\parts\ into ..\pattern-charge-coupling.html.
# Adapted on 6 December 2026 (BUILD of pattern-charge-coupling, wave 6) from
# theory_repo\docs\space-charge-coupling\tools\build.py (itself from force-electrostatic-overlap's, from
# GR-Dec 3\doc3\tools\build.py); none of them is changed. This document has no frozen statements, so Appendix D
# holds the Lean statements the page cites, copied by program from their files.
# Placeholders filled:
#   {{SVG:figN}}   the figure drawn by make_figs.py (..\parts\svg_figN.html);
#   {{PR:key}}     a statement in the patterns root (LEAN\patterns), given as file:line, not linked;
#   {{WC:key}}     a statement in a working copy of this index repository, linked (class "lw");
#   {{CARRY:key}}  a block of the published page, carried word for word by carry.py (div.carried).
# Every line number is found here by reading the file, never typed by hand.
# Run: python -I -B -X utf8 build.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import carry  # noqa: E402

DOC = os.path.dirname(HERE)                      # theory_repo\docs\pattern-charge-coupling
TR = os.path.dirname(os.path.dirname(DOC))       # theory_repo
DOC_ID = "pattern-charge-coupling"
PAGE = os.path.join(DOC, DOC_ID + ".html")
ROOT = r"LEAN\patterns"
PARTS = ["p00_head.html", "p01_open.html", "p02_against.html", "p03_s1.html", "p04_s2.html",
         "p05_s3.html", "p06_s4.html", "p07_s5.html", "p08_s6.html", "p09_s7.html", "p10_appx.html",
         "@APPXD", "p11_appxE.html", "p12_tail.html"]

PP = "particle-patterns/ParticlePatterns/"
REC = PP + "Reconciliation.lean"
IMG = PP + "Images.lean"
COV = {"ed1": PP + "Census/Coverage.lean", "ed2": PP + "CensusEd2/Coverage.lean", "ed3": PP + "CensusEd3/Coverage.lean"}
RCV = "Patterns/Analysis/Receivers.lean"
SPC = "Patterns/Analysis/Spectra.lean"
ALG = "Patterns/Finite/Algebra.lean"
RNK = "Patterns/Finite/Ranks.lean"
CEN = "Patterns/Finite/Census.lean"
CON = "Pilot/P/Constants.lean"

# key -> (file in the patterns root, declaration name as written in the file)
PR = {
    "CensusRow.readings": (REC, "CensusRow.readings"), "Reading": (REC, "Reading"),
    "Reading.Admitted": (REC, "Reading.Admitted"), "Alarm": (REC, "Alarm"), "alarm_iff": (REC, "alarm_iff"),
    "Certifies": (REC, "Certifies"), "admitted_every_value": (REC, "admitted_every_value"),
    "Candidate": (REC, "Candidate"),
    "receiver_image": (IMG, "receiver_image"),
    "r0001_receiver": (PP + "CensusEd3/Batch01.lean", "r0001_receiver"),
    "r1196_receiver": (PP + "CensusEd3/Batch06.lean", "r1196_receiver"),
    "receiver_force_image": (RCV, "receiver_force_image"), "neutral_controller_zero": (RCV, "neutral_controller_zero"),
    "receiver_centre_fixed_controls": (RCV, "receiver_centre_fixed_controls"),
    "stationary_receiver": (RCV, "stationary_receiver"),
    "ec_force_derivative": (ALG, "ec_force_derivative"), "ec_zero_coupling": (ALG, "ec_zero_coupling"),
    "ec_three_phases": (ALG, "ec_three_phases"),
    "profile_overlap": (SPC, "profile_overlap"), "profiles_orthogonal": (SPC, "profiles_orthogonal"),
    "ec_design_rank": (RNK, "ec_design_rank"),
    "E_EXT_witness": ("Pilot/R/Receiver.lean", "Pilot.Closed.E_EXT_witness"),
    "row_join_goal": ("Patterns/Finite/Targets.lean", "row_join_goal"),
    "row_join_goal_closed": ("Pilot/MF/DataClosures.lean", "Pilot.Closed.row_join_goal_closed"),
    "charge_histograms": (CEN, "charge_histograms"), "charges_known": (CEN, "charges_known"),
    "fractional_and_whole": (CEN, "fractional_and_whole"), "row_counts": (CEN, "row_counts"),
    "row_25_is_Q123": (CEN, "row_25_is_Q123"),
}
for ed, path in COV.items():
    PR["counts_receiver." + ed] = (path, "counts_receiver")
    PR["population_size." + ed] = (path, "population_size")
for c in ("RE", "cE", "κE", "g", "η"):
    PR["Unfixed." + c] = (CON, c)

E1 = os.path.join(TR, "docs", "general-batch-4", "codex_draft", "GeneralBatch4.lean")
C1 = os.path.join(TR, "docs", "pattern-colour", "codex_draft", "PatternMath.lean")
WC = {"uniform_turning_receiver_readings": E1, "uniform_turning_receiver": E1,
      "UnroutedVerdict": C1, "unrouted_no_reading_of_empty": C1, "unrouted_no_reading": C1,
      "receiver_no_reading": C1}

# Appendix D: the statements copied, in this order
APPXD = [("The census Lean (patterns root, particle-patterns)",
          ["CensusRow.readings", "Reading.Admitted", "Alarm", "alarm_iff", "Certifies", "Candidate",
           "receiver_image", "r0001_receiver", "counts_receiver.ed3", "population_size.ed3"]),
         ("The receiver Lean (patterns root)",
          ["receiver_force_image", "neutral_controller_zero", "receiver_centre_fixed_controls",
           "stationary_receiver", "ec_force_derivative", "ec_three_phases", "profile_overlap",
           "ec_design_rank", "Unfixed.RE"]),
         ("Working copies in this repository (C1's checked draft at pattern-colour; e1's checked draft at "
          "general-batch-4)",
          ["UnroutedVerdict", "unrouted_no_reading_of_empty", "unrouted_no_reading", "receiver_no_reading",
           "uniform_turning_receiver_readings"])]

DECL_KINDS = r"(?:theorem|lemma|def|abbrev|structure|inductive)"


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def decl_line(path, name):
    pat = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*%s\s+%s(?=[\s:({\[]|$)"
                     % (DECL_KINDS, re.escape(name)))
    hits = [i for i, ln in enumerate(read(path).split("\n"), 1) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit("%s: %d declarations of %s" % (path, len(hits), name))
    return hits[0]


def statement(path, name):
    """The declaration's statement: from its line to the line before the proof (cut at ':='); for a def,
    abbrev or inductive, its first line and its indented continuation lines."""
    lines = read(path).split("\n")
    i = decl_line(path, name) - 1
    first = lines[i]
    if re.match(r"^(?:noncomputable\s+)?(?:def|abbrev|inductive)\b", first.strip()):
        out = [first]
        j = i + 1
        while j < len(lines) and lines[j].strip() and lines[j][:1] in (" ", "\t", "|"):
            out.append(lines[j])
            j += 1
        return "\n".join(out).rstrip()
    out = []
    j = i
    while j < len(lines):
        ln = lines[j]
        if ":=" in ln:
            out.append(ln[:ln.index(":=")].rstrip())
            break
        out.append(ln)
        j += 1
    return "\n".join(out).rstrip()


def pr_span(key):
    rel, name = PR[key]
    n = decl_line(os.path.join(ROOT, *rel.split("/")), name)
    return '<span class="pr" data-name="%s" data-file="%s" data-line="%d">%s:%d</span>' % (
        html.escape(name), rel, n, os.path.basename(rel), n)


def wc_link(key):
    p = WC[key]
    n = decl_line(p, key)
    href = os.path.relpath(p, DOC).replace(os.sep, "/")
    return '<a class="lw" href="%s" data-name="%s">%s, line %d</a>' % (html.escape(href), key, os.path.basename(p), n)


def appendix_d():
    out = ['<h2 class="art-h" id="appxD"><span class="sn">D</span>The Lean statements cited, copied from their files</h2>',
           '<p class="art-lb">Copied by program, character for character, from each declaration\'s line to the start of '
           'its proof; the page\'s check copies them again and compares. Patterns-root files are not linked.</p>']
    for title, keys in APPXD:
        out.append('<h3>%s</h3>' % html.escape(title))
        for k in keys:
            if k in PR:
                rel, name = PR[k]
                path = os.path.join(ROOT, *rel.split("/"))
                where = pr_span(k)
            else:
                path, name = WC[k], k
                where = wc_link(k)
            out.append('<div class="card" id="ld-%s">' % re.sub(r"[^A-Za-z0-9_.-]", "_", k))
            out.append('<h3><code>%s</code></h3>' % html.escape(name))
            out.append('<pre class="src" data-lean="%s">%s</pre>' % (html.escape(k), html.escape(statement(path, name))))
            out.append('<p class="cp">%s</p>' % where)
            out.append('</div>')
    return "\n".join(out) + "\n"


def carried(key):
    return '<div class="carried" data-carry="%s">\n%s\n</div>' % (key, carry.to_html(key))


def main():
    chunks = []
    for p in PARTS:
        chunks.append(appendix_d() if p == "@APPXD" else read(os.path.join(DOC, "parts", p)))
    page = "".join(chunks)

    def fill(m):
        kind, key = m.group(1), m.group(2)
        if kind == "SVG":
            return read(os.path.join(DOC, "parts", "svg_%s.html" % key)).rstrip("\n")
        if kind == "PR":
            if key not in PR:
                raise SystemExit("unknown PR key " + key)
            return pr_span(key)
        if kind == "WC":
            if key not in WC:
                raise SystemExit("unknown WC key " + key)
            return wc_link(key)
        if kind == "CARRY":
            if key not in carry.BLOCKS:
                raise SystemExit("unknown CARRY key " + key)
            return carried(key)
        raise SystemExit("unknown placeholder " + m.group(0))

    page = re.sub(r"\{\{(SVG|PR|WC|CARRY):([^}]+)\}\}", fill, page)
    left = re.findall(r"\{\{[^}]*\}\}", page)
    with open(PAGE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print("wrote", PAGE, len(page), "characters")
    print("placeholders left:", len(left), left[:5])
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
