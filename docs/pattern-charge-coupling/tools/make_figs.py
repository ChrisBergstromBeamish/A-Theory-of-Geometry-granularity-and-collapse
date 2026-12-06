# make_figs.py: draws the four figures of ..\pattern-charge-coupling.html as inline SVG, into ..\parts\svg_figN.html.
# Written 6 December 2026 (BUILD of pattern-charge-coupling, wave 6). Every coordinate is computed here; the
# colours come from the page's CSS variables (classes of p00_head.html), so each figure reads in light and dark.
# No figure adds a claim: each draws a statement of Section 3 and names it.
#   fig1 (SPEC picture A): F_z/(Bη) = −cos(ηz) over one turn, the three phases marked; beside it q = 0.
#   fig2 (SPEC picture B): the census cells on K_E as one bar (0 · 0 · 1,196), and split by the listed charge.
#   fig3 (SPEC picture C): each external reading pointing to its own comparison; none to F_z, z or U.
#   fig4 (SPEC picture D): the zero at q = 0 beside the neutron's evaluated α_n interval.
# The census numbers are read from the census file by program (edition 5), never typed.
# Run: python -I -B -X utf8 make_figs.py
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
PARTS = os.path.join(DOC, "parts")
CENSUS = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name, svg):
    with open(os.path.join(PARTS, "svg_%s.html" % name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg + "\n")
    print("wrote", name, len(svg))


def census_split():
    rows = list(csv.DictReader(open(CENSUS, encoding="utf-8", newline="")))
    zero = sum(1 for r in rows if r["charge"].strip() and float(r["charge"]) == 0)
    nonzero = sum(1 for r in rows if r["charge"].strip() and float(r["charge"]) != 0)
    none = [r["name"].replace("f_0(", "f₀(") for r in rows if not r["charge"].strip()]
    return len(rows), zero, nonzero, none


# ---------------------------------------------------------------- figure 1
def fig1():
    W, H = 860, 330
    x0, x1, yc, amp = 70, 560, 165, 105          # plot box of the main panel: ηz from 0 to 2π
    px = lambda t: x0 + (x1 - x0) * t / (2 * math.pi)
    py = lambda v: yc - amp * v
    pts = " ".join("%.2f,%.2f" % (px(t), py(-math.cos(t)))
                   for t in [2 * math.pi * k / 240 for k in range(241)])
    o = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="f1t f1d" xmlns="http://www.w3.org/2000/svg">' % (W, H),
         '<title id="f1t">The receiver force over one turn of the dial, and at zero charge</title>',
         '<desc id="f1d">Left: the force on the receiver amount z, divided by B times eta, is minus the cosine of eta z. '
         'Over one turn it takes every value from minus one to plus one; at eta z equal to 0, pi over 2 and pi it is '
         'minus one, zero and plus one. Right: at zero charge the force is zero at every z.</desc>',
         '<text class="t-h" x="%d" y="24">At a nonzero charge (B = g q q<tspan baseline-shift="sub" font-size="9">s</tspan> λ C ≠ 0)</text>' % x0,
         '<line class="thin" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (x0, yc, x1 + 10, yc),
         '<line class="thin" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (x0, py(1.25), x0, py(-1.25)),
         '<rect class="band" x="%d" y="%.1f" width="%d" height="%.1f"/>' % (x0, py(1), x1 - x0, 2 * amp)]
    for v, lab in ((1, "+|B|η"), (-1, "−|B|η"), (0, "0")):
        o.append('<text class="t-l" x="%d" y="%.1f" text-anchor="end">%s</text>' % (x0 - 6, py(v) + 4, lab))
    o.append('<polyline points="%s" fill="none" class="s-acc" stroke-width="2.4"/>' % pts)
    for t, lab, val in ((0.0, "ηz = 0", "−Bη"), (math.pi / 2, "ηz = π/2", "0"), (math.pi, "ηz = π", "+Bη")):
        X, Y = px(t), py(-math.cos(t))
        o.append('<circle class="dot" cx="%.1f" cy="%.1f" r="5"/>' % (X, Y))
        dx, dy, anchor = {0.0: (8, 22, "start"), math.pi: (0, -12, "middle")}.get(t, (12, -10, "start"))
        o.append('<text class="t-s" x="%.1f" y="%.1f" text-anchor="%s">%s: F<tspan baseline-shift="sub" font-size="8">z</tspan> = %s</text>'
                 % (X + dx, Y + dy, anchor, lab, val))
    o.append('<text class="t-s" x="%d" y="%.1f">ηz →</text>' % (x1 + 14, yc + 4))
    o.append('<text class="t-s" x="%d" y="%d">shaded: the interval [−|B|η, |B|η], every value with its own wave (3.2, 3.5)</text>'
             % (x0, H - 14))
    # right panel
    r0, r1 = 620, 830
    o += ['<text class="t-h" x="%d" y="24">At zero charge</text>' % r0,
          '<line class="thin" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (r0, py(1.25), r0, py(-1.25)),
          '<line class="arrk" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (r0, yc, r1, yc),
          '<text class="t-s" x="%d" y="%.1f">F<tspan baseline-shift="sub" font-size="8">z</tspan> = 0 at every z,</text>' % (r0 + 6, yc - 14),
          '<text class="t-s" x="%d" y="%.1f">every setting, every member</text>' % (r0 + 6, yc + 22),
          '<text class="t-s" x="%d" y="%.1f">of the family (3.4, 3.7)</text>' % (r0 + 6, yc + 38)]
    o.append("</svg>")
    return ('<figure id="fig1">\n<p class="figtitle">Figure 1 · What a row\'s listed charge predicts for a K<sub>E</sub> reading</p>\n'
            + "\n".join(o) + '\n<figcaption>On the selected interaction (EQP4, UNTRACED) the receiver force at a fixed nonzero '
            'charge is −Bη cos(ηz): suppressed, reversed or largest by the dial ηz alone, with the charge unchanged. At zero '
            'charge it is zero for every interaction of the family. Drawn for the statements of <a href="#p3-2">3.2</a>, '
            '<a href="#p3-4">3.4</a> and <a href="#p3-5">3.5</a>; the figure adds no claim.</figcaption>\n</figure>')


