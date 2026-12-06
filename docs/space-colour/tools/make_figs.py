# make_figs.py: writes the three new pictures of space-colour.html (BUILD-space-colour, 6 December 2026):
#   ..\parts\fig_cone.html      Picture 4, the cone of readings (3.3, 3.6)
#   ..\parts\fig_closings.html  Picture 5, the closings of the turn on READ-TURN, reading by reading (3.8)
#   ..\parts\fig_lines.html     Picture 6, one reading split among 1, 3 and then k lines (3.6)
# Each draws a chosen case and carries nothing; the positions are computed exactly from the case drawn
# (fractions), and every label is the general statement's. Colours come from the page's style.
# Run: python -I -B -X utf8 make_figs.py
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def write(name, text):
    with open(os.path.join(PARTS, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", name)


def t(x, y, s, cls="sv-txt", anchor="start", extra=""):
    return '<text class="%s" x="%s" y="%s" text-anchor="%s"%s>%s</text>' % (cls, fmt(x), fmt(y), anchor, extra, s)


def fmt(v):
    v = float(v)
    return ("%.1f" % v).rstrip("0").rstrip(".")


def cone():
    # The (J, E) plane with nu drawn as 1: the cone E >= |J|. Origin at (380, 350); 1 unit = 120 px.
    ox, oy, u = 380, 350, 120
    top = 2
    def P(j, e):
        return ox + j * u, oy - e * u
    xl, yl = P(-top, top)
    xr, yr = P(top, top)
    sub = lambda s: '<tspan font-size="9" dy="3">%s</tspan><tspan dy="-3"></tspan>' % s
    parts = []
    parts.append('<polygon class="sv-cone" points="%s,%s %s,%s %s,%s"/>' % (fmt(ox), fmt(oy), fmt(xl), fmt(yl), fmt(xr), fmt(yr)))
    parts.append('<line class="sv-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(ox - 2.6 * u), fmt(oy), fmt(ox + 2.6 * u), fmt(oy)))
    parts.append('<line class="sv-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(ox), fmt(oy + 12), fmt(ox), fmt(oy - 2.3 * u)))
    parts.append('<line class="sv-edge" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(ox), fmt(oy), fmt(xl), fmt(yl)))
    parts.append('<line class="sv-edge" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(ox), fmt(oy), fmt(xr), fmt(yr)))
    # a level of energy e = 5/4 and its interval of readings
    e = F(5, 4)
    a, b = P(-e, e), P(e, e)
    parts.append('<line class="sv-greyline" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(a[0]), fmt(a[1]), fmt(b[0]), fmt(b[1])))
    parts.append(t(b[0] + 10, b[1] + 4, "energy e: every j with ν|j| ≤ e", "sv-txt sv-mut"))
    # the edges, labelled outside the cone near their tops
    q = P(F(-8, 5), F(8, 5))
    parts.append(t(q[0] - 12, q[1] - 2, "edge: one direction", "sv-txt", "end"))
    parts.append(t(q[0] - 12, q[1] + 15, "empty, k ≥ 1", "sv-txt", "end"))
    r = P(F(8, 5), F(8, 5))
    parts.append(t(r[0] + 12, r[1] - 2, "edge: one direction"))
    parts.append(t(r[0] + 12, r[1] + 15, "empty, k ≥ 1"))
    # the inside
    parts.append(t(ox + 12, oy - F(17, 10) * u, "inside: both ways", "sv-txt sv-b"))
    parts.append(t(ox + 12, oy - F(17, 10) * u + 17, "occupied, k ≥ 2", "sv-txt sv-b"))
    # the occupied zero, with a leader to its label outside the cone
    z = P(0, F(3, 5))
    parts.append('<line class="sv-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(z[0] + 6), fmt(z[1]), fmt(560), fmt(300)))
    parts.append('<circle class="sv-dot2" cx="%s" cy="%s" r="6"/>' % (fmt(z[0]), fmt(z[1])))
    parts.append(t(566, 298, "the occupied zero:"))
    parts.append(t(566, 316, "J" + sub("C") + " = 0, E" + sub("C") + " &gt; 0"))
    # the tip
    parts.append('<circle class="sv-dotz" cx="%s" cy="%s" r="6"/>' % (fmt(ox), fmt(oy)))
    parts.append(t(ox + 12, oy + 24, "(0, 0): only the zero wave, k = 0"))
    parts.append(t(ox + 2.6 * u, oy + 24, "J" + sub("C"), "sv-txt sv-b", "end"))
    parts.append(t(ox - 10, oy - 2.3 * u + 8, "E" + sub("C"), "sv-txt sv-b", "end"))
    parts.append(t(70, 330, "outside the cone: no wave", "sv-txt sv-mut"))
    svg = ('<svg id="cone" viewBox="0 0 760 390" role="img" aria-label="The cone of colour readings: '
           'the readings (J, E) with nu |J| at most E are shaded; its two edges, its inside, its tip and the '
           'occupied zero are labelled with the number of lines a wave there can have.">' + "".join(parts) + "</svg>")
    cap = ("Picture 4. The plane of the colour reading J<sub>C</sub> (across) and the energy E<sub>C</sub> (up), "
           "with ν<sub>C</sub> drawn as 1. Every wave lies in the shaded cone ν<sub>C</sub>|J<sub>C</sub>| ≤ E<sub>C</sub>, "
           "and every point of the cone is the reading of some wave (<a href=\"#p3-3\">3.3</a>). On an edge one direction "
           "is empty and a wave there can have any number of lines from one up; inside, both directions are occupied and "
           "any number from two up; at the tip only the zero wave lies (<a href=\"#p3-6\">3.6</a>). The red point is the "
           "occupied zero: a reading of zero with positive energy. The drawing adds no claim.")
    return ('<figure id="fig4"><p class="figtitle">Picture 4 · The cone of readings</p>' + svg +
            "<figcaption>" + cap + "</figcaption></figure>\n")


def closings():
    # The J axis in units of hbar/2 from -4 to 4; three rows of closings on READ-TURN, two rows greyed.
    x0, x1 = 230, 730
    n_lo, n_hi = -4, 4
    def X(k):  # k in units of hbar/2
        return x0 + (k - n_lo) * (x1 - x0) / (n_hi - n_lo)
    rows = [
        ("T2 · the sign inside one trip (TRIP-SIGN)", "J ∈ ħ(ℤ + ½)", lambda k: k % 2 != 0, True),
        ("T1 · the sign outside the trip's factor", "J ∈ ħℤ", lambda k: k % 2 == 0, False),
        ("T3 · the least run that returns the wave (TRIP-CLOSED)", "2J ∈ ħℤ", lambda k: True, False),
    ]
    parts = []
    y = 60
    for label, law, on, cross in rows:
        parts.append(t(14, y - 12, label, "sv-txt sv-b"))
        parts.append(t(14, y + 8, law, "sv-txt"))
        parts.append('<line class="sv-axis" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(x0 - 12), y, fmt(x1 + 12), y))
        for k in range(n_lo, n_hi + 1):
            if on(k):
                parts.append('<circle class="sv-dot" cx="%s" cy="%s" r="5.5"/>' % (fmt(X(k)), y))
            else:
                parts.append('<line class="sv-base" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(X(k)), y - 4, fmt(X(k)), y + 4))
        if cross:
            cx = X(0)
            parts.append('<line class="sv-edge" style="stroke:var(--minus)" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(cx - 7), y - 7, fmt(cx + 7), y + 7))
            parts.append('<line class="sv-edge" style="stroke:var(--minus)" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(cx - 7), y + 7, fmt(cx + 7), y - 7))
        y += 62
    # tick labels
    labels = {-4: "−2ħ", -2: "−ħ", 0: "0", 2: "ħ", 4: "2ħ"}
    for k, s in labels.items():
        parts.append(t(X(k), y - 30, s, "sv-txt", "middle"))
    parts.append(t(x1 + 10, y - 30, "J<tspan font-size=\"9\" dy=\"3\">C</tspan>", "sv-txt sv-b"))
    y += 6
    for label in ["the common phase: I ∈ ħℤ, not a turn on READ-TURN",
                  "the free return: 2E/ν ∈ ħℤ, not a turn on READ-TURN"]:
        parts.append('<rect class="sv-grey" x="14" y="%s" width="10" height="10" rx="2"/>' % (y - 9))
        parts.append(t(32, y, label, "sv-txt sv-mut"))
        y += 22
    svg = ('<svg id="closings" viewBox="0 0 760 %d" role="img" aria-label="Three rows of points on the axis of the '
           'colour reading: the closings of the circuit on three readings of one trip; two greyed lines name the '
           'common phase and the free return, which are not turns on READ-TURN.">' % (y + 4) + "".join(parts) + "</svg>")
    cap = ("Picture 5. On READ-TURN the one turn of C0 is the circuit, which brings the wave back as minus itself. "
           "Its closing on the standing-wave axiom, in the one unit ħ, on each reading of what one trip is: with the sign "
           "inside one trip, J<sub>C</sub> ∈ ħ(ℤ + ½) and zero is excluded (the cross); with the sign outside the trip's "
           "factor, J<sub>C</sub> ∈ ħℤ; on the least run that returns the wave unchanged, 2J<sub>C</sub> ∈ ħℤ. The bottom "
           "row holds the other two, so every reading gives 2J<sub>C</sub> ∈ ħℤ (<a href=\"#p3-8\">3.8</a>). The axis is "
           "drawn from −2ħ to 2ħ only; each lattice goes on without end. The drawing adds no claim.")
    return ('<figure id="fig5"><p class="figtitle">Picture 5 · The closings of the turn, reading by reading</p>' + svg +
            "<figcaption>" + cap + "</figcaption></figure>\n")


def lines():
    # One reading on the edge (all energy the marked way): E split among 1, 3 and k = 6 lines.
    # Directed lines m = -5/2 ... 5/2; bar heights are the line energies as fractions of E.
    # On the edge nothing runs the other way, so only the marked-way lines m = 1/2 ... 11/2 are drawn.
    ms = [F(2 * i + 1, 2) for i in range(6)]
    panels = [
        ("one line", {F(1, 2): F(1)}),
        ("three lines", {m: F(1, 3) for m in ms[:3]}),
        ("k lines (here six)", {m: F(1, 6) for m in ms}),
    ]
    for _title, alloc in panels:
        assert sum(alloc.values()) == 1          # the same energy in every panel
        # each marked-way line adds its energy over nu to the reading, so the reading is E/nu in every panel
    parts = []
    W, H = 230, 150
    for i, (title, alloc) in enumerate(panels):
        px = 20 + i * (W + 25)
        base = 190
        parts.append(t(px + W / 2, 30, title, "sv-txt sv-b", "middle"))
        parts.append('<line class="sv-base" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (fmt(px), base, fmt(px + W), base))
        step = W / (len(ms) + 1)
        for j, m in enumerate(ms):
            cx = px + step * (j + 1)
            parts.append(t(cx, base + 18, "%d/2" % m.numerator, "sv-txt sv-mut", "middle"))
            if m in alloc:
                h = float(alloc[m]) * H
                parts.append('<rect class="sv-bar" x="%s" y="%s" width="14" height="%s"/>' % (fmt(cx - 7), fmt(base - h), fmt(h)))
        parts.append(t(px + W / 2, base + 42, "same E<tspan font-size=\"9\" dy=\"3\">C</tspan><tspan dy=\"-3\">, same J</tspan><tspan font-size=\"9\" dy=\"3\">C</tspan>", "sv-txt", "middle"))
    svg = ('<svg id="lines" viewBox="0 0 760 250" role="img" aria-label="Three bar charts over the lines that run '
           'the marked way, m from one half to eleven halves: the same energy and reading carried by one line, by '
           'three lines, and by six.">' + "".join(parts) + "</svg>")
    cap = ("Picture 6. One reading on the edge of the cone (all the energy runs the marked way), carried by one line, "
           "by three lines with a third of the energy each, and by six. Each bar is a line's energy; under each line is "
           "its m; nothing runs the other way, so those lines are not drawn. Every split of the same energy among lines "
           "that run the marked way gives the same E<sub>C</sub> and the same J<sub>C</sub>, so the number of lines is "
           "free from one up; inside the cone it is free from two up (<a href=\"#p3-6\">3.6</a>). The drawing adds no "
           "claim.")
    return ('<figure id="fig6"><p class="figtitle">Picture 6 · One reading, any number of lines</p>' + svg +
            "<figcaption>" + cap + "</figcaption></figure>\n")


if __name__ == "__main__":
    write("fig_cone.html", cone())
    write("fig_closings.html", closings())
    write("fig_lines.html", lines())
