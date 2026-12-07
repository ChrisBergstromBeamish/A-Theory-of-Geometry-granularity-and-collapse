"""CHECK-KEPT-READINGS: the checker's own recomputation (exact arithmetic, sympy / fractions).

Written by the independent checker of DERIVE-KEPT-READINGS. Not the deriver's script.
Run: python -I -B -X utf8 check_kept_readings.py  (output beside it, check_kept_readings.out.txt)

Each check prints PASS or FAIL with what it shows. Checks marked FINDING show a place where
the derivation's wording says more (or less) than its mathematics carries.
"""
import itertools
import random
from fractions import Fraction as Fr
import sympy as sp

OUT = []
NPASS = 0
NFAIL = 0


def report(tag, ok, text):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    OUT.append(("PASS " if ok else "FAIL ") + tag + " " + text)


random.seed(20261206)

# ---------------------------------------------------------------------------
# K1 (i) and (ii): readings of the turns of a D-torus, J(gamma_k) = sum k_i J_i.
# ---------------------------------------------------------------------------
s = sp.Integer(1)  # the unit; every statement below is homogeneous in s


def is_whole(x):
    return sp.Rational(x).q == 1


# K1 (i) <=: whole basis readings give whole readings on every turn (random k, D = 1..6)
ok = True
for D in range(1, 7):
    for _ in range(200):
        J = [sp.Integer(random.randint(-9, 9)) for _ in range(D)]
        k = [random.randint(-9, 9) for _ in range(D)]
        if not is_whole(sum(ki * Ji for ki, Ji in zip(k, J))):
            ok = False
report("K1i", ok, "whole basis readings give a whole reading on every turn k in Z^D (D = 1..6, 1200 random k)")

# K1 (ii), rank r < D: the kernel of the tested turns' map has dimension exactly D - r,
# and a non-whole basic reading passes every tested turn.
ok = True
cases = 0
for D in range(2, 7):
    for r in range(1, D):
        for _ in range(20):
            G = sp.Matrix([[random.randint(-4, 4) for _ in range(D)] for _ in range(r)])
            if G.rank() != r:
                continue
            ker = G.nullspace()
            if len(ker) != D - r:
                ok = False
            v = ker[0]
            # find a coordinate where v is nonzero; scale so that coordinate is 1/2
            i = next(j for j in range(D) if v[j] != 0)
            Jv = v * sp.Rational(1, 2) / v[i]
            if not all(x == 0 for x in G * Jv):
                ok = False
            if is_whole(Jv[i]):
                ok = False
            cases += 1
report("K1ii-a", ok, f"rank r < D: kernel dimension is exactly D - r and a basic reading 1/2 passes every tested turn ({cases} random cases, D = 2..6)")

# K1 (ii), full rank, index N > 1: a point of the dual lattice outside Z^D passes every tested turn.
ok = True
cases = 0
for D in range(2, 6):
    for _ in range(40):
        G = sp.Matrix([[random.randint(-3, 3) for _ in range(D)] for _ in range(D)])
        det = G.det()
        if det == 0 or abs(det) == 1:
            continue
        # dual lattice: x with G x in Z^D; columns of G^{-1} are dual basis vectors
        Ginv = G.inv()
        found = False
        for c in range(D):
            x = Ginv[:, c]
            if not all(is_whole(t) for t in x):
                # x passes every tested turn: G x = e_c, whole
                gx = G * x
                if all(is_whole(t) for t in gx):
                    found = True
                    break
        if not found:
            ok = False
        cases += 1
report("K1ii-b", ok, f"full rank, index |det| > 1: a dual-lattice reading outside Z^D passes every tested turn ({cases} random cases, D = 2..5)")

# the two examples of the derivation
Jx = sp.Matrix([sp.Rational(1, 2), sp.Rational(1, 2)])
report("K1ii-c", (sp.Matrix([[1, 1], [1, -1]]) * Jx) == sp.Matrix([1, 0]),
       "Gamma = {(1,1),(1,-1)} passes J = (1/2, 1/2): readings (1, 0); Gamma = {2 e1} passes J1 = 1/2: 2*(1/2) = 1")

