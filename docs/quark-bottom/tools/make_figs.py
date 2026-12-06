# make_figs.py: writes the five pictures of quark-bottom.html as inline SVG parts (..\parts\fig_*.html).
# Written by BUILD-quark-bottom, 6 December 2026. Every coordinate is computed here from the readings the page
# states (equation (1) of III-09 at the two members the source names, rho = 1/3 and rho = 1/2; the readings of the
# reversal); exact fractions are used for the readings and the pixel positions are rounded only for display.
# Each picture adds no claim. Colours come from the page's style (light and dark).
# Run: python -I -B -X utf8 make_figs.py
import math
import os
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def px(x):
    return "%.2f" % float(x)


def encode(rho, r):
    """Equation (1): r = (2I3, B, S, C, B') -> (j1, ..., j5)."""
    return [r[0] / 2 + (Fr(1, 2) - rho) * (r[1] + r[4]), rho * r[1], r[2] / 2, r[3] / 2, rho * r[4]]


WHOLES = [("B⁺", 1, (1, 0, 0, 0, 1)), ("B⁰", 0, (-1, 0, 0, 0, 1)), ("Λb⁰", 0, (0, 1, 0, 0, -1))]
MEMBERS = (Fr(1, 3), Fr(1, 2))


def fig_wholes():
    s = []
    base, scale = 150, 90
    for p, (name, q, r) in enumerate(WHOLES):
        x0 = 20 + p * 262
        spectra = [encode(m, [Fr(v) for v in r]) for m in MEMBERS]
        for m, sp in zip(MEMBERS, spectra):
            assert sum(sp) == q, (name, m)
        s.append('<rect class="sv-hl" x="%s" y="40" width="46" height="196" rx="4"/>' % px(x0 + 8 + 4 * 46))
        s.append('<text class="sv-txt sv-b" x="%s" y="26">%s · whole charge %s</text>' % (px(x0 + 10), name, q))
        s.append('<line class="sv-axis" x1="%s" y1="%d" x2="%s" y2="%d"/>' % (px(x0 + 6), base, px(x0 + 244), base))
        for i in range(5):
            sx = x0 + 10 + i * 46
            for k, sp in enumerate(spectra):
                v = sp[i]
                if v == 0:
                    continue
                h = abs(v) * scale
                y = base - h if v > 0 else base
                cls = "sv-bar1" if k == 0 else "sv-bar2"
                s.append('<rect class="%s" x="%s" y="%s" width="15" height="%s"><title>j%d = %s at rho = %s</title></rect>'
                         % (cls, px(sx + 4 + k * 18), px(y), px(h), i + 1, sp[i], MEMBERS[k]))
            s.append('<text class="sv-txt sv-mut" x="%s" y="226" text-anchor="middle">n = %d</text>' % (px(sx + 21), i + 1))
        s.append('<text class="sv-txt" x="%s" y="252">sum of the five: %s at both members</text>' % (px(x0 + 10), q))
    s.append('<rect class="sv-bar1" x="24" y="268" width="14" height="10"/><text class="sv-txt" x="44" y="278">ρ = 1/3 (the quark model\'s −1/3 lies here: IMPORT)</text>')
    s.append('<rect class="sv-bar2" x="420" y="268" width="14" height="10"/><text class="sv-txt" x="440" y="278">ρ = 1/2 (AS-E03\'s five-mode representation)</text>')
    s.append('<text class="sv-txt sv-acc" x="24" y="298">shaded: the fifth mode, where the share sits (+ρ on B⁺ and B⁰, −ρ on Λb⁰)</text>')
    svg = ('<svg viewBox="0 0 800 310" role="img" aria-labelledby="f1-t f1-d"><title id="f1-t">Picture 1. Three '
           'tagged wholes on the electric interval at two members of the family</title><desc id="f1-d">For B plus, '
           'B zero and Lambda b zero, the signed circulations of the first five electric modes, in units of s_e, at '
           'rho one third and rho one half; the fifth mode is shaded; the five add to the same whole charge at both '
           'members.</desc>%s</svg>' % "".join(s))
    cap = ('Picture 1 (adds no claim). The five electric modes of three tagged wholes, by equation (1), drawn at '
           'the two members the source names. The spectra differ; the sum, the whole charge, is the same. The '
           'general statement holds for every 0 &lt; ρ &lt; 1 (<a href="#p3-3">3.3</a>); the two members are '
           'instances (<a href="#we6">W6</a>).')
    return '<figure class="fig" id="fig1">%s<figcaption>%s</figcaption></figure>\n' % (svg, cap)


