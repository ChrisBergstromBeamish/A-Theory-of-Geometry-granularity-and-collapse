# make_figs.py: the five pictures of quark-charm.html, written to ..\parts\fig_*.html as inline SVG that reads
# the page's colours (light and dark). Written by BUILD-quark-charm, 6 December 2026. Each picture adds no
# claim; the curves are computed from the preparations of III-09 (u_F,s = φ1 cos t + (s/2) φ2 cos 2t, with
# φn = √2 sin(nπξ/L_F)) and from the BN tuples of III-13, at the source's values (exact rationals).
# Run: python -I -B -X utf8 make_figs.py
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def put(name, text):
    with open(os.path.join(PARTS, "fig_%s.html" % name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def f(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def flavour_path(x0, y0, w, h, s, t, n=80):
    """The flavour wave u(ξ, t) = √2 sin(πξ) cos t + (s/2) √2 sin(2πξ) cos 2t on ξ in [0, 1], drawn from
    (x0, y0) over width w; h pixels per unit of u (up is positive)."""
    pts = []
    for k in range(n + 1):
        xi = k / n
        u = math.sqrt(2) * math.sin(math.pi * xi) * math.cos(t) + s / 2 * math.sqrt(2) * math.sin(2 * math.pi * xi) * math.cos(2 * t)
        pts.append("%s %s" % (f(x0 + w * xi), f(y0 - h * u)))
    return "M" + " L".join(pts)


def envelope(x0, y0, w, h, n=60, sign=1):
    pts = []
    for k in range(n + 1):
        xi = k / n
        pts.append("%s %s" % (f(x0 + w * xi), f(y0 - sign * h * math.sin(math.pi * xi))))
    return "M" + " L".join(pts)


def arc_arrow(cx, cy, r, sense):
    """A circular arrow round (cx, cy): sense +1 counterclockwise on the page (the oriented plane's positive
    sense, Im up), -1 clockwise."""
    a0 = 0.0
    a1 = math.radians(300) if sense > 0 else math.radians(-300)
    # page coordinates: (cx + r cos a, cy - r sin a), so a counterclockwise turn in the plane (Im up) is a
    # counterclockwise turn on the page, which is SVG's sweep flag 0
    p0 = (cx + r * math.cos(a0), cy - r * math.sin(a0))
    p1 = (cx + r * math.cos(a1), cy - r * math.sin(a1))
    sweep = 0 if sense > 0 else 1
    d = "M%s %s A%s %s 0 1 %d %s %s" % (f(p0[0]), f(p0[1]), f(r), f(r), sweep, f(p1[0]), f(p1[1]))
    # arrow head at p1, along the tangent of the motion (page coordinates)
    if sense > 0:
        tx, ty = -math.sin(a1), -math.cos(a1)
    else:
        tx, ty = math.sin(a1), math.cos(a1)
    nx, ny = -ty, tx
    hx = p1[0] + 9 * tx
    hy = p1[1] + 9 * ty
    head = "M%s %s L%s %s L%s %s Z" % (f(hx), f(hy), f(p1[0] + 5 * nx), f(p1[1] + 5 * ny),
                                        f(p1[0] - 5 * nx), f(p1[1] - 5 * ny))
    return '<path class="sv-link" d="%s"/><path class="sv-head" d="%s"/>' % (d, head)


# ---------------------------------------------------------------- Picture 1: the preparations side by side
def fig1():
    cols = [("P₊", +1, +1, "Q = +2/3", "W_F = +1/2"),
            ("P₊ with K_F reflected (𝒫_F alone)", +1, -1, "Q = +2/3", "W_F = −1/2"),
            ("P₋ = 𝒞(P₊)", -1, -1, "Q = −2/3", "W_F = −1/2")]
    out = ['<figure class="fig" id="fig1">',
           '<svg viewBox="0 0 860 400" role="img" aria-labelledby="fig1t fig1d">',
           '<title id="fig1t">Picture 1. The two preparations, and the flavour reflection at identical charge</title>',
           '<desc id="fig1d">Three columns. Each shows the electric interval with its mode-one profile and the sense of its circle, and the flavour interval with modes one and two at the starting moment. The middle column has the electric wave of the first column and the flavour wave of the third.</desc>']
    for i, (head, se, sf, q, wf) in enumerate(cols):
        x0 = 15 + i * 285
        out.append('<rect class="sv-box" x="%d" y="8" width="270" height="384" rx="8"/>' % x0)
        out.append('<text class="sv-txt sv-b" x="%d" y="32">%s</text>' % (x0 + 12, head))
        # electric interval
        out.append('<rect class="sv-s1" x="%d" y="44" width="246" height="5" rx="2"/>' % (x0 + 12))
        out.append('<text class="sv-txt" x="%d" y="68">K_Q: mode one, sense %s</text>' % (x0 + 12, "+" if se > 0 else "−"))
        y = 135
        out.append('<line class="sv-axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0 + 25, y, x0 + 245, y))
        out.append('<path class="sv-dash" d="%s"/>' % envelope(x0 + 25, y, 220, 45, sign=1))
        out.append('<path class="sv-dash" d="%s"/>' % envelope(x0 + 25, y, 220, 45, sign=-1))
        out.append(arc_arrow(x0 + 135, y, 22, se))
        out.append('<text class="sv-txt sv-acc sv-b" x="%d" y="%d">%s</text>' % (x0 + 12, 205, q))
        out.append('<text class="sv-txt sv-mut" x="%d" y="%d">E_Q = 2E₀/3</text>' % (x0 + 110, 205))
        # flavour interval
        out.append('<rect class="sv-s3" x="%d" y="222" width="246" height="5" rx="2"/>' % (x0 + 12))
        out.append('<text class="sv-txt" x="%d" y="246">K_F: φ₁ cos t + (%s/2) φ₂ cos 2t</text>' % (x0 + 12, "1" if sf > 0 else "−1"))
        y = 310
        out.append('<line class="sv-axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0 + 25, y, x0 + 245, y))
        out.append('<path class="sv-link" d="%s"/>' % flavour_path(x0 + 25, y, 220, 22, sf, 0.0))
        out.append('<text class="sv-txt sv-acc sv-b" x="%d" y="%d">%s</text>' % (x0 + 12, 375, wf))
        out.append('<text class="sv-txt sv-mut" x="%d" y="%d">energies E₀/2, E₀/2</text>' % (x0 + 110, 375))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 1.</b> The preparations of III-09 at the starting moment. Left: P₊, the electric '
               'interval holding one circle in mode one (+2/3) and the flavour interval holding modes one and two with '
               'W_F = +1/2. Right: P₋, the reversal 𝒞 of P₊: the circle turns the other way and W_F = −1/2. Middle: '
               'the flavour interval of P₊ reflected about its midpoint while the electric interval is held: the '
               'charge is the same as on the left, every modal energy is the same, and W_F is reversed (3.5). The '
               'dashed curves are the envelope of the electric mode; the value turns in its own plane, and the arrow '
               'gives the sense. In example units (E₀); the picture adds no claim.</figcaption>')
    out.append('</figure>')
    put("states", "\n".join(out) + "\n")


# ---------------------------------------------------------------- Picture 2: the seven spaces at one place
def fig2():
    boxes = [
        ("s1", "K_Q · electric charge", ["the up share's statement (3.2 to 3.4)", "in H_s: mode one 2s/3, mode two −2s/3"]),
        ("s2", "K_C · colour", ["the up's statements (3.5)", "marked profile, J_C = 0"]),
        ("s3", "K_F · flavour", ["the charm's own reading (3.5)", "modes 1, 2: W_F = s/2"]),
        ("s4", "K_S · spin", ["the up's statements (3.5)", "the station's doublet: a spectator"]),
        ("s5", "K_I · inertia", ["the up's statements (3.6)", ""]),
        ("s6", "K_G · gravitational coupling", ["the up's statements (3.6)", "equal tidal work for P₊, P₋"]),
        ("s7", "K_E · charge coupling", ["the up's statements (3.7)", "response reverses with s"]),
    ]
    pos = [(10, 20), (290, 20), (570, 20), (10, 250), (290, 250), (570, 250), (570, 135)]
    out = ['<figure class="fig" id="fig2">',
           '<svg viewBox="0 0 860 370" role="img" aria-labelledby="fig2t fig2d">',
           '<title id="fig2t">Picture 2. The seven internal spaces over the whole\'s place, with the charm share marked</title>',
           '<desc id="fig2t2">Seven boxes round a central point for the whole in M3 plus M1. A thin dashed line joins each box to the point; no line joins two boxes. The electric and flavour boxes are marked.</desc>']
    out[3] = out[3].replace('id="fig2t2"', 'id="fig2d"')
    cx, cy = 420, 185
    for (cls, head, lines), (x, y) in zip(boxes, pos):
        w, hgt = 280, 92
        if cls == "s7":
            x, y, w = 600, 140, 250
        bx, by = x + w / 2, y + hgt / 2
        out.append('<line class="sv-grid" x1="%s" y1="%s" x2="%s" y2="%s" stroke-dasharray="3 4"/>' % (f(cx), f(cy), f(bx), f(by)))
    for (cls, head, lines), (x, y) in zip(boxes, pos):
        w, hgt = 270, 92
        if cls == "s7":
            x, y, w = 600, 140, 250
        marked = cls in ("s1", "s3")
        out.append('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="8"/>' % ("sv-boxA" if marked else "sv-box", x, y, w, hgt))
        out.append('<rect class="sv-%s" x="%d" y="%d" width="%d" height="7" rx="3"/>' % (cls, x, y, w))
        out.append('<text class="sv-txt sv-b" x="%d" y="%d">%s</text>' % (x + 12, y + 30, head))
        out.append('<text class="sv-txt" x="%d" y="%d">%s</text>' % (x + 12, y + 54, lines[0]))
        if lines[1]:
            out.append('<text class="sv-txt %s" x="%d" y="%d">%s</text>' % ("sv-acc" if marked else "sv-mut", x + 12, y + 76, lines[1]))
    out.append('<circle class="sv-named" cx="%d" cy="%d" r="9"/>' % (cx, cy))
    out.append('<text class="sv-txt sv-b" x="%d" y="%d">the whole at its place in M³ + M¹</text>' % (cx - 215, cy + 5))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 2.</b> The seven internal spaces of the approved compact line over the place '
               'of the observed whole in M³ + M¹. Each space carries its own wave; "+" claims no product, no shared '
               'metric and no coupling, so no line joins two spaces, and the angle between two spaces is not yet '
               'defined. Marked: the electric space, where the charm share is the up share\'s statement, and the '
               'flavour space, which carries the charm\'s own reading W_F. The picture adds no claim.</figcaption>')
    out.append('</figure>')
    put("spaces", "\n".join(out) + "\n")


# ---------------------------------------------------------------- Picture 3: the free motion (animated)
def fig3():
    frames = 36
    dur = "9s"
    out = ['<figure class="fig" id="fig3">',
           '<svg viewBox="0 0 860 330" role="img" aria-labelledby="fig3t fig3d">',
           '<title id="fig3t">Picture 3. The flavour wave in free motion, and the reading that does not change</title>',
           '<desc id="fig3d">Two panels, one for each sign. In each, the flavour wave moves through one fundamental period; beside it, z1 turns once and z2 turns twice in the same time, while the product z1 squared times the conjugate of z2 stays fixed.</desc>']
    for i, s in enumerate((+1, -1)):
        x0 = 15 + i * 425
        out.append('<rect class="sv-box" x="%d" y="8" width="410" height="314" rx="8"/>' % x0)
        out.append('<text class="sv-txt sv-b" x="%d" y="32">%s: s = %s</text>' % (x0 + 12, "P₊" if s > 0 else "P₋", "+1" if s > 0 else "−1"))
        y = 140
        out.append('<line class="sv-axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0 + 15, y, x0 + 195, y))
        vals = ";".join(flavour_path(x0 + 15, y, 180, 24, s, 2 * math.pi * k / frames, n=48) for k in range(frames + 1))
        first = flavour_path(x0 + 15, y, 180, 24, s, 0.0, n=48)
        out.append('<path class="sv-link" d="%s"><animate attributeName="d" dur="%s" repeatCount="indefinite" values="%s"/></path>' % (first, dur, vals))
        out.append('<text class="sv-txt sv-mut" x="%d" y="230">K_F: the wave u_F,s(ξ, t)</text>' % (x0 + 15))
        # the dials: z1, z2 and the product
        for j, (lab, length, turns, start_left) in enumerate((("z₁", 34, 1, False), ("z₂", 17, 2, s < 0))):
            cx, cy = x0 + 245, 80 + j * 90
            out.append('<circle class="sv-cell" cx="%d" cy="%d" r="38"/>' % (cx, cy))
            out.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx - 40, cy, cx + 40, cy))
            out.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx, cy - 40, cx, cy + 40))
            x2 = cx - length if start_left else cx + length
            out.append('<g><line class="sv-link" x1="%d" y1="%d" x2="%d" y2="%d"/><circle class="sv-pt3" cx="%d" cy="%d" r="4"/>'
                       '<animateTransform attributeName="transform" type="rotate" from="0 %d %d" to="%d %d %d" dur="%s" repeatCount="indefinite"/></g>'
                       % (cx, cy, x2, cy, x2, cy, cx, cy, 360 * turns, cx, cy, dur))
            out.append('<text class="sv-txt" x="%d" y="%d">%s turns %s</text>' % (cx + 46, cy + 5, lab, "once" if turns == 1 else "twice"))
        cx, cy = x0 + 245, 260
        out.append('<circle class="sv-cell" cx="%d" cy="%d" r="38"/>' % (cx, cy))
        out.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx - 40, cy, cx + 40, cy))
        out.append('<line class="sv-grid" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx, cy - 40, cx, cy + 40))
        x2 = cx + (17 if s > 0 else -17)
        out.append('<line class="sv-link" x1="%d" y1="%d" x2="%d" y2="%d"/><circle class="sv-named" cx="%d" cy="%d" r="5"/>' % (cx, cy, x2, cy, x2, cy))
        out.append('<text class="sv-txt sv-b sv-acc" x="%d" y="%d">z₁² z̄₂ = %s</text>' % (cx + 46, cy - 4, "+1/2" if s > 0 else "−1/2"))
        out.append('<text class="sv-txt sv-mut" x="%d" y="%d">fixed: W_F = %s</text>' % (cx + 46, cy + 16, "+1/2" if s > 0 else "−1/2"))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 3</b> (animated). The flavour wave of each preparation moving freely through one '
               'fundamental period, on the flavour space\'s own clock. Its quadratures z₁ = x₁ + i r₁/ω₁ and '
               'z₂ = x₂ + i r₂/ω₂ turn at ω₁ and at 2ω₁, so the product z₁²z̄₂ stands still and W_F = Re(z₁²z̄₂) does '
               'not change (3.5, <code>phase_witness_constant</code>). The wave itself keeps changing; the reading '
               'does not. The motion is the idea of this picture; its numbers illustrate only, and it adds no '
               'claim.</figcaption>')
    out.append('</figure>')
    put("motion", "\n".join(out) + "\n")


