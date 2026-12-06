# make_figs.py: writes the four pictures of the page wf-curvature into ..\parts\fig_*.html (inline SVG,
# readable in light and dark through the page's colour variables). The pictures add no claim; their
# shapes are drawn from smooth functions chosen only to look right, and no value on them is a result.
# Run: python -I -B -X utf8 make_figs.py
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def f_field(x, y):
    """A smooth clock rate over the picture's plane, lowest near one spot (drawing only)."""
    return 1.0 - 0.42 * math.exp(-((x - 330) ** 2 + (y - 165) ** 2) / (2 * 120.0 ** 2))


def fig_one():
    out = []
    out.append('<figure id="fig1"><p class="figtitle">Picture 1 · clocks and rulers make the metric</p>')
    out.append('<svg viewBox="0 0 780 330" role="img" aria-labelledby="fig1t fig1d">')
    out.append('<title id="fig1t">Observers on platforms with clocks and rulers</title>')
    out.append('<desc id="fig1d">A grid of places; at each, an observer on a platform with a clock, whose hand shows '
               'how far it has run in the same span of A\'s time, and a ruler, drawn as the set of steps it reads as '
               'one unit. Together they make the metric.</desc>')
    out.append('<rect class="plane" x="10" y="20" width="520" height="290" rx="10"/>')
    for j in range(3):
        for i in range(5):
            x = 62 + 104 * i
            y = 72 + 95 * j
            f = f_field(x, y)
            # the ruler: an ellipse whose radius along the direction to the low spot shrinks with f
            ang = math.degrees(math.atan2(165 - y, 330 - x)) if (x, y) != (330, 165) else 0
            rx = 22 * (0.55 + 0.45 * f)
            ry = 22
            out.append('<ellipse class="ell" cx="%d" cy="%d" rx="%.1f" ry="%.1f" transform="rotate(%.1f %d %d)"/>'
                       % (x, y + 22, rx, ry * 0.5, ang, x, y + 22))
            # the clock: the hand's angle is how far it has run in the same span of A's time
            out.append('<circle class="face" cx="%d" cy="%d" r="13"/>' % (x, y - 12))
            a = math.radians(-90 + 300 * f)
            out.append('<line class="hand" x1="%d" y1="%d" x2="%.1f" y2="%.1f"/>'
                       % (x, y - 12, x + 10 * math.cos(a), y - 12 + 10 * math.sin(a)))
            out.append('<circle class="node" cx="%d" cy="%d" r="1.8"/>' % (x, y - 12))
    out.append('<text class="t-s" x="22" y="40">places of M3,1, each with an observer on a platform</text>')
    # the legend and the metric
    out.append('<g transform="translate(552,40)">')
    out.append('<circle class="face" cx="14" cy="14" r="12"/><line class="hand" x1="14" y1="14" x2="22" y2="8"/>')
    out.append('<text class="t-l" x="36" y="10">clock: rate f, a share</text>')
    out.append('<text class="t-l" x="36" y="26">of A\'s, at each place</text>')
    out.append('<ellipse class="ell" cx="14" cy="62" rx="12" ry="7"/>')
    out.append('<text class="t-l" x="36" y="58">rulers h: the steps the</text>')
    out.append('<text class="t-l" x="36" y="74">platform reads as one unit</text>')
    out.append('<rect class="soft" x="0" y="104" width="214" height="70" rx="6"/>')
    out.append('<text class="t-s" x="12" y="124">together, the metric on M3,1</text>')
    out.append('<text class="t-m" x="12" y="154">ĝ = −C²f²dT² + h</text>')
    out.append('<text class="t-s" x="0" y="206">its curvature: the Riemann</text>')
    out.append('<text class="t-s" x="0" y="222">curvature of ĝ, nothing else</text>')
    out.append('<text class="t-s" x="0" y="246">A: the observer at infinite</text>')
    out.append('<text class="t-s" x="0" y="262">distance, whose clock is the unit</text>')
    out.append('</g>')
    out.append('</svg>')
    out.append('<figcaption>Each observer on a platform has a clock, running at the rate f as a share of A\'s, and '
               'rulers h. Together they make the metric ĝ = −C²f²dT² + h on M3,1, and "curvature" means its Riemann '
               'curvature (<a href="#p3-1">3.1</a>). Where the clocks run slower the hands have moved less in the '
               'same span of A\'s time. The picture adds no claim.</figcaption></figure>')
    return "\n".join(out)