def sine_path(x0, y0, w, amp, halves, steps=120):
    pts = []
    for k in range(steps + 1):
        xi = Fr(k, steps)
        x = x0 + float(xi) * w
        y = y0 - amp * math.sin(halves * math.pi * float(xi))
        pts.append("%s,%s" % (px(x), px(y)))
    return "M" + " L".join(pts)


def fig_spaces():
    s = []
    # M3,1 grid
    for i in range(6):
        s.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (30, 40 + i * 32, 190, 40 + i * 32))
        s.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (30 + i * 32, 40, 30 + i * 32, 200))
    s.append('<text class="sv-txt sv-b" x="30" y="26">M3,1</text>')
    s.append('<circle class="sv-named" cx="110" cy="120" r="7"/><text class="sv-txt" x="40" y="222">the whole\'s place</text>')
    names = [("K_Q", "electric", "s1"), ("K_S", "spin", "s2"), ("K_C", "colour", "s3"), ("K_F", "flavour", "s4"),
             ("K_I", "inertia", "s5"), ("K_G", "grav. coupling", "s6"), ("K_E", "charge coupling", "s7")]
    for i, (k, w, c) in enumerate(names):
        y = 22 + i * 40
        s.append('<line class="sv-link" x1="117" y1="120" x2="300" y2="%d"/>' % (y + 15))
        s.append('<rect class="sv-box" x="300" y="%d" width="150" height="30" rx="5"/>' % y)
        s.append('<rect class="sv-%s" x="300" y="%d" width="8" height="30" rx="2"/>' % (c, y))
        s.append('<text class="sv-txt" x="316" y="%d">%s · %s</text>' % (y + 20, k, w))
    # the electric interval with the fifth mode
    s.append('<rect class="sv-hl" x="470" y="14" width="320" height="76" rx="6"/>')
    s.append('<line class="sv-axis" x1="490" y1="56" x2="770" y2="56"/>')
    s.append('<path class="sv-line-acc" d="%s"/>' % sine_path(490, 56, 280, 26, 5))
    s.append('<text class="sv-txt" x="480" y="106">K_Q: the fifth sine profile carries the share,</text>')
    s.append('<text class="sv-txt" x="480" y="124">J₅ = −ρ s_e (bottom) or +ρ s_e (antibottom)</text>')
    s.append('<text class="sv-txt sv-mut" x="480" y="160">The other six spaces: the whole\'s waves, read</text>')
    s.append('<text class="sv-txt sv-mut" x="480" y="178">as the up\'s statements (3.5 to 3.7).</text>')
    s.append('<text class="sv-txt sv-mut" x="480" y="214">Drawn apart for reading only: the angle</text>')
    s.append('<text class="sv-txt sv-mut" x="480" y="232">between two spaces is not yet defined.</text>')
    svg = ('<svg viewBox="0 0 800 310" role="img" aria-labelledby="f2-t f2-d"><title id="f2-t">Picture 2. A whole '
           'at its place in M3,1 with its seven internal spaces</title><desc id="f2-d">A grid for space and time '
           'with the whole\'s place marked, joined to seven boxes, one per internal space; the electric interval is '
           'drawn with its fifth sine profile, where the bottom share sits.</desc>%s</svg>' % "".join(s))
    cap = ('Picture 2 (adds no claim). The whole is at its place in M3,1 and carries a wave on each of the seven '
           'internal spaces; every part of it runs on the whole\'s clock. The bottom is read on the electric space, '
           'in the fifth mode (<a href="#p3-2">3.2</a>).')
    return '<figure class="fig" id="fig2">%s<figcaption>%s</figcaption></figure>\n' % (svg, cap)


