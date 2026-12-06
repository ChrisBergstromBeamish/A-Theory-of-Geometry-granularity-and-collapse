# make_figs.py: writes the pictures of quark-strange.html as parts (..\parts\fig_<name>.html), inline SVG and
# HTML tables that read the page's colour variables (light and dark). Written by BUILD-quark-strange,
# 6 December 2026. Each picture adds no claim: it draws what the cited statements say, and where it shows the
# values of a trial it says which worked example they belong to.
#   fig_electric.html   P1: the charged and the neutral two-mode whole on the electric interval
#   fig_flavour.html    P3 (animated): two flavour modes turning at rates 1 and 2, their combination fixed;
#                       the interval reflection keeps mode 1 and reverses mode 2
#   fig_tags.html       P6: the neutral tags joined at fixed modal energy; free and coupled motion keep J
#   fig_signs.html      P4 and P5: the four sign pairs, and the antistrange reading by reading
# Run: python -I -B -X utf8 make_figs.py
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def path_sine(x0, y0, length, amp, n, sign=1, steps=120):
    pts = []
    for k in range(steps + 1):
        u = k / steps
        x = x0 + u * length
        y = y0 - sign * amp * math.sin(n * math.pi * u)
        pts.append("%.2f,%.2f" % (x, y))
    return "M" + " L".join(pts)


def bar(x, base, h, w, cls):
    if h >= 0:
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" class="%s"/>' % (x, base - h, w, h, cls)
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" class="%s"/>' % (x, base, w, -h, cls)


def electric():
    W, H = 880, 360
    out = ['<figure class="fig" id="fig1"><svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig1t fig1d">' % (W, H),
           '<title id="fig1t">The charged and the neutral two-mode whole on the electric interval</title>',
           '<desc id="fig1d">Two panels. Each shows the electric interval with its first two sine modes and their '
           'circulations, and bars of the circulation and the energy of each mode. The first mode carries sigma over '
           'three in both wholes; the second carries two sigma over three in the charged whole and minus sigma over '
           'three in the neutral one.</desc>']
    panels = [(30, "Charged whole: total σ", [("σ/3", 1, 1 / 3), ("2σ/3", 2, 2 / 3)], "5|σ|/3", "sv-mode2"),
              (470, "Neutral whole: total 0", [("σ/3", 1, 1 / 3), ("−σ/3", 2, -1 / 3)], "|σ|", "sv-mode2n")]
    for x0, title, modes, etot, m2cls in panels:
        L = 300
        out.append('<text x="%d" y="26" class="sv-txt sv-b">%s</text>' % (x0, title))
        # interval with fixed ends
        out.append('<line x1="%d" y1="110" x2="%d" y2="110" class="sv-axis"/>' % (x0, x0 + L))
        out.append('<circle cx="%d" cy="110" r="4" class="sv-pt3"/><circle cx="%d" cy="110" r="4" class="sv-pt3"/>'
                   % (x0, x0 + L))
        out.append('<path d="%s" class="sv-mode1"/>' % path_sine(x0, 110, L, 48, 1))
        sgn2 = 1 if modes[1][2] > 0 else -1
        out.append('<path d="%s" class="%s"/>' % (path_sine(x0, 110, L, 36, 2, sgn2), m2cls))
        out.append('<text x="%d" y="132" class="sv-txt sv-mut">0</text>' % (x0 - 4))
        out.append('<text x="%d" y="132" class="sv-txt sv-mut">L</text>' % (x0 + L - 4))
        out.append('<text x="%d" y="52" class="sv-txt" style="fill:var(--s1)">mode 1, sense σ</text>' % (x0 + 330 - 120 - 60))
        lab2 = "mode 2, sense σ" if sgn2 > 0 else "mode 2, sense −σ"
        out.append('<text x="%d" y="168" class="sv-txt" style="fill:var(--s2)">%s</text>' % (x0 + 150, lab2))
        # bars: circulation J_n (in units of |σ|) and energy n|J_n|
        base = 290
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-grid"/>' % (x0, base, x0 + 380, base))
        out.append('<text x="%d" y="200" class="sv-txt sv-mut">circulation J<tspan dy="4" font-size="10">n</tspan></text>'
                   % x0)
        out.append('<text x="%d" y="200" class="sv-txt sv-mut">energy n|J<tspan dy="4" font-size="10">n</tspan>|</text>'
                   % (x0 + 200))
        scale = 60.0
        for i, (lab, n, j) in enumerate(modes):
            cls = "sv-s1" if n == 1 else "sv-s2"
            xb = x0 + 20 + i * 70
            out.append(bar(xb, base, j * scale, 34, cls))
            out.append('<text x="%d" y="%d" class="sv-txt">%s</text>' % (xb, base + (18 if j >= 0 else -j * scale + 16), lab))
            xe = x0 + 220 + i * 70
            out.append(bar(xe, base, n * abs(j) * scale * 0.75, 34, cls))
            out.append('<text x="%d" y="%d" class="sv-txt">%s</text>' % (xe - 2, base + 18, "|σ|/3" if n * abs(j) < 0.5 else ("4|σ|/3" if n * abs(j) > 1 else "2|σ|/3")))
        out.append('<text x="%d" y="345" class="sv-txt sv-b">first mode reads σ/3 · total energy %s</text>' % (x0, etot))
    out.append('</svg><figcaption>Picture 1 (adds no claim). The two wholes of <a href="#p3-2">3.2</a>, for every sign σ: '
               'the first mode of each reads σ/3 ({{L:first_mode}}); the charged whole totals σ at energy 5|σ|/3, the '
               'neutral one 0 at energy |σ| ({{L:whole_accounts}}); each mode on a circle has energy n|J<sub>n</sub>| '
               '({{L:circle}}). With σ = −1 these are the strange trial\'s values (worked example <a href="#we1">W1</a>). '
               'The bars are drawn to scale in units of |σ|.</figcaption></figure>')
    return "\n".join(out)