def phi_curve(n=120):
    """phi'' = K(s) phi, phi(0) = 1, phi'(0) = slope: a smooth positive K (drawing only)."""
    K = lambda s: 2.4 * math.exp(-((s - 0.55) ** 2) / (2 * 0.16 ** 2)) + 0.4
    phi, dphi = 1.0, -0.9
    pts, ks = [(0.0, phi)], [(0.0, K(0.0))]
    h = 1.0 / n
    for k in range(n):
        s = k * h
        # a midpoint step, fine for a picture
        a1 = K(s) * phi
        p_mid = phi + 0.5 * h * dphi
        d_mid = dphi + 0.5 * h * a1
        a2 = K(s + 0.5 * h) * p_mid
        phi += h * d_mid
        dphi += h * a2
        pts.append((s + h, phi))
        ks.append((s + h, K(s + h)))
    return pts, ks


def fig_two():
    pts, ks = phi_curve()
    lo = min(p for _, p in pts)
    hi = 1.0
    # the plot: x from 470 to 750, y of phi from 60 (phi = 1) to 200 (phi = lo - margin)
    X = lambda s: 470 + 270 * s
    Y = lambda p: 60 + 150 * (hi - p) / (hi - lo + 0.08)
    d_phi = "M" + " L".join("%.1f %.1f" % (X(s), Y(p)) for s, p in pts)
    kmax = max(k for _, k in ks)
    YK = lambda k: 300 - 60 * k / kmax
    d_k = "M%.1f 300 " % X(0) + " ".join("L%.1f %.1f" % (X(s), YK(k)) for s, k in ks) + " L%.1f 300 Z" % X(1)
    out = []
    out.append('<figure id="fig2"><p class="figtitle">Picture 3 · the curvature added up along a straightest path '
               'gives the factor between its ends</p>')
    out.append('<svg viewBox="0 0 780 340" role="img" aria-labelledby="fig2t fig2d">')
    out.append('<title id="fig2t">The curvature along a path and the factor between its ends</title>')
    out.append('<desc id="fig2d">Left: a straightest path of the rulers from P to Q, a point moving along it. '
               'Right: the clock rate along the path divided by its value at P, starting at 1 with the slope of '
               'the clock rate at the start, bending by the curvature component along the path, and ending at '
               'the factor 1/Gamma between P and Q; below it, the curvature component along the path, added up '
               'as the point moves.</desc>')
    out.append('<rect class="plane" x="10" y="20" width="420" height="300" rx="10"/>')
    for k in range(1, 7):
        out.append('<path class="grid" d="M%d 28 Q %d 170 %d 312"/>' % (10 + 60 * k, 10 + 60 * k + 14 * math.sin(k), 10 + 60 * k))
    for k in range(1, 5):
        out.append('<path class="grid" d="M18 %d Q 220 %d 422 %d"/>' % (20 + 60 * k, 20 + 60 * k - 10, 20 + 60 * k))
    out.append('<path id="g2path" class="acc" stroke-width="3" d="M60 270 C 150 250, 230 140, 380 70"/>')
    out.append('<circle class="node" cx="60" cy="270" r="5"/><text class="t-h" x="44" y="296">P</text>')
    out.append('<circle class="node" cx="380" cy="70" r="5"/><text class="t-h" x="390" y="64">Q</text>')
    out.append('<text class="t-s" x="150" y="300">a straightest path γ of the rulers</text>')
    out.append('<circle class="warmf mv-dot" r="6"><animateMotion dur="6s" repeatCount="indefinite">'
               '<mpath href="#g2path"/></animateMotion></circle>')
    # the plot
    out.append('<path class="ax" d="M470 40 L470 216 L756 216"/>')
    out.append('<text class="t-s" x="476" y="34">f(γ(s)) / f(P)</text>')
    out.append('<text class="t-s" x="700" y="234">s along γ</text>')
    out.append('<line class="ax dash" x1="466" y1="%.1f" x2="756" y2="%.1f"/>' % (Y(1.0), Y(1.0)))
    out.append('<text class="t-s" x="452" y="%.1f">1</text>' % (Y(1.0) + 4))
    # the tangent at the start: the slope of the clock rate at the start
    out.append('<line class="warm dash" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
               % (X(0), Y(1.0), X(0.34), Y(1.0 - 0.9 * 0.34)))
    out.append('<text class="t-s" x="%.1f" y="%.1f">slope at the start</text>' % (X(0.2), Y(1.0 - 0.9 * 0.34) + 18))
    out.append('<path class="acc mv-draw" stroke-width="2.6" pathLength="1000" d="%s"/>' % d_phi)
    out.append('<path id="g2phi" fill="none" stroke="none" d="%s"/>' % d_phi)
    out.append('<circle class="warmf mv-dot" r="5"><animateMotion dur="6s" repeatCount="indefinite">'
               '<mpath href="#g2phi"/></animateMotion></circle>')
    sE, pE = pts[-1]
    out.append('<circle class="accf" cx="%.1f" cy="%.1f" r="4"/>' % (X(1), Y(pE)))
    out.append('<text class="t-s" text-anchor="end" x="%.1f" y="%.1f">at Q: 1/Γ(P, Q) = exp(W/C²)</text>'
               % (X(1) + 6, Y(pE) + 20))
    # the curvature component along the path, added up as the point moves
    out.append('<path class="ax" d="M470 240 L470 300 L756 300"/>')
    out.append('<path class="soft mv-area" d="%s"/>' % d_k)
    out.append('<text class="t-s" x="476" y="254">C_γ′(s), the curvature along γ</text>')
    out.append('<text class="t-m" x="560" y="330">φ″ = C_γ′ · φ</text>')
    out.append('</svg>')
    out.append('<figcaption>Along a straightest path of the rulers from P to Q, the clock rate divided by its value '
               'at P, φ(s) = f(γ(s))/f(P), starts at 1 with the slope of the clock rate at the start and bends by '
               'the curvature component along the path: φ″ = C_γ′·φ. Added up to Q it gives the factor 1/Γ(P, Q) '
               'between the ends, which the bridge writes as exp(W/C²), W the integral of f · dr from P to Q '
               '(<a href="#p3-3">3.3</a>). At every place, C_γ′ is the second derivative of the same factor between '
               'the place and its neighbours. The moving points show the curvature added up as the path is '
               'followed; the curve is drawn for the picture only. The picture adds no claim.</figcaption></figure>')
    return "\n".join(out)


