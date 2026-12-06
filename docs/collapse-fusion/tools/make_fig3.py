# make_fig3.py: writes ..\parts\p23_fig3.html, Figure 3 of collapse-fusion (picture P2 of the specification):
# the torus of the relative phases of three waves on one mode at one place, unrolled as a square, with the
# level sets on which the joint turning is a whole number of units drawn as curves. A picture, no claim: the
# amplitudes below are chosen only to draw it, and no number of the picture enters any statement of the page.
# The curves are traced by marching squares on a grid (pure Python, no library); each level set is a set of
# zero area, which is what M-1 states for every number of waves (its core sq_norm_trig_sum_int_null).
# Run: python -I -B -X utf8 make_fig3.py
import cmath
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "parts", "p23_fig3.html")

A = (1.0, 0.8, 0.6)          # drawing only
LEVELS = (1, 2, 3, 4, 5)     # the whole values drawn (in units of the turning's unit)
N = 120                      # grid cells per side
X0, Y0, S = 60.0, 50.0, 280.0


def f(p1, p2):
    z = A[0] + A[1] * cmath.exp(1j * p1) + A[2] * cmath.exp(1j * p2)
    return abs(z) ** 2


def interp(pa, pb, va, vb, lev):
    t = (lev - va) / (vb - va)
    return (pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1]))


def segments(lev):
    h = 2 * math.pi / N
    vals = [[f(i * h, j * h) for j in range(N + 1)] for i in range(N + 1)]
    segs = []
    for i in range(N):
        for j in range(N):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            v = [vals[a][b] for a, b in c]
            pts = []
            for k in range(4):
                a, b = k, (k + 1) % 4
                if (v[a] - lev) * (v[b] - lev) < 0:
                    pts.append(interp(c[a], c[b], v[a], v[b], lev))
            if len(pts) == 2:
                segs.append((pts[0], pts[1]))
            elif len(pts) == 4:
                segs.append((pts[0], pts[1]))
                segs.append((pts[2], pts[3]))
    return segs


def to_xy(p):
    return (X0 + p[0] / N * S, Y0 + S - p[1] / N * S)


def path(segs):
    out = []
    for a, b in segs:
        (x1, y1), (x2, y2) = to_xy(a), to_xy(b)
        out.append("M%.1f %.1fL%.1f %.1f" % (x1, y1, x2, y2))
    return "".join(out)


def main():
    paths = "\n".join('<path class="lvl" d="%s"/>' % path(segments(lev)) for lev in LEVELS)
    html = """
<figure id="fig3">
<p class="figtitle">Figure 3 · Where the turning is whole: curves on the torus of relative phases, of zero area</p>
<svg viewBox="0 0 760 400" role="img" aria-labelledby="fig3t fig3d">
<title id="fig3t">The relative phases of three waves on one mode at one place, unrolled as a square, with the curves on which their joint turning is a whole number of units</title>
<desc id="fig3d">A square whose two sides are the two relative phases, each from 0 to a full turn, with opposite sides joined (a torus). Closed curves mark the phases at which the joint turning passes the whole-turn test. Everything off the curves is removed by Granularity. The curves have zero area. Beside it, the same for any number of waves in words.</desc>
<text x="60" y="34" class="t-h">relative phases of waves 2 and 3 against wave 1</text>
<rect x="60" y="50" width="280" height="280" class="plane"/>
{paths}
<text x="200" y="352" text-anchor="middle" class="t-l">φ₂ − φ₁, one full turn →</text>
<text transform="translate(44,190) rotate(-90)" text-anchor="middle" class="t-l">φ₃ − φ₁, one full turn →</text>
<text x="60" y="380" class="t-xs">opposite sides are the same place: the square is a torus; drawn for three waves</text>
<text x="390" y="74" class="t-h">What the picture shows (no claim of its own)</text>
<text x="390" y="104" class="t-s">· the joint turning |Σ a<tspan dy="3" font-size="9">k</tspan><tspan dy="-3"> e</tspan><tspan dy="-5" font-size="9">iφ</tspan><tspan dy="5">|² s passes the whole-turn test</tspan></text>
<text x="390" y="122" class="t-s">  only on the curves (each a whole number of units)</text>
<text x="390" y="150" class="t-s">· the curves have zero area: almost every relative</text>
<text x="390" y="168" class="t-s">  phase fails, so Granularity removes almost every</text>
<text x="390" y="186" class="t-s">  option with the waves on one mode at one place</text>
<text x="390" y="214" class="t-s">· for N waves the torus has N − 1 phases and the</text>
<text x="390" y="232" class="t-s">  passing set has volume zero: M-1, for every N ≥ 2</text>
<text x="390" y="260" class="t-s t-m">· turned into odds only with PHASE-DENSITY</text>
<text x="390" y="278" class="t-s t-m">  (UNTRACED): the odds of the phases have no atoms</text>
<text x="390" y="306" class="t-s t-o">· a fusion option can still pass: outside this class</text>
<text x="390" y="324" class="t-s t-o">  (its content on a mode of its own), or on a curve</text>
<text x="390" y="342" class="t-s t-o">  that the odds give a positive share (3.3)</text>
</svg>
<figcaption>Picture P2 of the specification. The passing phases of the joint turning lie on curves of zero area (M-1, its core verified, review pending); everything else is removed. Whether a fusion option passes is not settled by this picture: <a href="#p3-3">3.3</a> says which two kinds of fusion option can pass, and what is not yet understood about which kind a named collision has.</figcaption>
</figure>
""".replace("{paths}", paths)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("written", OUT, len(html), "characters")


if __name__ == "__main__":
    main()
