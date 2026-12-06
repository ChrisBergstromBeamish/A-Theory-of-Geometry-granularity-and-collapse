"""DERIVE-MOM, script 1: the filter's identities in the general case, checked exactly.

Every check uses exact rational arithmetic (fractions.Fraction) on randomly drawn members of the
class (any finite option set, ANY joint odds -- no product --, any number of bodies N, any number
of distance coordinates d), or sympy on symbols. Nothing is rounded. Run:

    python -I -B -X utf8 check_filter_general.py

Statements checked (numbering of MOMENTUM_GENERAL.md):
  3.2 (i)   mean1 X - mean0 X = Cov0(X, g) / E0[g]           (filtered_mean, every pass share g)
  3.2 (ii)  0/1 filter: Delta_a = -k (m_a - xbar_a), k = rho/(1-rho)
  3.2 (iii) removed options pass with share f: Delta_a = -k_f (m_a - xbar_a)
  3.3 (G)   amounts that depend on the option: X1 - X0 = -kt (XtR - X0) on the energy-scaled odds
  3.3 (I)   amounts the same in every option: X1 - X0 = -k (X_R - X0)
  3.4       M(O) = -k [ S + (sum E) (X0 - O) ^ (X_R - X0) ],  S = sum_a E_a (xbar_a - X0) ^ (m_a - X0)
  3.4 (2)   two bodies, every removed option with both at one place: m_A = m_B, S = 0 (any joint odds)
  3.4 (3)   two bodies, some removed option with them apart: S = E_A (xbar_A - X0) ^ (m_A - m_B)
  3.5       histories: the shift at every moment t with one k; per-option momentum Pi and moment L
  3.7       spin: odds and filter that factor across spaces -> each space's mean moved by its own filter
"""
from fractions import Fraction as F
import itertools
import random

import sympy as sp

random.seed(20261204)
FAIL = []


def check(name, cond):
    if not cond:
        FAIL.append(name)
        print("FAIL", name)


def rnd(lo=-9, hi=9, den=7):
    return F(random.randint(lo, hi), random.randint(1, den))


def vec(d):
    return tuple(rnd() for _ in range(d))


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def smul(c, u):
    return tuple(c * a for a in u)


def zero(d):
    return tuple(F(0) for _ in range(d))


def wedge(u, v):
    """The wedge u ^ v as the antisymmetric array W_ij = u_i v_j - u_j v_i (any d)."""
    d = len(u)
    return tuple(tuple(u[i] * v[j] - u[j] * v[i] for j in range(d)) for i in range(d))


def wadd(A, B):
    return tuple(tuple(a + b for a, b in zip(r, s)) for r, s in zip(A, B))


def wsmul(c, A):
    return tuple(tuple(c * a for a in r) for r in A)


def wzero(d):
    return tuple(tuple(F(0) for _ in range(d)) for _ in range(d))


def mean(P, X, d):
    acc = zero(d)
    for o in P:
        acc = add(acc, smul(P[o], X[o]))
    return acc


def member(nb, d, nopt, removed_frac=0.4, overlap_only=False):
    """A random member: nopt options, each a placement of nb bodies in Q^d, ANY joint odds
    (positive, summing to one, not a product), and a removed set R."""
    places = [vec(d) for _ in range(max(3, nb))]
    opts = []
    for _ in range(nopt):
        opts.append(tuple(random.choice(places) for _ in range(nb)))
    opts = list(dict.fromkeys(opts))  # distinct options
    w = [F(random.randint(1, 20)) for _ in opts]
    s = sum(w)
    P0 = {o: wi / s for o, wi in zip(opts, w)}
    if overlap_only:
        R = {o for o in opts if len(set(o)) < nb}
    else:
        R = {o for o in opts if random.random() < removed_frac}
    return places, opts, P0, R


# ---------------------------------------------------------------- 3.2 (i): every pass share g
for trial in range(300):
    nb = random.randint(1, 5)
    d = random.randint(1, 4)
    _, opts, P0, _ = member(nb, d, 12)
    g = {o: F(random.randint(0, 9), 9) for o in opts}
    Eg = sum(P0[o] * g[o] for o in opts)
    if Eg == 0:
        continue
    P1 = {o: P0[o] * g[o] / Eg for o in opts}
    for a in range(nb):
        X = {o: o[a] for o in opts}
        m0 = mean(P0, X, d)
        m1 = mean(P1, X, d)
        cov = sub(mean(P0, {o: smul(g[o], X[o]) for o in opts}, d), smul(Eg, m0))
        check("3.2(i)", sub(m1, m0) == smul(1 / Eg, cov))