# D-JOINT is the test of the one joint turn (1,...,1): K1 (ii) with r = 1
D = 3
G = sp.Matrix([[1, 1, 1]])
J = sp.Matrix([sp.Rational(1, 3), sp.Rational(1, 3), sp.Rational(1, 3)])
report("K1-DJOINT", (G * J)[0] == 1 and not is_whole(J[0]),
       "testing only the joint turn (1,1,1) (the D-JOINT reading of TRIP-DOMAIN) passes J = (1/3,1/3,1/3): each basic reading fractional, the joint reading whole")

# ---------------------------------------------------------------------------
# K2: whole-coefficient readings, k < D, never separate the admitted whole points;
# and this holds under EVERY tested set Gamma (s Z^D lies inside s <Gamma>*).
# ---------------------------------------------------------------------------
ok = True
cases = 0
for D in range(2, 7):
    for k in range(1, D):
        for _ in range(30):
            M = sp.Matrix([[random.randint(-5, 5) for _ in range(D)] for _ in range(k)])
            ker = M.nullspace()
            v = ker[0]
            den = sp.ilcm(*[sp.Rational(t).q for t in v])
            v = v * den
            nz = [int(t) for t in v if t != 0]
            g = sp.igcd(*nz) if len(nz) > 1 else abs(nz[0])
            v = v / g
            Nn = max(abs(int(t)) for t in v) + 1
            n = sp.Matrix([Nn] * D)
            m = n + v
            if not (all(t >= 0 for t in m) and m != n and M * n == M * m):
                ok = False
            cases += 1
report("K2-whole", ok, f"k < D whole-coefficient readings: two different non-negative whole points with equal readings ({cases} random integer matrices, D = 2..6)")

# FINDING: with real coefficients one additive reading CAN separate every admitted point.
# On K_S's Form (omega^2 = v^2 l(l+2)/r^2, GEO-X-16), modes l = 1 and l = 2 have omega
# proportional to sqrt(3) and sqrt(8). The energy E = sqrt(3) n1 + sqrt(8) n2 (in units of
# s v / r) adds over parts and is injective on Z^2.
a, b = sp.symbols('a b', integer=True)
ratio = sp.sqrt(3) / sp.sqrt(8)
mp = sp.minimal_polynomial(ratio, sp.Symbol('x'))
irr = sp.degree(mp) == 2  # sqrt(3/8) is irrational, so n1 sqrt3 + n2 sqrt8 = 0 forces n1 = n2 = 0
# exhaustive exact test on a box, in integer arithmetic:
# d1 sqrt3 + d2 sqrt8 = 0 needs d1, d2 of opposite signs (or both 0) and 3 d1^2 = 8 d2^2.
inj = True
for d1 in range(-24, 25):
    for d2 in range(-24, 25):
        if (d1, d2) == (0, 0):
            continue
        if d1 * d2 <= 0 and 3 * d1 * d1 == 8 * d2 * d2:
            inj = False
report("K2-real-FINDING", irr and inj,
       "with REAL coefficients one additive reading separates: on K_S's Form, E = sqrt3 n1 + sqrt8 n2 (modes l = 1, 2) is injective on Z^2 (minimal polynomial of sqrt(3/8) is "
       + str(mp) + "; exact test on n in 0..24 squared). So K2 needs whole (or rational) coefficients.")

# with whole multiples of one frequency (K_F: omega_n = n omega_1) the energy does not separate
report("K2-KF", (1 * 2 + 2 * 0) == (1 * 0 + 2 * 1),
       "on K_F (omega_n = n omega_1) the energy omega_1 (1*I1 + 2*I2) does not separate (I1, I2) = (2, 0) from (0, 1): K2 applies there")

# K2 holds under every trip domain: Z^D is inside the dual of every subgroup of Z^D
ok = True
for D in range(2, 6):
    for _ in range(30):
        r = random.randint(1, D)
        G = sp.Matrix([[random.randint(-4, 4) for _ in range(D)] for _ in range(r)])
        x = sp.Matrix([random.randint(-6, 6) for _ in range(D)])
        if not all(is_whole(t) for t in G * x):
            ok = False
report("K2-every-domain", ok, "every whole point of Z^D passes every tested set Gamma (Z^D inside <Gamma>*), so K2's two points are admitted under D-SPACE, D-JOINT or any other trip domain")