# ---------------------------------------------------------------- figure 2
def fig2():
    n, zero, nonzero, none = census_split()
    W, H = 860, 250
    x0, x1 = 30, 830
    wid = lambda k: (x1 - x0) * k / n
    o = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="f2t f2d" xmlns="http://www.w3.org/2000/svg">' % (W, H),
         '<title id="f2t">The census cells on the charge-coupling space</title>',
         '<desc id="f2d">Top bar: all %d rows of the census are no-reading cells on K_E: none admitted, no alarm. '
         'Bottom bar: the same rows split by what their listed charge predicts: %d rows with charge zero predict exactly '
         'zero; %d rows with a nonzero charge predict the whole force interval; %d row has no listed charge.</desc>'
         % (n, zero, nonzero, len(none)),
         '<text class="t-h" x="%d" y="22">Every census row on K<tspan baseline-shift="sub" font-size="9">E</tspan>: admitted 0 · alarm 0 · no reading %s (3.3)</text>' % (x0, format(n, ",")),
         '<rect class="boxc" x="%d" y="34" width="%.1f" height="40"/>' % (x0, x1 - x0),
         '<text class="t-l" x="%.1f" y="59" text-anchor="middle">NO-READING: no census column reads F<tspan baseline-shift="sub" font-size="9">z</tspan>, z or U</text>' % ((x0 + x1) / 2),
         '<text class="t-h" x="%d" y="112">The same rows, by what the listed charge predicts for a reading if one were made (3.4)</text>' % x0]
    x = x0
    for k, cls, lab in ((zero, "wm", "q = 0 (%d rows): exactly {0}" % zero),
                        (nonzero, "wp", "q ≠ 0 (%d rows): the whole interval" % nonzero),
                        (len(none), "boxo", "no charge listed (%d)" % len(none))):
        w = max(wid(k), 4)
        o.append('<rect class="%s" x="%.1f" y="124" width="%.1f" height="40"/>' % (cls, x, w))
        if k > 50:
            o.append('<text class="t-l" x="%.1f" y="149" text-anchor="middle">%s</text>' % (x + w / 2, lab))
        else:
            o.append('<line class="thin" x1="%.1f" y1="166" x2="%.1f" y2="190"/>' % (x + w / 2, x + w / 2))
            o.append('<text class="t-s" x="%.1f" y="204" text-anchor="end">%s: %s</text>' % (x + w / 2, lab, esc(", ".join(none))))
        x += w
    o.append('<text class="t-s" x="%d" y="%d">census edition 5 (the charge column is the same in edition 3); the prediction is for the selected interaction</text>' % (x0, H - 12))
    o.append("</svg>")
    return ('<figure id="fig2">\n<p class="figtitle">Figure 2 · The census on K<sub>E</sub></p>\n' + "\n".join(o) +
            '\n<figcaption>No row has a reading on this space, so none is admitted and none raises an alarm. What a '
            'reading would have to be, if one were made, follows from the listed charge alone. Widths are to scale. '
            'Drawn for <a href="#p3-3">3.3</a> and <a href="#p3-4">3.4</a>.</figcaption>\n</figure>')