print("3.2 (i)   filtered_mean for every pass share g, any joint odds, N in 1..5, d in 1..4: checked")

# ---------------------------------------------------------------- 3.2 (ii), (iii); 3.3
n_ii = 0
for trial in range(400):
    nb = random.randint(2, 6)
    d = random.randint(1, 4)
    _, opts, P0, R = member(nb, d, 14)
    rho = sum(P0[o] for o in R)
    if not (0 < rho < 1):
        continue
    n_ii += 1
    k = rho / (1 - rho)
    Eg = 1 - rho
    P1 = {o: (P0[o] if o not in R else F(0)) / Eg for o in opts}
    # removed share f in [0, 1): options in R pass with share f
    f = F(random.randint(0, 8), 9)
    gf = {o: (f if o in R else F(1)) for o in opts}
    Egf = sum(P0[o] * gf[o] for o in opts)
    P1f = {o: P0[o] * gf[o] / Egf for o in opts}
    kf = (1 - f) * rho / (1 - (1 - f) * rho)
    E = [F(random.randint(1, 30), random.randint(1, 5)) for _ in range(nb)]  # amounts, same in every option
    sE = sum(E)
    xbar, m, D = [], [], []
    for a in range(nb):
        X = {o: o[a] for o in opts}
        xb = mean(P0, X, d)
        ma = smul(1 / rho, mean({o: P0[o] for o in R}, X, d))
        xbar.append(xb)
        m.append(ma)
        Da = sub(mean(P1, X, d), xb)
        D.append(Da)
        check("3.2(ii)", Da == smul(-k, sub(ma, xb)))
        check("3.2(iii)", sub(mean(P1f, X, d), xb) == smul(-kf, sub(ma, xb)))
    X0 = smul(1 / sE, mean({a: E[a] for a in range(nb)}, {a: xbar[a] for a in range(nb)}, d))
    XR = smul(1 / sE, mean({a: E[a] for a in range(nb)}, {a: m[a] for a in range(nb)}, d))
    X1 = smul(1 / sE, mean({a: E[a] for a in range(nb)}, {a: add(xbar[a], D[a]) for a in range(nb)}, d))
    check("3.3(I)", sub(X1, X0) == smul(-k, sub(XR, X0)))
    # the same through filtered_mean applied to the energy-scaled place Y(o) directly
    Y = {o: smul(1 / sE, mean({a: E[a] for a in range(nb)}, {a: o[a] for a in range(nb)}, d)) for o in opts}
    check("3.3(I) via Y", mean(P1, Y, d) == X1 and mean(P0, Y, d) == X0)
    check("3.3(I) X_R is the mean of Y over R", smul(1 / rho, mean({o: P0[o] for o in R}, Y, d)) == XR)
    # 3.4: the moment about O, about several O
    S = wzero(d)
    for a in range(nb):
        S = wadd(S, wsmul(E[a], wedge(sub(xbar[a], X0), sub(m[a], X0))))
    for _ in range(4):
        O = vec(d)
        M = wzero(d)
        for a in range(nb):
            M = wadd(M, wsmul(E[a], wedge(sub(xbar[a], O), D[a])))
        rhs = wsmul(-k, wadd(S, wsmul(sE, wedge(sub(X0, O), sub(XR, X0)))))
        check("3.4 moment identity", M == rhs)
        # levers from the centres after give the same moment
        Ma = wzero(d)
        for a in range(nb):
            Ma = wadd(Ma, wsmul(E[a], wedge(sub(add(xbar[a], D[a]), O), D[a])))
        check("3.4 levers after", Ma == M)
    # S in its second form
    S2 = wzero(d)
    for a in range(nb):
        S2 = wadd(S2, wsmul(E[a], wedge(xbar[a], m[a])))
    S2 = wadd(S2, wsmul(-sE, wedge(X0, XR)))
    check("3.4 S second form", S2 == S)
print(f"3.2 (ii), (iii); 3.3 (I); 3.4 moment identity: checked on {n_ii} members (N in 2..6, d in 1..4, any joint odds)")

