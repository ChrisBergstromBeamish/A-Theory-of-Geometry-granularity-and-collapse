# make_figs.py: writes ..\parts\fig_p1.html, picture P1 of geometry-baryon-constraints.html: the 41 names of
# the library's roster (Patterns/Finite/Roster.lean in the local clone of the public repository
# particle-reconstruction-lean-proofs, release tag v1.2.0, its HEAD) on the plane (2(Q - I3), B + H_f).
# Written by BUILD-geometry-baryon-constraints, 6 December 2026. Every coordinate is an exact integer read
# from the roster's data block (q and r = (2I3, B, S, C, B')); nothing is rounded. The picture carries no
# claim: the identity it shows is classified_residual (a constraint check on IMPORT classifications).
# Run: python -I -B -X utf8 make_figs.py
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
ROSTER = (r"SITES\particle-reconstruction-lean-proofs"
          r"\Patterns\Finite\Roster.lean")
OUT = os.path.join(ART, "parts", "fig_p1.html")


def rows():
    with open(ROSTER, encoding="utf-8") as fh:
        text = fh.read()
    block = text[text.index("def roster : List Entry := ["):]
    block = block[:block.index("]\n")]
    out = []
    for m in re.finditer(r'⟨"([^"]+)",\s*(-?\d+),\s*\[([^\]]*)\],\s*(\d+)⟩', block):
        name, q = m.group(1), int(m.group(2))
        r = [int(x) for x in m.group(3).split(",")]
        out.append((name, q, r))
    return out


def main():
    rs = rows()
    if len(rs) != 41:
        raise SystemExit("expected 41 roster names, read %d" % len(rs))
    pts = Counter()
    for _name, q, r in rs:
        x = 2 * q - r[0]          # 2(Q - I3), exact integer
        y = sum(r[1:])            # B + S + C + B'
        if x != y:
            raise SystemExit("a roster name off the diagonal: %s" % _name)
        pts[(x, y)] += 1
    lo = min(min(p) for p in pts) - 1
    hi = max(max(p) for p in pts) + 1
    W, H, L, T, S = 640, 430, 70, 30, 52     # width, height, left, top, pixels per unit

    def X(v):
        return L + (v - lo) * S

    def Y(v):
        return T + (hi - v) * S

    g = []
    for v in range(lo, hi + 1):
        g.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (X(v), Y(lo), X(v), Y(hi)))
        g.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (X(lo), Y(v), X(hi), Y(v)))
        g.append('<text class="sv-txt sv-mut" x="%d" y="%d" text-anchor="middle">%d</text>' % (X(v), Y(lo) + 18, v))
        g.append('<text class="sv-txt sv-mut" x="%d" y="%d" text-anchor="end">%d</text>' % (X(lo) - 8, Y(v) + 4, v))
    g.append('<line class="sv-dash" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (X(lo), Y(lo), X(hi), Y(hi)))
    for (x, y), n in sorted(pts.items()):
        rad = 7 + 2 * min(n, 8) ** 0.5
        g.append('<circle class="sv-pt3" cx="%d" cy="%d" r="%.1f"/>' % (X(x), Y(y), rad))
        g.append('<text class="sv-txt sv-b" x="%d" y="%d">×%d</text>' % (X(x) + rad + 3, Y(y) - rad + 2, n))
    # the two partners the identity predicts on assigned doublets (tests, not observed offsets)
    for (x, y) in [(3, 3), (1, 1)]:
        g.append('<circle class="sv-open" cx="%d" cy="%d" r="20" stroke-dasharray="4 3"/>' % (X(x), Y(y)))
    g.append('<text class="sv-txt" x="%d" y="%d" text-anchor="middle">2(Q − I₃)</text>' % ((X(lo) + X(hi)) // 2, H - 6))
    g.append('<text class="sv-txt" x="16" y="%d" transform="rotate(-90 16 %d)" text-anchor="middle">B + S + C + B′</text>'
             % ((Y(lo) + Y(hi)) // 2, (Y(lo) + Y(hi)) // 2))
    svg = ('<svg viewBox="0 0 %d %d" role="img" aria-labelledby="f1t f1d"><title id="f1t">The 41 classified wholes '
           'on the plane of the hadron identity</title><desc id="f1d">Each filled circle is a point of the plane '
           '(2(Q minus I3), B plus S plus C plus B prime) holding the number of roster names shown beside it; every '
           'point lies on the dashed diagonal. Dashed rings mark the two partners the identity predicts on '
           'assigned doublets.</desc>%s</svg>' % (W, H, "".join(g)))
    total = sum(pts.values())
    cap = ('<figcaption><b>Picture 1.</b> The %d names of the library\'s roster, each placed at (2(Q − I₃), B + S + C + B′) '
           'with the numbers the roster assigns (classifications, IMPORT); the number beside each circle says how many '
           'names share that point. Every name sits on the diagonal: that is the hadron identity of '
           '<a href="#p3-2">3.2</a>, a constraint check, not a result of the Geometry. Dashed rings: the two partners the '
           'identity predicts on assigned doublets (a doubly charmed baryon of charge +1, and a neutral partner of the '
           'P<sub>c</sub>(4312) state), tests and not observed offsets. No name has topness T ≠ 0, so the picture says '
           'nothing about T\'s coefficient. The picture carries no claim.</figcaption>' % total)
    html = '<figure class="fig" id="fig1">\n%s\n%s\n</figure>\n' % (svg, cap)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("wrote", OUT, "points", dict(sorted(pts.items())), "names", total)


if __name__ == "__main__":
    main()
