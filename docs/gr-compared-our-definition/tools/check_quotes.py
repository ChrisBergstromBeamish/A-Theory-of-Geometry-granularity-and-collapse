# check_quotes.py: the quotations on gr-compared-our-definition.html against their sources, word for word. Read only
# (it writes ..\reviews\BUILD-gr-compared-our-definition_work\CHECKS_quotes.txt). Adapted from TR\docs\particle-photon\
# tools\check_quotes.py (itself from particle-electron's and force-gravity-overlap's) by
# BUILD-gr-compared-our-definition, 6 December 2026; no source is changed. Change: the sources are the published
# Documents 3, 6, 7 and 8 (the published clone; an HTML source is read as its text, tags removed and entities read)
# and the author's archived message that holds his approved template.
#   1. The author's words: every stretch of the visible text led by "The author (" is searched for quotations
#      in curly quotation marks; each is looked up in the two archives of his messages, with runs of white
#      space read as one space and straight and curly quotation marks read alike.
#   2. The quotations of files and the approved prose (FILE_QUOTES below): each must be on the page and in its
#      file, read the same way.
# Prints every quotation and whether it was found; exit 1 if any is not found.
# Run: python -I -B -X utf8 check_quotes.py
import html as htmlmod
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PAGE = os.path.join(ART, "gr-compared-our-definition.html")
OUTFILE = os.path.join(ART, "reviews", "BUILD-gr-compared-our-definition_work", "CHECKS_quotes.txt")
GR = r"GR"
ARCHIVES = [os.path.join(GR, "chris_words"),
            r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"]
SITE = (r"SITES\general-relativity\Relativity"
        r"\Textbook-Solution-Does-Not-Conserve-Energy")
D3 = os.path.join(SITE, "Document_3_The_Two_Circumstances_in_Which_Einsteins_Definition_of_Conservation_Holds.html")
D6 = os.path.join(SITE, "Document_6_The_Conservation_Laws_Give_the_Field_Equations.html")
D7 = os.path.join(SITE, "Document_7_Einsteins_Field_Equations_Beside_Ours_with_One_Definition_of_Conservation_on_"
                        "Both_Sides.html")
D8 = os.path.join(SITE, "Document_8_Schwarzschilds_Solution_Beside_Ours_with_One_Definition_of_Conservation_on_"
                        "Both_Sides.html")
TEMPLATE = os.path.join(GR, "chris_words",
                        "msg_1271_2026-12-04_replace_the_sentence_under_the_title_with_3_sentences_on_the_project.txt")
FILE_QUOTES = [
    ("Einstein's definition (and test) of conservation laws is incomplete. It only applies to these two special "
     "cases: 1. at infinite distance, or 2. between N places joined by a path along which the integral of f · dr is "
     "zero, with nothing moving relative to them and nothing changing during the time light takes between them. As "
     "such, Einstein's field equations, derived with that definition, are only valid for scenarios that are "
     "consistent with the two requirements above. If used elsewhere, the results rely on an incorrect definition of "
     "conservation.", TEMPLATE),
    ("Where the two agree, that confirms neither.", D7),
    ("Where the two agree, that confirms neither.", D8),
    ("die rechte Seite von (2a) ein Tensor", D7),
    ("Wie stets nehmen wir an, daß die Divergenz des Energietensors der Materie im Sinne des allgemeinen "
     "Differentialkalkuls verschwinde (Impulsenergiesatz).", D7),
    ("α eine durch die Sonnenmasse bestimmte Konstante.", D7),
    ("von der Gesamtenergie des Systems, also von der ponderablen und Gravitationsenergie zusammen", D7),
    ("Es muß zugegeben werden, daß diese Einführung des Energietensors der Materie durch das Relativitätspostulat "
     "allein nicht gerechtfertigt wird; deshalb haben wir sie im vorigen aus der Forderung abgeleitet, daß die "
     "Energie des Gravitationsfeldes in gleicher Weise gravitierend wirken soll, wie jegliche Energie anderer Art. "
     "Der stärkste Grund für die Wahl der vorstehenden Gleichungen liegt aber darin, daß sie zur Folge haben, daß für "
     "die Komponenten der Totalenergie Erhaltungsgleichungen (des Impulses und der Energie) gelten, welche den "
     "Gleichungen (49) und (49a) genau entsprechen.", D7),
    ("Diese Gleichungen zeigen, daß man für eine erste Näherung s = x₄ setzen kann. Dann sind die ersten drei "
     "Gleichungen genau die Newtonschen.", D7),
    ("Dasselbe enthält die eine Konstante α, welche von der Größe der im Nullpunkt befindlichen Masse abhängt.", D8),
    ("(α Integrationskonstante)", D8),
    ("die eine Konstante α", D8),
    ("für eine erste Näherung", D8),
    ("For a round arrangement every part of which is still, outside its content, the conservation laws' definition "
     "put into Schwarzschild's derivation changes none of his equations a) to d), c″), (10) to (14), (15) to (18).",
     D8),
    ("With the conservation laws' definition, his finished solution's one constant α is the value of f·Λ for every "
     "observer and A's amount in A's units, written as a length; each observer on a platform holds 𝓜/f(R) and has "
     "the own length α/f(R); what passes between observers is the bridge's factor; the surface where his clock rate "
     "reaches zero is his printed origin, A's own surface, and every other observer's own surface lies inside his "
     "printed solution.", D8),
    ("constrains the rulers only through √(det h)·h⁻¹df", D6),
    ("neither a cycle of probes, carriers and stores nor the totals inside closed surfaces separate a still "
     "solution, read with its own clock, from the conservation laws", D3),
]


def source_text(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read()
    if path.lower().endswith(".html"):
        raw = re.sub(r"(?s)<(script|style|svg)\b.*?</\1>", " ", raw)
        raw = htmlmod.unescape(re.sub(r"<[^>]+>", "", raw))
    return raw
sys.path.insert(0, HERE)
from pagetext import Page  # noqa: E402

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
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
        pg = Page(fh.read())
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
    say("\n2. Quotations of files and the approved prose")
    text = norm(pg.text)
    for q, path in FILE_QUOTES:
        src = norm(source_text(path))
        on_page = norm(q) in text
        in_src = norm(q) in src
        if not (on_page and in_src):
            bad += 1
        say("%s on the page: %s; in %s: %s  %s" % ("ok  " if on_page and in_src else "FAIL", on_page,
                                                   os.path.basename(path), in_src, q[:100]))
    say("\nNOT FOUND", bad)
    with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(OUT) + "\n")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