# ---------------------------------------------------------------- 3.3 (G): amounts that depend on the option
n_g = 0
for trial in range(400):
    nb = random.randint(2, 6)
    d = random.randint(1, 4)
    _, opts, P0, R = member(nb, d, 14)
    rho = sum(P0[o] for o in R)
    if not (0 < rho < 1):
        continue
    n_g += 1
    Eo = {o: [F(random.randint(1, 30), random.randint(1, 5)) for _ in range(nb)] for o in opts}
    Dn = {o: sum(Eo[o]) for o in opts}  # the bodies' own amounts in option o
    Nn = {o: mean({a: Eo[o][a] for a in range(nb)}, {a: o[a] for a in range(nb)}, d) for o in opts}
    Eg = 1 - rho
    P1 = {o: (P0[o] if o not in R else F(0)) / Eg for o in opts}
    X0 = smul(1 / sum(P0[o] * Dn[o] for o in opts), mean(P0, Nn, d))
    X1 = smul(1 / sum(P1[o] * Dn[o] for o in opts), mean(P1, Nn, d))
    rt = sum(P0[o] * Dn[o] for o in R) / sum(P0[o] * Dn[o] for o in opts)
    kt = rt / (1 - rt)
    XtR = smul(1 / sum(P0[o] * Dn[o] for o in R), mean({o: P0[o] for o in R}, Nn, d))
    check("3.3(G)", sub(X1, X0) == smul(-kt, sub(XtR, X0)))
    # the same as filtered_mean of Y = N/D under the energy-scaled odds Pt0 = P0 D / E0[D]
    ED = sum(P0[o] * Dn[o] for o in opts)
    Pt0 = {o: P0[o] * Dn[o] / ED for o in opts}
    Yo = {o: smul(1 / Dn[o], Nn[o]) for o in opts}
    g = {o: (F(0) if o in R else F(1)) for o in opts}
    Egt = sum(Pt0[o] * g[o] for o in opts)
    Pt1 = {o: Pt0[o] * g[o] / Egt for o in opts}
    check("3.3(G) energy-scaled odds", mean(Pt0, Yo, d) == X0 and mean(Pt1, Yo, d) == X1)
    # the change of the bodies' own total amount at the event (what A3.1's complete amount must hold elsewhere)
    dD = sum(P1[o] * Dn[o] for o in opts) - sum(P0[o] * Dn[o] for o in opts)
    covD = sum(P0[o] * g[o] * Dn[o] for o in opts) - Eg * sum(P0[o] * Dn[o] for o in opts)
    check("3.3(G) change of the own amounts", dD == covD / Eg)
print(f"3.3 (G) option-dependent amounts (energy-scaled odds): checked on {n_g} members")

# ---------------------------------------------------------------- 3.4 (2), (3): two bodies
n2 = 0
for trial in range(400):
    d = random.randint(2, 4)
    _, opts, P0, R = member(2, d, 12, overlap_only=True)
    rho = sum(P0[o] for o in R)
    if not (0 < rho < 1):
        continue
    n2 += 1
    mA = smul(1 / rho, mean({o: P0[o] for o in R}, {o: o[0] for o in R}, d))
    mB = smul(1 / rho, mean({o: P0[o] for o in R}, {o: o[1] for o in R}, d))
    check("3.4(2) m_A = m_B", mA == mB)
    E = [F(random.randint(1, 30)), F(random.randint(1, 30))]
    xA = mean(P0, {o: o[0] for o in opts}, d)
    xB = mean(P0, {o: o[1] for o in opts}, d)
    X0 = smul(1 / (E[0] + E[1]), add(smul(E[0], xA), smul(E[1], xB)))
    S = wadd(wsmul(E[0], wedge(sub(xA, X0), sub(mA, X0))), wsmul(E[1], wedge(sub(xB, X0), sub(mB, X0))))
    check("3.4(2) S = 0", S == wzero(d))
n3 = 0
for trial in range(400):
    d = random.randint(2, 4)
    _, opts, P0, R = member(2, d, 12)  # a removed set that need not be the coincidences
    rho = sum(P0[o] for o in R)
    if not (0 < rho < 1):
        continue
    n3 += 1
    mA = smul(1 / rho, mean({o: P0[o] for o in R}, {o: o[0] for o in R}, d))
    mB = smul(1 / rho, mean({o: P0[o] for o in R}, {o: o[1] for o in R}, d))
    E = [F(random.randint(1, 30)), F(random.randint(1, 30))]
    xA = mean(P0, {o: o[0] for o in opts}, d)
    xB = mean(P0, {o: o[1] for o in opts}, d)
    X0 = smul(1 / (E[0] + E[1]), add(smul(E[0], xA), smul(E[1], xB)))
    S = wadd(wsmul(E[0], wedge(sub(xA, X0), sub(mA, X0))), wsmul(E[1], wedge(sub(xB, X0), sub(mB, X0))))
    check("3.4(3) two-body S form", S == wsmul(E[0], wedge(sub(xA, X0), sub(mA, mB))))
