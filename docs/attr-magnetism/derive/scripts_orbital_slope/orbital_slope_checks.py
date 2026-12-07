# orbital_slope_checks.py: the checks of DERIVE-ORBITAL-SLOPE (row R592, attr-magnetism C3's orbital case).
# Not load bearing: the derivation is algebra and one derivative; this script recomputes it.
#   Part A (sympy, exact): -grad_B H = (q/2)(X - O) x V at every setting B, every speed, every place,
#           every origin O; V = dH/dp; pi = gamma M V; the Legendre step from L = -E* sqrt(1 - V^2/C^2)
#           - J_Q Omega + J_Q a.V - Uc; the slope referred to E/C^2 has factor 1 at every speed.
#   Part B (mpmath, 50 digits): the same at random points; a closed orbit's mean of (X - O) x V does
#           not depend on O (the trapezoid sum of a smooth periodic integrand, 2000 points).
# Run: python -I -B -X utf8 orbital_slope_checks.py   (output: orbital_slope_checks_output.txt beside it)
import os
import sympy as sp
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "orbital_slope_checks_output.txt")
LINES = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


say("DERIVE-ORBITAL-SLOPE checks")
C, Es = sp.symbols("C E_star", positive=True)
q, W0 = sp.symbols("q W0", real=True)
X = sp.Matrix(sp.symbols("X1 X2 X3", real=True))
O = sp.Matrix(sp.symbols("O1 O2 O3", real=True))
p = sp.Matrix(sp.symbols("p1 p2 p3", real=True))
B = sp.Matrix(sp.symbols("B1 B2 B3", real=True))
Y = X - O
pi = p - (q / 2) * B.cross(Y)                    # kinetic momentum: p - J_Q a, J_Q a = (q/2) B x (X - O)
E = sp.sqrt(Es ** 2 + C ** 2 * (pi.T * pi)[0])
H = E + W0                                       # W0: every setting-independent entry (J_Q Omega + Uc)
grad = sp.Matrix([sp.diff(H, b) for b in B])
V = sp.Matrix([sp.diff(H, pk) for pk in p])     # V = dH/dp
A1 = sp.simplify(V - C ** 2 * pi / E)
say("A1. V = dH/dp = C^2 pi / E:", A1 == sp.zeros(3, 1))
A2 = sp.simplify(-grad - (q / 2) * Y.cross(V))
say("A2. -grad_B H = (q/2)(X - O) x V at every B, X, O, p:", A2 == sp.zeros(3, 1))
v2 = sp.simplify((V.T * V)[0])
gam = 1 / sp.sqrt(1 - v2 / C ** 2)
A3 = sp.simplify(sp.simplify(gam) - E / Es)
say("A3. 1/sqrt(1 - V^2/C^2) = E/E*, so E = gamma E* and pi = gamma (E*/C^2) V:", A3 == 0,
    sp.simplify(pi - (E / C ** 2) * V) == sp.zeros(3, 1))
A4 = sp.simplify(-grad - (q * C ** 2 / (2 * E)) * Y.cross(pi))
say("A4. -grad_B H = (q C^2 / (2E)) (X - O) x pi = (q / (2 gamma M_I)) L_O, L_O = (X - O) x pi:", A4 == sp.zeros(3, 1))
v2s = sp.symbols("v2s", nonnegative=True)
ratio_rest = sp.simplify((q * C ** 2 / (2 * E)) / (q / (2 * Es / C ** 2)))   # referred to M_I = E*/C^2
say("A5. the factor referred to the rest amount E*/C^2 is E*/E = 1/gamma:", sp.simplify(ratio_rest - Es / E) == 0,
    "; referred to the moving amount E/C^2 it is 1:", sp.simplify((q * C ** 2 / (2 * E)) / (q / (2 * E / C ** 2))) == 1)
