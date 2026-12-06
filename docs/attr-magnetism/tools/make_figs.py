# make_figs.py: writes the five pictures of attr-magnetism.html into ..\parts\fig_p1.html to fig_p5.html.
# Written for BUILD-attr-magnetism, 6 December 2026. Each picture draws a chosen case and carries no claim;
# the claims are in Section 3. Colours come from the page's style (classes sv-*), so the pictures read in
# light and in dark. Run: python -I -B -X utf8 make_figs.py
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def arrow(x1, y1, x2, y2, cls="sv-vec", head="sv-head", size=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - size * math.cos(ang), y2 - size * math.sin(ang)
    px, py = -math.sin(ang) * size * 0.5, math.cos(ang) * size * 0.5
    return ('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
            '<polygon class="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>'
            % (cls, x1, y1, bx, by, head, x2, y2, bx + px, by + py, bx - px, by - py))


def text(x, y, s, cls="sv-txt", anchor="middle"):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, s)


def fig(fid, title, desc, w, h, body, caption):
    return ('<figure class="fig" id="%s">\n<svg viewBox="0 0 %d %d" role="img" aria-labelledby="%s-t %s-d">'
            '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>\n%s\n</svg>\n<figcaption>%s</figcaption>\n</figure>\n'
            % (fid, w, h, fid, fid, fid, title, fid, desc, body, caption))


def dial(cx, cy, r, label1, label2, anim, cls, head):
    out = ['<circle class="sv-ring" cx="%d" cy="%d" r="%d"/>' % (cx, cy, r)]
    g = arrow(cx, cy + r * 0.55, cx, cy - r * 0.85, cls, head)
    if anim:
        out.append('<g class="anim" style="transform-box:view-box;transform-origin:%dpx %dpx;animation:mgturn %ds '
                   'linear infinite">%s</g>' % (cx, cy, anim, g))
    else:
        out.append(g)
    out.append(text(cx, cy + r + 18, label1, "sv-txt sv-s"))
    if label2:
        out.append(text(cx, cy + r + 33, label2, "sv-txt sv-s sv-mut"))
    return "\n".join(out)


def p1():
    b = []
    cx, cy, r = 165, 150, 100
    b.append(text(cx, 22, "the laboratory: a charged packet in a bend", "sv-txt sv-b"))
    b.append('<circle class="sv-path" cx="%d" cy="%d" r="%d"/>' % (cx, cy, r))
    for dx, dy in ((-40, -40), (40, -40), (-40, 40), (40, 40), (0, 0)):
        b.append('<circle class="sv-unit" cx="%d" cy="%d" r="6"/><circle class="sv-dot" cx="%d" cy="%d" r="1.8"/>'
                 % (cx + dx, cy + dy, cx + dx, cy + dy))
    b.append(text(cx, cy + r + 34, "the setting B, out of the page (a calibrated response)", "sv-txt sv-s sv-mut"))
    pk = ('<circle class="sv-dot" cx="%d" cy="%d" r="7"/>' % (cx + r, cy)
          + arrow(cx + r, cy, cx + r, cy - 46, "sv-vec", "sv-head")
          + arrow(cx + r, cy, cx + r - 30, cy, "sv-vec2", "sv-head2", 7))
    b.append('<g class="anim" style="transform-box:view-box;transform-origin:%dpx %dpx;animation:mgturn 12s linear '
             'infinite">%s</g>' % (cx, cy, pk))
    b.append(text(cx, 40, "blue: the velocity V · green: the bend, qV × B", "sv-txt sv-s sv-mut"))
    b.append('<line class="sv-grid" x1="330" y1="20" x2="330" y2="285"/>')
    b.append(text(560, 22, "the same clock: the velocity's turn and three carriages of the spin", "sv-txt sv-b"))
    b.append(dial(560, 92, 36, "the velocity", "one turn per orbit", 12, "sv-vec", "sv-head"))
    b.append(dial(420, 212, 36, "boosts alone", "no turn at low speed", 0, "sv-spin", "sv-head2"))
    b.append(dial(560, 212, 36, "half the velocity's turn", "one turn per two orbits", 24, "sv-spin2", "sv-head"))
    b.append(dial(700, 212, 36, "with the velocity", "one turn per orbit", 12, "sv-spin3", "sv-headm"))
    return fig("fig1", "A charged packet in a bend, its velocity and three carriages of its spin",
               "Left: a packet moves on a circle in a setting out of the page; its velocity arrow turns once per orbit. "
               "Right: a dial for the velocity and three dials for the spin: carried by boosts alone it does not turn at "
               "low speed; at half the rate it turns once in two orbits; carried with the velocity it turns with it.",
               760, 300, "\n".join(b),
               "Figure 1 (animated; still where reduced motion is asked). A charged packet in a bend at low speed, read "
               "on the laboratory clock. The velocity turns once per orbit. Three carriages of the spin are drawn, each "
               "allowed by the frame relations (3.4): boosts alone (the spin turns 1 − γ times per turn of the velocity, "
               "nothing at low speed), half the velocity's rate, and the velocity's own rate. Which one a species has is "
               "a constant its observation fixes; what turns the axes is not yet understood. The picture is a chosen case "
               "and carries nothing.")