print(f"3.4 (2) two bodies, removed = coincidences, any joint odds: m_A = m_B and S = 0 on {n2} members")
print(f"3.4 (3) two bodies, any removed set: S = E_A (xbar_A - X0) ^ (m_A - m_B) on {n3} members")

# ---------------------------------------------------------------- 3.4 symbolic, N = 3, d = 3 (generic symbols)
k, r = sp.symbols("k r")
d = 3
N = 3
Es = sp.symbols("E1:4", positive=True)
xb = [sp.Matrix(sp.symbols(f"xb{a}_1:4")) for a in range(N)]
mm = [sp.Matrix(sp.symbols(f"m{a}_1:4")) for a in range(N)]
O = sp.Matrix(sp.symbols("O1:4"))
sE = sum(Es)
X0s = sum((Es[a] * xb[a] for a in range(N)), sp.zeros(3, 1)) / sE
XRs = sum((Es[a] * mm[a] for a in range(N)), sp.zeros(3, 1)) / sE
Dl = [-k * (mm[a] - xb[a]) for a in range(N)]
Ms = sum((Es[a] * (xb[a] - O).cross(Dl[a]) for a in range(N)), sp.zeros(3, 1))
Ss = sum((Es[a] * (xb[a] - X0s).cross(mm[a] - X0s) for a in range(N)), sp.zeros(3, 1))
rhs = -k * (Ss + sE * (X0s - O).cross(XRs - X0s))
check("3.4 symbolic N=3 d=3", sp.simplify(Ms - rhs) == sp.zeros(3, 1))
print("3.4 symbolic identity, N = 3, d = 3, every symbol free: checked")

# ---------------------------------------------------------------- 3.5: histories (options are whole histories)
t = sp.symbols("t", real=True)
n5 = 0
for trial in range(60):
    nb = random.randint(2, 4)
    d = random.randint(1, 3)
    nh = random.randint(4, 8)
    # each history: each body's place a polynomial in t of degree <= 3 with rational coefficients
    H = []
    for _ in range(nh):
        H.append([sp.Matrix([sum(sp.Rational(random.randint(-9, 9), random.randint(1, 5)) * t**p for p in range(4))
                             for _ in range(d)]) for _ in range(nb)])
    w = [random.randint(1, 9) for _ in range(nh)]
    P0 = [sp.Rational(wi, sum(w)) for wi in w]
    Rset = [h for h in range(nh) if random.random() < 0.4]
    rho = sum(P0[h] for h in Rset)
    if not (0 < rho < 1):
        continue
    n5 += 1
    kk = rho / (1 - rho)
    P1 = [(P0[h] if h not in Rset else 0) / (1 - rho) for h in range(nh)]
    E = [sp.Rational(random.randint(1, 20), random.randint(1, 4)) for _ in range(nb)]
    Cs = sp.symbols("C", positive=True)
    sE = sum(E)
    xbar = [sum((P0[h] * H[h][a] for h in range(nh)), sp.zeros(d, 1)) for a in range(nb)]
    ma = [sum((P0[h] * H[h][a] for h in Rset), sp.zeros(d, 1)) / rho for a in range(nb)]
    x1 = [sum((P1[h] * H[h][a] for h in range(nh)), sp.zeros(d, 1)) for a in range(nb)]
    for a in range(nb):
        check("3.5 shift at every t", sp.expand(x1[a] - xbar[a] + kk * (ma[a] - xbar[a])) == sp.zeros(d, 1))
    X0t = sum((E[a] * xbar[a] for a in range(nb)), sp.zeros(d, 1)) / sE
    XRt = sum((E[a] * ma[a] for a in range(nb)), sp.zeros(d, 1)) / sE
    # per-option momentum Pi(h, t) = sum_a E_a v_a / C^2
    Pi = [sum((E[a] * H[h][a].diff(t) for a in range(nb)), sp.zeros(d, 1)) / Cs**2 for h in range(nh)]
    Pi0 = sum((P0[h] * Pi[h] for h in range(nh)), sp.zeros(d, 1))
    Pi1 = sum((P1[h] * Pi[h] for h in range(nh)), sp.zeros(d, 1))
    PiR = sum((P0[h] * Pi[h] for h in Rset), sp.zeros(d, 1)) / rho
    check("3.5 Pi", sp.simplify(Pi1 - Pi0 + kk * (PiR - Pi0)) == sp.zeros(d, 1))
    check("3.5 Pi via centres", sp.simplify(Pi1 - Pi0 + kk * sE / Cs**2 * (XRt - X0t).diff(t)) == sp.zeros(d, 1))
    if d >= 2:
        # per-option moment L(O, h, t) = sum_a E_a (x_a - O) ^ v_a / C^2, as its (0,1) component and full array
        Ov = sp.Matrix(sp.symbols(f"O1:{d+1}"))

        def Lh(h):
            Wm = sp.zeros(d, d)
            for a in range(nb):
                u = H[h][a] - Ov
                v = H[h][a].diff(t)
                Wm += E[a] * (u * v.T - v * u.T)
            return Wm / Cs**2
        Ls = [Lh(h) for h in range(nh)]
        L0 = sum((P0[h] * Ls[h] for h in range(nh)), sp.zeros(d, d))
        L1 = sum((P1[h] * Ls[h] for h in range(nh)), sp.zeros(d, d))
        LR = sum((P0[h] * Ls[h] for h in Rset), sp.zeros(d, d)) / rho
        check("3.5 L", sp.simplify(L1 - L0 + kk * (LR - L0)) == sp.zeros(d, d))
        # L(O) = L(0) - O ^ Pi: so L_R(O) - L0(O) = (L_R(0) - L0(0)) - O ^ (Pi_R - Pi0)
        sub0 = {s: 0 for s in Ov}
        dL0 = (LR - L0).subs(sub0)
        dPi = PiR - Pi0
        Owedge = Ov * dPi.T - dPi * Ov.T
        check("3.5 L decomposition", sp.simplify((LR - L0) - (dL0 - Owedge)) == sp.zeros(d, d))