def fig_motion():
    s = []
    T = 10  # seconds for one turn of mode 1 on the screen (a display choice); mode 5 turns five times as fast
    for i in range(6):
        s.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (20, 50 + i * 30, 260, 50 + i * 30))
    for i in range(9):
        s.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (20 + i * 30, 50, 20 + i * 30, 200))
    s.append('<text class="sv-txt sv-b" x="20" y="34">M3,1, still</text>')
    s.append('<circle class="sv-named" cx="40" cy="125" r="7"><animate attributeName="cx" values="40;240;40" '
             'dur="%ds" repeatCount="indefinite"/></circle>' % (2 * T))
    s.append('<text class="sv-txt sv-mut" x="20" y="224">the whole carried through the grid</text>')
    # the two value-plane circles of B0: j1 = -rho (one sense), j5 = +rho (the other)
    for cx, lab, sense, period, cls in ((380, "mode 1: j₁ = −ρ", -1, T, "sv-line-min"),
                                        (600, "mode 5: j₅ = +ρ", 1, Fr(T, 5), "sv-line-acc")):
        s.append('<circle class="%s" cx="%d" cy="125" r="62"/>' % (cls, cx))
        s.append('<line class="sv-axis" x1="%d" y1="125" x2="%d" y2="125"/><line class="sv-axis" x1="%d" y1="55" '
                 'x2="%d" y2="195"/>' % (cx - 72, cx + 72, cx, cx))
        # positive circulation turns counterclockwise in the value plane (y up); on the screen y points down
        end = -360 if sense > 0 else 360
        s.append('<g><circle class="sv-dot" cx="%d" cy="125" r="8"/><animateTransform attributeName="transform" '
                 'type="rotate" from="0 %d 125" to="%d %d 125" dur="%ss" repeatCount="indefinite"/></g>'
                 % (cx + 62, cx, end, cx, px(period)))
        s.append('<text class="sv-txt" x="%d" y="224" text-anchor="middle">%s</text>' % (cx, lab))
    s.append('<text class="sv-txt sv-mut" x="490" y="34" text-anchor="middle">B⁰\'s electric value plane, two occupied modes on the whole\'s clock</text>')
    s.append('<text class="sv-txt sv-mut" x="490" y="252" text-anchor="middle">opposite senses: the readings add to zero; mode 5 turns five times as often</text>')
    svg = ('<svg viewBox="0 0 800 270" role="img" aria-labelledby="f3-t f3-d"><title id="f3-t">Picture 3. The '
           'neutral B wave in motion</title><desc id="f3-d">Left: a still grid of space and time with the whole '
           'moving across it. Right: the value planes of the first and fifth electric modes of the neutral B, each '
           'with a point turning; the first turns one way, the fifth the other way and five times as often, both on '
           'the whole\'s clock.</desc>%s</svg>' % "".join(s))
    cap = ('Picture 3 (adds no claim; motion is the idea). The internal waves keep the whole\'s clock while the '
           'whole moves through a still M3,1 grid. On the neutral B the first and fifth modes turn in opposite '
           'senses with equal and opposite circulations, so the electric total reads zero; reversing both gives a '
           'different wave that also reads zero (<a href="#p3-3">3.3</a>, <a href="#p3-10">3.10</a>). The screen '
           'period is a display choice.')
    return '<figure class="fig" id="fig3">%s<figcaption>%s</figcaption></figure>\n' % (svg, cap)