def fig_three():
    rows = [("z₁", 1.00, 78, "2.0s"), ("z₂", 0.82, 92, "2.45s"), ("z₃", 0.66, 112, "3.05s")]
    out = []
    out.append('<figure id="fig3"><p class="figtitle">Picture 4 · what W1 states: identical standing waves read '
               'the clock rate and the rulers (not yet proved)</p>')
    out.append('<svg viewBox="0 0 780 330" role="img" aria-labelledby="fig3t fig3d">')
    out.append('<title id="fig3t">Identical standing waves at several places</title>')
    out.append('<desc id="fig3d">Identical standing waves at several places, each oscillating on A\'s clock more '
               'slowly where the clock rate is smaller, and each with its crests spaced differently against the '
               'grid of places where the rulers differ. This is the statement W1 owes; it is not yet proved.</desc>')
    out.append('<circle class="face" cx="40" cy="36" r="16"/><line class="hand" x1="40" y1="36" x2="50" y2="28"/>'
               '<circle class="node" cx="40" cy="36" r="2"/>')
    out.append('<text class="t-l" x="64" y="32">every oscillation is read on A\'s clock</text>')
    out.append('<text class="t-s" x="64" y="48">(A: the observer at infinite distance)</text>')
    for r, (lab, f, lam, dur) in enumerate(rows):
        y0 = 100 + 82 * r
        out.append('<rect class="plane" x="90" y="%d" width="520" height="64" rx="6"/>' % (y0 - 32))
        for gx in range(100, 610, 40):
            out.append('<line class="grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (gx, y0 - 30, gx, y0 + 30))
        # the standing wave: sin(2 pi x / lam) between nodes, its height oscillating in time
        pts = []
        for k in range(0, 501, 4):
            x = 100 + k
            pts.append("%.1f %.1f" % (x, y0 - 22 * math.sin(2 * math.pi * k / lam)))
        out.append('<g class="mv-osc" style="animation-duration:%s"><path class="wave" d="M%s"/></g>'
                   % (dur, " L".join(pts)))
        out.append('<line class="ax" x1="100" y1="%d" x2="600" y2="%d"/>' % (y0, y0))
        out.append('<text class="t-h" x="30" y="%d">place %s</text>' % (y0 + 5, lab))
        out.append('<text class="t-s" x="624" y="%d">rate on A\'s clock:</text>' % (y0 - 6))
        out.append('<text class="t-m" x="624" y="%d">ω = f(%s)·ω₀</text>' % (y0 + 14, lab))
    out.append('<text class="t-s" x="100" y="%d">the grid lines are the places; the crests\' spacing against them, '
               'read on each platform\'s own rulers, gives h</text>' % (100 + 82 * 3 - 22))
    out.append('</svg>')
    out.append('<figcaption>W1, the one proof this document owes (<a href="#p3-4">3.4</a>, '
               '<a href="#p4-4">4.4</a>), states: an identical standing wave at each place, read on A\'s clock, '
               'oscillates at f times its own rate ω₀, slower where f is smaller; and the spacing of its crests, '
               'against its own wavelength, gives the rulers. Then every component of the curvature is read from '
               'the waves. It is derived on file for a still, round arrangement only, and is not yet proved for '
               'every member of the class. In flat space every component is zero while each standing wave keeps its '
               'nodes: the curvature compares the rate across places, not the profile of one wave. The picture adds '
               'no claim.</figcaption></figure>')
    return "\n".join(out)


def fig_four():
    out = []
    out.append('<figure id="fig4"><p class="figtitle">Picture 2 · every component, in blocks</p>')
    out.append('<svg viewBox="0 0 780 320" role="img" aria-labelledby="fig4t fig4d">')
    out.append('<title id="fig4t">The components of the curvature in blocks</title>')
    out.append('<desc id="fig4d">The components of the Riemann curvature of the metric, arranged by pairs of '
               'directions: the block with the time direction once in each pair comes from the clock rate; the '
               'blocks with it in one pair only are zero; the block without it is the rulers\' own curvature.</desc>')
    X0, Y0, S, S2 = 190, 50, 210, 110
    out.append('<text class="t-s" x="%d" y="%d">pair (0, j)</text>' % (X0 + 70, Y0 - 12))
    out.append('<text class="t-s" x="%d" y="%d">pair (k, l)</text>' % (X0 + S + 70, Y0 - 12))
    out.append('<text class="t-s" x="%d" y="%d">pair (0, i)</text>' % (X0 - 92, Y0 + S2 // 2 + 4))
    out.append('<text class="t-s" x="%d" y="%d">pair (i, j)</text>' % (X0 - 92, Y0 + S2 + S2 // 2 + 4))
    # four blocks: top-left big (clock), top-right zero, bottom-left zero, bottom-right rulers
    out.append('<rect class="soft" x="%d" y="%d" width="%d" height="%d" rx="4"/>' % (X0, Y0, S, S2))
    out.append('<text class="t-m" x="%d" y="%d">R₀ᵢ₀ⱼ = C²f ∇ᵢ∇ⱼf</text>' % (X0 + 22, Y0 + 50))
    out.append('<text class="t-s" x="%d" y="%d">from the clock rate</text>' % (X0 + 44, Y0 + 76))
    out.append('<rect class="zero" x="%d" y="%d" width="%d" height="%d" rx="4"/>' % (X0 + S, Y0, S, S2))
    out.append('<text class="t-m" x="%d" y="%d">R₀ᵢₖₗ = 0</text>' % (X0 + S + 62, Y0 + 50))
    out.append('<text class="t-s" x="%d" y="%d">no term joins the time and a place</text>' % (X0 + S + 12, Y0 + 76))
    out.append('<rect class="zero" x="%d" y="%d" width="%d" height="%d" rx="4"/>' % (X0, Y0 + S2, S, S2))
    out.append('<text class="t-m" x="%d" y="%d">Rᵢⱼ₀ₗ = 0</text>' % (X0 + 62, Y0 + S2 + 50))
    out.append('<text class="t-s" x="%d" y="%d">the same, by the symmetries</text>' % (X0 + 30, Y0 + S2 + 76))
    out.append('<rect class="soft" x="%d" y="%d" width="%d" height="%d" rx="4"/>' % (X0 + S, Y0 + S2, S, S2))
    out.append('<text class="t-m" x="%d" y="%d">Rᵢⱼₖₗ of h alone</text>' % (X0 + S + 40, Y0 + S2 + 50))
    out.append('<text class="t-s" x="%d" y="%d">from the rulers</text>' % (X0 + S + 58, Y0 + S2 + 76))
    out.append('<text class="t-s" x="%d" y="%d">sum over an orthonormal triple of the rulers: Σₙ Cₙ = Δ_h f / f = '
               'R₀₀ / (C²f²)</text>' % (X0 - 20, Y0 + 2 * S2 + 30))
    out.append('</svg>')
    out.append('<figcaption>The components of the curvature of ĝ = −C²f²dT² + h, arranged by pairs of directions '
               '(i, j, k, l the distance directions, 0 the time). The block with the time direction once in each '
               'pair is the clock rate\'s covariant second derivative on the rulers; the blocks with it in one pair '
               'only are zero; the block without it is the curvature of the rulers alone; with the two '
               'antisymmetries, every component is in one of these blocks (<a href="#p3-2">3.2</a>). The picture '
               'adds no claim.</figcaption></figure>')
    return "\n".join(out)


def main():
    for name, fn in (("one", fig_one), ("two", fig_two), ("three", fig_three), ("four", fig_four)):
        p = os.path.join(PARTS, "fig_%s.html" % name)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(fn() + "\n")
        print("wrote", p)


if __name__ == "__main__":
    main()