# the Legendre step (IP3 with P7): L = -E* sqrt(1 - V^2/C^2) - Wc + J_Q a.V ; p = dL/dV ; H = p.V - L
Vs = sp.Matrix(sp.symbols("V1 V2 V3", real=True))
Ja = (q / 2) * B.cross(Y)
Lag = -Es * sp.sqrt(1 - (Vs.T * Vs)[0] / C ** 2) - W0 + (Ja.T * Vs)[0]
pL = sp.Matrix([sp.diff(Lag, v) for v in Vs])
HL = sp.simplify((pL.T * Vs)[0] - Lag)
piL = pL - Ja
EL = sp.sqrt(Es ** 2 + C ** 2 * (piL.T * piL)[0])
# general check: put V = C w (|w| < 1); both sides equal E*/sqrt(1 - |w|^2)
w1, w2, w3 = sp.symbols("w1 w2 w3", real=True)
subsV = {Vs[0]: C * w1, Vs[1]: C * w2, Vs[2]: C * w3}
wsq = w1 ** 2 + w2 ** 2 + w3 ** 2
h_left = sp.simplify((HL - W0).subs(subsV))
pi_sq = sp.simplify((piL.T * piL)[0].subs(subsV))
h_right_sq = sp.simplify(Es ** 2 + C ** 2 * pi_sq)
say("A6. Legendre: p = dL/dV gives H - W0 = E*/sqrt(1 - V^2/C^2) for every V:",
    sp.simplify(h_left - Es / sp.sqrt(1 - wsq)) == 0,
    "; and E*^2 + C^2 |p - J_Q a|^2 = E*^2/(1 - V^2/C^2), so H = sqrt(E*^2 + C^2 |p - J_Q a|^2) + W0:",
    sp.simplify(h_right_sq - Es ** 2 / (1 - wsq)) == 0)
# the limit at low speed (a limit, exact): (q C^2/(2E)) / (q/(2 E*/C^2)) -> 1 as V -> 0
lim = sp.limit(1 / (1 / sp.sqrt(1 - v2s / C ** 2)), v2s, 0)
say("A7. the factor E*/E = sqrt(1 - V^2/C^2) tends to", lim, "as V -> 0 (the page's low-speed form is this limit)")

# Part B
mp.mp.dps = 50
import random
random.seed(5)


def r():
    return mp.mpf(random.randint(-900, 900)) / 1000


Cn, Esn, qn = mp.mpf(2), mp.mpf("1.3"), mp.mpf("0.8")


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def Hn(Bv, Xv, Ov, pv):
    Yv = [x - o for x, o in zip(Xv, Ov)]
    c = cross(Bv, Yv)
    piv = [pk - qn / 2 * ck for pk, ck in zip(pv, c)]
    return mp.sqrt(Esn ** 2 + Cn ** 2 * sum(x * x for x in piv))


worst = mp.mpf(0)
for trial in range(5):
    Bv, Xv, Ov, pv = [r() for _ in range(3)], [r() for _ in range(3)], [r() for _ in range(3)], [3 * r() for _ in range(3)]
    Yv = [x - o for x, o in zip(Xv, Ov)]
    c = cross(Bv, Yv)
    piv = [pk - qn / 2 * ck for pk, ck in zip(pv, c)]
    En = Hn(Bv, Xv, Ov, pv)
    Vv = [Cn ** 2 * x / En for x in piv]
    pred = [qn / 2 * x for x in cross(Yv, Vv)]
    for k in range(3):
        f = lambda t: Hn([Bv[i] + (t if i == k else 0) for i in range(3)], Xv, Ov, pv)
        dk = mp.diff(f, 0)
        worst = max(worst, abs(-dk - pred[k]))
    assert sum(x * x for x in Vv) < Cn ** 2
say("B1. five random points (50 digits): largest |-dH/dB_k - ((q/2)(X - O) x V)_k| =", mp.nstr(worst, 5))

# B2. a closed orbit (an ellipse traversed at varying speed) and two origins
Np = 2000
T = 2 * mp.pi


def Xo(t):
    return [mp.mpf("0.7") * mp.cos(t) + mp.mpf("0.1"), mp.mpf("0.4") * mp.sin(t) - mp.mpf("0.2"), mp.mpf("0.05") * mp.sin(2 * t)]


def Vo(t):
    return [mp.mpf("-0.7") * mp.sin(t), mp.mpf("0.4") * mp.cos(t), mp.mpf("0.1") * mp.cos(2 * t)]


def mean_moment(Ov):
    acc = [mp.mpf(0)] * 3
    for i in range(Np):
        t = T * i / Np
        Yv = [x - o for x, o in zip(Xo(t), Ov)]
        m = cross(Yv, Vo(t))
        acc = [a + b for a, b in zip(acc, m)]
    return [qn / 2 * a / Np for a in acc]


m1 = mean_moment([0, 0, 0])
m2 = mean_moment([mp.mpf("0.3"), mp.mpf("-0.8"), mp.mpf("0.5")])
say("B2. closed orbit: mean of (q/2)(X - O) x V for O = 0:", [mp.nstr(x, 20) for x in m1])
say("    for O = (0.3, -0.8, 0.5):", [mp.nstr(x, 20) for x in m2], "; largest difference:",
    mp.nstr(max(abs(a - b) for a, b in zip(m1, m2)), 5))
say("    (exact value of the z component, (q/2)(0.7)(0.4) = ", mp.nstr(qn / 2 * mp.mpf("0.7") * mp.mpf("0.4"), 20), ")")

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")