# ---------------------------------------------------------------------------
# K_S: separation of variables on S^3, z = (cos eta e^{i alpha}, sin eta e^{i beta})
# Delta f = (1/(sin cos)) d_eta (sin cos d_eta f) + (1/cos^2) d_alpha^2 f + (1/sin^2) d_beta^2 f
# f = e^{i(p alpha + q beta)} cos^{|p|} sin^{|q|} P_k^{(|q|,|p|)}(cos 2 eta)? test both orders.
# ---------------------------------------------------------------------------
eta = sp.Symbol('eta', positive=True)


cS, sS = sp.symbols('c s')  # c = cos eta, s = sin eta, with s^2 + c^2 = 1


def d_eta(g):
    # d/d eta of g(c, s): dc/deta = -s, ds/deta = c
    return -sS * sp.diff(g, cS) + cS * sp.diff(g, sS)


def test_order(order):
    allok = True
    for P in range(0, 4):
        for Q in range(0, 4):
            for k in range(0, 4):
                al, be = (Q, P) if order == 'qp' else (P, Q)
                u = sp.Symbol('u')
                Jp = sp.expand(sp.jacobi(k, al, be, u)).subs(u, cS**2 - sS**2)  # cos 2 eta = c^2 - s^2
                F = sp.expand(cS**P * sS**Q * Jp)
                l = P + Q + 2 * k
                # (c^2 s^2) * [ (1/(s c)) d(s c dF) - P^2 F/c^2 - Q^2 F/s^2 + l(l+2) F ], a polynomial
                num = sp.expand(cS * sS * d_eta(sS * cS * d_eta(F)) - P**2 * sS**2 * F - Q**2 * cS**2 * F
                                + l * (l + 2) * cS**2 * sS**2 * F)
                rem = sp.reduced(num, [sS**2 + cS**2 - 1], sS, cS)[1]
                if sp.expand(rem) != 0:
                    allok = False
    return allok


ok_qp = test_order('qp')
ok_pq = test_order('pq')
report("KS-H4", ok_qp or ok_pq,
       f"on S^3 the waves e^(i(p alpha + q beta)) cos^|p| sin^|q| P_k^(a,b)(cos 2 eta) solve Delta f = -l(l+2) f, l = |p|+|q|+2k, for |p|,|q| <= 3, k <= 3 (Jacobi order (|q|,|p|): {ok_qp}; (|p|,|q|): {ok_pq})")

