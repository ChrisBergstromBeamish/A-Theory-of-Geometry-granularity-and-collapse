# make_figs.py: draws the five figures of ..\space-charge-coupling.html as inline SVG and writes them to
# ..\parts\svg_fig1.html to svg_fig5.html; build.py puts each where the page has {{SVG:figN}}.
# Written 6 December 2026 (BUILD of space-charge-coupling). Every curve is computed here from its formula
# (cos, sin) in double precision; the coordinates are rounded only to place the drawing on the page (two
# decimals of a pixel). No figure carries a measured or chosen physical value: the axes are in units of
# |B|eta, of F_z(0), or are schematic, as each caption says.
# Run: python -I -B -X utf8 make_figs.py
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def f2(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def path(points):
    return "M" + " L".join("%s %s" % (f2(x), f2(y)) for x, y in points)


def fig1():
    # left: a sheet standing for two of the three directions of M3, with one marked event; right: the circle
    # K_E at that event, with the standing wave n = 2 at its two extremes, its four still points, and the mark
    # a of the registered profile. No angle between the circle and the sheet is drawn.
    W, H = 820, 390
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig1t fig1d">' % (W, H),
           '<title id="fig1t">The charge-coupling space at one event, with a standing wave on it</title>',
           '<desc id="fig1d">Left, a sheet standing for two directions of space with one event marked. A dashed '
           'line joins it to a circle on the right: the copy of the charge-coupling space at that event. On the '
           'circle, the standing wave with two wavelengths around it is drawn at its two extremes, with its four '
           'still points and the mark a of the registered profile. No angle between the circle and space is '
           'drawn.</desc>']
    # the sheet
    out.append('<path class="plane" d="M40 210 L250 170 L330 250 L120 290 Z"/>')
    out.append('<text class="t-s" x="52" y="312">M3 (two of its three directions drawn); every event of M3,1 '
               'has its own copy of K<tspan baseline-shift="sub" font-size="9">E</tspan></text>')
    texts_y = (342, 360, 378)
    ex, ey = 190, 228
    out.append('<circle class="dot" cx="%d" cy="%d" r="4.5"/>' % (ex, ey))
    out.append('<text class="t-l" x="%d" y="%d">one event</text>' % (ex - 30, ey + 22))
    # the circle
    cx, cy, R, A = 600, 150, 92, 26
    out.append('<path class="dash" d="M%d %d C 330 120, 430 90, %d %d"/>' % (ex, ey, cx - R - 34, cy))
    out.append('<text class="t-s" x="318" y="96">the copy of K<tspan baseline-shift="sub" font-size="9">E</tspan> '
               'at this event</text>')
    out.append('<circle class="ink" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R))
    n, a = 2, math.radians(20.0)
    for sgn, cls in ((1, "s-plus"), (-1, "s-minus")):
        pts = []
        for k in range(0, 361):
            th = math.radians(k)
            r = R + sgn * A * math.cos(n * (th - a))
            pts.append((cx + r * math.cos(th), cy - r * math.sin(th)))
        out.append('<path class="%s" fill="none" stroke-width="2" d="%s Z"/>' % (cls, path(pts)))
    for j in range(2 * n):
        th = a + (2 * j + 1) * math.pi / (2 * n)
        out.append('<circle class="hollow" cx="%s" cy="%s" r="4"/>' % (f2(cx + R * math.cos(th)),
                                                                        f2(cy - R * math.sin(th))))
    # the mark a
    out.append('<line class="arrk" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (
        f2(cx + (R - 10) * math.cos(a)), f2(cy - (R - 10) * math.sin(a)),
        f2(cx + (R + 40) * math.cos(a)), f2(cy - (R + 40) * math.sin(a))))
    out.append('<text class="t-l" x="%s" y="%s">a</text>' % (f2(cx + (R + 46) * math.cos(a)),
                                                            f2(cy - (R + 46) * math.sin(a))))
    out.append('<text class="t-h" x="%d" y="%d">K<tspan baseline-shift="sub" font-size="10">E</tspan>: '
               'a circle of radius R<tspan baseline-shift="sub" font-size="10">E</tspan></text>' % (cx - 95, 22))
    out.append('<text class="t-s" x="40" y="%d">Blue and red: the wave n = 2 at its two extremes; '
               'open circles: its 2n = 4 still points; the stroke at a: the mark of the registered profile.</text>'
               % texts_y[0])
    out.append('<text class="t-s" x="40" y="%d">z = the amount along h<tspan baseline-shift="sub" font-size="9">r'
               '</tspan> = √2 cos n(θ − a); the wave\'s value is a number, drawn in and out from the circle.</text>'
               % texts_y[1])
    out.append('<text class="t-s" x="40" y="%d">The angle between K<tspan baseline-shift="sub" font-size="9">E'
               '</tspan> and space, or any other space, is not drawn: it is not yet defined.</text>' % texts_y[2])
    out.append('</svg>')
    return "\n".join(out)


