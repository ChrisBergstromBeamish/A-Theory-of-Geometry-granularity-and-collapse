# figs.py: the computed coordinates of the page's pictures (Section 1), filled into the parts by
# build.py. The pictures carry no claim; the forms drawn are those of the statements they name.
#   FIG1_PATH, FIG1_CY, FIG1_KT: a share on two shared lines whose indices differ by d, drawn as
#     sin^2(d w tau / 2) with the drawn rates of the two phasors (one turn in 6 s and in 2 s: the
#     indices in the ratio 1 : 3, so d = 2 in units of the smaller rate); the whole state returns
#     after the slower phasor's turn, 2 pi / w_F on the drawing's scale.
#   FIG3_COS: J_n(theta)/J_n(0) = cos 2 theta on [0, pi/2] (c2).
import math

X0, X1, T = 260.0, 780.0, 12.0  # the time axis: tau from 0 to 12 s of drawing time
Y0, AMP = 250.0, 170.0


def share(t):
    return math.sin(math.pi * t / 3.0) ** 2  # relative turn: 1/2 - 1/6 = 1/3 turn per second


def fig1_path(n=240):
    pts = []
    for i in range(n + 1):
        t = T * i / n
        pts.append("%.1f,%.1f" % (X0 + (X1 - X0) * t / T, Y0 - AMP * share(t)))
    return "M" + " L".join(pts)


def fig1_cy(m=96):
    return ";".join("%.1f" % (Y0 - AMP * share(T * i / m)) for i in range(m + 1))


def fig1_kt(m=96):
    return ";".join("%.4f" % (i / m) for i in range(m + 1))


def fig3_cos(n=60):
    pts = []
    for i in range(n + 1):
        th = (math.pi / 2) * i / n
        pts.append("%.1f,%.1f" % (620 + 160 * i / n, 150 - 70 * math.cos(2 * th)))
    return "M" + " L".join(pts)


def fills():
    return {"FIG1_PATH": fig1_path(), "FIG1_CY": fig1_cy(), "FIG1_KT": fig1_kt(), "FIG3_COS": fig3_cos()}