# ---------------------------------------------------------------- figure 3
def fig3():
    readings = [("Bent tracks of e⁻ and e⁺ (OC-32)", "the sign of a centre response"),
                ("Penning-trap ratio p̄ / p (S016CMR)", "charge over inertia"),
                ("Muonium interval (S004MEC)", "a charge ratio"),
                ("Gas neutrality, neutron deflection (S016DQ, S017Q)", "a charge sum; a whole's charge"),
                ("Moments and dipole limits (V's spin table)", "a spin response"),
                ("Compton polarizabilities of p, n and π⁻", "an induced response"),
                ("Radii and form-factor slopes", "a spatial slope"),
                ("Hall plateaus near 1/137 (AN-6)", "an electric strength"),
                ("Photon and neutrino charge limits", "a charge bound on its reduction")]
    W = 860
    top, step = 46, 34
    H = top + step * len(readings) + 30
    o = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="f3t f3d" xmlns="http://www.w3.org/2000/svg">' % (W, H),
         '<title id="f3t">Each external reading and the comparison it constrains</title>',
         '<desc id="f3d">Nine kinds of external reading, each with an arrow to the comparison it constrains. A box for '
         'the receiver force, amount and energy on K_E has no arrow into it: no forward map is on file.</desc>',
         '<text class="t-h" x="20" y="24">External reading</text>',
         '<text class="t-h" x="420" y="24">What it constrains</text>']
    for k, (a, b) in enumerate(readings):
        y = top + step * k
        o.append('<rect class="box" x="20" y="%d" width="330" height="26" rx="4"/>' % (y - 18))
        o.append('<text class="t-s" x="30" y="%d">%s</text>' % (y, esc(a)))
        o.append('<line class="arr" x1="352" y1="%d" x2="410" y2="%d"/>' % (y - 5, y - 5))
        o.append('<path class="f-acc" d="M410,%d l-8,-5 l0,10 z"/>' % (y - 5))
        o.append('<rect class="box" x="414" y="%d" width="230" height="26" rx="4"/>' % (y - 18))
        o.append('<text class="t-s" x="424" y="%d">%s</text>' % (y, esc(b)))
    yb = top + step * 3
    o += ['<rect class="boxo" x="672" y="%d" width="170" height="%d" rx="6"/>' % (yb - 40, 120),
          '<text class="t-l" x="757" y="%d" text-anchor="middle">F<tspan baseline-shift="sub" font-size="9">z</tspan>, z, U on K<tspan baseline-shift="sub" font-size="9">E</tspan></text>' % (yb - 14),
          '<text class="t-s" x="757" y="%d" text-anchor="middle">no arrow in:</text>' % (yb + 10),
          '<text class="t-s" x="757" y="%d" text-anchor="middle">no forward map</text>' % (yb + 28),
          '<text class="t-s" x="757" y="%d" text-anchor="middle">on file (n1)</text>' % (yb + 46)]
    o.append("</svg>")
    return ('<figure id="fig3">\n<p class="figtitle">Figure 3 · Each external reading constrains its own comparison</p>\n' +
            "\n".join(o) + '\n<figcaption>Every reading on the left is a constraint on the comparison on its right, at '
            'its own reduction. None has an equation on file that takes it to the receiver force, the receiver amount or '
            'the interaction energy on K<sub>E</sub>. Drawn for <a href="#p3-6">3.6</a>.</figcaption>\n</figure>')


