# make_figs.py: writes the four pictures of force-gravity-overlap (..\parts\fig_p1.html to fig_p4.html).
# Each picture draws a chosen case that stands for every case of its class; it adds no claim and carries
# nothing (SPEC F.5). The numbers below only place marks on the screen; where a mark shows a centre of the
# odds, it is computed exactly (in double precision) from the shares and factors drawn, so the picture is
# drawn right. Colours come from the page's style (classes sv-...), so the pictures read in light and dark.
# Run: python -I -B -X utf8 make_figs.py
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(os.path.dirname(HERE), "parts")


def write(name, s):
    with open(os.path.join(PARTS, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s)
    print("wrote", name)


def f_line(x):
    """P1's clock rate along the line: slower to the right (a chosen smooth profile)."""
    return 0.95 - 0.55 * (x + 10.0) / 20.0


def fig_p1():
    xs = [i * 1.0 for i in range(-10, 11)]
    sig = 3.2
    p = [math.exp(-x * x / (2 * sig * sig)) for x in xs]
    w = [1.0 / f_line(x) for x in xs]
    P = sum(p)
    PW = sum(pi * wi for pi, wi in zip(p, w))
    c = sum(pi * x for pi, x in zip(p, xs)) / P
    cw = sum(pi * wi * x for pi, wi, x in zip(p, w, xs)) / PW
    X0, X1, Y0 = 70.0, 650.0, 262.0

    def px(x):
        return X0 + (x + 10.0) / 20.0 * (X1 - X0)
    hmax = 120.0
    q = [pi * wi / PW * P for pi, wi in zip(p, w)]   # the odds scaled to the same total as the shares
    sc = hmax / max(max(p), max(q))
    bw = (X1 - X0) / 20.0 * 0.62
    out = ['<figure class="fig" id="fig1" aria-labelledby="f1-t" aria-describedby="f1-d">',
           '<svg viewBox="0 0 720 330" role="img" aria-labelledby="f1-t f1-d">',
           '<title id="f1-t">The odds of a wave on a local factor that rises toward the slower clock</title>',
           '<desc id="f1-d">Grey bars: the wave\'s own shares. Outlined bars: the odds, share times local factor, over '
           'their total. The curve: the local factor 1/f, rising to the right where the clock is slower. The dashed '
           'line is the wave\'s own centre, the solid line the centre of the odds; the arrow between them is the '
           'offset.</desc>']
    for x, pi, qi in zip(xs, p, q):
        h = pi * sc
        out.append('<rect class="sv-bar" x="%.2f" y="%.2f" width="%.2f" height="%.2f"/>' % (px(x) - bw / 2, Y0 - h, bw, h))
    for x, qi in zip(xs, q):
        h = qi * sc
        out.append('<rect class="sv-odds" x="%.2f" y="%.2f" width="%.2f" height="%.2f"/>' % (px(x) - bw / 2, Y0 - h, bw, h))
    out.append('<line class="sv-axis" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X0 - 20, Y0, X1 + 20, Y0))
    # the local factor curve, in a band above the bars
    wmin, wmax = min(w), max(w)
    pts = []
    for k in range(0, 201):
        x = -10.0 + 20.0 * k / 200.0
        wy = 1.0 / f_line(x)
        y = 112.0 - (wy - wmin) / (wmax - wmin) * 74.0
        pts.append("%.2f,%.2f" % (px(x), y))
    out.append('<polyline class="sv-curve" points="%s"/>' % " ".join(pts))
    out.append('<text class="sv-txt sv-acc" x="%.1f" y="30">local factor w = 1/f</text>' % (X1 - 150))
    # centres
    out.append('<line class="sv-c0" x1="%.2f" y1="98" x2="%.2f" y2="%.2f"/>' % (px(c), px(c), Y0 + 8))
    out.append('<line class="sv-c1" x1="%.2f" y1="98" x2="%.2f" y2="%.2f"/>' % (px(cw), px(cw), Y0 + 8))
    ya = Y0 + 22
    out.append('<line class="sv-arrow" x1="%.2f" y1="%.1f" x2="%.2f" y2="%.1f" marker-end="url(#p1h)"/>' % (px(c), ya, px(cw), ya))
    out.append('<defs><marker id="p1h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" '
               'orient="auto-start-reverse"><path class="sv-head" d="M0,0 L10,5 L0,10 z"/></marker></defs>')
    out.append('<text class="sv-txt" x="%.1f" y="%.1f" text-anchor="end">own centre</text>' % (px(c) - 6, ya + 30))
    out.append('<text class="sv-txt sv-acc" x="%.1f" y="%.1f">centre of the odds</text>' % (px(cw) + 6, ya + 30))
    out.append('<text class="sv-txt" x="%.1f" y="%.1f" text-anchor="end">offset →</text>' % (px(c) - 6, ya + 5))
    out.append('<text class="sv-txt" x="%.1f" y="%.1f">share p</text>' % (X0 - 10, Y0 - 0.28 * hmax))
    out.append('<text class="sv-txt sv-acc" x="%.1f" y="%.1f">odds p·w / Σ p·w</text>' % (px(4.2), Y0 - 0.55 * hmax))
    out.append('<text class="sv-txt sv-mut" x="%.1f" y="%.1f" text-anchor="end">clock slower this way →</text>' % (X1 + 20, Y0 + 52))
    out.append('</svg>')
    out.append('<figcaption><b>Picture 1.</b> A wave\'s own shares p (grey) and its odds p·w/Σp·w (outlined), '
               'with a local factor w = 1/f that rises toward the slower clock. The centre of the odds lies off the '
               'wave\'s own centre by Cov<sub>p</sub>(x, w)/E<sub>p</sub>[w] (3.2). The wave and the factor are '
               'chosen; they stand for every finite wave and every factor, and the picture carries nothing.</figcaption>')
    out.append('</figure>')
    return "\n".join(out) + "\n", cw - c


# ---------------------------------------------------------------- P2: N bodies, waves leaning to lower f
BODIES = [(-4.2, 1.2, 1.0, 0.9), (3.6, -1.6, 0.6, 0.7), (1.0, 3.4, 0.35, 0.55)]   # (x, y, strength, softening)


def f2(x, y):
    d = 0.0
    for bx, by, a, s in BODIES:
        d += a / math.sqrt((x - bx) ** 2 + (y - by) ** 2 + s * s)
    return 1.0 - 0.16 * d


def contours(fun, levels, xr, yr, n):
    """Marching squares on an n x n grid; returns, per level, a list of segments in data coordinates."""
    xa, xb = xr
    ya, yb = yr
    hx = (xb - xa) / n
    hy = (yb - ya) / n
    grid = [[fun(xa + i * hx, ya + j * hy) for i in range(n + 1)] for j in range(n + 1)]
    out = {}
    for lev in levels:
        segs = []
        for j in range(n):
            for i in range(n):
                v = [grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]]
                p = [(xa + i * hx, ya + j * hy), (xa + (i + 1) * hx, ya + j * hy),
                     (xa + (i + 1) * hx, ya + (j + 1) * hy), (xa + i * hx, ya + (j + 1) * hy)]
                cross = []
                for k in range(4):
                    a, b = v[k], v[(k + 1) % 4]
                    if (a - lev) * (b - lev) < 0:
                        t = (lev - a) / (b - a)
                        cross.append((p[k][0] + t * (p[(k + 1) % 4][0] - p[k][0]),
                                      p[k][1] + t * (p[(k + 1) % 4][1] - p[k][1])))
                if len(cross) == 2:
                    segs.append((cross[0], cross[1]))
                elif len(cross) == 4:
                    segs.append((cross[0], cross[1]))
                    segs.append((cross[2], cross[3]))
        out[lev] = segs
    return out


def odds_offset_2d(cx, cy, sig):
    """The exact centre of the odds of a round wave (shares on a grid) with local factor 1/f2."""
    sp = sw = sx = sy = 0.0
    h = sig / 6.0
    for i in range(-24, 25):
        for j in range(-24, 25):
            x, y = cx + i * h, cy + j * h
            pv = math.exp(-((i * h) ** 2 + (j * h) ** 2) / (2 * sig * sig))
            wv = 1.0 / f2(x, y)
            sp += pv
            sw += pv * wv
            sx += pv * wv * (x - cx)
            sy += pv * wv * (y - cy)
    return sx / sw, sy / sw


def fig_p2():
    xr, yr = (-9.0, 9.0), (-6.0, 6.0)
    W, H = 720.0, 480.0

    def px(x):
        return 20 + (x - xr[0]) / (xr[1] - xr[0]) * (W - 40)

    def py(y):
        return 20 + (yr[1] - y) / (yr[1] - yr[0]) * (H - 40)
    levels = [0.93, 0.90, 0.87, 0.84, 0.81]
    cs = contours(f2, levels, xr, yr, 120)
    out = ['<figure class="fig" id="fig2" aria-labelledby="f2-t" aria-describedby="f2-d">',
           '<svg viewBox="0 0 720 480" role="img" aria-labelledby="f2-t f2-d">',
           '<title id="f2-t">Waves among N bodies lean toward the slower clock</title>',
           '<desc id="f2-d">Filled discs: bodies of an arrangement. Thin lines: surfaces of equal clock rate. Each '
           'small cloud is a wave; its moving dot is the centre of its odds, which leans toward lower clock rate; '
           'the cloud\'s middle is its own centre.</desc>']
    for lev in levels:
        d = " ".join("M%.1f,%.1fL%.1f,%.1f" % (px(a[0]), py(a[1]), px(b[0]), py(b[1])) for a, b in cs[lev])
        out.append('<path class="sv-contour" d="%s"/>' % d)
    for bx, by, a, s in BODIES:
        out.append('<circle class="sv-body" cx="%.1f" cy="%.1f" r="%.1f"/>' % (px(bx), py(by), 10 + 16 * a))
    waves = [(-7.2, -3.6), (6.8, 2.6), (-0.6, -1.0), (5.6, -4.6), (-2.6, 4.4), (0.4, 0.9)]
    sig = 0.9
    style = []
    gain = 9.0   # the drawn offset is enlarged so that it can be seen; the direction is exact
    for k, (wx, wy) in enumerate(waves):
        ox, oy = odds_offset_2d(wx, wy, sig)
        dx, dy = px(wx + gain * ox) - px(wx), py(wy + gain * oy) - py(wy)
        out.append('<circle class="sv-wave" cx="%.1f" cy="%.1f" r="%.1f"/>' % (px(wx), py(wy), 30))
        out.append('<circle class="sv-wave-c" cx="%.1f" cy="%.1f" r="3"/>' % (px(wx), py(wy)))
        out.append('<circle class="sv-dot anim p2d%d" cx="%.1f" cy="%.1f" r="5"/>' % (k, px(wx), py(wy)))
        style.append("@keyframes p2k%d{0%%,15%%{transform:translate(0,0)}55%%,85%%{transform:translate(%.1fpx,%.1fpx)}"
                     "100%%{transform:translate(0,0)}}.p2d%d{animation:p2k%d 4.2s ease-in-out infinite}" % (k, dx, dy, k, k))
    out.append('<text class="sv-txt sv-mut" x="30" y="470">thin lines: surfaces of equal clock rate · moving dot: '
               'the centre of each wave\'s odds (its lean drawn enlarged)</text>')
    out.append('</svg>')
    out.append('<style>%s</style>' % "".join(style))
    out.append('<figcaption><b>Picture 2 (animated).</b> An arrangement of N bodies, its surfaces of equal clock rate, '
               'and several waves. The centre of each wave\'s odds leans toward lower clock rate. The arrangement, '
               'the clock rates and the waves are chosen; they stand for every arrangement of Document 6\'s class and '
               'every finite wave, and the picture carries nothing. Each lean is drawn enlarged by one common factor; '
               'its direction is computed exactly from the wave and the factor drawn.</figcaption>')
    out.append('</figure>')
    return "\n".join(out) + "\n"


def fig_p3():
    box = []

    def b(x, y, w, h, cls, lines, ident=None):
        idattr = ' id="%s"' % ident if ident else ""
        box.append('<rect class="%s"%s x="%d" y="%d" width="%d" height="%d" rx="8"/>' % (cls, idattr, x, y, w, h))
        for k, ln in enumerate(lines):
            box.append('<text class="sv-txt" x="%d" y="%d" text-anchor="middle">%s</text>' % (x + w // 2, y + 22 + 18 * k, ln))
    b(30, 50, 300, 50, "sv-box", ["A3.1, A3.2: the clock step", "C²∇f = f·w"])
    b(30, 130, 300, 50, "sv-box", ["law (T) on every region", "(L1 HINT, L5 OBSERVED)"])
    b(30, 210, 300, 50, "sv-box", ["the bridge Γ = exp(−W/C²);", "rulers h = 1 + (Γ² − 1) n⊗n"])
    b(30, 290, 300, 50, "sv-box", ["the force on every carrier:", "let go at rest, −a, a = C²∇ln f"])
    b(390, 50, 300, 50, "sv-box2", ["a wave's shares p on the", "flat reference of the calculation"])
    b(390, 130, 300, 50, "sv-box2", ["the Collapse's odds", "p·w / Σ p·w (one odds)"])
    b(390, 210, 300, 50, "sv-box2", ["the offset Cov(x, w)/E[w] under the", "share p, with w = 1/f"])
    b(390, 290, 300, 50, "sv-box2 sv-open", ["an acceleration per collapse?", "(not yet understood: b2)"])
    b(210, 380, 300, 44, "sv-box3", ["−a: the acceleration of a body let go at rest"])
    b(390, 452, 300, 44, "sv-box2 sv-open", ["the overlap (no definition in mathematics yet)"])
    arr = []

    def a(x1, y1, x2, y2, dash=False):
        arr.append('<line class="%s" x1="%d" y1="%d" x2="%d" y2="%d" marker-end="url(#p3h)"/>'
                   % ("sv-link sv-dash" if dash else "sv-link", x1, y1, x2, y2))
    a(180, 100, 180, 128)
    a(180, 180, 180, 208)
    a(180, 260, 180, 288)
    a(540, 100, 540, 128)
    a(540, 180, 540, 208)
    a(540, 260, 540, 288, dash=True)
    a(180, 340, 300, 378)
    a(540, 340, 420, 378, dash=True)
    a(330, 235, 388, 235)
    arr.append('<path class="sv-link sv-dash" d="M690,474 L708,474 L708,235 L692,235" marker-end="url(#p3h)"/>')
    out = ['<figure class="fig" id="fig3" aria-labelledby="f3-t" aria-describedby="f3-d">',
           '<svg viewBox="0 0 720 510" role="img" aria-labelledby="f3-t f3-d">',
           '<title id="f3-t">Two routes to the same acceleration</title>',
           '<desc id="f3-d">Left column, Document 6\'s route from the conservation laws to the force. Right column, '
           'this page\'s route through the Collapse\'s odds. They meet at the acceleration of a body let go at rest. '
           'Dashed arrows are the steps not yet understood.</desc>',
           '<defs><marker id="p3h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           'orient="auto-start-reverse"><path class="sv-head" d="M0,0 L10,5 L0,10 z"/></marker></defs>',
           '<text class="sv-txt sv-b" x="180" y="34" text-anchor="middle">Document 6 (derived)</text>',
           '<text class="sv-txt sv-b" x="540" y="34" text-anchor="middle">this page (through the Collapse)</text>']
    out += box + arr
    out.append('<text class="sv-txt sv-mut" x="352" y="228" text-anchor="middle">w</text>')
    out.append('</svg>')
    out.append('<figcaption><b>Picture 3.</b> Document 6\'s chain (left) and this page\'s chain (right), meeting at −a. '
               'Solid arrows are carried (3.1 to 3.3, and Document 6); dashed arrows are not yet understood: how an '
               'offset per collapse becomes an acceleration (b2), and which quantity the overlap is and whether it '
               'sets the clock rate (b1, b3). The picture carries nothing.</figcaption>')
    out.append('</figure>')
    return "\n".join(out) + "\n"


def f4(x):
    """P4's clock rate along a line: least in the middle (a chosen smooth profile)."""
    return 1.0 - 0.32 * math.exp(-x * x / (2 * 3.0 * 3.0))


def offset_1d(c, sig):
    sp = sw = sx = 0.0
    for k in range(-60, 61):
        x = c + k * sig / 12.0
        pv = math.exp(-((x - c) ** 2) / (2 * sig * sig))
        wv = 1.0 / f4(x)
        sw += pv * wv
        sx += pv * wv * (x - c)
    return sx / sw


def fig_p4():
    X0, X1 = 60.0, 660.0

    def px(x):
        return X0 + (x + 10.0) / 20.0 * (X1 - X0)
    yf0, yf1 = 40.0, 150.0     # band of the clock-rate curve
    fmin = f4(0.0)

    def pyf(fv):
        return yf0 + (1.0 - fv) / (1.0 - fmin) * (yf1 - yf0)
    pts = " ".join("%.2f,%.2f" % (px(-10 + 20 * k / 300.0), pyf(f4(-10 + 20 * k / 300.0))) for k in range(301))
    sig = 1.3
    ybase = 280.0
    bell = []
    for k in range(-40, 41):
        u = k * 4 * sig / 40.0
        bell.append("%.2f,%.2f" % (u / 20.0 * (X1 - X0), ybase - 70 * math.exp(-u * u / (2 * sig * sig))))
    # keyframes: the wave's centre goes from -8 to +8 and back; the arrow is the exact offset, enlarged
    gain = 60.0
    frames_w, frames_a = [], []
    n = 40
    for k in range(n + 1):
        t = k / n
        c = -8.0 + 16.0 * (2 * t if t <= 0.5 else 2 - 2 * t)
        off = offset_1d(c, sig)
        X = px(c) - X0 - (X1 - X0) / 2.0 + (X1 - X0) / 2.0   # translation of the bell drawn at x = X0
        X = px(c)
        frames_w.append("%.1f%%{transform:translate(%.2fpx,0)}" % (100 * t, X))
        s = gain * off * (X1 - X0) / 20.0 / 100.0   # the arrow is drawn 100 units long
        frames_a.append("%.1f%%{transform:translate(%.2fpx,0) scale(%.4f,1)}" % (100 * t, X, s))
    style = ("@keyframes p4w{%s}@keyframes p4a{%s}.p4w{animation:p4w 9s linear infinite}"
             ".p4a{animation:p4a 9s linear infinite}" % ("".join(frames_w), "".join(frames_a)))
    out = ['<figure class="fig" id="fig4" aria-labelledby="f4-t" aria-describedby="f4-d">',
           '<svg viewBox="0 0 720 340" role="img" aria-labelledby="f4-t f4-d">',
           '<title id="f4-t">A wave crossing the place where the clock rate is least</title>',
           '<desc id="f4-d">Top: the clock rate along a line, least in the middle. Bottom: a wave moving along the '
           'line; the arrow is the offset of the centre of its odds, toward lower clock rate. It shrinks to nothing '
           'where the clock rate is least and turns over past it.</desc>',
           '<defs><marker id="p4h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           'orient="auto-start-reverse"><path class="sv-head" d="M0,0 L10,5 L0,10 z"/></marker></defs>',
           '<polyline class="sv-curve" points="%s"/>' % pts,
           '<text class="sv-txt sv-acc" x="%.1f" y="28">clock rate f along the line (lower is slower)</text>' % (X0),
           '<line class="sv-c0" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (px(0), yf1 + 6, px(0), ybase + 10),
           '<text class="sv-txt sv-mut" x="%.1f" y="%.1f" text-anchor="middle">least clock rate: offset zero</text>' % (px(0), ybase + 50),
           '<line class="sv-axis" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (X0, ybase, X1, ybase),
           '<g class="anim p4w"><polyline class="sv-bell" points="%s"/></g>' % " ".join(bell),
           '<g class="anim p4a"><line class="sv-arrow" x1="0" y1="%.1f" x2="100" y2="%.1f" marker-end="url(#p4h)"/></g>'
           % (ybase + 22, ybase + 22),
           '</svg>',
           '<style>%s</style>' % style,
           '<figcaption><b>Picture 4 (animated).</b> A wave crossing the place where the clock rate is least. The arrow '
           'is the offset of the centre of its odds (3.2 with w = 1/f), computed exactly for the wave drawn and drawn '
           'enlarged: it points toward lower clock rate, shrinks to nothing where the clock rate is least, and turns '
           'over past it. The offset never leaves the wave\'s places (3.2 (iv)), and the acceleration a = C²∇ln f is '
           'zero there (3.6). The profile and the wave are chosen; the picture carries nothing.</figcaption>',
           '</figure>']
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    s1, off1 = fig_p1()
    write("fig_p1.html", s1)
    print("P1 offset (data units):", repr(off1))
    write("fig_p2.html", fig_p2())
    write("fig_p3.html", fig_p3())
    write("fig_p4.html", fig_p4())