def p2():
    b = []
    cx, cy, r = 120, 125, 70
    b.append(text(cx, 22, "readings that turn as a vector", "sv-txt sv-b"))
    b.append('<circle class="sv-ring" cx="%d" cy="%d" r="%d"/>' % (cx, cy, r))
    b.append(arrow(cx, cy, cx + 55, cy - 30, "sv-vec", "sv-head"))
    b.append(text(cx + 64, cy - 34, "M₁", "sv-txt sv-acc", "start"))
    b.append(arrow(cx, cy, cx - 50, cy - 40, "sv-vec2", "sv-head2"))
    b.append(text(cx - 58, cy - 46, "M₂", "sv-txt", "end"))
    b.append(arrow(cx, cy, cx - 10, cy + 60, "sv-ph", "sv-headm"))
    b.append(text(cx - 4, cy + 80, "M₃", "sv-txt sv-min"))
    b.append(arrow(215, 125, 285, 125, "sv-turn", "sv-head"))
    b.append(text(250, 110, "covariant under", "sv-txt sv-s"))
    b.append(text(250, 145, "every turn", "sv-txt sv-s"))
    cx2 = 380
    b.append(text(cx2, 22, "on one spin multiplet", "sv-txt sv-b"))
    b.append('<circle class="sv-ring" cx="%d" cy="%d" r="%d"/>' % (cx2, cy, r))
    b.append(arrow(cx2, cy, cx2 + 30, cy - 58, "sv-spin", "sv-head2"))
    b.append(text(cx2 + 36, cy - 62, "S", "sv-txt sv-b", "start"))
    b.append(text(cx2, cy + r + 24, "every Mᵢ = γ·Jᵢ: along S only", "sv-txt sv-s"))
    b.append('<line class="sv-grid" x1="480" y1="20" x2="480" y2="230"/>')
    b.append(text(615, 22, "how many joint states", "sv-txt sv-b"))
    b.append('<rect class="sv-box" x="505" y="55" width="100" height="120" rx="6"/>')
    for y in (90, 140):
        b.append('<circle class="sv-dot" cx="555" cy="%d" r="8"/>' % y)
    b.append(text(555, 195, "one doublet:", "sv-txt sv-s"))
    b.append(text(555, 210, "two branches", "sv-txt sv-s sv-mut"))
    b.append('<rect class="sv-box" x="630" y="55" width="110" height="120" rx="6"/>')
    for x in (660, 710):
        for y in (90, 140):
            b.append('<circle class="sv-dot sv-out" cx="%d" cy="%d" r="8"/>' % (x, y))
    b.append(text(685, 195, "a second two-valued", "sv-txt sv-s"))
    b.append(text(685, 210, "label: four", "sv-txt sv-s sv-mut"))
    return fig("fig2", "On one spin multiplet a vector reading points along the spin",
               "Left: three readings that turn as a vector, drawn in different directions. Middle: on one spin multiplet, "
               "covariance under every turn leaves only the direction of the spin. Right: a doublet has two branches; a "
               "second, independently preparable two-valued label would need four joint states.",
               760, 240, "\n".join(b),
               "Figure 2. Before the turns are imposed, the readings could point anywhere (left). On one spin multiplet, "
               "a reading covariant under every turn is one real multiple of the spin (3.5): a moment has no direction of "
               "its own. Two independently preparable readings with p and q values need at least pq joint states; for two "
               "two-valued labels that is four, where the silver analyser shows two branches. Drawn for the doublet; it "
               "carries nothing.")


