# build.py: joins ..\parts\ into ..\pattern-overview.html and draws Pictures A to D.
# Adapted from build-particle-overview\tools\build.py (itself from doc3\tools\build.py), 6 December 2026
# (build wave 6); neither is changed. The tallies drawn in Pictures A, B and D are the census's
# read-backs of edition 3 (CensusEd3/Coverage.lean, counts_*, spin_degrees, whole_sectors) and the
# bases of the census's report; they are copied here as data, not computed, and the build checks that
# they add up. Every other number in a drawing is a drawing constant (pixels).
# Run: python -I -B -X utf8 build.py
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
PARTS = os.path.join(ART, "parts")
OUT = os.path.join(ART, "pattern-overview.html")
ORDER = ["p00_head.html", "p01_style.html", "p02a_style.html", "p02b_style.html", "p03_open.html",
         "p04_s1.html", "p05_s2.html", "p06_s3.html", "p07_s4.html", "p08_s5.html", "p09_s6.html",
         "p10_s7.html", "p11_appx.html", "p12_tail.html"]

ROWS = 1196
# (space letter, name, colour index, ADMITTED, NO-READING, pattern document): edition 3 read-backs.
SPACES = [
    ("Q", "electric charge", 1, 1195, 1, "pattern-charge"),
    ("S", "spin", 4, 980, 216, "pattern-spin"),
    ("C", "colour", 2, 0, 1196, "pattern-colour"),
    ("F", "flavour", 3, 0, 1196, "pattern-flavour"),
    ("I", "inertia", 5, 1034, 162, "pattern-inertia"),
    ("G", "gravitational coupling", 6, 0, 1196, "pattern-gravitational-coupling"),
    ("E", "charge coupling", 7, 0, 1196, "pattern-charge-coupling"),
]
# The bases of the ADMITTED cells, edition 3 (the census's report): per space Q, S, I.
BASES = [
    ("observation on the row's own tag", "b-obs", (8, 107, 297)),
    ("observation through a named premise", "b-nam", (247, 0, 0)),
    ("attribution", "b-att", (25, 11, 725)),
    ("assignment of the listing", "b-asg", (901, 857, 10)),
    ("search hypothesis", "b-hyp", (2, 1, 0)),
    ("no test", "b-nt", (12, 4, 2)),
]
SPIN_OCCUPIED = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15}   # spin_degrees (2j), edition 3
CHARGE_OCCUPIED = {-2, -1, 0, 1, 2}                                   # whole_sectors, edition 3


def selfcheck():
    for s, _, _, a, n, _ in SPACES:
        assert a + n == ROWS, s
    adm = {s: a for s, _, _, a, _, _ in SPACES}
    for k, s in enumerate("QSI"):
        assert sum(b[2][k] for b in BASES) == adm[s], s
    assert sum(a for _, _, _, a, _, _ in SPACES) == 3209
    assert sum(n for _, _, _, _, n, _ in SPACES) == 5163
    assert sum(sum(b[2]) for b in BASES) == 3209


def sub(letter):
    return 'K<tspan baseline-shift="sub" font-size="9">%s</tspan>' % letter


def fmt(n):
    return "{:,}".format(n)


def figA():
    o = []
    x0, w, y0, h, gap = 200, 420, 34, 24, 14
    o.append('<text class="t-s" x="%d" y="20">each bar: the 1,196 rows of the census</text>' % x0)
    for i, (s, name, c, a, n, _) in enumerate(SPACES):
        y = y0 + i * (h + gap)
        o.append('<text class="t-h" x="10" y="%d">%s · %s</text>' % (y + 17, sub(s), name))
        wa = w * a / ROWS
        if a:
            o.append('<rect class="b-adm" x="%d" y="%d" width="%.1f" height="%d" rx="2"/>' % (x0, y, wa, h))
        if n:
            o.append('<rect class="b-nr" x="%.1f" y="%d" width="%.1f" height="%d" rx="2"/>' % (x0 + wa, y, w * n / ROWS, h))
        o.append('<text class="t-l" x="%d" y="%d">%s · %s</text>' % (x0 + w + 10, y + 17, fmt(a), fmt(n)))
    yl = y0 + 7 * (h + gap) + 6
    o.append('<rect class="b-adm" x="10" y="%d" width="16" height="12"/>' % (yl - 10))
    o.append('<text class="t-l" x="32" y="%d">ADMITTED</text>' % yl)
    o.append('<rect class="b-nr" x="130" y="%d" width="16" height="12"/>' % (yl - 10))
    o.append('<text class="t-l" x="152" y="%d">NO-READING</text>' % yl)
    o.append('<text class="t-l" x="270" y="%d">ALARM: <tspan class="zero">0</tspan> on every space · numbers: admitted · no reading</text>' % yl)
    return "\n".join(o)


def figB():
    o = []
    total = 3209
    x0, w = 30, 700
    o.append('<text class="t-h" x="%d" y="24">All 3,209 passing cells</text>' % x0)
    x = x0
    for label, cls, v in BASES:
        ww = w * sum(v) / total
        o.append('<rect class="%s" x="%.1f" y="32" width="%.1f" height="30"/>' % (cls, x, ww))
        x += ww
    names = [("Q", 1195, 0), ("S", 980, 1), ("I", 1034, 2)]
    scale = w / total
    for j, (s, tot, k) in enumerate(names):
        y = 96 + j * 40
        o.append('<text class="t-h" x="%d" y="%d">%s · %s</text>' % (x0, y + 17, sub(s), fmt(tot)))
        x = x0 + 110
        for label, cls, v in BASES:
            ww = scale * v[k]
            if ww > 0:
                o.append('<rect class="%s" x="%.1f" y="%d" width="%.1f" height="24"/>' % (cls, x, y, ww))
            x += ww
    for i, (label, cls, v) in enumerate(BASES):
        col, row = i % 2, i // 2
        lx, ly = x0 + col * 360, 228 + row * 22
        o.append('<rect class="%s" x="%d" y="%d" width="14" height="12"/>' % (cls, lx, ly - 10))
        o.append('<text class="t-l" x="%d" y="%d">%s: %s</text>' % (lx + 20, ly, label, fmt(sum(v))))
    return "\n".join(o)


