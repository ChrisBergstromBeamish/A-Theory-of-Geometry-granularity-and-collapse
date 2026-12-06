# make_summary_part.py: writes ..\parts\p04b_summary.html, the published summary "Flavour at a
# Glance" (29 November 2026) carried word for word into Section 1, from the published file itself
# (read only). Changes, each made by an exact replacement that must match once:
#   L1: the two sentences that set the angle of the line to space and time and to the other
#       internal dimensions, and the figure caption's two phrases on right angles, are replaced by a
#       marked span (class "chg"): THEORY_COMMON section 3's standing exception, with the author's
#       answer of 6 December 2026 ("Agreed. We haven't determined the answer.").
#   Markup only (no word changed): the title lines become one kicker line; the three figures get the
#   ids fig1, fig2, fig3; the summary's footer becomes a div; the two links to the Lean repository's
#   main branch point to the release tag v1.2.0 (the brief: public Lean at release tags).
# Every other sentence is carried as published; those that today's files make out of date are
# listed in 7.7 of the page (L2 to L6), not changed.
# Run: python -I -B -X utf8 make_summary_part.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
SRC = r"SITES\general-relativity\Internal-Spaces\Flavor\Summary.html"
OUT = os.path.join(ART, "parts", "p04b_summary.html")

L1A_OLD = "It's orthogonal to space and time, and all other internal dimensions."
L1A_NEW = ('<span class="chg">[L1, changed: the angle between this dimension and space and time, and between it '
           'and every other internal dimension, is not yet determined.]</span>')
L1B_OLD = "It's orthogonal to space and time, and to all the other internal dimensions: every place"
L1B_NEW = ('<span class="chg">[L1, changed: the angle between this line and space and time, and between it and '
           'every other internal dimension, is not yet determined]</span>: every place')
L1C_OLD = ("rises from one place, at right angles to them; time and the other internal dimensions are further "
           "directions, also at right angles, and are not drawn.")
L1C_NEW = ('rises from one place <span class="chg">[L1, changed: the angle at which it is drawn carries no claim; '
           'the angle between this line and space is not yet determined]</span>; time and the other internal '
           'dimensions are further directions <span class="chg">[L1, changed: at angles not yet determined]</span>, '
           'and are not drawn.')
MARKUP = [
    ('<p class="kicker">Internal spaces · the standard summary</p>\n<h1>Flavour</h1>\n'
     '<p class="sub">The internal space at a glance, 29 November 2026</p>',
     '<p class="kicker">Flavour at a Glance · Internal spaces · the standard summary · Flavour · '
     'The internal space at a glance, 29 November 2026</p>'),
    ('<figure>\n<p class="figtitle">The space: a line coming off space</p>',
     '<figure id="fig1">\n<p class="figtitle">The space: a line coming off space</p>'),
    ('<figure>\n<p class="figtitle">The standing waves that can occupy the line</p>',
     '<figure id="fig2">\n<p class="figtitle">The standing waves that can occupy the line</p>'),
    ('<figure>\n<p class="figtitle">How the wave moves</p>',
     '<figure id="fig3">\n<p class="figtitle">How the wave moves</p>'),
    ("<footer>\n<p><b>Sources.</b>", '<div class="note" id="sum-sources">\n<p><b>Sources.</b>'),
    ("</p>\n</footer>\n</main>", "</p>\n</div>\n"),
    ("particle-reconstruction-lean-proofs/tree/main/internal-spaces/Flavor",
     "particle-reconstruction-lean-proofs/tree/v1.2.0/internal-spaces/Flavor"),
    ("particle-reconstruction-lean-proofs/blob/main/reports/pilot/P/REPORT.md",
     "particle-reconstruction-lean-proofs/blob/v1.2.0/reports/pilot/P/REPORT.md"),
]


def once(s, old, new):
    n = s.count(old)
    if n != 1:
        raise SystemExit("expected one match, found %d: %r" % (n, old[:80]))
    return s.replace(old, new)


def main():
    with open(SRC, encoding="utf-8") as fh:
        src = fh.read()
    a = src.index("<main>") + len("<main>")
    b = src.index("</main>") + len("</main>")
    body = src[a:b]
    for old, new in MARKUP:
        body = once(body, old, new)
    body = once(body, L1A_OLD, L1A_NEW)
    body = once(body, L1B_OLD, L1B_NEW)
    body = once(body, L1C_OLD, L1C_NEW)
    out = ('<div class="approved" id="summary">\n<p class="tag">The author\'s approved prose, carried word for word '
           '(the published summary of 29 November 2026); changed only where marked L1</p>\n' + body.strip() + '\n</div>\n')
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print("wrote", OUT, len(out), "characters")


if __name__ == "__main__":
    main()