def curve(x0, y0, wpx, amp, f, n=80):
    pts = []
    for i in range(n + 1):
        x = math.pi * i / n
        pts.append("%.1f,%.1f" % (x0 + wpx * i / n, y0 - amp * f(x)))
    return " ".join(pts)


def p3():
    b = []
    panels = [(20, "a neutral whole wave", lambda x: math.sin(x) ** 2 - math.sin(2 * x) ** 2, "reads  r"),
              (270, "its reflection, u₂ ↦ −u₂", lambda x: -(math.sin(x) ** 2 - math.sin(2 * x) ** 2), "reads  −r"),
              (520, "the linear wave, u₂ = 0", lambda x: 0.0, "reads  0")]
    for x0, title, f, reading in panels:
        wpx, y0, amp = 220, 120, 60
        b.append(text(x0 + wpx / 2, 22, title, "sv-txt sv-b"))
        b.append('<line class="sv-axis" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, y0, x0 + wpx, y0))
        b.append(text(x0, y0 + 18, "0", "sv-txt sv-s sv-mut"))
        b.append(text(x0 + wpx, y0 + 18, "L", "sv-txt sv-s sv-mut"))
        b.append('<polyline class="sv-step" points="%s"/>' % curve(x0, y0, wpx, amp, f))
        b.append('<polyline class="sv-path" points="%s"/>' % curve(x0, y0, wpx, 30, lambda x: math.cos(2 * x)))
        b.append(text(x0 + wpx / 2, 215, reading, "sv-txt sv-acc sv-b"))
    b.append(text(380, 245, "solid: the time-averaged charge density on the interval; dashed: an even sampling profile",
                  "sv-txt sv-s sv-mut"))
    return fig("fig3", "A whole charge wave of zero total charge, read through an uneven profile",
               "Three panels on the charge interval from 0 to L. A neutral wave's averaged density is positive in some "
               "places and negative in others; its reflection reverses it at every place; the linear wave has zero "
               "density. A dashed even profile samples each; the readings are r, minus r and zero.",
               760, 255, "\n".join(b),
               "Figure 3. On the electric interval (L here is the length of the value interval, not a place of M3,1; "
               "there is no difference between inside and outside L), a whole wave with zero total charge has a density "
               "that does not vanish. Read through an even profile, it gives some value r; its reflection gives −r at the "
               "same energy; the linear wave gives zero. On neutral finite-energy waves each even reading takes every real "
               "value (3.6). Which neutral wave the neutron is needs a reading that the reflection reverses. A chosen "
               "case; it carries nothing.")


def p4():
    b = []
    for x0, title, up, turn in ((40, "before the reversal", True, False), (400, "after the reversal", False, True)):
        b.append(text(x0 + 160, 22, title, "sv-txt sv-b"))
        cx = x0 + 160
        b.append('<line class="sv-axis" x1="%d" y1="35" x2="%d" y2="75"/>' % (cx, cx))
        b.append('<rect class="sv-box sv-ext" x="%d" y="75" width="60" height="130" rx="8"/>' % (cx - 30))
        for i, yy in enumerate((95, 125, 155, 185)):
            for xx in (cx - 14, cx + 14):
                if up:
                    b.append(arrow(xx, yy + 10, xx, yy - 10, "sv-spin", "sv-head2", 6))
                else:
                    b.append(arrow(xx, yy - 10, xx, yy + 10, "sv-spin3", "sv-headm", 6))
        if turn:
            b.append('<path class="sv-turn" d="M %d 215 A 60 14 0 1 0 %d 215"/>' % (cx - 60, cx + 60))
            b.append('<polygon class="sv-head" points="%d,215 %d,207 %d,223"/>' % (cx + 60, cx + 52, cx + 50))
            b.append(text(cx + 85, 250, "the rod turns: its ΔJ = −Σᵢ ΔSᵢ", "sv-txt sv-s"))
        else:
            b.append(text(cx, 250, "N spins along the axis; the rod still", "sv-txt sv-s"))
    return fig("fig4", "Reversing the spins of a hanging rod turns the rod",
               "Two panels. Before: a rod hanging on a fibre, with its spins pointing up and the rod still. After: the "
               "spins point down and the rod turns about the fibre's axis, so that the rod's change of angular momentum "
               "balances the spins' change.",
               760, 265, "\n".join(b),
               "Figure 4. A rod hangs on a fibre; its N spins reverse. If the interaction is unchanged by every joint turn of "
               "the body and the spins, the sum of the body's and the spins' angular momentum is constant, and an applied "
               "setting along the axis gives no torque about it (3.7). With one recipient and one slope (IS-JM), the rod's "
               "ratio of moment to angular momentum is the packet's, for every N. Drawn for a chosen N; it carries nothing.")


def p5():
    b = []
    mark = {6: ("sv-g1", "overlap"), 7: ("sv-g1", "overlap"), 8: ("sv-g1", "overlap"),
            26: ("sv-g3", "spin"), 27: ("sv-g2", "together")}
    size, gap, x0, y0 = 38, 8, 40, 45
    for n in range(1, 32):
        i = (n - 1) % 11
        j = (n - 1) // 11
        x = x0 + i * (size + gap)
        y = y0 + j * (size + gap)
        cls = mark[n][0] if n in mark else "sv-g7"
        b.append('<rect class="sv-cell %s" x="%d" y="%d" width="%d" height="%d" rx="4"/>' % (cls, x, y, size, size))
        b.append('<text class="sv-num" x="%d" y="%d" text-anchor="middle">%d</text>' % (x + size / 2, y + size / 2 + 4, n))
    b.append(text(40, 25, "the index of measured attributes; the magnetic rows marked", "sv-txt sv-b", "start"))
    ly = 200
    for k, (cls, lab) in enumerate((("sv-g1", "6, 7, 8: an overlap of spaces (spin, charge coupling, charge)"),
                                    ("sv-g3", "26: spin, with the turn of the body (Einstein and de Haas)"),
                                    ("sv-g2", "27: existing readings taken together (para- and diamagnetism)"))):
        b.append('<rect class="sv-cell %s" x="40" y="%d" width="14" height="14" rx="2"/>' % (cls, ly + k * 22 - 11))
        b.append(text(62, ly + k * 22, lab, "sv-txt sv-s", "start"))
    return fig("fig5", "Where each magnetic row of the index lives",
               "The 31 rows of the index as numbered squares. Rows 6, 7 and 8 are marked as an overlap of spaces; row 26 as "
               "spin with the turn of the body; row 27 as existing readings taken together.",
               560, 270, "\n".join(b),
               "Figure 5. The 31 measured attributes of the index. The magnetic rows: 6 (the moments of the electron and "
               "the muon), 7 (of the proton and the neutron) and 8 (a permanent electric dipole tied to spin) live in an "
               "overlap of spaces; 26 (ferromagnetism and the Einstein–de Haas ratio) on spin with the body's turn; 27 "
               "(paramagnetism and diamagnetism) on existing readings taken together (3.9). The sort is the attributes-by-"
               "space file's first sort, not checked row by row; the picture carries nothing.")


def main():
    for name, f in (("p1", p1), ("p2", p2), ("p3", p3), ("p4", p4), ("p5", p5)):
        path = os.path.join(PARTS, "fig_%s.html" % name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f())
        print("wrote", path)


if __name__ == "__main__":
    main()