def fig_family():
    s = []
    X0, X1, Y0, Y1 = 70, 470, 230, 30  # rho in [0, 1] -> [X0, X1]; reading in [-1, 1] -> [Y0, Y1]

    def X(r):
        return X0 + float(r) * (X1 - X0)

    def Y(v):
        return Y0 + (float(v) + 1) / 2 * (Y1 - Y0)
    for v in (-1, 0, 1):
        s.append('<line class="sv-grid" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X0), px(Y(v)), px(X1), px(Y(v))))
        s.append('<text class="sv-txt sv-mut" x="%s" y="%s" text-anchor="end">%d</text>' % (px(X0 - 8), px(Y(v) + 4), v))
    s.append('<line class="sv-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X0), px(Y(0)), px(X1), px(Y(0))))
    s.append('<line class="sv-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X0), px(Y0), px(X0), px(Y1)))
    for r, lab in ((0, "0"), (1, "1")):
        s.append('<text class="sv-txt sv-mut" x="%s" y="%s" text-anchor="middle">%s</text>' % (px(X(r)), px(Y0 + 20), lab))
    s.append('<text class="sv-txt" x="%s" y="%s" text-anchor="middle">ρ, the fifth-mode share, on (0, 1)</text>' % (px((X0 + X1) / 2), px(Y0 + 38)))
    for r, lab in ((Fr(1, 3), "1/3"), (Fr(1, 2), "1/2")):
        s.append('<line class="sv-dash" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X(r)), px(Y0), px(X(r)), px(Y1)))
        s.append('<text class="sv-txt sv-mut" x="%s" y="%s" text-anchor="middle">%s</text>' % (px(X(r)), px(Y0 + 20), lab))
    # whole charges: flat
    s.append('<line class="sv-line-fix" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X(0)), px(Y(1)), px(X(1)), px(Y(1))))
    s.append('<line class="sv-line-fix" x1="%s" y1="%s" x2="%s" y2="%s" stroke-dasharray="2 3"/>' % (px(X(0)), px(Y(0)) , px(X(1)), px(Y(0))))
    # fifth-mode readings: +rho on B+ and B0, -rho on Lambda_b0
    s.append('<line class="sv-line-acc" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X(0)), px(Y(0)), px(X(1)), px(Y(1))))
    s.append('<line class="sv-line-min" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (px(X(0)), px(Y(0)), px(X(1)), px(Y(-1))))
    for r, v in ((0, 0), (1, 1), (1, -1)):
        s.append('<circle class="sv-open" cx="%s" cy="%s" r="4"/>' % (px(X(r)), px(Y(v))))
    s.append('<text class="sv-txt" x="490" y="%s">whole charge of B⁺ (flat)</text>' % px(Y(1) + 4))
    s.append('<text class="sv-txt" x="490" y="%s">B⁰, Λb⁰: whole charge 0 (flat)</text>' % px(Y(0) + 4))
    s.append('<text class="sv-txt sv-acc" x="490" y="%s">j₅ = +ρ on B⁺ and B⁰</text>' % px(Y(Fr(1, 2)) + 4))
    s.append('<text class="sv-txt sv-minus" x="490" y="%s">j₅ = −ρ on Λb⁰ (the bottom share)</text>' % px(Y(Fr(-1, 2)) + 4))
    s.append('<text class="sv-txt sv-mut" x="490" y="%s">dashed: the two members the source names</text>' % px(Y(-1) + 4))
    svg = ('<svg viewBox="0 0 800 290" role="img" aria-labelledby="f4-t f4-d"><title id="f4-t">Picture 4. The '
           'family: the fifth-mode share against rho, the whole charges flat</title><desc id="f4-d">On the open '
           'interval from 0 to 1, the fifth-mode reading rises as rho on B plus and B zero and falls as minus rho on '
           'Lambda b zero, while the whole charges stay at 1 and 0 for every rho; dashed lines mark one third and one '
           'half.</desc>%s</svg>' % "".join(s))
    cap = ('Picture 4 (adds no claim). Every share in the open interval gives the same whole charges, so the '
           'whole charges cannot choose ρ (<a href="#p3-3">3.3</a>). The form that would fix ρ is derived; its '
           'anchor is not on file (<a href="#p3-9">3.9</a>).')
    return '<figure class="fig" id="fig4">%s<figcaption>%s</figcaption></figure>\n' % (svg, cap)


READINGS = [
    ("(1)", "the active reversal 𝒞 (S4)", "−1", "1", "(+ρ, E₅)"),
    ("(2)", "x ↦ ix, real clock, bilinear readouts", "−1", "−1", "(+ρ, −E₅)"),
    ("(3)", "coordinate and clock continued jointly", "i", "1", "(−iρ, E₅)"),
    ("(4)", "Hermitian energy, bilinear circulation", "−1", "1", "(+ρ, E₅)"),
    ("(5)", "one extra negative direction, old projection", "−1", "1", "(+ρ, E₅)"),
    ("(6)", "an extra direction with its own data", "—", "—", "stopped at its readout"),
]


def fig_readings():
    s = []
    s.append('<text class="sv-txt sv-b" x="20" y="24">The share J₅ = −ρ (units s_e), E₅ = 5ρ (units s_e ω₁), and its reversal, reading by reading</text>')
    heads = [("reading", 20), ("what is reversed", 70), ("κ (charge)", 410), ("η (energy)", 500), ("the antibottom share reads", 590)]
    for h, x in heads:
        s.append('<text class="sv-txt sv-mut" x="%d" y="52">%s</text>' % (x, h))
    for i, (n, what, k, e, res) in enumerate(READINGS):
        y = 66 + i * 34
        s.append('<rect class="%s" x="14" y="%d" width="772" height="28" rx="4"/>' % ("sv-cell" if i % 2 == 0 else "sv-hdr", y))
        s.append('<text class="sv-txt sv-b" x="20" y="%d">%s</text>' % (y + 19, n))
        s.append('<text class="sv-txt" x="70" y="%d">%s</text>' % (y + 19, what))
        s.append('<text class="sv-txt" x="410" y="%d">%s</text>' % (y + 19, k))
        s.append('<text class="sv-txt" x="500" y="%d">%s</text>' % (y + 19, e))
        s.append('<text class="sv-txt sv-acc" x="590" y="%d">%s</text>' % (y + 19, res))
    s.append('<text class="sv-txt sv-mut" x="20" y="290">Which reading is physical is not yet understood.</text>')
    svg = ('<svg viewBox="0 0 800 300" role="img" aria-labelledby="f5-t f5-d"><title id="f5-t">Picture 5. The six '
           'readings of the reversal for the bottom share</title><desc id="f5-d">A table of the six readings of the '
           'reversal, each with the factor it gives the charge reading and the energy, and what the reversed share '
           'reads; the sixth stops at its readout.</desc>%s</svg>' % "".join(s))
    cap = ('Picture 5 (adds no claim). The conjugate\'s charge reading is κ times the particle\'s and its energy η '
           'times (<a href="#p3-10">3.10</a>). Readings (1), (4) and (5) give (+ρ, E₅): the opposite charge reading '
           'at equal energy; that alone does not say which reading is physical.')
    return '<figure class="fig" id="fig5">%s<figcaption>%s</figcaption></figure>\n' % (svg, cap)


def main():
    figs = {"wholes": fig_wholes(), "spaces": fig_spaces(), "motion": fig_motion(), "family": fig_family(),
            "readings": fig_readings()}
    for name, body in figs.items():
        with open(os.path.join(PARTS, "fig_%s.html" % name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(body)
        print("wrote fig_%s.html" % name, len(body))


if __name__ == "__main__":
    main()
