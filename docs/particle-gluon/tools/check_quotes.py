# check_quotes.py: the quotations on particle-gluon.html against their sources, word for word. Read only (it
# writes ..\reviews\BUILD-particle-gluon_work\CHECKS_quotes.txt). Adapted from particle-electron's (itself from
# force-gravity-overlap's, quark-attributes' and quark-up's) by BUILD-particle-gluon, 6 December 2026; no source is
# changed.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files (FILE_QUOTES below): each must be on the page and in its file, read the same way
#      (markdown emphasis marks are dropped from the file before the comparison).
#   3. Every quotation of a source on the page (<q class="src">) must be found in one of the files named below.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "particle-gluon.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-particle-gluon_work", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
APX = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp47_four_part_sequence\appendices"
AX = r"LEAN\patterns\reports\unified\axioms_premises"
TXT = r"LEAN\patterns\quarks\evidence\census-ed2\work\text"
CEN5 = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
SITE = r"SITES\general-relativity"
TRD = os.path.join(GR, "theory_repo", "docs")
LISTING = os.path.join(TXT, "rpp2026-list-gluon.pdf.txt")
MESONS = os.path.join(TXT, "rpp2026-sum-mesons.pdf.txt")
BOS = os.path.join(APX, "III-bosons.md")
SPINP = os.path.join(SITE, "Internal-Spaces", "Spin-from-Internal-Geometry", "Patterns.md")
ATTR = os.path.join(SITE, "Attributes", "Attributes.md")
GCP = os.path.join(SITE, "Internal-Spaces", "Gravitational-Coupling", "Patterns.md")
COLP = os.path.join(SITE, "Internal-Spaces", "Color", "Patterns.md")
FILE_QUOTES = [
    ("SU(3) color octet", LISTING),
    ("Mass m = 0. Theoretical value. A mass as large as a few MeV may not be precluded, see YNDURAIN 95.", LISTING),
    ("Spin 1, not 0", LISTING),
    ("G (2220) is a possible glueball resonance.", MESONS),
    ("OBSERVED through a QED model", CEN5),
    ("ASSUMED: no measurement found", CEN5),
    ("the database's family flag (Gauge and Higgs Bosons) with the row's cc_type", CEN5),
    ("decoded from the Monte Carlo number by the numbering scheme's convention", CEN5),
    ("self-conjugate state", CEN5),
    ("no node of this kind under the entry for this charge state", CEN5),
    ("measurements only, no 2026 summary value", CEN5),
    ("gauge or Higgs boson code: no quark content", CEN5),
    ("Three-jet events from e+e- annihilation at PETRA were selected and the angular correlations between the three "
     "jet axes", CEN5),
    ("were compared with the vector-gluon and scalar-gluon predictions.", CEN5),
    ("first-order matrix elements for e+e- -> q qbar + vector gluon and + scalar gluon", CEN5),
    ("the three jet axes follow the parton directions", CEN5),
    ("only J = 0 and J = 1 compared", CEN5),
    ("spin 2 not tested", CEN5),
    ("MEASURED (conditional): vector favoured over scalar; other spins not tested", CEN5),
    ("scalar gluons are disfavoured by 3.8 standard deviations, corresponding to a confidence level of about 10-4", CEN5),
    ("not checked by script", CEN5),
    ("None known", os.path.join(AX, "DEFINITIONS_ATTRIBUTES_v0.1.md")),
    ("no sourced external trajectory, emission map or independent gluon tag", BOS),
    ("Independent responses to prepared sources would constrain exchange rank", BOS),
    ("unresolved", BOS),
    ("an identified carrier space of responses and measurements distinguishing its independent exchanges", BOS),
    ("A jet additionally needs a clustering prescription, a resolution setting, a treatment of neutral energy and a "
     "detector response.", BOS),
    ("missing selected tracks or binned event shapes by beam energy, jet definition, cuts, resolution, exposure, "
     "background and covariance", BOS),
    ("constructed", BOS),
    ("The proposed list of additional attribute spaces for these five families, which the author’s III-38 passage "
     "asks to surface, is empty", BOS),
    ("colour exchange is read on the colour loop, one of the seven", BOS),
    ("It has no independent tag of an isolated gluon’s spin.", SPINP),
    ("The photon’s exact exclusion supplies no gluon exclusion.", SPINP),
    ("Colour has its own space, one of the seven. Its loop spectrum is a consequence (possibility 2); its link to jets "
     "is not yet understood.", ATTR),
    ("For the gluon, the agreed construction stops before an independently propagating packet and its centre clock.",
     GCP),
    ("The adjoint assignment is IMPORT.", COLP),
    ("Three colours, eight exchanges and colour-neutral wholes are assignments of the comparison theory",
     os.path.join(TRD, "pattern-colour", "SPEC.md")),
    ("How a whole's momentum divides among its spaces is not on file.", os.path.join(AX, "QUARK_MODEL_CHECK.md")),
    ("about half, named from memory", os.path.join(AX, "QUARK_MODEL_CHECK.md")),
    ("None needed", os.path.join(AX, "FIELDS.md")),
    ("dim Im(P_adC)=8", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("M²_H,C = 0", os.path.join(AX, "OBJECT_GEOMETRY_v0.1.md")),
    ("A change between separated bodies is carried at the speed of light.",
     os.path.join(AX, "SECONDARY_AXIOMS_v0.6.md")),
    ("the exact data will be provided with the output of lean proof gluon_instance.",
     os.path.join(TRD, "particle-gluon", "SPEC.md")),
]
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("**", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def corpus():
    texts = []
    for root in ARCHIVES:
        for dp, _dn, fns in os.walk(root):
            for fn in fns:
                if fn.endswith((".txt", ".md")):
                    with open(os.path.join(dp, fn), encoding="utf-8", errors="replace") as fh:
                        texts.append(norm(fh.read()))
    return texts


def main():
    with open(PAGE, encoding="utf-8") as fh:
        raw = fh.read()
    pg = Page(raw)
    texts = corpus()
    bad = 0
    n = 0
    say("1. The author's words")
    for _s0, _e0, line in pg.lines():
        for m in re.finditer(r"The author \(([^)]*)\)", line):
            tail = line[m.end():]
            nxt = tail.find("The author (")
            if nxt >= 0:
                tail = tail[:nxt]
            for q in re.findall(r"“(.*?)”", tail):
                n += 1
                ok = any(norm(q) in t for t in texts)
                if not ok:
                    bad += 1
                say("%s  (%s)  %s" % ("ok  " if ok else "MISSING", m.group(1), q[:150]))
            if not re.search(r"“", tail):
                say("NOTE no quotation after: The author (%s)" % m.group(1))
    say("quotations of the author: %d, not found: %d" % (n, bad))
    say("\n2. Quotations of files")
    text = norm(pg.text)
    srcs = {}
    for q, path in FILE_QUOTES:
        if path not in srcs:
            with open(path, encoding="utf-8", errors="replace") as fh:
                srcs[path] = norm(fh.read())
        on_page = norm(q) in text
        in_src = norm(q) in srcs[path]
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("\n3. Every source quotation on the page (q.src) found in one of the files above")
    nq = 0
    for m in re.finditer(r'<q class="src">(.*?)</q>', raw, flags=re.S):
        nq += 1
        q = norm(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))))
        ok = any(q in s for s in srcs.values())
        if not ok:
            bad += 1
        say("%s  %s" % ("ok  " if ok else "MISSING", q[:110]))
    say("source quotations on the page: %d" % nq)
    say("\nNOT FOUND", bad)
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
