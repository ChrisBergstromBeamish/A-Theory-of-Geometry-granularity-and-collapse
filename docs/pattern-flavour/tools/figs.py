# figs.py: writes ..\parts\p04b_figs.html, the four pictures of Section 1 (Figures D, B, A, C), as inline
# SVG that reads the page's colour variables (light and dark). Written 6 December 2026 (build wave 6).
# Every number drawn is a value the page states with its carrier; no picture adds a claim.
#   Figure D: the fixed-end modes n = 1 to 4 (space-flavour 3.2) and the two-line comparison
#             sin^2(d Omega tau / 2) for d = 1 and d = 2 (flavour_gap_wave); a moving dot where motion is the idea.
#   Figure B: the census cells of edition 3 (Lean) on three spaces: electric (1195, 0, 1) and spin (980, 0, 216),
#             pattern-charge's and pattern-spin's, cited; flavour (0, 0, 1196), this page's 3.1.
#   Figure A: (a) the four windows divided by their gaps on the branch d_K = 1, linear axis, with their
#             intersection [5.284, 5087/960]; (b) the passing set on a logarithmic axis: the first interval and
#             the copies [5.284/k, 5.302/k] for k = 2 to 12 (the copies continue for every k).
#   Figure C: the dilation (Omega, d) -> (Omega/2, 2d) and the shift (n, m) -> (n + t, m + t), schematic.
# Run: python -I -B -X utf8 figs.py (build.py calls it)
import math
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "parts", "p04b_figs.html")


def path(points):
    return "M" + " L".join("%.1f %.1f" % p for p in points)


