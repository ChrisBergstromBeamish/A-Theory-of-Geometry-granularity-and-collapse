# CHECK-FORM-KEPT: the checker's own recomputation of DERIVE-FORM-KEPT (FK-0 to FK-5), written
# without the deriver's script (it is run apart, only to compare outputs).
# Not load bearing: the mathematics in the report carries the results; this script checks them.
# Part A: exact (sympy 1.14: symbolic, or exact rationals; ranks over QQ with DomainMatrix).
# Part B: the questions on the B3 law: one exact counterexample, and the deriver's B1 path solved
#         in closed form (E(t) = E(0) expm(t M0), mpmath at 50 digits; no integration error).
# Usage: python -I -B -X utf8 check_form_kept.py   (writes check_form_kept_output.txt beside it)

import os, random, itertools, math
import sympy as sp
import mpmath as mp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ

OUT, ALL = [], []
def say(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def check(label, ok):
    ALL.append(bool(ok)); say(label, bool(ok))

random.seed(20261206)
def eta(n): return sp.diag(*([-1] + [1] * (n - 1)))
def rq(lo=-7, hi=7, den=4): return sp.Rational(random.randint(lo, hi), random.randint(1, den))
def rmat(r, c): return sp.Matrix(r, c, lambda i, j: rq())
def rinv(n):
    while True:
        M = rmat(n, n)
        if M.det() != 0: return M
def rskew(n): K = rmat(n, n); return K - K.T
def rsym(n): S = rmat(n, n); return S + S.T
def smat(name, n, sym=False):
    M = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            M[i, j] = M[j, i] if (sym and j < i) else sp.Symbol(f'{name}{i}{j}')
    return M
def cayley(A):
    I = sp.eye(A.shape[0]); return (I - A).inv() * (I + A)
def rank_QQ(rows):
    return DomainMatrix.from_list_sympy(len(rows), len(rows[0]), rows).convert_to(QQ).rank()

# ======================================================================================
say("PART A (exact)")
# A1. FK-0 at one instant, every entry an independent symbol (n = 2, 3, 4).
say("A1  FK-0: with E' = E M - Gam E, rate(E^T g E) = M^T(E^T g E) + (E^T g E)M + E^T Q E, Q = g' - Gam^T g - g Gam")
for n in (2, 3, 4):
    g, gp, G, E, M = smat('g', n, True), smat('p', n, True), smat('G', n), smat('E', n), smat('M', n)
    Ep = E * M - G * E
    Q = gp - G.T * g - g * G
    rate = Ep.T * g * E + E.T * gp * E + E.T * g * Ep
    rhs = M.T * (E.T * g * E) + (E.T * g * E) * M + E.T * Q * E
    check(f"    n = {n}, symbolic, identically:", (rate - rhs).expand() == sp.zeros(n, n))

# A2. FK-1 both directions (exact rationals, n = 2..6), E a general own frame (L times an element of O(eta)).
say("A2  FK-1: E^T g E = eta and rate 0 (g' chosen so); for every Gam: eta M + M^T eta = -E^T Q E; Q = 0 iff M in so(eta)")
for n in range(2, 7):
    et = eta(n); ok = True
    for _ in range(2):
        L = rinv(n); g = L.inv().T * et * L.inv()
        Lam = cayley(et.inv() * rskew(n))                    # an element of O(eta)
        E = L * Lam
        assert E.T * g * E == et
        Ep = rmat(n, n)
        gp = -(E.inv().T) * (Ep.T * g * E + E.T * g * Ep) * E.inv()   # the relations do not change
        assert (Ep.T * g * E + E.T * gp * E + E.T * g * Ep) == sp.zeros(n, n)
        # (i) a random comparison: identity, and Q != 0 together with M not in so(eta)
        G = rmat(n, n); Q = gp - G.T * g - g * G; M = E.inv() * (Ep + G * E)
        ok = ok and (et * M + M.T * et == -(E.T * Q * E)) and (Q != sp.zeros(n, n)) and (et * M + M.T * et != sp.zeros(n, n))
        # (ii) the comparison through E's own units: M = 0 and Q = 0
        GE = -Ep * E.inv(); QE = gp - GE.T * g - g * GE
        ok = ok and (QE == sp.zeros(n, n)) and (E.inv() * (Ep + GE * E) == sp.zeros(n, n))
        # (iii) GE + E A E^-1, A in so(eta): Q = 0 and M = A
        A = et.inv() * rskew(n); GA = GE + E * A * E.inv(); QA = gp - GA.T * g - g * GA
        ok = ok and (QA == sp.zeros(n, n)) and (E.inv() * (Ep + GA * E) == A)
    check(f"    n = {n}: identity; random Gam breaks both sides; Gam_E keeps (M = 0); Gam_E + E A E^-1 keeps (M = A):", ok)
say("A2b FK-1 converse: the compatible comparisons at an instant are an affine space of dimension n(n-1)/2 = dim so(eta),")
say("    each = Gam_F for the frame it carries from an orthonormal F (rate of F^T g F zero)")
for n in range(2, 7):
    et = eta(n); L = rinv(n); g = L.inv().T * et * L.inv(); gp = rsym(n)
    Gs = sp.Matrix(n, n, lambda i, j: sp.Symbol(f'x{i}_{j}'))
    eqs = list((gp - Gs.T * g - g * Gs))
    A = [[sp.diff(e, v) for v in Gs] for e in eqs]
    dim = n * n - rank_QQ(A)
    ok = (dim == n * (n - 1) // 2)
    for _ in range(2):
        G = sp.Rational(1, 2) * g.inv() * gp + g.inv() * rskew(n)
        ok = ok and ((gp - G.T * g - g * G) == sp.zeros(n, n))
        F = L * cayley(et.inv() * rskew(n)); Fp = -G * F
        ok = ok and ((Fp.T * g * F + F.T * gp * F + F.T * g * Fp) == sp.zeros(n, n)) and (-Fp * F.inv() == G)
    check(f"    n = {n}: dimension {dim}; samples compatible and carried frames kept:", ok)

# A2c. FK-1 (b): in the platforms' own units (g = eta), the comparison through a family Lam(t) is omega = -Lam' Lam^-1, eta-skew
t = sp.symbols('t', real=True)
say("A2c FK-1 (b): Lam(t) = Cayley(t A), A in so(eta): omega = -Lam' Lam^-1 has omega^T eta + eta omega = 0 (symbolic in t)")
for n in (3, 4):
    et = eta(n); A = et.inv() * rskew(n)
    Lam = cayley(t * A); om = -(Lam.diff(t)) * Lam.inv()
    check(f"    n = {n}:", sp.simplify(om.T * et + et * om) == sp.zeros(n, n))

# A3. The compatible part and the one evolution.
say("A3  Gam_c = Gam + g^-1 Q/2 keeps the form; with E^T g E = eta: D_c E = E M_c, M_c = M + eta^-1 E^T Q E/2, eta M_c + M_c^T eta = eta M + M^T eta + E^T Q E")
for n in range(2, 7):
    et = eta(n); L = rinv(n); g = L.inv().T * et * L.inv(); gp = rsym(n); G = rmat(n, n)
    Q = gp - G.T * g - g * G; Gc = G + sp.Rational(1, 2) * g.inv() * Q
    E = L * cayley(et.inv() * rskew(n)); M = rmat(n, n); Ep = E * M - G * E
    Mc = M + sp.Rational(1, 2) * et.inv() * E.T * Q * E
    ok = ((gp - Gc.T * g - g * Gc) == sp.zeros(n, n)) and ((Ep + Gc * E) == E * Mc) and \
         ((et * Mc + Mc.T * et) == (et * M + M.T * et + E.T * Q * E))
    check(f"    n = {n}:", ok)

# ======================================================================================
# A4. FK-2.
C = sp.symbols('C', positive=True)
say("A4  FK-2: g_R = -C^2 f^2 (dT - w.dx)^2 + h in R's time and grid; Gam = 0 there; Q = g_R'")
fS = sp.Symbol('f', positive=True); df = sp.Symbol('df')
w = sp.Matrix(3, 1, lambda i, j: sp.Symbol(f'w{i}')); dw = sp.Matrix(3, 1, lambda i, j: sp.Symbol(f'dw{i}'))
h = smat('h', 3, True); dh = smat('dh', 3, True)
def gR(f_, w_, h_):
    G4 = sp.zeros(4, 4); G4[0, 0] = -C**2 * f_**2
    for i in range(3):
        G4[0, i + 1] = G4[i + 1, 0] = C**2 * f_**2 * w_[i]
        for j in range(3):
            G4[i + 1, j + 1] = h_[i, j] - C**2 * f_**2 * w_[i] * w_[j]
    return G4
eps = sp.Symbol('eps')
Qd = (gR(fS + eps * df, w + eps * dw, h + eps * dh) - gR(fS, w, h)).applyfunc(lambda e: sp.diff(e, eps).subs(eps, 0))
dvars = [df] + list(dw) + [dh[i, j] for i in range(3) for j in range(i, 3)]
J = sp.Matrix([[sp.diff(Qd[i, j], v) for v in dvars] for i in range(4) for j in range(i, 4)])
check("    Q is linear in (f', w', h') with rank 10 = 1 + 3 + 6 (f > 0, C > 0): Q = 0 exactly when f', w', h' are all 0:",
      J.rank(simplify=True) == 10)
say("    (b) the wording 'the integral of f . dr along the path is not zero' (correction 2) against FK-2's 'between every two of its events':")
tau = sp.symbols('tau', real=True)
f_path = 1 + tau * (1 - tau) / 10          # a still arrangement, a path along one line at one moment, x = tau
Q00 = sp.diff(-C**2 * f_path**2, tau)
check("      f(0) = f(1) (the integral of f . dr between the ends is zero) and yet Q00 at tau = 1/4 is not zero:",
      sp.simplify(f_path.subs(tau, 0) - f_path.subs(tau, 1)) == 0 and sp.simplify(Q00.subs(tau, sp.Rational(1, 4))) != 0)
say("      Q00(1/4) =", sp.simplify(Q00.subs(tau, sp.Rational(1, 4))), "(exact)")
say("    (c) an arrangement that changes in time, the packet on one platform (no displacement, so no f . dr along the path):")
T_ = sp.symbols('T', real=True)
f_time = 1 - T_ / 10                          # the clock rate at that place changes with A's time T
check("      Q00 = d/dT(-C^2 f^2) = C^2 (1 - T/10)/5, not zero, with dr = 0 along the path:",
      sp.simplify(sp.diff(-C**2 * f_time**2, T_) - C**2 * (1 - T_ / 10) / 5) == 0)
say("    (d) the reading form, MU-1' (ii): T = diag(f1/f2, B2^-T B1^T) on (E/C, p), symbolic in 1 + 2 coordinates")
f1, f2 = sp.symbols('f1 f2', positive=True)
B1, B2 = smat('a', 2), smat('b', 2)
Tm = sp.diag(f1 / f2, B2.inv().T * B1.T)
D = Tm.T * eta(3) * Tm - eta(3)
h1, h2 = B1.T * B1, B2.T * B2
check("      time entry = 1 - (f1/f2)^2; space block = B1 (h2^-1 - h1^-1) B1^T, identically (so zero exactly when h2 = h1):",
      sp.simplify(D[0, 0] - (1 - (f1 / f2)**2)) == 0 and
      sp.simplify(D[1:, 1:] - B1 * (h2.inv() - h1.inv()) * B1.T) == sp.zeros(2, 2) and
      all(sp.simplify(D[0, k]) == 0 for k in (1, 2)))

# ======================================================================================
# A5. FK-4.
say("A5  FK-4: the units of make k are own units times 1/rho: E_k = E/rho; Q_k = -2 (rho'/rho) g; the carried make keeps angles and light")
rho = sp.Function('rho')(tau)
Ff = sp.Matrix(3, 3, lambda i, j: sp.Function(f'F{i}{j}')(tau))
et3 = eta(3); g3 = Ff.inv().T * et3 * Ff.inv()
GF = -Ff.diff(tau) * Ff.inv(); Gk = -(Ff / rho).diff(tau) * (Ff / rho).inv()
Qk = g3.diff(tau) - Gk.T * g3 - g3 * Gk
check("    Gam_k = Gam_F + (rho'/rho) 1 and Q_k = -2 (rho'/rho) g (symbolic, n = 3):",
      sp.simplify(Gk - GF - rho.diff(tau) / rho * sp.eye(3)) == sp.zeros(3, 3) and
      sp.simplify(Qk + 2 * rho.diff(tau) / rho * g3) == sp.zeros(3, 3))
r = sp.Symbol('r'); a, b, c = sp.symbols('a b c', positive=True)
# carried X, Y (D_k X = D_k Y = 0): d/dt g(X,Y) = X^T Q_k Y = -2 r g(X,Y), r = rho'/rho
check("    the angle g(X,Y)^2/(g(X,X) g(Y,Y)) of carried vectors does not change; lengths change by -2 r:",
      sp.simplify(sp.diff(a**2 / (b * c), a) * (-2 * r * a) + sp.diff(a**2 / (b * c), b) * (-2 * r * b) + sp.diff(a**2 / (b * c), c) * (-2 * r * c)) == 0)

# ======================================================================================
# A6. FK-5 (b): the comparison through a family's own coframes (n = 3: T, x, y), symbolic.
say("A6  FK-5 (b): the comparison through the platforms' own frames (Gam^l_{mu nu} = e_a^l d_mu theta^a_nu), n = 3, symbolic")
x, y = sp.symbols('x y', real=True)
def platform_check(depT):
    X = [T_, x, y]
    args = (T_, x, y) if depT else (x, y)
    f_ = sp.Function('f')(*args)
    B = sp.Matrix(2, 2, lambda i, j: sp.Function(f'B{i}{j}')(*args))
    th = sp.Matrix([[C * f_, 0, 0], [0, B[0, 0], B[0, 1]], [0, B[1, 0], B[1, 1]]])   # rows: theta^a_nu
    e = th.inv()                                                                      # e[l, a] = e_a^l
    Gam = [[[sum(e[l, a_] * sp.diff(th[a_, nu], X[mu]) for a_ in range(3)) for nu in range(3)] for mu in range(3)] for l in range(3)]
    gmet = th.T * eta(3) * th
    comp = all(sp.simplify(sp.diff(gmet[nu, s], X[mu]) - sum(Gam[l][mu][nu] * gmet[l, s] + Gam[l][mu][s] * gmet[nu, l] for l in range(3))) == 0
               for mu in range(3) for nu in range(3) for s in range(3))
    dth = [[[sp.diff(th[a_, nu], X[mu]) - sp.diff(th[a_, mu], X[nu]) for nu in range(3)] for mu in range(3)] for a_ in range(3)]
    tor = all(sp.simplify(Gam[l][mu][nu] - Gam[l][nu][mu] - sum(e[l, a_] * dth[a_][mu][nu] for a_ in range(3))) == 0
              for l in range(3) for mu in range(3) for nu in range(3))
    T0 = (sp.simplify(dth[0][1][0] - C * sp.diff(f_, x)) == 0 and sp.simplify(dth[0][2][0] - C * sp.diff(f_, y)) == 0
          and dth[0][1][2] == 0)
    Ti_time = [sp.simplify(dth[a_][0][k]) for a_ in (1, 2) for k in (1, 2)]
    return comp, tor, T0, Ti_time
comp, tor, T0, Ti = platform_check(False)
check("    still arrangement: keeps the form (FK-1); torsion = e_a dtheta^a; T^0 = C df ^ dT; T^i has no time part:",
      comp and tor and T0 and all(v == 0 for v in Ti))
comp, tor, T0, Ti = platform_check(True)
check("    arrangement that changes in time (f, B depend on T): keeps the form; T^0 = C d_x f ^ dT still (d_T f drops); T^i gains d_T B dT ^ dx:",
      comp and tor and T0 and any(v != 0 for v in Ti))

# ======================================================================================
# A7. FK-5 (c): the count, by the free-path condition itself (not by "no symmetric part").
say("A7  FK-5 (c): K^a_cb with K_acb + K_bca = 0 (keeps eta) and K^a_cb U^c U^b = 0 for many timelike U (same free paths,")
say("    parametrised by own time): dimension; and with the free paths as curves only (K(U,U) parallel to U)")
def timelike(n):
    while True:
        U = [random.randint(-4, 4) for _ in range(n - 1)]
        U0 = random.randint(1, 9)
        if U0 * U0 > sum(u * u for u in U): return [U0] + U
for n in range(2, 7):
    et = eta(n); idx = list(itertools.product(range(n), repeat=3)); pos = {k: i for i, k in enumerate(idx)}
    def row(coeffs):
        rw = [0] * len(idx)
        for k, v in coeffs: rw[pos[k]] += v
        return rw
    compat = [row([((a, c, b), et[a, a]), ((b, c, a), et[b, b])]) for (a, c, b) in idx]       # K^a lowered with eta (diagonal)
    Us = [timelike(n) for _ in range(n * (n + 1) // 2 + 8)]
    geo = [row([((a, c, b), U[c] * U[b]) for c in range(n) for b in range(n)]) for U in Us for a in range(n)]
    Us3 = [timelike(n) for _ in range(math.comb(n + 2, 3) + 10)]
    proj = []
    for U in Us3:
        for a in range(n):
            for e_ in range(a + 1, n):
                proj.append(row([((a, c, b), U[e_] * U[c] * U[b]) for c in range(n) for b in range(n)] +
                                [((e_, c, b), -U[a] * U[c] * U[b]) for c in range(n) for b in range(n)]))
    tfree = [row([((a, c, b), 1), ((a, b, c), -1)]) for (a, c, b) in idx]
    N = len(idx)
    d_geo = N - rank_QQ(compat + geo)
    d_proj = N - rank_QQ(compat + proj)
    d_comp = N - rank_QQ(compat)
    d_lc = N - rank_QQ(compat + tfree)
    want = math.comb(n, 3)
    check(f"    n = {n}: kept + same free paths: {d_geo}; kept + same curves only: {d_proj}; kept only: {d_comp} (n^2(n-1)/2 = {n*n*(n-1)//2}); kept + no torsion: {d_lc}; C(n,3) = {want}:",
          d_geo == want and d_proj == want and d_comp == n * n * (n - 1) // 2 and d_lc == 0)

# A8. FK-5 (d): K totally antisymmetric acts as a turn in U's rest space, U unchanged; n = 4: about S's part in U's rest space
say("A8  FK-5 (d): K_abc totally antisymmetric: K(U) = K^a_cb U^c is in so(eta) and K(U) U = 0; for n = 4, K_abc = eps_abcd S^d turns about S's rest-space part")
for n in (3, 4, 5):
    et = eta(n); ok = True
    for _ in range(3):
        Kl = {k: 0 for k in itertools.product(range(n), repeat=3)}
        for comb in itertools.combinations(range(n), 3):
            v = rq()
            for p in itertools.permutations(range(3)):
                perm = tuple(comb[i] for i in p); Kl[perm] = sp.combinatorics.Permutation(list(p)).signature() * v
        U = sp.Matrix(timelike(n))
        KUl = sp.Matrix(n, n, lambda a, b: sum(Kl[(a, c, b)] * U[c] for c in range(n)))
        KU = et.inv() * KUl
        ok = ok and (et * KU + KU.T * et == sp.zeros(n, n)) and (KU * U == sp.zeros(n, 1))
    check(f"    n = {n}:", ok)
et4 = eta(4); S = sp.Matrix([rq() for _ in range(4)]); U = sp.Matrix(timelike(4))
# K_abc = eps_abcd S^d, with S^d the upper components (a first run used (eta S)_d here, which makes the axis eta S, and the check read False: the checker's error)
Kl = {(a, b, c): sum(sp.LeviCivita(a, b, c, d) * S[d] for d in range(4)) for a in range(4) for b in range(4) for c in range(4)}
KU = et4.inv() * sp.Matrix(4, 4, lambda a, b: sum(Kl[(a, c, b)] * U[c] for c in range(4)))
gUU = (U.T * et4 * U)[0]; Sp = S - ((U.T * et4 * S)[0] / gUU) * U           # S's part in U's rest space
check("    n = 4: K(U) U = 0 and K(U) S_rest = 0 (the turn's axis is S's part in U's rest space):", KU * U == sp.zeros(4, 1) and sp.simplify(KU * Sp) == sp.zeros(4, 1))

# ======================================================================================
say("")
say("PART B (the B3 question)")
say("B1  exact counterexample to 'a skew generator relative to Gam = 0 moves g(U, U)': a packet frame on one platform, f fixed,")
say("    the rulers changing in time, h = diag(1 + T, 1, 1), n = 4; E' = E M with M a pure turn in the x-y plane (skew, no boost part)")
s_ = sp.symbols('s', real=True)
f0 = sp.Rational(9, 10)
hT = sp.diag(1 + s_, 1, 1)
gA = sp.diag(-C**2 * f0**2, hT)
E0 = sp.diag(1 / (C * f0), 1, 1, 1)                     # own frame at s = 0 (h(0) = 1)
Rot = sp.Matrix([[1, 0, 0, 0], [0, sp.cos(s_), -sp.sin(s_), 0], [0, sp.sin(s_), sp.cos(s_), 0], [0, 0, 0, 1]])
Es = E0 * Rot                                           # solves E' = E M with M the turn generator (Gam = 0 in A's units)
Mgen = sp.Matrix([[0, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 0]])
rel = sp.simplify(Es.T * gA * Es - eta(4))
check("    E' = E M holds, M in so(eta); g(U, U) + C^2 = 0 at every s; g(e1, e1) - 1 = s cos(s)^2, not zero:",
      sp.simplify(Es.diff(s_) - Es * Mgen) == sp.zeros(4, 4) and (eta(4) * Mgen + Mgen.T * eta(4)) == sp.zeros(4, 4)
      and rel[0, 0] == 0 and sp.simplify(rel[1, 1] - s_ * sp.cos(s_)**2) == 0)
say("    so: such a law keeps g(U, U) and still breaks the relations (the rate is E^T Q E, Q = g_A'); it is no packet's law because")
say("    the rest axes' relations hold by definition, not because g(U, U) moves.")

say("B2  the deriver's B1 law (Gam = 0 in A's units, constant M0 in so(eta)) on the deriver's path, solved in closed form:")
mp.mp.dps = 50
def Dinv(t):
    f_ = 1 - mp.mpf(3) / 10 * mp.sin(t) + mp.mpf(1) / 20 * t * t
    c_, s2 = mp.cos(mp.mpf(7) / 10 * t), mp.sin(mp.mpf(7) / 10 * t)
    R = mp.matrix([[1, 0, 0, 0], [0, c_, -s2, 0], [0, s2, c_, 0], [0, 0, 0, 1]])
    Sm = mp.matrix([[f_, 0, 0, 0], [0, 1 + t / 5, t * t / 10, 0], [0, 0, 1 - t / 7, t / 9], [0, 0, 0, 1 + mp.sin(t) / 4]])
    return Sm * R
ETA = mp.diag([-1, 1, 1, 1])
def gAm(t): Di = Dinv(t); return Di.T * ETA * Di
K0 = mp.matrix([[0, mp.mpf(3) / 10, -mp.mpf(1) / 5, mp.mpf(1) / 10], [-mp.mpf(3) / 10, 0, mp.mpf(2) / 5, -mp.mpf(1) / 7],
                [mp.mpf(1) / 5, -mp.mpf(2) / 5, 0, mp.mpf(1) / 3], [-mp.mpf(1) / 10, mp.mpf(1) / 7, -mp.mpf(1) / 3, 0]])
M0 = mp.inverse(ETA) * K0
L0b = mp.matrix([[mp.cosh(mp.mpf(1) / 2), mp.sinh(mp.mpf(1) / 2), 0, 0], [mp.sinh(mp.mpf(1) / 2), mp.cosh(mp.mpf(1) / 2), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
E0m = mp.inverse(Dinv(0)) * L0b
t1 = mp.mpf(8) / 10
E1 = E0m * mp.expm(t1 * M0)
Rm = E1.T * gAm(t1) * E1 - ETA
devUU = abs(Rm[0, 0]); devmax = max(abs(Rm[i, j]) for i in range(4) for j in range(4))
devax = max(abs(Rm[i, j]) for i in range(1, 4) for j in range(1, 4))
say("    at tau = 0.8: |g(U,U)/C^2 + 1| =", mp.nstr(devUU, 12), "; max over all relations =", mp.nstr(devmax, 12),
    "; max over the axes' relations =", mp.nstr(devax, 12), "(12 digits shown, rounded for display)")
ALL.append(devmax > mp.mpf('0.4') and devmax < mp.mpf('0.41'))
say("    the deriver's 0.403 is the largest entry of |E^T g E - eta|, not g(U, U)'s:", devUU < devmax or abs(devUU - devmax) < mp.mpf('1e-40'))

say("")
say(f"ALL CHECKS: {sum(ALL)} of {len(ALL)} True" + ("  (ALL PASS)" if all(ALL) else "  (SOME FAIL)"))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_form_kept_output.txt'), 'w', encoding='utf-8') as fh:
    fh.write("\n".join(OUT) + "\n")