# ---------------------------------------------------------------- figure 4
def fig4():
    # the axis in units of 1e-4 fm^3; alpha_n = (11.8 ± 1.1) as the published register prints it (evaluated, IMPORT)
    W, H = 860, 210
    x0, x1, lo, hi = 60, 820, -1.0, 14.0
    px = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    yl = 120
    c, u = 11.8, 1.1
    o = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="f4t f4d" xmlns="http://www.w3.org/2000/svg">' % (W, H),
         '<title id="f4t">The zero at zero charge beside the neutron\'s evaluated polarizability</title>',
         '<desc id="f4d">A number line in units of ten to the minus four cubic femtometres. A dot at zero: the response '
         'of the Form at zero charge, times any conversion. A bar from 10.7 to 12.9 with its centre at 11.8: the '
         'neutron\'s evaluated electric polarizability. Zero lies outside the bar.</desc>',
         '<line class="ink" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, yl, x1, yl)]
    for v in range(0, 15, 2):
        o.append('<line class="thin" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (px(v), yl - 5, px(v), yl + 5))
        o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (px(v), yl + 22, v))
    o.append('<text class="t-s" x="%d" y="%d" text-anchor="end">× 10⁻⁴ fm³</text>' % (x1, yl + 42))
    o.append('<circle class="dot" cx="%.1f" cy="%d" r="7"/>' % (px(0), yl))
    o.append('<text class="t-l" x="%.1f" y="%d">k · ∂²V = 0 at q = 0,</text>' % (px(0) - 8, yl - 52))
    o.append('<text class="t-l" x="%.1f" y="%d">for every conversion k (c1, 3.7)</text>' % (px(0) - 8, yl - 34))
    o.append('<rect class="wm" x="%.1f" y="%d" width="%.1f" height="22" rx="3"/>' % (px(c - u), yl - 11, px(c + u) - px(c - u)))
    o.append('<line class="arrm" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (px(c), yl - 16, px(c), yl + 16))
    o.append('<text class="t-l" x="%.1f" y="%d" text-anchor="middle">α<tspan baseline-shift="sub" font-size="9">n</tspan> = (11.8 ± 1.1) × 10⁻⁴ fm³</text>' % (px(c), yl - 52))
    o.append('<text class="t-s" x="%.1f" y="%d" text-anchor="middle">S017EPL, evaluated (IMPORT): [10.7, 12.9]</text>' % (px(c), yl - 34))
    o.append("</svg>")
    return ('<figure id="fig4">\n<p class="figtitle">Figure 4 · Zero charge, no setting response, against the neutron</p>\n' +
            "\n".join(o) + '\n<figcaption>At zero charge the Form\'s static energy does not change with any setting, so '
            'every derivative in a setting is zero, and so is any constant multiple of it. The neutron\'s evaluated '
            'electric polarizability lies away from zero at its quoted uncertainty. So the identification of the Form\'s '
            'response with the neutron\'s measured one does not hold; the zero itself keeps its strength. Drawn for '
            '<a href="#p3-7">3.7</a>.</figcaption>\n</figure>')


if __name__ == "__main__":
    write("fig1", fig1())
    write("fig2", fig2())
    write("fig3", fig3())
    write("fig4", fig4())