def flavour():
    W, H = 880, 360
    out = ['<figure class="fig" id="fig2"><svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig2t fig2d">' % (W, H),
           '<title id="fig2t">The flavour sign: two modes turning at rates one and two, their combination fixed</title>',
           '<desc id="fig2d">Left: the flavour interval with mode one, unchanged by the reflection of the interval, and '
           'mode two, reversed by it. Right: the two complex quadratures turn, the second twice as fast as the first, '
           'and the combination z1 squared times the conjugate of z2 stays fixed.</desc>']
    # left: the interval and its reflection
    x0, L = 30, 330
    out.append('<text x="%d" y="26" class="sv-txt sv-b">The flavour interval and its reflection ξ ↦ L − ξ</text>' % x0)
    out.append('<line x1="%d" y1="120" x2="%d" y2="120" class="sv-axis"/>' % (x0, x0 + L))
    out.append('<line x1="%d" y1="50" x2="%d" y2="200" class="sv-faint"/>' % (x0 + L / 2, x0 + L / 2))
    out.append('<path d="%s" class="sv-mode1"/>' % path_sine(x0, 120, L, 50, 1))
    out.append('<path d="%s" class="sv-mode2"/>' % path_sine(x0, 120, L, 38, 2))
    out.append('<text x="%d" y="62" class="sv-txt" style="fill:var(--s1)">φ₁: kept by the reflection</text>' % (x0 + 4))
    out.append('<text x="%d" y="186" class="sv-txt" style="fill:var(--s2)">φ₂: reversed by the reflection</text>' % (x0 + 4))
    out.append('<text x="%d" y="232" class="sv-txt sv-mut">sin(nπ(L − ξ)/L) = (−1)<tspan dy="-6" font-size="10">n+1</tspan>'
               '<tspan dy="6"> sin(nπξ/L)</tspan></text>' % x0)
    out.append('<text x="%d" y="256" class="sv-txt sv-mut">so z₂ ↦ −z₂, z₁ kept, |z₁| and |z₂| kept:</text>' % x0)
    out.append('<text x="%d" y="280" class="sv-txt sv-mut">every modal energy is unchanged, and Ξ<tspan dy="4" font-size="10">F</tspan>'
               '<tspan dy="-4"> ↦ −Ξ</tspan><tspan dy="4" font-size="10">F</tspan></text>' % x0)
    # right: the phasors
    cx, cy, R = 590, 175, 110
    out.append('<text x="%d" y="26" class="sv-txt sv-b">Free motion: z₁e<tspan dy="-6" font-size="10">−iΩt</tspan>'
               '<tspan dy="6">, z₂e</tspan><tspan dy="-6" font-size="10">−2iΩt</tspan></text>' % (cx - 110))
    out.append('<circle cx="%d" cy="%d" r="%d" class="sv-faint"/>' % (cx, cy, R))
    out.append('<circle cx="%d" cy="%d" r="%d" class="sv-faint"/>' % (cx, cy, R // 2))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-grid"/>' % (cx - R - 14, cy, cx + R + 14, cy))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-grid"/>' % (cx, cy - R - 14, cx, cy + R + 14))
    out.append('<text x="%d" y="%d" class="sv-txt sv-mut">Re</text>' % (cx + R + 2, cy - 6))
    out.append('<text x="%d" y="%d" class="sv-txt sv-mut">Im</text>' % (cx + 6, cy - R - 2))
    # z1: length R, starts at angle 0, turns clockwise at rate 1 (period 8 s)
    out.append('<g><line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-mode1"/>'
               '<circle cx="%d" cy="%d" r="5" class="sv-arr1"/>'
               '<animateTransform class="anim" attributeName="transform" type="rotate" from="0 %d %d" to="360 %d %d" '
               'dur="8s" repeatCount="indefinite"/></g>' % (cx, cy, cx + R, cy, cx + R, cy, cx, cy, cx, cy))
    # z2: length R/2, starts at sigma/2 with sigma = -1 (pointing left), turns at rate 2 (period 4 s)
    out.append('<g><line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-mode2"/>'
               '<circle cx="%d" cy="%d" r="5" class="sv-arr2"/>'
               '<animateTransform class="anim" attributeName="transform" type="rotate" from="0 %d %d" to="360 %d %d" '
               'dur="4s" repeatCount="indefinite"/></g>' % (cx, cy, cx - R // 2, cy, cx - R // 2, cy, cx, cy, cx, cy))
    # the fixed product z1^2 conj(z2) = sigma/2 (sigma = -1): its own small axes beside the phasors
    px, py, pr = cx + 175, cy, 38
    out.append('<circle cx="%d" cy="%d" r="%d" class="sv-faint"/>' % (px, py, pr))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-grid"/>' % (px - pr - 8, py, px + pr + 8, py))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="sv-prod"/>' % (px, py, px - pr + 8, py))
    out.append('<polygon points="%d,%d %d,%d %d,%d" class="sv-arrp"/>' % (px - pr, py, px - pr + 12, py - 6, px - pr + 12, py + 6))
    out.append('<text x="%d" y="%d" class="sv-txt" style="fill:var(--minus)">z₁²z̄₂: fixed</text>' % (px - 46, py - pr - 12))
    out.append('<text x="%d" y="%d" class="sv-txt" style="fill:var(--s1)">z₁ (rate 1)</text>' % (cx - 60, cy + R + 32))
    out.append('<text x="%d" y="%d" class="sv-txt" style="fill:var(--s2)">z₂ (rate 2)</text>' % (cx + 40, cy + R + 32))
    out.append('</svg><figcaption>Picture 2 (adds no claim; animated, because what stays the same while both phases turn '
               'is the idea). The two flavour quadratures turn at rates 1 and 2; the combination z₁²z̄₂ does not turn '
               '({{L:phase_witness_constant}}), so Ξ<sub>F</sub> = Re(z₁²z̄₂)/(|z₁|²|z₂|) is the same at every time of '
               'free motion. The reflection of the interval reverses φ₂ and keeps φ₁ ({{L:reflection_sign}}), so it '
               'reverses Ξ<sub>F</sub> at fixed modal energies ({{L:reflection_reverses_witness}}). Drawn at the strange '
               'trial\'s start, z₁ = 1 and z₂ = σ/2 with σ = −1 (worked example <a href="#we3">W3</a>); the combination '
               'then points along −1.</figcaption></figure>')
    return "\n".join(out)


def tags():
    W, H = 880, 330
    x0, y0, w, h = 90, 40, 520, 220   # plot box: theta from 0 to pi/2, value from -1 to 1
    out = ['<figure class="fig" id="fig3"><svg viewBox="0 0 %d %d" role="img" aria-labelledby="fig3t fig3d">' % (W, H),
           '<title id="fig3t">The neutral tags joined at fixed modal energy</title>',
           '<desc id="fig3d">Against the path label theta from zero to a quarter turn: the circulation along the fixed '
           'energy path falls as cos two theta from plus one to minus one, the modal energy stays flat, and free or '
           'coupled motion keeps the circulation at its starting value.</desc>']

    def X(th):
        return x0 + w * th / (math.pi / 2)

    def Y(v):
        return y0 + h * (1 - (v + 1) / 2)

    out.append('<rect x="%d" y="%d" width="%d" height="%d" class="sv-cell"/>' % (x0, y0, w, h))
    for v in (-1, 0, 1):
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" class="sv-grid"/>' % (x0, Y(v), x0 + w, Y(v)))
        out.append('<text x="%d" y="%.1f" class="sv-txt sv-mut">%s</text>' % (x0 - 34, Y(v) + 4, {-1: "−1", 0: "0", 1: "+1"}[v]))
    for th, lab in ((0, "0"), (math.pi / 4, "π/4"), (math.pi / 2, "π/2")):
        out.append('<text x="%.1f" y="%d" class="sv-txt sv-mut">%s</text>' % (X(th) - 8, y0 + h + 18, lab))
    out.append('<text x="%d" y="%d" class="sv-txt sv-mut">θ (labels the endpoints; no time is assigned)</text>' % (x0 + 120, y0 + h + 40))
    pts = " L".join("%.2f,%.2f" % (X(th), Y(math.cos(2 * th))) for th in [k * (math.pi / 2) / 100 for k in range(101)])
    out.append('<path d="M%s" class="sv-prod"/>' % pts)
    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" class="sv-mode1"/>' % (x0, Y(1) + 3, x0 + w, Y(1) + 3))
    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" class="sv-flav"/>' % (x0, Y(0.62), x0 + w, Y(0.62)))
    out.append('<text x="%d" y="%.1f" class="sv-txt" style="fill:var(--minus)">J(θ)/|J(0)| = cos 2θ on the fixed-energy path</text>' % (x0 + w + 12, Y(-0.55)))
    out.append('<text x="%d" y="%.1f" class="sv-txt" style="fill:var(--s1)">free and coupled motion: J stays J(0)</text>' % (x0 + w + 12, Y(1) + 8))
    out.append('<text x="%d" y="%.1f" class="sv-txt" style="fill:var(--s4)">modal energy (own scale): the same</text>' % (x0 + w + 12, Y(0.62) + 4))
    out.append('<circle cx="%.1f" cy="%.1f" r="5" class="sv-arrp"/><circle cx="%.1f" cy="%.1f" r="5" class="sv-arrp"/>'
               % (X(0), Y(1), X(math.pi / 2), Y(-1)))
    out.append('<text x="%.1f" y="%.1f" class="sv-txt sv-b">one tag</text>' % (X(0) + 8, Y(1) + 20))
    out.append('<text x="%.1f" y="%.1f" class="sv-txt sv-b">the opposite tag</text>' % (X(math.pi / 2) - 118, Y(-1) - 8))
    out.append('</svg><figcaption>Picture 3 (adds no claim). Along the data of {{L:neutral_path}} the circulation of a '
               'circular mode is J(0) cos 2θ at the same modal energy, so θ from 0 to π/2 joins a tag to its opposite. '
               'Free motion and the coupled motion, with any rates that change in time, keep every circulation '
               '({{L:constant_mode}}): along them J stays where it started, and a nonzero J never becomes −J '
               '({{L:no_conversion}}). What carries a kaon along the fixed-energy path, at the rate its tags are '
               'measured to change, is not yet understood (card {{T:c7}}).</figcaption></figure>')
    return "\n".join(out)


def signs():
    out = ['<figure class="fig" id="fig4">',
           '<p class="lab small"><b>(a) The four sign pairs, each a solution of the same equations</b></p>',
           '<table class="grid4"><tr><th>Operation on the strange trial (Q, Ξ<sub>F</sub>) = (σ/3, σ)</th><th>Q</th><th>Ξ<sub>F</sub></th></tr>',
           '<tr><td>none</td><td>σ/3</td><td>σ</td></tr>',
           '<tr><td>the electric mirror (charge reversed, flavour held)</td><td>−σ/3</td><td>σ</td></tr>',
           '<tr><td>the flavour mirror (flavour reversed, charge held)</td><td>σ/3</td><td>−σ</td></tr>',
           '<tr><td>both mirrors</td><td>−σ/3</td><td>−σ</td></tr></table>',
           '<p class="lab small"><b>(b) The antistrange, reading by reading (the strange: charge q, energy E, flavour reading Ξ<sub>F</sub>)</b></p>',
           '<table class="grid4"><tr><th>Reading of the reversal</th><th>charge</th><th>energy</th><th>Ξ<sub>F</sub>, flavour reflected</th><th>Ξ<sub>F</sub>, flavour kept</th></tr>',
           '<tr><td>(1) S4 on every space</td><td>−q</td><td>E</td><td>−Ξ<sub>F</sub></td><td>Ξ<sub>F</sub></td></tr>',
           '<tr><td>(2) x ↦ ix, the real clock, bilinear decoders</td><td>−q</td><td>−E</td><td colspan="2">the strange\'s Ξ<sub>F</sub> with the continued distance on the electric space; 0 on the prepared blend with it on the flavour coordinates</td></tr>',
           '<tr><td>(3) the jointly continued clock</td><td>iq</td><td>E</td><td colspan="2">the strange\'s Ξ<sub>F</sub>, or 0 on the prepared blend with continued flavour coordinates</td></tr>',
           '<tr><td>(4) a Hermitian energy on the real clock</td><td>−q</td><td>E</td><td colspan="2">the strange\'s Ξ<sub>F</sub>, or 0 on the prepared blend with continued flavour coordinates</td></tr>',
           '<tr><td>(5) an extra direction of negative square</td><td colspan="2">S4\'s values on the old projection</td><td colspan="2">its own decoder not yet understood</td></tr>',
           '<tr><td>(6) a direction with its own data</td><td colspan="4">stopped at its readout</td></tr></table>',
           '<figcaption>Picture 4 (adds no claim). (a) The two mirrors act on separate spaces: {{L:separate_controls}}, '
           'for every preparation. (b) The readings of <a href="#p3-10">3.10</a>, each with the flavour reflected or '
           'kept ({{L:both_columns}}, {{L:competing_actions}}); readings (2) to (4) rest on SIGNED-ATTRIBUTES with '
           'QUADRATIC-READOUT (UNTRACED). With σ = −1, row (1) gives the antistrange (+1/3, +1) or (+1/3, −1) '
           '(worked example <a href="#we5">W5</a>). Which reading is physical is not yet understood.</figcaption></figure>']
    return "\n".join(out)


def main():
    for name, fn in (("electric", electric), ("flavour", flavour), ("tags", tags), ("signs", signs)):
        p = os.path.join(PARTS, "fig_%s.html" % name)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(fn() + "\n")
        print("wrote", p)


if __name__ == "__main__":
    main()