def fig_d():
    rows = []
    x0, x1 = 60.0, 360.0
    for n in range(1, 5):
        y = 46.0 + (n - 1) * 62.0
        pts = [(x0 + (x1 - x0) * i / 240.0, y - 20.0 * math.sin(n * math.pi * i / 240.0)) for i in range(241)]
        rows.append('<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (x0, y, x1, y))
        rows.append('<path class="wv s-acc" d="%s"/>' % path(pts))
        rows.append('<circle class="f-zero" cx="%.0f" cy="%.0f" r="3.2"/><circle class="f-zero" cx="%.0f" cy="%.0f" r="3.2"/>'
                    % (x0, y, x1, y))
        for j in range(1, n):
            rows.append('<circle class="f-acc" cx="%.1f" cy="%.0f" r="3"/>' % (x0 + (x1 - x0) * j / n, y))
        rows.append('<text class="t-l" x="16" y="%.0f">n = %d</text>' % (y + 4, n))
    rows.append('<text class="t-s" x="60" y="290">both ends held; n − 1 still points between them; frequency nΩ<tspan font-size="9" dy="3">F</tspan></text>')
    # right: the comparison sin^2(d Omega tau/2), tau from 0 to 4 pi / Omega (two periods for d = 1)
    X0, X1, Yb, Yt = 450.0, 800.0, 240.0, 60.0
    rows.append('<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (X0, Yb, X1 + 6, Yb))
    rows.append('<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (X0, Yb, X0, Yt - 14))
    rows.append('<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" style="stroke-dasharray:3 4"/>' % (X0, Yt, X1, Yt))
    for d, cls, dash in ((1, "s-acc", ""), (2, "s-fix", ' style="stroke-dasharray:7 5"')):
        pts = [(X0 + (X1 - X0) * i / 400.0, Yb - (Yb - Yt) * math.sin(d * 2 * math.pi * i / 400.0) ** 2) for i in range(401)]
        rows.append('<path class="wv %s" d="%s"%s/>' % (cls, path(pts), dash))
        if d == 1:
            p1 = path(pts)
    rows.append('<g class="mv"><circle r="5" class="f-acc"><animateMotion dur="6s" repeatCount="indefinite" path="%s"/></circle></g>' % p1)
    rows.append('<text class="t-s" x="%.0f" y="%.0f">1</text><text class="t-s" x="%.0f" y="%.0f">0</text>' % (X0 - 12, Yt + 4, X0 - 12, Yb + 4))
    rows.append('<text class="t-l" x="%.0f" y="%.0f">τ, the whole\'s own clock</text>' % (X1 - 150, Yb + 22))
    rows.append('<text class="t-l" x="%.0f" y="36">sin²(dΩ<tspan font-size="9" dy="3">F</tspan><tspan dy="-3">τ/2), lines 1 and 1 + d</tspan></text>' % X0)
    rows.append('<text class="t-s" x="%.0f" y="276">solid: d = 1; dashed: d = 2 (rate dΩ<tspan font-size="9" dy="3">F</tspan><tspan dy="-3">)</tspan></text>' % X0)
    svg = ('<svg viewBox="0 0 820 300" role="img" aria-label="Left: the first four standing waves of the flavour line, '
           'each held at both ends, with n minus 1 still points between the ends. Right: the comparison of two shared lines '
           '1 and 1 plus d rises and falls as sine squared of d Omega tau over 2, for d = 1 and d = 2.">\n%s\n</svg>' % "\n".join(rows))
    return ('<figure id="figD">\n<p class="figtitle">Figure D. The standing waves of K<sub>F</sub>, and the beat of two shared lines</p>\n%s\n'
            '<figcaption>From <code>space-flavour</code> 3.2: every whole number n ≥ 1 has its standing wave. A reading that changes in '
            'time needs two shared lines; on lines 1 and 1 + d the comparison is sin²(dΩ<sub>F</sub>τ/2) for every gap d ≥ 1 '
            '(<code>flavour_gap_wave</code>, 3.2). Which lines a tagged particle shares is not read by any observation on file (3.7). '
            'The dot moves where motion is the idea; it stops where reduced motion is asked.</figcaption>\n</figure>' % svg)


def fig_b():
    rows = []
    X0, X1 = 170.0, 790.0
    N = 1196
    data = [("electric", 1195, 0, 1, "pattern-charge"), ("spin", 980, 0, 216, "pattern-spin"), ("flavour", 0, 0, 1196, "this page, 3.1")]
    for i, (nm, a, al, no, who) in enumerate(data):
        y = 40.0 + i * 70.0
        wa = (X1 - X0) * a / N
        wn = (X1 - X0) * no / N
        if a:
            rows.append('<rect class="f-fixbg" x="%.1f" y="%.0f" width="%.1f" height="30"/>' % (X0, y, wa))
        if no:
            rows.append('<rect class="f-none" x="%.1f" y="%.0f" width="%.1f" height="30"/>' % (X0 + wa, y, max(wn, 2.0)))
        rows.append('<text class="t-h" x="16" y="%.0f">%s</text>' % (y + 20, nm))
        rows.append('<text class="t-s" x="16" y="%.0f">%s</text>' % (y + 46, who))
        lab = "%s admitted · %d alarms · %s NO-READING" % ("{:,}".format(a), al, "{:,}".format(no))
        rows.append('<text class="t-s" x="%.0f" y="%.0f">%s</text>' % (X0, y + 46, lab))
    rows.append('<rect class="f-fixbg" x="170" y="252" width="22" height="14"/><text class="t-s" x="198" y="263">admitted: a reading on the row, inside the space\'s image</text>')
    rows.append('<rect class="f-none" x="520" y="252" width="22" height="14"/><text class="t-s" x="548" y="263">NO-READING: no reading on the row</text>')
    svg = ('<svg viewBox="0 0 820 280" role="img" aria-label="Three bars of the 1,196 census cells of edition 3. Electric: 1,195 '
           'admitted, 1 with no reading. Spin: 980 admitted, 216 with no reading. Flavour: all 1,196 with no reading. No bar has an alarm.">\n'
           '%s\n</svg>' % "\n".join(rows))
    return ('<figure id="figB">\n<p class="figtitle">Figure B. The census on three spaces: every flavour cell is NO-READING</p>\n%s\n'
            '<figcaption>Census edition 3, as proved by kernel decision in the patterns root (<code>counts_electric</code>, '
            '<code>counts_spin</code>, <code>counts_flavour</code>); the electric and spin bars are <code>pattern-charge</code>\'s and '
            '<code>pattern-spin</code>\'s, drawn beside this page\'s for comparison only. No column of the census is routed to K<sub>F</sub>, '
            'so the flavour bar is empty of readings: it neither confirms nor excludes any flavour pattern, and it holds no alarm (3.1).'
            '</figcaption>\n</figure>' % svg)


def fig_a():
    rows = []
    # (a) linear axis 5.25 to 5.32
    lo, hi = 5.25, 5.32
    X0, X1 = 150.0, 790.0

    def x(v):
        return X0 + (X1 - X0) * (v - lo) / (hi - lo)
    bs_lo = float(F(17760, 3363))
    bs_hi = float(F(17772, 3352))
    bars = [("K, gap 1", 5.284, 5.302), ("D, gap 2", max(lo, 8.81 / 2), min(hi, 11.13 / 2)),
            ("B_d, gap 96", 504.9 / 96, 508.7 / 96), ("B_s, gaps 3352 to 3363", bs_lo, bs_hi)]
    for i, (nm, a, b) in enumerate(bars):
        y = 34.0 + i * 30.0
        rows.append('<rect class="stripe" x="%.1f" y="%.0f" width="%.1f" height="18"/>' % (x(a), y, x(b) - x(a)))
        lab = nm.replace("B_d", "B<tspan font-size=\"9\" dy=\"3\">d</tspan><tspan dy=\"-3\">").replace("B_s", "B<tspan font-size=\"9\" dy=\"3\">s</tspan><tspan dy=\"-3\">")
        if "tspan" in lab:
            lab = lab + "</tspan>"
        rows.append('<text class="t-s" x="12" y="%.0f">%s</text>' % (y + 13, lab))
    ya = 34.0 + 4 * 30.0 + 16.0
    a, b = 5.284, 5087 / 960
    rows.append('<rect class="stripe1" x="%.1f" y="%.0f" width="%.1f" height="18"/>' % (x(a), ya, x(b) - x(a)))
    rows.append('<text class="t-h" x="12" y="%.0f">all four</text>' % (ya + 13))
    rows.append('<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (X0, ya + 30, X1, ya + 30))
    for v in (5.25, 5.26, 5.27, 5.28, 5.29, 5.30, 5.31, 5.32):
        rows.append('<line class="ax" x1="%.1f" y1="%.0f" x2="%.1f" y2="%.0f"/><text class="t-s" x="%.1f" y="%.0f" text-anchor="middle">%.2f</text>'
                    % (x(v), ya + 26, x(v), ya + 34, x(v), ya + 48, v))
    rows.append('<text class="t-s" x="%.1f" y="%.0f" text-anchor="middle">5.284</text>' % (x(5.284), ya - 6))
    rows.append('<text class="t-s" x="%.1f" y="%.0f">5087/960</text>' % (x(5087 / 960) + 4, ya - 6))
    rows.append('<text class="t-s" x="%.0f" y="%.0f" text-anchor="end">(a) Ω<tspan font-size="9" dy="3">F</tspan><tspan dy="-3"> in rad ns⁻¹, on the branch d</tspan><tspan font-size="9" dy="3">K</tspan><tspan dy="-3"> = 1</tspan></text>' % (X1, ya + 66))
    # (b) log axis 0.4 to 7
    L0, L1 = math.log10(0.4), math.log10(7.0)
    Y = ya + 110

    def xl(v):
        return X0 + (X1 - X0) * (math.log10(v) - L0) / (L1 - L0)
    rows.append('<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (X0, Y + 24, X1, Y + 24))
    for k in range(1, 13):
        a = 5.284 / k
        b = (5087 / 960) if k == 1 else 5.302 / k
        w = max(2.4, xl(b) - xl(a))
        rows.append('<rect class="%s" x="%.1f" y="%.0f" width="%.1f" height="22"/>' % ("stripe1" if k == 1 else "stripe", xl(a), Y, w))
        if k <= 6 or k in (8, 12):
            rows.append('<text class="t-s" x="%.1f" y="%.0f" text-anchor="middle">k = %d</text>' % (xl(a) + w / 2, Y - 6, k))
    for v in (0.5, 1, 2, 3, 5, 7):
        rows.append('<line class="ax" x1="%.1f" y1="%.0f" x2="%.1f" y2="%.0f"/><text class="t-s" x="%.1f" y="%.0f" text-anchor="middle">%s</text>'
                    % (xl(v), Y + 20, xl(v), Y + 28, xl(v), Y + 42, ("%g" % v)))
    rows.append('<text class="t-s" x="12" y="%.0f">(b) the passing set,</text><text class="t-s" x="12" y="%.0f">logarithmic axis</text>' % (Y + 10, Y + 24))
    rows.append('<text class="t-s" x="%.0f" y="%.0f" text-anchor="end">the copies [5.284/k, 5.302/k] go on for every k ≥ 2, toward 0; stripes drawn at least 2.4 px wide</text>' % (X1, Y + 62))
    svg = ('<svg viewBox="0 0 820 %d" role="img" aria-label="Panel a: on a linear axis from 5.25 to 5.32 radians per nanosecond, the kaon window, '
           'the D window divided by 2, the B_d window divided by 96 and the B_s window divided by every gap from 3352 to 3363 overlap '
           'exactly on 5.284 to 5087/960. Panel b: on a logarithmic axis, the passing set is that interval and its copies 5.284/k to 5.302/k '
           'for every k from 2 on.">\n%s\n</svg>' % (int(Y + 76), "\n".join(rows)))
    return ('<figure id="figA">\n<p class="figtitle">Figure A. The exact passing set of the four meson windows on one spacing</p>\n%s\n'
            '<figcaption>(a) On the kaon gap 1 the other gaps are forced to 2 and 96, and the B<sub>s</sub> gap runs over 3352 to 3363 '
            '(<code>kaon_one_branch</code>, <code>kaon_one_branch_attained</code>); the four windows, each divided by its gap, overlap exactly '
            'on [5.284, 5087/960] (<code>four_window_set</code>, <code>exact_maximum</code>). (b) The whole passing set: that interval and, for '
            'every k ≥ 2, the copy [5.284/k, 5.302/k] (<code>four_window_set</code>). On H-FWD, with the windows as evaluated (IMPORT). '
            'Each stripe of (b) is far narrower than drawn.</figcaption>\n</figure>' % svg)


def fig_c():
    rows = []
    X0 = 290.0
    s = 40.0

    def ladder(y, step, n, label, mark):
        out = ['<line class="ax" x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (X0, y, X0 + step * n + 10, y)]
        for i in range(n + 1):
            out.append('<line class="s-mut" x1="%.1f" y1="%.0f" x2="%.1f" y2="%.0f" stroke-width="1.2"/>' % (X0 + step * i, y - 7, X0 + step * i, y + 7))
        a, b = mark
        out.append('<circle class="f-acc" cx="%.1f" cy="%.0f" r="5"/><circle class="f-acc" cx="%.1f" cy="%.0f" r="5"/>' % (X0 + step * a, y, X0 + step * b, y))
        out.append('<line class="s-acc" x1="%.1f" y1="%.0f" x2="%.1f" y2="%.0f" stroke-width="3"/>' % (X0 + step * a, y - 16, X0 + step * b, y - 16))
        out.append('<text class="t-s" x="12" y="%.0f">%s</text>' % (y + 4, label))
        return out
    rows += ladder(50, s, 12, "spacing Ω, a pair with gap d", (1, 3))
    rows += ladder(110, s / 2, 24, "spacing Ω/2, the gap 2d", (2, 6))
    rows.append('<text class="t-s" x="%.0f" y="140">the same rate dΩ = (2d)(Ω/2): the bar has one length on both ladders (dilation, every k ≥ 1)</text>' % 150)
    rows += ladder(200, s, 12, "pair (n, m)", (1, 3))
    rows += ladder(260, s, 12, "pair (n + t, m + t)", (5, 7))
    rows.append('<text class="t-s" x="%.0f" y="290">the same gap: a common shift of a pair\'s indices keeps its rate (shift, every t)</text>' % 150)
    svg = ('<svg viewBox="0 0 820 300" role="img" aria-label="Two ladders of frequencies. Halving the spacing and doubling the gap '
           'gives a bar of the same length, so the same rate. Below, shifting both indices of a pair by the same amount keeps the gap.">\n'
           '%s\n</svg>' % "\n".join(rows))
    return ('<figure id="figC">\n<p class="figtitle">Figure C. Why the windows fix no spacing and no index</p>\n%s\n'
            '<figcaption>Every passing (Ω, d<sub>i</sub>) has the partner (Ω/k, kd<sub>i</sub>) with the same four rates '
            '(<code>dilation_preserves_rates</code>), and every pair (n, m) has the partner (n + t, m + t) with the same gap '
            '(<code>translation_preserves_gap</code>). So even an exact rate on each whole fixes no spacing, no gap and no mode number '
            '(3.4, 3.6; c2 states it for every finite family of windows). Schematic: no value is drawn to scale.</figcaption>\n</figure>' % svg)


def main():
    html = ('\n<h3 id="s1-figs">Four pictures of this page</h3>\n'
            '<p class="art-lb">Not load bearing. Each picture draws statements of Section 3 and names their carriers; none adds a claim.</p>\n\n'
            + "\n\n".join([fig_d(), fig_b(), fig_a(), fig_c()]) + "\n</section>\n")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("wrote", OUT, len(html))


if __name__ == "__main__":
    main()