def plot_frame(x0, y0, w, h, ymax_label, ylabel):
    out = ['<line class="thin" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y0, x0 + w, y0),
           '<line class="thin" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y0 - h, x0, y0 + h)]
    out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">+%s</text>' % (x0 - 4, y0 - h + 4, ymax_label))
    out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">0</text>' % (x0 - 4, y0 + 4))
    out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">−%s</text>' % (x0 - 4, y0 + h + 4, ymax_label))
    out.append('<text class="t-l" x="%d" y="%d">%s</text>' % (x0 + 60, y0 - h - 6, ylabel))
    return out


def fig2():
    # F_z/(|B| eta) against eta z over one turn, for J_Q > 0, J_Q < 0 and J_Q = 0 (drawn for g kappa_Q q_s
    # lambda C > 0), with the three phases 0, pi/2, pi marked.
    W, H = 820, 470
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig2t fig2d">' % (W, H),
           '<title id="fig2t">The force on the receiver amount over one turn of the dial, at three charges</title>',
           '<desc id="fig2d">Three rows of curves of the force on z, in units of |B| eta, against eta z from 0 to '
           '2 pi. Top, positive charge: minus cosine. Middle, the charge reversed: plus cosine. Bottom, zero '
           'charge: zero at every z. Dots mark eta z = 0, pi/2 and pi.</desc>']
    x0, w, h = 120, 640, 52
    rows = [(90, "J<tspan baseline-shift=\"sub\" font-size=\"9\">Q</tspan> &gt; 0", -1, "s-plus"),
            (240, "J<tspan baseline-shift=\"sub\" font-size=\"9\">Q</tspan> &lt; 0 (reversed)", 1, "s-minus"),
            (390, "J<tspan baseline-shift=\"sub\" font-size=\"9\">Q</tspan> = 0", 0, "s-acc")]
    for y0, lab, sgn, cls in rows:
        out += plot_frame(x0, y0, w, h, "1", "F<tspan baseline-shift=\"sub\" font-size=\"9\">z</tspan>/(|B|η), " + lab)
        pts = [(x0 + w * k / 720.0, y0 - h * sgn * math.cos(2 * math.pi * k / 720.0)) for k in range(721)]
        out.append('<path class="%s" fill="none" stroke-width="2.2" d="%s"/>' % (cls, path(pts)))
        for ph in (0.0, math.pi / 2, math.pi):
            out.append('<circle class="dot" cx="%s" cy="%s" r="4"/>' % (
                f2(x0 + w * ph / (2 * math.pi)), f2(y0 - h * sgn * math.cos(ph))))
    for ph, lab in ((0.0, "0"), (math.pi / 2, "π/2"), (math.pi, "π"), (1.5 * math.pi, "3π/2"),
                    (2 * math.pi, "2π")):
        out.append('<text class="t-s" x="%s" y="%d" text-anchor="middle">%s</text>' % (
            f2(x0 + w * ph / (2 * math.pi)), 460, lab))
    out.append('<text class="t-l" x="%d" y="%d">ηz</text>' % (x0 + w + 14, 394))
    out.append('</svg>')
    return "\n".join(out)