print(f"3.5 histories (degree <= 3 polynomials in t): shift at every t, Pi, L and its decomposition on {n5} members")

# ---------------------------------------------------------------- 3.7: spin, odds and filter that factor across spaces
n7 = 0
for trial in range(200):
    nM, nS = random.randint(2, 5), random.randint(2, 4)
    pM = [F(random.randint(1, 9)) for _ in range(nM)]
    pS = [F(random.randint(1, 9)) for _ in range(nS)]
    pM = [x / sum(pM) for x in pM]
    pS = [x / sum(pS) for x in pS]
    gM = [F(random.randint(0, 1)) for _ in range(nM)]
    gS = [F(random.randint(0, 1)) for _ in range(nS)]
    if sum(p * g for p, g in zip(pM, gM)) == 0 or sum(p * g for p, g in zip(pS, gS)) == 0:
        continue
    n7 += 1
    Sv = [vec(3) for _ in range(nS)]
    Lv = [vec(3) for _ in range(nM)]
    joint = {(i, j): pM[i] * pS[j] for i in range(nM) for j in range(nS)}
    g = {(i, j): gM[i] * gS[j] for i in range(nM) for j in range(nS)}
    Eg = sum(joint[o] * g[o] for o in joint)
    P1 = {o: joint[o] * g[o] / Eg for o in joint}
    meanS1 = mean(P1, {o: Sv[o[1]] for o in joint}, 3)
    onlyS = smul(1 / sum(p * gg for p, gg in zip(pS, gS)), mean({j: pS[j] * gS[j] for j in range(nS)}, {j: Sv[j] for j in range(nS)}, 3))
    check("3.7 spin mean moved only by K_S's own filter", meanS1 == onlyS)
    meanL1 = mean(P1, {o: Lv[o[0]] for o in joint}, 3)
    onlyM = smul(1 / sum(p * gg for p, gg in zip(pM, gM)), mean({i: pM[i] * gM[i] for i in range(nM)}, {i: Lv[i] for i in range(nM)}, 3))
    check("3.7 orbital mean moved only by M3,1's own filter", meanL1 == onlyM)
print(f"3.7 spin: with odds and pass shares that factor across the spaces, each mean moved by its own filter ({n7} members)")

print()
print("ALL CHECKS PASS" if not FAIL else f"FAILURES: {sorted(set(FAIL))}")
