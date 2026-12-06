# make_figs.py: writes the five pictures of quark-top.html as ..\parts\fig_*.html (inline SVG, readable in light and
# dark through the page's CSS variables). Written by BUILD-quark-top, 6 December 2026. Each picture adds no claim;
# its numbers are the ones the page states (the share 2/3, the two wholes m = 0 and m = 1 of III-30, the 41 rows of
# III-21), and every curve is computed here in double precision (positions only; no value of the page is computed).
# Run: python -I -B -X utf8 make_figs.py
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def path_sine(x0, x1, y0, amp, n, steps=120):
    pts = []
    for k in range(steps + 1):
        u = k / steps
        x = x0 + (x1 - x0) * u
        y = y0 - amp * math.sin(n * math.pi * u)
        pts.append("%s%.2f,%.2f" % ("M" if k == 0 else " L", x, y))
    return "".join(pts)


def txt(x, y, s, cls="sv-txt", anchor=None):
    a = ' text-anchor="%s"' % anchor if anchor else ""
    return '<text class="%s" x="%s" y="%s"%s>%s</text>' % (cls, x, y, a, s)


def write(name, svg):
    with open(os.path.join(PARTS, "fig_%s.html" % name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg + "\n")


# Picture 1: the two-band electric whole: a lone share, the whole with m = 0, the whole with m = 1.
def fig_whole():
    out = ['<figure class="fig" id="fig1"><svg viewBox="0 0 800 330" role="img" aria-labelledby="f1-t f1-d">'
           '<title id="f1-t">Picture 1. The top share alone, and inside two wholes of integer charge</title>'
           '<desc id="f1-d">Three panels. Each shows the electric interval with the first and second sine profiles and '
           'bars for the circulations of band 1 and band 2. The first panel has the share alone, 2/3, not a whole '
           'number. The second has 2/3 and minus 2/3, total 0. The third has 2/3 and 1/3, total 1.</desc>']
    panels = [("A lone share", [2 / 3, None], "total 2/3: not a whole number", "fails its own whole-turn test", True),
              ("A whole with m = 0", [2 / 3, -2 / 3], "total 0", "energy 2/3 + 2·(2/3) = 2", False),
              ("A whole with m = 1", [2 / 3, 1 / 3], "total 1", "energy 2/3 + 2·(1/3) = 4/3", False)]
    for i, (title, js, l1, l2, lone) in enumerate(panels):
        x = 12 + i * 262
        out.append('<rect class="%s" x="%d" y="10" width="250" height="310" rx="6"/>' % ("sv-boxO" if lone else "sv-box", x))
        out.append(txt(x + 125, 32, title, "sv-txt sv-b", "middle"))
        # the two profiles on the interval
        out.append('<line class="sv-axis" x1="%d" y1="70" x2="%d" y2="70"/>' % (x + 20, x + 230))
        out.append('<path class="sv-line-acc" d="%s"/>' % path_sine(x + 20, x + 230, 70, 24, 1))
        out.append(txt(x + 20, 96, "band 1: sin(πξ/L)", "sv-txt sv-acc"))
        if js[1] is not None:
            out.append('<line class="sv-axis" x1="%d" y1="130" x2="%d" y2="130"/>' % (x + 20, x + 230))
            out.append('<path class="sv-line-min" d="%s"/>' % path_sine(x + 20, x + 230, 130, 18, 2))
            out.append(txt(x + 20, 160, "band 2: sin(2πξ/L)", "sv-txt sv-minus"))
        else:
            out.append(txt(x + 20, 134, "band 2: empty", "sv-txt sv-mut"))
        # bars: circulations in units s_e, scale 48 px per unit, zero line at y = 236
        zero = 236
        out.append('<line class="sv-axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x + 30, zero, x + 220, zero))
        out.append(txt(x + 24, zero + 4, "0", "sv-txt sv-mut", "end"))
        for k, j in enumerate(js):
            if j is None:
                continue
            bx = x + 70 + k * 80
            h = abs(j) * 48
            y = zero - h if j > 0 else zero
            cls = "sv-bar1" if k == 0 else "sv-bar2"
            out.append('<rect class="%s" x="%d" y="%.2f" width="40" height="%.2f"/>' % (cls, bx, y, h))
            lab = {2 / 3: "+2/3", -2 / 3: "−2/3", 1 / 3: "+1/3"}[j]
            ly = y - 6 if j > 0 else y + h + 16
            out.append(txt(bx + 20, "%.2f" % ly, "J%s = %s" % ("₁" if k == 0 else "₂", lab), "sv-txt", "middle"))
        out.append(txt(x + 125, 300, l1, "sv-txt sv-b", "middle"))
        out.append(txt(x + 125, 316, l2, "sv-txt sv-mut", "middle"))
    out.append('</svg><figcaption>Picture 1 (adds no claim). The top share is the circular first band at +2/3 '
               '(units s<sub>e</sub>; energies in s<sub>e</sub>ω₁). With a second band carrying m − 2/3 it sits inside '
               'a whole of charge m for every integer m (<a href="#p3-3">3.3</a>); drawn here are m = 0 and m = 1, '
               'the two wholes III-30 uses. Alone, its reading 2/3 is not a whole number and it fails its own '
               'whole-turn test (<a href="#p3-4">3.4</a>). The anti-top is the mirror image: −2/3, inside m = 0 or '
               'm = −1.</figcaption></figure>')
    write("whole", "".join(out))


# Picture 2: the whole at its place in M3,1 with its seven internal spaces.
def fig_spaces():
    out = ['<figure class="fig" id="fig2"><svg viewBox="0 0 800 330" role="img" aria-labelledby="f2-t f2-d">'
           '<title id="f2-t">Picture 2. A whole at its place in M3,1 with its seven internal spaces</title>'
           '<desc id="f2-d">A grid for space and time with the whole\'s place marked, joined to seven boxes, one per '
           'internal space; the electric interval is drawn with its first sine profile, where the top share sits.</desc>']
    for k in range(6):
        out.append('<line class="sv-grid" x1="30" y1="%d" x2="190" y2="%d"/>' % (40 + 32 * k, 40 + 32 * k))
        out.append('<line class="sv-grid" x1="%d" y1="40" x2="%d" y2="200"/>' % (30 + 32 * k, 30 + 32 * k))
    out.append(txt(30, 26, "M3,1", "sv-txt sv-b"))
    out.append('<circle class="sv-named" cx="110" cy="120" r="7"/>')
    out.append(txt(40, 222, "the whole's place"))
    names = [("K_Q · electric", "the share: band 1"), ("K_S · spin", "a doublet; 2π turn gives −1"),
             ("K_C · colour", "two marked profiles, ±δ"), ("K_F · flavour", "an index chosen in the preparation"),
             ("K_I · inertia", "a standing wave at every energy"), ("K_G · grav. coupling", "a tidal receiver"),
             ("K_E · charge coupling", "a receiver; total J reads")]
    for k, (nm, note) in enumerate(names):
        y = 22 + 40 * k
        out.append('<line class="sv-link" x1="117" y1="120" x2="300" y2="%d"/>' % (y + 15))
        out.append('<rect class="sv-box" x="300" y="%d" width="160" height="30" rx="5"/>' % y)
        out.append('<rect class="sv-s%d" x="300" y="%d" width="8" height="30" rx="2"/>' % (k + 1, y))
        out.append(txt(316, y + 20, nm))
        if k > 0:
            out.append(txt(470, y + 20, note, "sv-txt sv-mut"))
    out.append('<rect class="sv-hl" x="470" y="8" width="320" height="46" rx="6"/>')
    out.append('<line class="sv-axis" x1="478" y1="46" x2="578" y2="46"/>')
    out.append('<path class="sv-line-acc" d="%s"/>' % path_sine(478, 578, 46, 30, 1))
    out.append(txt(588, 27, "J₁ = +(2/3) s_e (top)", "sv-txt sv-b"))
    out.append(txt(588, 45, "or −(2/3) s_e (anti-top)", "sv-txt sv-b"))
    out.append(txt(20, 322, "Drawn apart for reading only: the angle between two spaces is not yet defined.",
                   "sv-txt sv-mut"))
    out.append('</svg><figcaption>Picture 2 (adds no claim). The whole is at its place in M3,1 and carries a wave '
               'on each of the seven internal spaces; every part of it runs on the whole\'s clock. The top is read on '
               'the electric space, in the first band (<a href="#p3-2">3.2</a>); the other six spaces carry the '
               'solved waves of III-09, read as the up\'s statements (<a href="#p3-5">3.5</a> to '
               '<a href="#p3-7">3.7</a>).</figcaption></figure>')
    write("spaces", "".join(out))


# Picture 3: the complete production event, with the assignment of a jet to a parent drawn as an inference.
def fig_event():
    cx, cy = 300, 160
    out = ['<figure class="fig" id="fig3"><svg viewBox="0 0 800 330" role="img" aria-labelledby="f3-t f3-d">'
           '<defs><marker id="f3-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           'orient="auto-start-reverse"><path class="sv-head" d="M0,0 L10,5 L0,10 z"/></marker></defs>'
           '<title id="f3-t">Picture 3. The complete production event at CDF or DØ</title>'
           '<desc id="f3-d">An incident proton and antiproton meet. Out of their meeting come a charged lepton whose '
           'sign is read, four jets, beam remnants along the beam, and a dashed arrow for the missing transverse '
           'recoil. Dashed lines from two jets to two boxes marked parent show that assigning a jet to a parent is '
           'an inference. A side panel lists what is observed and what is inferred.</desc>']
    out.append('<line class="sv-link" x1="40" y1="%d" x2="%d" y2="%d" marker-end="url(#f3-ah)"/>' % (cy, cx - 12, cy))
    out.append('<line class="sv-link" x1="560" y1="%d" x2="%d" y2="%d" marker-end="url(#f3-ah)"/>' % (cy, cx + 12, cy))
    out.append(txt(40, cy - 10, "p (incident)"))
    out.append(txt(560, cy - 10, "p̄ (incident)", anchor="end"))
    out.append('<circle class="sv-named" cx="%d" cy="%d" r="7"/>' % (cx, cy))
    # remnants
    out.append('<line class="sv-dash" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx - 12, cy + 6, 120, cy + 20))
    out.append('<line class="sv-dash" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx + 12, cy + 6, 480, cy + 20))
    out.append(txt(114, cy + 24, "remnants", "sv-txt sv-mut", "end"))
    out.append(txt(486, cy + 24, "remnants", "sv-txt sv-mut"))
    # lepton
    out.append('<line class="sv-line-acc" x1="%d" y1="%d" x2="%d" y2="%d" marker-end="url(#f3-ah)"/>' % (cx, cy, cx + 150, cy - 110))
    out.append(txt(cx + 155, cy - 112, "ℓ⁺ or ℓ⁻: its sign is read", "sv-txt sv-acc"))
    # jets as wedges
    jets = [(-60, -125), (-150, 70), (90, 120), (25, -135)]
    for k, (dx, dy) in enumerate(jets):
        ang = math.atan2(dy, dx)
        r = math.hypot(dx, dy)
        a1, a2 = ang - 0.13, ang + 0.13
        p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
        p2 = (cx + r * math.cos(a2), cy + r * math.sin(a2))
        out.append('<path class="sv-boxA" d="M%d,%d L%.2f,%.2f L%.2f,%.2f z"/>' % (cx, cy, p1[0], p1[1], p2[0], p2[1]))
        out.append(txt("%.0f" % (cx + dx * 1.12), "%.0f" % (cy + dy * 1.12 + 4), "jet %d" % (k + 1), "sv-txt", "middle"))
    # missing transverse recoil
    out.append('<line class="sv-dash" x1="%d" y1="%d" x2="%d" y2="%d" marker-end="url(#f3-ah)"/>' % (cx, cy, cx + 175, cy + 70))
    out.append(txt(cx + 120, cy + 100, "missing transverse recoil k_T", "sv-txt"))
    # parents as inference
    out.append('<rect class="sv-boxO" x="70" y="12" width="120" height="30" rx="5"/>')
    out.append(txt(130, 32, "parent of sign +?", "sv-txt", "middle"))
    out.append('<rect class="sv-boxO" x="70" y="284" width="120" height="30" rx="5"/>')
    out.append(txt(130, 304, "parent of sign −?", "sv-txt", "middle"))
    out.append('<line class="sv-dash" x1="190" y1="27" x2="%d" y2="%d"/>' % (cx - 62, cy - 118))
    out.append('<line class="sv-dash" x1="190" y1="299" x2="%d" y2="%d"/>' % (cx - 150, cy + 74))
    # side panel
    out.append('<rect class="sv-box" x="600" y="20" width="190" height="290" rx="6"/>')
    lines = [("Observed", "sv-txt sv-b"), ("the lepton and its sign", "sv-txt"), ("the jets", "sv-txt"),
             ("the transverse imbalance", "sv-txt"), ("", "sv-txt"), ("Inferred, not observed", "sv-txt sv-b"),
             ("which jet came from", "sv-txt"), ("which parent (shares", "sv-txt"), ("w and 1 − w)", "sv-txt"),
             ("the invisible object's", "sv-txt"), ("longitudinal momentum z", "sv-txt"), ("(left free)", "sv-txt"),
             ("the split of k_T between", "sv-txt"), ("two invisible objects", "sv-txt")]
    for k, (s, cls) in enumerate(lines):
        if s:
            out.append(txt(612, 44 + 19 * k, s, cls))
    out.append('</svg><figcaption>Picture 3 (adds no claim). What the colliders register is the whole event: an '
               'incident proton and antiproton, the remnants, a charged lepton whose sign is read, jets and an '
               'imbalance in transverse momentum. “Assigning a particular jet to a particular parent is an '
               'inference.” (III-top). The dashed lines are that inference; the tests of '
               '<a href="#p3-8">3.8</a> say what the event determines and what it leaves free.</figcaption></figure>')
    write("event", "".join(out))


# Picture 4: the 41 classified wholes, each with residual 0 and topness 0.
WHOLES = ["p", "n", "Λ⁰", "Σ⁺", "Σ⁰", "Σ⁻", "Ξ⁰", "Ξ⁻", "Ω⁻", "Δ⁺⁺", "Δ⁺", "Δ⁰", "Δ⁻", "Λc⁺", "Σc⁺⁺", "Ξc⁰",
          "Ωc⁰", "Ξcc⁺⁺", "Λb⁰", "Σb⁻", "p̄", "π⁺", "π⁰", "π⁻", "K⁺", "K⁰", "K⁻", "K̄⁰", "η", "D⁺", "D⁰", "Ds⁺",
          "B⁺", "B⁰", "Bs⁰", "Bc⁺", "J/ψ", "Υ(1S)", "Pc(4312)⁺", "Zc(3900)⁺", "Tcc⁺"]


def fig_roster():
    assert len(WHOLES) == 41
    out = ['<figure class="fig" id="fig4"><svg viewBox="0 0 800 340" role="img" aria-labelledby="f4-t f4-d">'
           '<title id="f4-t">Picture 4. The 41 classified wholes: residual zero, topness zero</title>'
           '<desc id="f4-d">Three columns list the 41 classified wholes of the roster, each with its residual '
           'D_h, which is 0, and its topness column T, which is 0 and highlighted. A note says the coefficient of '
           'topness is unread.</desc>']
    per = 14
    for c in range(3):
        x = 14 + c * 262
        out.append('<rect class="sv-hl" x="%d" y="28" width="44" height="%d" rx="3"/>' % (x + 196, per * 18 + 6))
        out.append(txt(x + 6, 22, "whole", "sv-txt sv-mut"))
        out.append(txt(x + 150, 22, "D_h", "sv-txt sv-mut", "middle"))
        out.append(txt(x + 218, 22, "T", "sv-txt sv-b", "middle"))
        for r in range(per):
            k = c * per + r
            if k >= len(WHOLES):
                break
            y = 44 + r * 18
            out.append(txt(x + 6, y, WHOLES[k]))
            out.append(txt(x + 150, y, "0", "sv-txt", "middle"))
            out.append(txt(x + 218, y, "0", "sv-txt sv-b", "middle"))
    out.append(txt(14, 312, "D_h = 2Q − 2I₃ − B − S − C − B′ is 0 on each of the 41; the topness column T is 0 on each "
                   "(BN-E01's assignment, IMPORT).", "sv-txt"))
    out.append(txt(14, 332, "So D_h + a·T = D_h for every coefficient a: these wholes leave the coefficient of "
                   "topness unread.", "sv-txt sv-b"))
    out.append('</svg><figcaption>Picture 4 (adds no claim). The 41 classified wholes of the roster (III-21), each '
               'with its residual and its topness. No row has a nonzero topness, so no precision of these rows reads '
               'the coefficient a (<a href="#p3-8">3.8</a>). A top is sought instead in the complete production '
               'event (Picture 3).</figcaption></figure>')
    write("roster", "".join(out))


# Picture 5: the six readings of the reversal for the top share.
def fig_readings():
    rows = [("(1)", "the active reversal 𝒞 (S4)", "−1", "1", "(−2/3, E₁)"),
            ("(2)", "x ↦ ix, real clock, bilinear readouts", "−1", "−1", "(−2/3, −E₁)"),
            ("(3)", "coordinate and clock continued jointly", "i", "1", "(+2i/3, E₁)"),
            ("(4)", "Hermitian energy, bilinear circulation", "−1", "1", "(−2/3, E₁)"),
            ("(5)", "one extra negative direction, old projection", "−1", "1", "(−2/3, E₁)"),
            ("(6)", "an extra direction with its own data", "—", "—", "stopped at its readout")]
    out = ['<figure class="fig" id="fig5"><svg viewBox="0 0 800 320" role="img" aria-labelledby="f5-t f5-d">'
           '<title id="f5-t">Picture 5. The six readings of the reversal for the top share</title>'
           '<desc id="f5-d">A table of the six readings of the reversal, each with the factor it gives the charge '
           'reading and the energy, and what the reversed share reads; the sixth stops at its readout.</desc>']
    out.append(txt(20, 24, "The share J₁ = +2/3 (units s_e), E₁ = 2/3 (units s_e ω₁), and its reversal, reading by "
                   "reading", "sv-txt sv-b"))
    for x, s in ((20, "reading"), (70, "what is reversed"), (410, "κ (charge)"), (500, "η (energy)"),
                 (590, "the anti-top share reads")):
        out.append(txt(x, 52, s, "sv-txt sv-mut"))
    for k, (a, b, kap, eta, res) in enumerate(rows):
        y = 66 + 34 * k
        out.append('<rect class="%s" x="14" y="%d" width="772" height="28" rx="4"/>' % ("sv-cell" if k % 2 == 0 else "sv-hdr", y))
        out.append(txt(20, y + 19, a, "sv-txt sv-b"))
        out.append(txt(70, y + 19, b))
        out.append(txt(410, y + 19, kap))
        out.append(txt(500, y + 19, eta))
        out.append(txt(590, y + 19, res, "sv-txt sv-acc"))
    out.append(txt(20, 290, "Colour: the marked reflection or the identity, both kept; a signed and spatially "
                   "registered probe would tell them apart.", "sv-txt sv-mut"))
    out.append(txt(20, 310, "Which reading is physical is not yet understood.", "sv-txt sv-mut"))
    out.append('</svg><figcaption>Picture 5 (adds no claim). The conjugate\'s charge reading is κ times the '
               'particle\'s and its energy η times (<a href="#p3-10">3.10</a>). Readings (1), (4) and (5) give '
               '(−2/3, E₁): the opposite charge reading at equal energy; that alone does not say which reading is '
               'physical.</figcaption></figure>')
    write("readings", "".join(out))


if __name__ == "__main__":
    fig_whole()
    fig_spaces()
    fig_event()
    fig_roster()
    fig_readings()
    print("wrote five pictures to", PARTS)