def fig3():
    # Figure A: F_z(z)/F_z(0) for the selected member (cos eta z) and the second member on file (cos 2 eta z),
    # eta z from 0 to pi, both marked at eta z = pi/3 (+1/2 and -1/2).
    W, H = 820, 330
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig3t fig3d">' % (W, H),
           '<title id="fig3t">Two members of the family with the same start and opposite signed force at eta z = '
           'pi/3</title>',
           '<desc id="fig3d">The force on z divided by its value at z = 0, against eta z from 0 to pi. The '
           'selected member gives cosine of eta z, the second member on file gives cosine of 2 eta z. At eta z '
           '= pi/3 the first is +1/2 and the second -1/2.</desc>']
    x0, y0, w, h = 120, 165, 600, 120
    out += plot_frame(x0, y0, w, h, "1", "F<tspan baseline-shift=\"sub\" font-size=\"9\">z</tspan>(z)/"
                      "F<tspan baseline-shift=\"sub\" font-size=\"9\">z</tspan>(0)")
    for m, cls in ((1, "s-acc"), (2, "s-minus")):
        pts = [(x0 + w * k / 600.0, y0 - h * math.cos(m * math.pi * k / 600.0)) for k in range(601)]
        out.append('<path class="%s" fill="none" stroke-width="2.4" d="%s"/>' % (cls, path(pts)))
    xm = x0 + w / 3.0
    out.append('<line class="dash" x1="%s" y1="%d" x2="%s" y2="%d"/>' % (f2(xm), y0 - h, f2(xm), y0 + h))
    for m, cls in ((1, "f-acc"), (2, "f-minus")):
        out.append('<circle class="%s" cx="%s" cy="%s" r="5"/>' % (cls, f2(xm), f2(y0 - h * math.cos(m * math.pi / 3))))
    out.append('<text class="t-l" x="%s" y="%s">+1/2: U = B sin ηz (EQP4)</text>' % (f2(xm + 10), f2(y0 - h * 0.5 - 6)))
    out.append('<text class="t-l" x="%s" y="%s">−1/2: U = ½B sin 2ηz</text>' % (f2(xm + 16), f2(y0 + h * 0.5 + 18)))
    for ph, lab in ((0.0, "0"), (math.pi / 3, "π/3"), (math.pi / 2, "π/2"), (math.pi, "π")):
        out.append('<text class="t-s" x="%s" y="%d" text-anchor="middle">%s</text>' % (f2(x0 + w * ph / math.pi),
                                                                                      y0 + h + 22, lab))
    out.append('<text class="t-l" x="%d" y="%d">ηz</text>' % (x0 + w + 14, y0 + 4))
    out.append('</svg>')
    return "\n".join(out)


