# make_figs.py: writes the five pictures of pattern-colour.html (BUILD-pattern-colour, 6 December 2026),
# from the SPEC's captions C1 to C5:
#   ..\parts\fig_plane.html     Picture 1 (C1): the (J, E) plane, the cone, the occupied zero, the empty
#                               wave, and no census point (P is empty)
#   ..\parts\fig_cells.html     Picture 2 (C2): the 1,196 colour cells of the census as one NO-READING
#                               bar, beside the published page's 110 frozen rows by code
#   ..\parts\fig_lines.html     Picture 3 (C3, animated): one wave's lines at a fixed E and J, one, three,
#                               then k lines; the toy calculation's picture, marked so
#   ..\parts\fig_evidence.html  Picture 4 (C4): the evidence families, what each reads, the colour-value
#                               column empty, and where the comparison theory's "three" enters
#   ..\parts\fig_lattices.html  Picture 5 (C5): the lattices of the closed cycles on the colour reading,
#                               side by side; no census reading to place on any of them
# Each picture draws what its point says and adds no claim. Positions are computed from the numbers
# drawn (fractions); the census numbers are those of 3.3 (1,196) and of the published page (110 = 96 +
# 12 + 1 + 1). Colours come from the page's style.
# Run: python -I -B -X utf8 make_figs.py
import os
import re
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def write(name, text):
    with open(os.path.join(PARTS, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", name)


def fmt(v):
    v = float(v)
    return ("%.1f" % v).rstrip("0").rstrip(".")


def t(x, y, s, cls="sv-txt", anchor="start", extra=""):
    # a subscript lowers the text by 3; the text after it is raised back inside the next tspan
    bits = re.split("\u0005(.*?)\u0006", s)
    out = bits[0]
    for k in range(1, len(bits), 2):
        rest = bits[k + 1] if k + 1 < len(bits) else ""
        out += '<tspan font-size="9" dy="3">%s</tspan><tspan dy="-3">%s</tspan>' % (bits[k], rest or "​")
    return '<text class="%s" x="%s" y="%s" text-anchor="%s"%s>%s</text>' % (cls, fmt(x), fmt(y), anchor, extra, out)


def sub(s):
    return "\u0005%s\u0006" % s


def line(x1, y1, x2, y2, cls="sv-axis", extra=""):
    return '<line class="%s" x1="%s" y1="%s" x2="%s" y2="%s"%s/>' % (cls, fmt(x1), fmt(y1), fmt(x2), fmt(y2), extra)


def rect(x, y, w, h, cls, extra=""):
    return '<rect class="%s" x="%s" y="%s" width="%s" height="%s"%s/>' % (cls, fmt(x), fmt(y), fmt(w), fmt(h), extra)


def figure(fid, title, svg, cap):
    return ('<figure id="%s"><p class="figtitle">%s</p>%s<figcaption>%s</figcaption></figure>\n'
            % (fid, title, svg, cap))


def plane():
    # nu drawn as 1: the cone E >= |J|. Origin (360, 330); one unit = 110 px.
    ox, oy, u, top = 360, 330, 110, 2
    P = lambda j, e: (ox + j * u, oy - e * u)
    xl, yl = P(-top, top)
    xr, yr = P(top, top)
    p = ['<polygon class="sv-cone" points="%s,%s %s,%s %s,%s"/>' % (fmt(ox), fmt(oy), fmt(xl), fmt(yl), fmt(xr), fmt(yr))]
    p.append(line(ox - 2.7 * u, oy, ox + 2.7 * u, oy))
    p.append(line(ox, oy + 12, ox, oy - 2.35 * u))
    p.append(line(ox, oy, xl, yl, "sv-edge"))
    p.append(line(ox, oy, xr, yr, "sv-edge"))
    p.append(t(ox + 2.7 * u, oy + 22, "J" + sub("C"), "sv-txt sv-b", "end"))
    p.append(t(ox - 10, oy - 2.35 * u + 8, "E" + sub("C"), "sv-txt sv-b", "end"))
    q = P(F(-17, 10), F(17, 10))
    p.append(t(q[0] - 12, q[1], "ν" + sub("C") + "|J" + sub("C") + "| = E" + sub("C"), "sv-txt", "end"))
    p.append(t(ox + 14, oy - F(19, 10) * u, "every reading of the Form:", "sv-txt sv-b"))
    p.append(t(ox + 14, oy - F(19, 10) * u + 17, "ν" + sub("C") + "|J" + sub("C") + "| ≤ E" + sub("C"), "sv-txt sv-b"))
    z = P(0, F(3, 5))
    p.append(line(z[0] + 6, z[1], 560, 270))
    p.append('<circle class="sv-dot2" cx="%s" cy="%s" r="6"/>' % (fmt(z[0]), fmt(z[1])))
    p.append(t(566, 268, "the occupied zero:"))
    p.append(t(566, 286, "J" + sub("C") + " = 0 at positive energy"))
    p.append('<circle class="sv-dotz" cx="%s" cy="%s" r="6"/>' % (fmt(ox), fmt(oy)))
    p.append(t(ox + 12, oy + 24, "(0, 0): the empty wave"))
    p.append(t(36, 64, "census points on K" + sub("C") + ": none", "sv-txt sv-b"))
    p.append(t(36, 82, "P = ∅ (no row carries a colour reading)", "sv-txt sv-mut"))
    p.append(t(40, 300, "outside the cone: no wave", "sv-txt sv-mut"))
    svg = ('<svg viewBox="0 0 760 370" role="img" aria-label="The plane of the colour reading and the energy: '
           'the cone of readings shaded, the occupied zero marked on the energy axis, the empty wave at the '
           'origin, and no census point anywhere.">' + "".join(p) + "</svg>")
    cap = ("Picture 1. The colour reading J<sub>C</sub> (across) and the wave's energy E<sub>C</sub> (up), with "
           "ν<sub>C</sub> drawn as 1. Every wave of the Form lies in the shaded cone, and every point of it is the "
           "reading of some wave (<code>space-colour</code> 3.3, cited in <a href=\"#p3-2\">3.2</a>). The red point is "
           "the occupied zero, a zero reading that carries energy; the open point at the origin is the empty wave. "
           "The census places no point anywhere in the plane: no row carries a colour reading "
           "(<a href=\"#p3-3\">3.3</a>). The drawing adds no claim.")
    return figure("fig1", "Picture 1 · Every reading the Form allows, and no census point", svg, cap)


def cells():
    x0, w = 210, 500
    p = []
    # bar 1: the census, every edition with Lean: 1,196 cells, all NO-READING
    y = 50
    p.append(t(14, y + 17, "the census", "sv-txt sv-b"))
    p.append(t(14, y + 35, "1,196 rows, K" + sub("C"), "sv-txt sv-mut"))
    p.append(rect(x0, y, w, 34, "sv-nr", ' rx="3"'))
    p.append(t(x0 + w / 2, y + 22, "NO-READING 1,196", "sv-txt sv-b", "middle"))
    p.append(t(x0, y + 54, "ADMITTED 0 · ALARM 0 · NO-READING 1,196", "sv-txt sv-mut"))
    p.append(t(x0, y + 72, "in each of editions 1 to 3; in all five by the routing", "sv-txt sv-mut"))
    # bar 2: the published page's frozen list, 110 rows by code
    y = 164
    parts = [("W", 96, "sv-w"), ("Q", 12, "sv-q"), ("G", 1, "sv-g"), ("X", 1, "sv-x")]
    total = sum(n for _c, n, _k in parts)
    assert total == 110
    p.append(t(14, y + 17, "the frozen list", "sv-txt sv-b"))
    p.append(t(14, y + 35, "110 rows, by code", "sv-txt sv-mut"))
    x = x0
    for code, n, cls in parts:
        ww = F(n, total) * w
        p.append(rect(x, y, ww, 34, cls))
        if n >= 10:
            p.append(t(x + ww / 2, y + 22, "%s %d" % (code, n), "sv-txt sv-b", "middle"))
        x += ww
    p.append(line(x0 + w - 4, y + 36, x0 + w - 4, y + 52))
    p.append(t(x0 + w, y + 66, "G 1 · X 1", "sv-txt", "end"))
    p.append(t(x0, y + 66, "no row with a measured colour value", "sv-txt sv-mut"))
    svg = ('<svg viewBox="0 0 760 256" role="img" aria-label="Two bars: the census colour cells, all 1,196 '
           'without a reading; and the published frozen list of 110 rows by code, 96 W, 12 Q, 1 G, 1 X, none with '
           'a measured value.">' + "".join(p) + "</svg>")
    cap = ("Picture 2. Above, the colour cells of the census, one per row: no census quantity is routed to K<sub>C</sub>, "
           "so every cell has no reading, none is admitted and none raises an alarm (<a href=\"#p3-3\">3.3</a>). Below, "
           "the published page's frozen list by its codes: W, a whole with no measurement on this space; Q, a quark "
           "or antiquark label; G, the gluon entry; X, a joint listing without a particle row. No row of either "
           "carries a measured colour value (<a href=\"#p3-4\">3.4</a>). The drawing adds no claim.")
    return figure("fig2", "Picture 2 · The census on K<sub>C</sub>", svg, cap)


def lines_anim():
    ms = [F(2 * i + 1, 2) for i in range(6)]
    panels = [("one line", {F(1, 2): F(1)}, "ph1"),
              ("three lines", {m: F(1, 3) for m in ms[:3]}, "ph2"),
              ("k lines (here six)", {m: F(1, 6) for m in ms}, "ph3")]
    for _t, alloc, _c in panels:
        assert sum(alloc.values()) == 1
    base, H, px, W = 200, 140, 120, 520
    p = [line(px, base, px + W, base, "sv-base")]
    step = F(W, len(ms) + 1)
    for j, m in enumerate(ms):
        cx = px + step * (j + 1)
        p.append(t(cx, base + 18, "m = %d/2" % m.numerator, "sv-txt sv-mut", "middle"))
    for title, alloc, cls in panels:
        g = ['<g class="ph %s">' % cls, t(px + W / 2, 34, title, "sv-txt sv-b", "middle")]
        for j, m in enumerate(ms):
            if m in alloc:
                cx = px + step * (j + 1)
                h = alloc[m] * H
                g.append(rect(cx - 9, base - h, 18, h, "sv-bar"))
        g.append("</g>")
        p.append("".join(g))
    p.append(t(px + W / 2, base + 44, "the same E" + sub("C") + " and the same J" + sub("C") + " in every frame",
               "sv-txt", "middle"))
    svg = ('<svg viewBox="0 0 760 260" role="img" aria-label="An animation: the same energy and reading carried '
           'by one line, then by three lines with a third each, then by six lines with a sixth each; all lines run '
           'the marked way.">' + "".join(p) + "</svg>")
    cap = ("Picture 3 (animated; part of the toy calculation, not load bearing). All the energy runs the marked way, so "
           "the reading is E<sub>C</sub>/ν<sub>C</sub> in every frame; it is carried by one line, then by three lines "
           "with a third of the energy each, then by six. Each bar is a line's energy, drawn above its m. The general statement is "
           "<a href=\"#p3-6\">3.6</a>: at every reading with positive energy, any number of lines from the fewest up. "
           "With reduced motion the three-line frame stands still. The drawing adds no claim.")
    return figure("fig3", "Picture 3 · One reading, one, three or k lines (toy)", svg, cap)


def evidence():
    rows = [
        ("Jets and scattering (CL1)", "tracks, energies, angles", "none; jet assignments IMPORT"),
        ("Hadron-to-muon ratio (CL2)", "a ratio of event rates", "N" + sub("eff") + " = 3R/2: equal colour copies"),
        ("Neutral pion (CL3)", "a lifetime; a two-photon width", "Γ ∝ N" + sub("c") + "²: the pion's amplitude"),
        ("Δ and Ω, J = 3/2 (CL4)", "a listed spin designation", "d ≥ 3: antisymmetry (a lower bound)"),
        ("Daughter channels H25–H27", "detected channels, electric sums", "none"),
        ("Searches S027, S015, S056 (CL5)", "candidate numbers, responses", "the templates' colour assignments"),
    ]
    xs = [14, 262, 448, 540]
    p = [t(xs[0], 30, "evidence family", "sv-txt sv-b"), t(xs[1], 30, "what it reads", "sv-txt sv-b"),
         t(xs[2] + 32, 30, "colour value", "sv-txt sv-b", "middle"), t(xs[3], 30, "where a “three” enters (IMPORT)", "sv-txt sv-b")]
    y = 46
    for fam, reads, three in rows:
        p.append(line(10, y, 750, y, "sv-greyline"))
        p.append(t(xs[0], y + 24, fam))
        p.append(t(xs[1], y + 24, reads, "sv-txt sv-mut"))
        p.append(rect(xs[2] + 14, y + 9, 36, 22, "sv-empty", ' rx="3"'))
        p.append(t(xs[3], y + 24, three, "sv-txt"))
        y += 40
    p.append(line(10, y, 750, y, "sv-greyline"))
    p.append(t(14, y + 26, "The colour-value column is empty on every row: no family reads a colour value.", "sv-txt sv-mut"))
    svg = ('<svg viewBox="0 0 760 %d" role="img" aria-label="A table drawn as a picture: six evidence families, '
           'what each reads, an empty box for a colour value on every row, and where the comparison theory '
           'brings in three.">' % (y + 40) + "".join(p) + "</svg>")
    cap = ("Picture 4. Each family of observations on file, what its instruments read, and where a three enters. Each "
           "three comes from the comparison theory's own premises (IMPORT): equal colour copies in the rate, the "
           "charge trace in the pion's amplitude, the antisymmetry of three like constituents (which gives d ≥ 3, a "
           "lower bound), the colour assignments of the search templates. None reads a colour value, so each is a "
           "constraint at its own detector on a forward equation not yet written (<a href=\"#p3-5\">3.5</a>, "
           "<a href=\"#p3-8\">3.8</a>). The drawing adds no claim.")
    return figure("fig4", "Picture 4 · What the observations on file read", svg, cap)


def lattices():
    x0, x1 = 250, 730
    lo, hi = -4, 4                      # units of hbar/2
    X = lambda k: x0 + F(k - lo, hi - lo) * (x1 - x0)
    rows = [
        ("the circuit, the sign inside one trip (T2)", "J ∈ ħ(ℤ + ½)", lambda k: k % 2 != 0, True),
        ("the circuit, the sign outside the trip (T1)", "J ∈ ħℤ", lambda k: k % 2 == 0, False),
        ("the double circuit; the least closed run (T3)", "2J ∈ ħℤ", lambda k: True, False),
    ]
    p = []
    y = 56
    for label, law, on, cross in rows:
        p.append(t(14, y - 8, label, "sv-txt sv-b"))
        p.append(t(14, y + 10, law, "sv-txt"))
        p.append(line(x0 - 12, y, x1 + 12, y))
        for k in range(lo, hi + 1):
            if on(k):
                p.append('<circle class="sv-dot" cx="%s" cy="%s" r="5.5"/>' % (fmt(X(k)), y))
            else:
                p.append(line(X(k), y - 4, X(k), y + 4, "sv-base"))
        if cross:
            c = X(0)
            p.append(line(c - 7, y - 7, c + 7, y + 7, "sv-edge", ' style="stroke:var(--minus)"'))
            p.append(line(c - 7, y + 7, c + 7, y - 7, "sv-edge", ' style="stroke:var(--minus)"'))
        y += 58
    for k, s in {-4: "−2ħ", -2: "−ħ", 0: "0", 2: "ħ", 4: "2ħ"}.items():
        p.append(t(X(k), y - 28, s, "sv-txt", "middle"))
    p.append(t(x1 + 10, y - 28, "J" + sub("C"), "sv-txt sv-b"))
    y += 4
    for s in ["the common phase: I ∈ ħℤ, and J then fills [−hI, hI] on a band h",
              "the free return: 2E/ν ∈ ħℤ",
              "census readings to place on any of these: none (P = ∅)"]:
        p.append(rect(14, y - 9, 10, 10, "sv-grey", ' rx="2"'))
        p.append(t(32, y, s, "sv-txt sv-mut"))
        y += 22
    svg = ('<svg viewBox="0 0 760 %d" role="img" aria-label="Three rows of points on the axis of the colour '
           'reading, the lattices of the circuit and the double circuit; two lines name the common phase and the '
           'free return; a last line says no census reading is there to place.">' % (y + 4) + "".join(p) + "</svg>")
    cap = ("Picture 5. On the standing-wave axiom, in the one unit ħ, each closed cycle of a colour wave puts its own "
           "lattice on its reading: the circuit (with the sign inside one trip, the reading is ħ times a half-odd number "
           "and zero is excluded: the cross), the double circuit, the common phase and the free return. Which cycle is "
           "colour's turn, and what one trip is, are not yet understood; on READ-TURN the turn is the circuit, and "
           "2J<sub>C</sub> ∈ ħℤ on every reading of one trip (<code>space-colour</code> 3.8, cited in "
           "<a href=\"#p3-2\">3.2</a>). No census reading is there to place on any lattice. The axis is drawn from "
           "−2ħ to 2ħ only. The drawing adds no claim.")
    return figure("fig5", "Picture 5 · The lattices of the closed cycles, side by side", svg, cap)


if __name__ == "__main__":
    write("fig_plane.html", plane())
    write("fig_cells.html", cells())
    write("fig_lines.html", lines_anim())
    write("fig_evidence.html", evidence())
    write("fig_lattices.html", lattices())