def figC():
    o = []
    o.append('<rect class="box" x="40" y="20" width="680" height="240" rx="10"/>')
    o.append('<text class="t-h" x="58" y="44">∏<tspan baseline-shift="sub" font-size="9">σ</tspan> R<tspan baseline-shift="sub" font-size="9">σ</tspan>(A<tspan baseline-shift="sub" font-size="9">σ</tspan>): every list of seven readings, one from each space\'s image</text>')
    o.append('<path class="jset" d="M150 150 C 150 90, 260 70, 340 92 C 420 112, 470 80, 520 120 C 570 160, 500 230, 400 222 C 300 214, 260 240, 200 214 C 160 196, 150 180, 150 150 Z"/>')
    o.append('<text class="t-l" x="210" y="130">Y<tspan baseline-shift="sub" font-size="9">W</tspan>: the lists one whole\'s histories give</text>')
    o.append('<circle class="pt0" cx="330" cy="172" r="6"/>')
    o.append('<text class="t-l" x="342" y="176">one row: seven readings, one history</text>')
    o.append('<circle cx="610" cy="200" r="6" fill="none" stroke="currentColor" stroke-width="1.6"/>')
    o.append('<text class="t-s" x="560" y="226">a list in the product that</text>')
    o.append('<text class="t-s" x="560" y="242">no whole carries (c1)</text>')
    o.append('<text class="t-s" x="58" y="284">inclusion: proved for every history · the converse: n2 · strictly smaller: card c1, to come</text>')
    return "\n".join(o)


def figD():
    o = []
    x0, x1, y0, dy = 210, 740, 30, 62
    for i, (s, name, c, a, n, doc) in enumerate(SPACES):
        y = y0 + i * dy
        o.append('<a href="../%s/SPEC.md"><text class="t-h" x="10" y="%d">%s · %s</text></a>' % (doc, y + 4, sub(s), name))
        if s in ("Q", "S"):
            o.append('<line class="ln" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y, x1, y))
        if s == "Q":
            for m in range(-6, 7):
                x = x0 + (m + 6) * (x1 - x0) / 12
                if m in CHARGE_OCCUPIED:
                    o.append('<circle class="d%d" cx="%.1f" cy="%d" r="6"/>' % (c, x, y))
                else:
                    o.append('<circle class="opn f%d" cx="%.1f" cy="%d" r="6"/>' % (c, x, y))
                o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x, y + 20, m))
            o.append('<text class="t-s" x="%d" y="%d">whole sectors m = q/Δ; the line goes on both ways</text>' % (x0, y - 12))
        elif s == "S":
            for l in range(0, 19):
                x = x0 + l * (x1 - x0) / 18
                if l in SPIN_OCCUPIED:
                    o.append('<circle class="d%d" cx="%.1f" cy="%d" r="5.5"/>' % (c, x, y))
                else:
                    o.append('<circle class="opn f%d" cx="%.1f" cy="%d" r="5.5"/>' % (c, x, y))
                o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x, y + 20, l))
            o.append('<text class="t-s" x="%d" y="%d">degree ℓ = 2j: odd on k = 1, even on the k = 2 return (conditional)</text>' % (x0, y - 12))
        elif s == "I":
            o.append('<line class="cont f%d" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (c, x0 + 14, y, x1, y))
            o.append('<line class="axl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y - 8, x0, y + 8))
            o.append('<text class="t-s" x="%d" y="%d">every positive rest energy is allowed; 1,034 rows read a positive value on it</text>' % (x0, y - 12))
            o.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">0</text>' % (x0, y + 20))
        else:
            o.append('<line class="dl" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y, x1, y))
            o.append('<text class="t-s" x="%d" y="%d">the whole image is open: no census quantity reads this space</text>' % (x0, y - 12))
    yl = y0 + 7 * dy - 6
    o.append('<circle class="d1" cx="16" cy="%d" r="5.5"/>' % yl)
    o.append('<text class="t-l" x="28" y="%d">a value some row carries</text>' % (yl + 4))
    o.append('<circle class="opn f1" cx="226" cy="%d" r="5.5"/>' % yl)
    o.append('<text class="t-l" x="238" y="%d">allowed, carried by no row (a candidate)</text>' % (yl + 4))
    return "\n".join(o)


def main():
    selfcheck()
    page = []
    for name in ORDER:
        with open(os.path.join(PARTS, name), encoding="utf-8") as fh:
            page.append(fh.read())
    text = "".join(page)
    fills = {"FIGA": figA(), "FIGB": figB(), "FIGC": figC(), "FIGD": figD()}
    for k, v in fills.items():
        text = text.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z0-9_:]+\}\}", text)
    if left:
        raise SystemExit("placeholders left: %s" % sorted(set(left)))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", OUT, len(text), "characters")


if __name__ == "__main__":
    main()