def fig4():
    # Figure B (schematic, no values): the entries H_Q, H_E, U and the controller's work at three moments of one
    # controlled run. H_Q is the same at every moment; H_E + U changes; the sum moves only with the work.
    W, H = 820, 330
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig4t fig4d">' % (W, H),
           '<title id="fig4t">The entries of the amount over one controlled run (schematic)</title>',
           '<desc id="fig4d">Three stacked bars, before, during and after a controlled run. The bottom block, '
           'the electric wave energy, is the same height in all three. The receiver energy and the interaction '
           'change. A dashed line at each bar marks the starting total plus the controller work so far; the top '
           'of each bar meets it. The heights are schematic and carry no values.</desc>']
    base = 280
    hq = 110
    cols = [(170, "before", 40, 30, 0), (400, "during", 62, 48, 40), (630, "after", 88, 42, 60)]
    for x, lab, he, u, wk in cols:
        out.append('<rect class="box" x="%d" y="%d" width="90" height="%d"/>' % (x, base - hq, hq))
        out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">H<tspan baseline-shift="sub" '
                   'font-size="9">Q</tspan></text>' % (x + 45, base - hq / 2))
        out.append('<rect class="wp" x="%d" y="%d" width="90" height="%d"/>' % (x, base - hq - he, he))
        out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">H<tspan baseline-shift="sub" '
                   'font-size="9">E</tspan></text>' % (x + 45, base - hq - he / 2 + 4))
        out.append('<rect class="wm" x="%d" y="%d" width="90" height="%d"/>' % (x, base - hq - he - u, u))
        out.append('<text class="t-s" x="%d" y="%d" text-anchor="middle">U</text>' % (x + 45, base - hq - he - u / 2 + 4))
        top = base - hq - he - u
        out.append('<line class="dash" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x - 16, top, x + 106, top))
        out.append('<text class="t-l" x="%d" y="%d" text-anchor="middle">%s</text>' % (x + 45, base + 22, lab))
        out.append('<text class="t-s" x="%d" y="%d">H(0) + W</text>' % (x + 110, top + 4))
    out.append('<line class="thin" x1="120" y1="%d" x2="760" y2="%d"/>' % (base, base))
    out.append('<text class="t-s" x="120" y="24">schematic: heights carry no values; the identity drawn is '
               'd/dt(H<tspan baseline-shift="sub" font-size="9">Q</tspan> + H<tspan baseline-shift="sub" '
               'font-size="9">E</tspan> + U) = J<tspan baseline-shift="sub" font-size="9">Q</tspan>∂<tspan '
               'baseline-shift="sub" font-size="9">λ</tspan>Ω λ̇ (the controller\'s power)</text>')
    out.append('</svg>')
    return "\n".join(out)


def fig5():
    # Figure C: the five readings against the five constants: the exponents of the forward equations, the
    # matrix ecDesign (determinant 1, rank 5).
    W, H = 820, 340
    rows = [("𝒞 = 2πR_E", "len", [1, 0, 0, 0, 0]),
            ("ω_n = nc_E/R_E", "mode", [-1, 1, 0, 0, 0]),
            ("H_E = κ_Eω_n²A²/2", "energy", [-2, 2, 1, 0, 0]),
            ("Δz = 2π/η", "cycle", [0, 0, 0, 0, -1]),
            ("F_z(0) = −g q q_s λCη", "force", [0, 0, 0, 1, 1])]
    cols = ["R_E", "c_E", "κ_E", "g", "η"]

    def sub(t):
        return re.sub(r"_([A-Za-z]+)", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', t)
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig5t fig5d">' % (W, H),
           '<title id="fig5t">The five readings against the five constants</title>',
           '<desc id="fig5d">A five by five grid. Rows are the five readings: the circumference, a harmonic\'s '
           'frequency, its energy, the dial\'s cycle and the force at z = 0. Columns are the constants R_E, c_E, '
           'kappa_E, g and eta. Each filled cell holds the power with which the constant enters the reading. The '
           'determinant is 1 and the rank 5.</desc>']
    x0, y0, cw, rh = 330, 60, 70, 46
    for j, c in enumerate(cols):
        out.append('<text class="t-h" x="%d" y="%d" text-anchor="middle">%s</text>' % (x0 + cw * j + cw / 2, y0 - 14, sub(c)))
    for i, (lab, name, ex) in enumerate(rows):
        y = y0 + rh * i
        out.append('<text class="t-l" x="%d" y="%d" text-anchor="end">%s</text>' % (x0 - 92, y + rh / 2 + 5, sub(lab)))
        out.append('<text class="t-s" x="%d" y="%d" text-anchor="end">c_E_%s</text>' % (x0 - 10, y + rh / 2 + 5, name))
        for j, e in enumerate(ex):
            cls = "wp" if e > 0 else ("wm" if e < 0 else "boxc")
            out.append('<rect class="%s" x="%d" y="%d" width="%d" height="%d"/>' % (cls, x0 + cw * j + 3, y + 3, cw - 6, rh - 6))
            if e:
                out.append('<text class="t-h" x="%d" y="%d" text-anchor="middle">%+d</text>' % (
                    x0 + cw * j + cw / 2, y + rh / 2 + 5, e))
    out.append('<text class="t-s" x="%d" y="%d">powers of each constant in each reading: the matrix ecDesign, '
               'determinant 1, rank 5 (a printed matrix; card e4 computes it from the forward equations)</text>' % (
                   x0 - 300, y0 + rh * 5 + 26))
    out.append('</svg>')
    return "\n".join(out)


def main():
    for k, fn in enumerate((fig1, fig2, fig3, fig4, fig5), 1):
        p = os.path.join(PARTS, "svg_fig%d.html" % k)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(fn() + "\n")
        print("wrote", p)


if __name__ == "__main__":
    main()