# ---------------------------------------------------------------- Picture 4: D0 -> K- pi+ on five electric modes
def fig4():
    rows = [("D⁰ (parent)", (-1, 0, 0, 1, 0), 5), ("K⁻", (-1, 0, -1, 0, 0), 4), ("π⁺", (2, 0, 0, 0, 0), 2)]
    labels = ["2I₃", "B", "S", "C", "B′"]
    out = ['<figure class="fig" id="fig4">',
           '<svg viewBox="0 0 860 330" role="img" aria-labelledby="fig4t fig4d">',
           '<title id="fig4t">Picture 4. D0 to K minus pi plus on the five electric modes of the AS code</title>',
           '<desc id="fig4d">Three groups of five bars. Each bar is the signed reading r_n of mode n in units of J_star, for the parent and the two daughters; beneath each group, the least electric energy n times the absolute value of r_n summed over the modes.</desc>']
    for i, (name, r, tot) in enumerate(rows):
        x0 = 20 + i * 285
        out.append('<rect class="sv-box" x="%d" y="8" width="255" height="314" rx="8"/>' % x0)
        out.append('<text class="sv-txt sv-b" x="%d" y="32">%s</text>' % (x0 + 12, name))
        base = 130
        out.append('<line class="sv-axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0 + 15, base, x0 + 240, base))
        out.append('<text class="sv-txt sv-mut" x="%d" y="%d">electric mode n, and its label in r:</text>' % (x0 + 12, 212))
        for n in range(5):
            bx = x0 + 28 + n * 43
            v = r[n]
            hgt = 40 * abs(v)
            y = base - hgt if v > 0 else base
            if v != 0:
                out.append('<rect class="%s" x="%d" y="%s" width="26" height="%s"/>' % ("sv-s1" if v > 0 else "sv-s7", bx, f(y), f(hgt)))
            out.append('<text class="sv-txt" x="%d" y="%d">%d</text>' % (bx + 9, 236, n + 1))
            out.append('<text class="sv-txt sv-mut" x="%d" y="%d">%s</text>' % (bx + 2, 260, labels[n]))
            out.append('<text class="sv-txt" x="%d" y="%d">%s</text>' % (bx + 6, (base - 40 * v - 6) if v > 0 else (base + 40 * abs(v) + 16) if v < 0 else base - 6, ("+%d" % v) if v > 0 else ("−%d" % -v) if v < 0 else "0"))
        out.append('<text class="sv-txt sv-b sv-acc" x="%d" y="%d">least energy Σ n|r_n| = %d J_*ω₁</text>' % (x0 + 12, 300, tot))
    out.append('<text class="sv-txt sv-big" x="%d" y="%d">→</text>' % (279, 140))
    out.append('<text class="sv-txt sv-big" x="%d" y="%d">+</text>' % (568, 140))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 4.</b> The test of 3.8 on AS-P11\'s representation (UNTRACED), J_n = J_*r_n, with '
               'the BN classifications (IMPORT) r = (2I₃, B, S, C, B′) on electric modes one to five. Parent: '
               '(1 + 4)J_*ω₁ = 5J_*ω₁ at its least; the daughters on separate supports: (1 + 3)J_*ω₁ + 2J_*ω₁ = '
               '6J_*ω₁; so a parent at its least electric energy is short of the daughters\' by exactly J_*ω₁. The '
               'classified change is r(K⁻) + r(π⁺) − r(D⁰) = (2, 0, −1, −1, 0): S and C each change by −1. The map '
               'that produces the daughters is the Collapse\'s, out of scope. The picture adds no claim.</figcaption>')
    out.append('</figure>')
    put("d0", "\n".join(out) + "\n")