# eigenspace sizes and the bijection (p, q, k) <-> (j, m, m')
ok = True
for l in range(0, 13):
    trip = [(p, q, (l - abs(p) - abs(q)) // 2) for p in range(-l, l + 1) for q in range(-l, l + 1)
            if abs(p) + abs(q) <= l and (l - abs(p) - abs(q)) % 2 == 0]
    if len(trip) != (l + 1)**2:
        ok = False
    j = Fr(l, 2)
    ms = [j - t for t in range(0, l + 1)]
    image = set()
    for m in ms:
        for mp_ in ms:
            p_, q_ = m + mp_, m - mp_
            if p_.denominator != 1 or q_.denominator != 1:
                ok = False
            kk = j - max(abs(m), abs(mp_))
            if kk.denominator != 1 or kk < 0:
                ok = False
            image.add((int(p_), int(q_), int(kk)))
    if image != set(trip):
        ok = False
report("KS-H3", ok, "for 2j = l = 0..12 the labels (p, q, k) with |p|+|q|+2k = l number (l+1)^2 and are in bijection with (j, m, m') by p = m+m', q = m-m', k = j - max(|m|,|m'|)")

# ---------------------------------------------------------------------------
# K_Q value plane: D1, D2, D3
# ---------------------------------------------------------------------------
x, y, px, py, mu, Om = sp.symbols('x y p_x p_y mu Omega', real=True)
H = (px**2 + py**2) / (2 * mu) + mu * Om**2 * (x**2 + y**2) / 2
Jc = x * py - y * px
HD = H.subs({y: -y, py: -py}, simultaneous=True)
JD = Jc.subs({y: -y, py: -py}, simultaneous=True)
HT = H.subs({px: -px, py: -py}, simultaneous=True)
JT = Jc.subs({px: -px, py: -py}, simultaneous=True)
report("D1D2", sp.simplify(HD - H) == 0 and sp.simplify(JD + Jc) == 0 and sp.simplify(HT - H) == 0 and sp.simplify(JT + Jc) == 0,
       "the reflection D(x,y) = (x,-y) and the reversal P -> -P each keep H and send J = det(X,P) to -J")
lhs = H / Om - Jc
rhs = ((px + mu * Om * y)**2 + (py - mu * Om * x)**2) / (2 * mu * Om)
report("D3", sp.simplify(lhs - rhs) == 0, "H/Omega - J = |P - mu Omega (-y, x)|^2 / (2 mu Omega) (so J <= H/Omega)")

# ---------------------------------------------------------------------------
# F1: the catalogue partner (every quark line reversed; P15 IMPORT as constraint) keeps
# A3 item 5's totals (charge, signed baryon number) exactly when BOTH are zero.
# ---------------------------------------------------------------------------
QQ = {'u': Fr(2, 3), 'd': Fr(-1, 3), 's': Fr(-1, 3), 'c': Fr(2, 3), 'b': Fr(-1, 3)}
SS = {'s': -1}
CC = {'c': 1}
BB = {'b': -1}


def totals(lines):
    Q = Fr(0); B = Fr(0); S = 0; C = 0; Bp = 0
    for ln in lines:
        anti = ln.endswith('~')
        f = ln[0]
        sg = -1 if anti else 1
        Q += sg * QQ[f]; B += sg * Fr(1, 3)
        S += sg * SS.get(f, 0); C += sg * CC.get(f, 0); Bp += sg * BB.get(f, 0)
    return Q, B, S, C, Bp


def partner(lines):
    return [ln[:-1] if ln.endswith('~') else ln + '~' for ln in lines]


wholes = {
    'K0 (d sbar)': ['d', 's~'], 'D0 (c ubar)': ['c', 'u~'], 'B0 (d bbar)': ['d', 'b~'], 'Bs0 (s bbar)': ['s', 'b~'],
    'n (udd)': ['u', 'd', 'd'], 'Lambda (uds)': ['u', 'd', 's'], 'Xi0 (uss)': ['u', 's', 's'],
    'K+ (u sbar)': ['u', 's~'], 'p (uud)': ['u', 'u', 'd'],
}
ok = True
lines_out = []
for name, ls in wholes.items():
    Q, B, S, C, Bp = totals(ls)
    Q2, B2, S2, C2, Bp2 = totals(partner(ls))
    kept = (Q == Q2 and B == B2)
    expect = (Q == 0 and B == 0)
    if kept != expect:
        ok = False
    lines_out.append(f"{name}: Q {Q}, B {B}; partner Q {Q2}, B {B2}; A3 item 5 kept: {kept}")
report("F1-B-FINDING", ok,
       "the turn into the catalogue partner keeps A3 item 5's totals exactly when Q = 0 AND B = 0: allowed for K0, D0, B0, Bs0; excluded for the neutral baryons n, Lambda, Xi0 (B 1 -> -1) as for K+ and p | "
       + " ; ".join(lines_out))

# F1 (ii): the reflection of K_F's interval
xi, L = sp.symbols('xi L', positive=True)
ok = True
for n in range(1, 13):
    lhs = sp.sin(sp.expand(n * sp.pi * (L - xi) / L))
    rhs = (-1)**(n + 1) * sp.sin(n * sp.pi * xi / L)
    if sp.simplify(lhs - rhs) != 0:
        ok = False
for m in range(1, 13):
    for n in range(1, 13):
        em, en = (-1)**(m + 1), (-1)**(n + 1)
        if em**n * en**m != (-1)**(m + n):
            ok = False
report("F1-KF", ok, "sin(n pi (L - xi)/L) = (-1)^(n+1) sin(n pi xi/L) for n = 1..12, and eps_m^n eps_n^m = (-1)^(m+n) for m, n = 1..12")

# F3: the converse of 'exactly when' fails: z -> r z (r > 0, r != 1) is not the identity yet keeps
# the sign of every witness T_mn = z_m^n conj(z_n)^m and of every circulation.
r = sp.Rational(3, 2)
zs = [sp.Rational(1, 2) + sp.I * sp.Rational(1, 3), -sp.Rational(2, 5) + sp.I / 7, sp.Rational(5, 9) - sp.I * sp.Rational(1, 4)]
ok = True
for m in range(1, 4):
    for n in range(1, 4):
        if m == n:
            continue
        T = zs[m - 1]**n * sp.conjugate(zs[n - 1])**m
        Tr = (r * zs[m - 1])**n * sp.conjugate(r * zs[n - 1])**m
        if sp.simplify(Tr - r**(m + n) * T) != 0:
            ok = False
report("F3-converse", ok, "z -> (3/2) z multiplies every T_mn by (3/2)^(m+n) > 0 and every J by (3/2)^2 > 0: every sign kept, the map not the identity; so 'keeps S, C, B' only if the part on K_F is the identity' is not derived")

# F3 / P21: channels that create or remove a quark line pair (catalogue content, IMPORT as constraint)
Kst = ['u', 's~']; dau = ['d', 's~'] + ['u', 'd~']
S0 = totals(Kst)[2]; S1 = totals(dau)[2]
pi0 = ['u', 'u~']
report("F3-P21-FINDING", S0 == S1 and sorted(Kst) != sorted(dau) and totals(pi0)[2] == 0,
       f"K*+ (u sbar) -> K0 pi+ keeps S ({S0} -> {S1}) while its lines change from {Kst} to {dau} (a d dbar pair added); pi0 -> gamma gamma (CL3, OBSERVED) removes every line: if each quark line occupies K_F, the part on K_F is not the identity in these channels, so P21 cannot carry OPL-0105 there")

# ---------------------------------------------------------------------------
# V2: what free motion keeps (D = 3, frequencies n omega, n = 1, 2, 3): rank of the invariants = 2D - 1
# ---------------------------------------------------------------------------
X = sp.symbols('x1:4', real=True); Y = sp.symbols('y1:4', real=True)
Z = [X[i] + sp.I * Y[i] for i in range(3)]
inv = [sp.expand(Z[i] * sp.conjugate(Z[i])) for i in range(3)]
for (m, n) in [(1, 2), (1, 3), (2, 3)]:
    T = sp.expand(Z[m - 1]**n * sp.conjugate(Z[n - 1])**m)
    inv += [sp.re(T), sp.im(T)]
vars_ = list(X) + list(Y)
Jm = sp.Matrix([[sp.diff(f, v) for v in vars_] for f in inv])
pt = {X[0]: sp.Rational(1, 2), X[1]: sp.Rational(-1, 3), X[2]: sp.Rational(2, 7), Y[0]: sp.Rational(1, 5), Y[1]: sp.Rational(3, 4), Y[2]: sp.Rational(-2, 9)}
rk = Jm.subs(pt).rank()
# and every invariant is constant along z_n -> z_n e^{-i n w t}
w, t = sp.symbols('w t', real=True)
ok = True
for (m, n) in [(1, 2), (1, 3), (2, 3)]:
    zm, zn = sp.Symbol('zm'), sp.Symbol('zn')
    Tt = (zm * sp.exp(-sp.I * m * w * t))**n * (sp.conjugate(zn) * sp.exp(sp.I * n * w * t))**m
    if sp.simplify(Tt - zm**n * sp.conjugate(zn)**m) != 0:
        ok = False
report("V2", rk == 5 and ok, f"free motion z_n -> z_n e^(-i n w t) keeps every T_mn; the kept readings (3 actions, 3 witnesses) have rank {rk} = 2D - 1 at a rational point (D = 3)")

# ---------------------------------------------------------------------------
# V3: equality case, and its generalization to unequal and varying shares.
# Per history h: two-line amplitudes (a_h, b_h); registered share at scan phase phi:
#   (1/2)|a_h + e^{i phi} b_h|^2 = (|a|^2+|b|^2)/2 + Re(conj(a) b e^{i phi}).
# Averaged: visibility (relative to 1) = 2|E[conj(a) b]| <= 2 E|a b| <= E(|a|^2+|b|^2) <= 1,
# equality iff |a_h| = |b_h|, |a|^2+|b|^2 = 1 and arg(conj(a_h) b_h) one value, outside zero odds.
# ---------------------------------------------------------------------------
phi = sp.Symbol('phi', real=True)
a1, b1 = sp.symbols('a1 b1')
lhs = sp.Rational(1, 2) * (a1 + sp.exp(sp.I * phi) * b1) * sp.conjugate(a1 + sp.exp(sp.I * phi) * b1)
rhs = (a1 * sp.conjugate(a1) + b1 * sp.conjugate(b1)) / 2 + (sp.conjugate(a1) * b1 * sp.exp(sp.I * phi) + a1 * sp.conjugate(b1) * sp.exp(-sp.I * phi)) / 2
report("V3-share", sp.simplify(sp.expand(lhs - rhs)) == 0, "per history the registered share is (|a|^2+|b|^2)/2 + Re(conj(a) b e^(i phi)) (the squared comparison; its use as event numbers is MX-P03, question 12)")


def vis(hist):
    # hist: list of (odds, a, b) exact
    Eab = sum(p * sp.conjugate(A) * Bv for p, A, Bv in hist)
    return 2 * sp.Abs(sp.nsimplify(Eab))


h_equal = [(sp.Rational(1, 2), 1 / sp.sqrt(2), 1 / sp.sqrt(2)), (sp.Rational(1, 2), 1 / sp.sqrt(2), 1 / sp.sqrt(2))]
h_phase = [(sp.Rational(1, 2), 1 / sp.sqrt(2), 1 / sp.sqrt(2)), (sp.Rational(1, 2), 1 / sp.sqrt(2), sp.I / sp.sqrt(2))]
h_shares = [(sp.Rational(1, 2), sp.sqrt(sp.Rational(9, 10)), sp.sqrt(sp.Rational(1, 10))), (sp.Rational(1, 2), sp.sqrt(sp.Rational(1, 10)), sp.sqrt(sp.Rational(9, 10)))]
v1, v2, v3 = [sp.simplify(vis(h)) for h in (h_equal, h_phase, h_shares)]
report("V3-general", v1 == 1 and v2 < 1 and v3 < 1,
       f"visibility 1 for one state on every history; {sp.nsimplify(v2)} when the relative phase differs; {v3} when only the SHARES differ (same phase): full visibility fixes shares and phase on every history, not the relative phase alone")
# continuous odds: one value on a set of odds one is the exact condition
u = sp.Symbol('u', real=True)
cc = sp.Rational(1, 3)
I1 = sp.integrate(sp.exp(sp.I * 2 * sp.pi * cc * u), (u, 0, 1))
I1sq = sp.simplify(sp.expand_complex(I1 * sp.conjugate(I1)).rewrite(sp.cos))
target = sp.Rational(27, 4) / sp.pi**2          # (3 sqrt3 / (2 pi))^2
report("V3-measure", sp.simplify(I1sq - target) == 0 and target < 1,
       f"for uniform odds on [0,1] every single option has odds zero, so 'one value on every option of positive odds' is empty; with Theta = 2 pi u/3, |E e^(i Theta)|^2 = {I1sq} = 27/(4 pi^2), so |E e^(i Theta)| = 3 sqrt3/(2 pi) < 1: the exact condition is one value outside a set of zero odds")

# ---------------------------------------------------------------------------
# V4: the first circular moment. psi = sum c_n e^{i n theta}. Which formula?
# ---------------------------------------------------------------------------
th = sp.Symbol('theta', real=True)
c0, c1, c2 = sp.symbols('c0 c1 c2')
psi = c0 + c1 * sp.exp(sp.I * th) + c2 * sp.exp(2 * sp.I * th)
dens = sp.expand(psi * (sp.conjugate(c0) + sp.conjugate(c1) * sp.exp(-sp.I * th) + sp.conjugate(c2) * sp.exp(-2 * sp.I * th)))
m1 = sp.simplify(sp.integrate(sp.expand(dens * sp.exp(sp.I * th)), (th, 0, 2 * sp.pi)) / (2 * sp.pi))
mine = c0 * sp.conjugate(c1) + c1 * sp.conjugate(c2)          # sum c_n conj(c_{n+1})
theirs = sp.conjugate(c0) * c1 + sp.conjugate(c1) * c2        # sum conj(c_n) c_{n+1}
report("V4-FINDING", sp.simplify(m1 - mine) == 0 and sp.simplify(m1 - theirs) != 0,
       f"(1/2pi) int |psi|^2 e^(i theta) d theta = {m1} = sum c_n conj(c_(n+1)); the derivation's sum conj(c_n) c_(n+1) is its complex conjugate (the moduli agree, so (i) to (iii) stand)")
m2 = sp.simplify(sp.integrate(sp.expand(dens * sp.exp(2 * sp.I * th)), (th, 0, 2 * sp.pi)) / (2 * sp.pi))
report("V4-second", sp.simplify(m2 - c0 * sp.conjugate(c2)) == 0,
       f"the second moment is {m2}: two values two apart give an angle reading modulo pi; 'adjacent' holds for the first moment only")

# ---------------------------------------------------------------------------
# R460: a turn reading i J. Trip factor u = e^{2 pi i (iJ)/s} = e^{-2 pi J/s}.
# J > 0: |u| < 1 (no_wave_of_lossy). J < 0: |u| > 1, a gain; the average over N trips diverges.
# ---------------------------------------------------------------------------
Jr = sp.Symbol('J', real=True)
u_ = sp.exp(2 * sp.pi * sp.I * (sp.I * Jr))
ok = sp.simplify(u_ - sp.exp(-2 * sp.pi * Jr)) == 0
Nsym = sp.Symbol('N', positive=True, integer=True)
avg_gain = (2**Nsym - 1) / Nsym       # u = 2: (1/N) sum_{n<N} 2^n
avg_loss = (1 - sp.Rational(1, 2)**Nsym) / (Nsym / 2)   # u = 1/2: (1/N) sum (1/2)^n = (1 - 2^-N)/(N/2)
report("R460", ok and sp.limit(avg_gain, Nsym, sp.oo) == sp.oo and sp.limit(avg_loss, Nsym, sp.oo) == 0,
       "u = e^(-2 pi J/s): for J > 0 the trips lose size (average -> 0; no_wave_of_lossy); for J < 0 they GAIN size (u = 2: average (2^N - 1)/N -> infinity), excluded by EXIST-READING's nonzero finite limit, not by no_wave_of_lossy")

# ---------------------------------------------------------------------------
# R105: the reflection theta -> -theta of a circle keeps a state up to phase iff c_{-n} = lam c_n.
# Zero signed winding is necessary, not sufficient.
# ---------------------------------------------------------------------------
cA = {2: sp.sqrt(sp.Rational(1, 3)), -1: sp.sqrt(sp.Rational(2, 3))}
wind = sum(n * sp.Abs(v)**2 for n, v in cA.items())
refl = {-n: v for n, v in cA.items()}
kept = set(refl.keys()) == set(cA.keys())
report("R105", wind == 0 and not kept,
       "c_2 = sqrt(1/3), c_(-1) = sqrt(2/3) has total signed winding 0 but the reflection moves it to support {-2, 1}: not kept; kept states are exactly those with c_(-n) = lam c_n, |lam| = 1")

# ---------------------------------------------------------------------------
# L1: 0nu beta beta and mu+ -> e+ gamma
# ---------------------------------------------------------------------------
Zs, As = sp.symbols('Z A', integer=True)
Qb, Qa = Zs, (Zs + 2) - 2
Bb, Ba = As, As
Lb, La = 0, 2
ok = (Qb == Qa) and (Bb == Ba) and (La - Lb == 2)
# mu+ : L_mu = -1 ; e+ : L_e = -1 ; gamma : 0
ok2 = ((-1) + 0 == 0 + (-1))  # total L
report("L1", ok and ok2, "0nubb keeps Q and B for every (Z, A) and changes L by 2; mu+ -> e+ gamma keeps Q, B, L and moves L_mu by +1, L_e by -1. A3.1 needs besides the parent's amount of energy to cover the daughters' rest energies (not every (Z, A))")

# ---------------------------------------------------------------------------
# C1: whole readings spaced by s; finitely many in an energy window; positions are not spaced.
# ---------------------------------------------------------------------------
# On a circle with E proportional to n^2: |n| <= sqrt(Emax). The places on M3,1 (C2 (c)) form a continuum.
Emax = 50
pts = [n for n in range(-100, 101) if n * n <= Emax]
report("C1", len(pts) == 15 and all(abs(p1 - p2) >= 1 for p1, p2 in itertools.combinations(pts, 2)),
       f"whole readings in a window are finite ({len(pts)} windings with n^2 <= 50) and at least one unit apart; the places where an outcome lands (C2 (c)) are not whole readings, so C1's 'finitely many' holds for the whole readings only")

# ---------------------------------------------------------------------------
# The author's words: the derivation's quotations against the archive (whitespace normalized)
# ---------------------------------------------------------------------------
import os
import re

CW = r"GR\chris_words"
CW2 = r"RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12"
DER = r"TR\docs\object-collapse\derive\DERIVE-KEPT-READINGS.md"


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def load(folder, prefix):
    for f in os.listdir(folder):
        if f.startswith(prefix):
            with open(os.path.join(folder, f), encoding='utf-8') as fh:
                return norm(fh.read())
    return None


quotes = [
    ('msg_1455_', CW, "I don't think one reading is enough. If there are three degrees of freedom, I think we need three reading (I think). We also collape the past and the future so we can encode velocity. For this, I think we can also \"ask what the physics requires\" and use that as a constraint. The real hint here is that \"collapse is required for life to exist\". Our guiding principle can be that is is what allows life to make choices. I think the planks constant is useful here. This is what allows life to make choices (I think the ability to collapse things) is actually the most important ability of what makes life. So, we can think about what would be required for life to choose to do things, and also what is required for anything to happen. Our guiding principle here is that this part of the universe was designed very elegantly so that life can exist and have free will to make choices. We want to stay grounded in physics and math, but this is what the math seems to be telling us."),
    ('msg_871_', CW2, "The collapse happens on either (a) every space, or (b) every dimension. So, if we have 26 dimensions, there would be 26 different collapses."),
    ('msg_871_', CW2, "Finally, remember that it happens in all times as well. This is how motion is carried to the next frame (t+1). When we collapse at t, we also collapse at t+1, t-1, etc."),
    ('msg_871_', CW2, "Otherwise, there's no way to encode motion in the geometry."),
    ('msg_871_', CW2, "This also shapens the idea that the wave function cannot interfere with the past and future versions of itself."),
    ('msg_865_', CW2, "The science can tell us, but we need a standing wave in all internal dimensions, and it can't interfere with itself in the past and future."),
    ('msg_1454_', CW, "It just is. We can say \"It was to. Otherwise, life could not exist\"."),
    ('msg_895_', CW2, "The planks constant allows for uncertaintly which is also required for life to \"Choose a future world\"."),
    ('msg_919_', CW2, "collapse can only choose between options that granularity provides"),
    ('msg_1446_', CW, "We assume possibilities exist unless we can prove they can't."),
]
with open(DER, encoding='utf-8') as fh:
    dtext = norm(fh.read())
ok = True
bad = []
for pre, folder, q in quotes:
    src = load(folder, pre)
    if src is None or norm(q) not in src or norm(q) not in dtext:
        ok = False
        bad.append(pre)
report("WORDS", ok, f"{len(quotes)} quotations of the derivation found word for word in the archive and in the derivation" + ("" if ok else f"; not found: {bad}"))
src865 = load(CW2, 'msg_865_')
report("WORDS-865-FINDING", "we need to allow for this idea" in src865 and "we need to allow for this idea" not in dtext,
       "msg_865's second half ('a pattern in a single dimension or space ... can exist if and only iff it's part of a larger standing wave ... But, we need to allow for this idea.') is on file and is not quoted beside ALL-TURNS in the derivation")
src871 = load(CW2, 'msg_871_')
report("WORDS-871-NOTE", "how collapse encoded velicity vectors" in src871 and "velicity vectors" not in dtext,
       "msg_871's sentence on velocity ('I think we might need to include this other premsise (how collapse encoded velicity vectors) via collasing at all points in time.') is on file and not quoted")

OUT.append("")
OUT.append(f"checks: {NPASS + NFAIL}  passed: {NPASS}  failed: {NFAIL}")
txt = "\n".join(OUT)
print(txt)
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "check_kept_readings.out.txt"), "w", encoding="utf-8") as fh:
    fh.write(txt + "\n")