# ---------------------------------------------------------------- Picture 5: the anticharm readings
def fig5():
    head = ["Reading of the reversal", "charge", "electric energy", "W_F on the flavour column"]
    rows = [
        ("(1) 𝒞 = (D_Q, −𝒫_C, 𝒫_F, 1, 1, 1, −1_E), S4", "−2/3", "+E", "−1/2"),
        ("(2) x ↦ ix, real clock, bilinear decoders", "−2/3", "−E", "−iW_F, 0 or +1/2 *"),
        ("(3) Hermitian energy", "−2/3", "+E", "−iW_F, 0 or +1/2 *"),
        ("(4) jointly continued clock", "2i/3", "E", "−iW_F, 0 or +1/2 *"),
        ("(5) an extra negative direction", "−2/3 (old projection)", "E (old projection)", "own readout not yet understood"),
    ]
    xs = [12, 330, 500, 640]
    out = ['<figure class="fig" id="fig5">',
           '<svg viewBox="0 0 860 300" role="img" aria-labelledby="fig5t fig5d">',
           '<title id="fig5t">Picture 5. The anticharm, reading by reading</title>',
           '<desc id="fig5d">A grid with five rows, one per reading of the reversal, and columns for the charge, the electric energy and the flavour reading of the conjugate of P plus.</desc>']
    out.append('<rect class="sv-hdr" x="6" y="8" width="848" height="34"/>')
    for x, h in zip(xs, head):
        out.append('<text class="sv-txt sv-b" x="%d" y="30">%s</text>' % (x, h))
    for i, row in enumerate(rows):
        y = 42 + i * 42
        out.append('<rect class="sv-cell" x="6" y="%d" width="848" height="42"/>' % y)
        for x, cell in zip(xs, row):
            cls = "sv-txt" + (" sv-acc" if cell in ("−2/3", "2i/3") else "")
            out.append('<text class="%s" x="%d" y="%d">%s</text>' % (cls, x, y + 26, cell))
    out.append('<text class="sv-txt sv-mut" x="12" y="282">* −iW_F with the bilinear decoder; 0 on the prepared blend with the conjugating decoder (if the flavour distance is the continued one);</text>')
    out.append('<text class="sv-txt sv-mut" x="12" y="298">   +1/2 if another space\'s distance is the continued one (CONTINUED-COORDINATE, UNTRACED).</text>')
    out.append('</svg>')
    out.append('<figcaption><b>Picture 5.</b> The readings of the reversal on the share of P₊ (3.10): the charge, the '
               'electric energy and the flavour reading of each. Which reading is physical is not yet understood; '
               'the observations on file do not select one. The picture adds no claim.</figcaption>')
    out.append('</figure>')
    put("anti", "\n".join(out) + "\n")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    print("wrote five pictures to", PARTS)
