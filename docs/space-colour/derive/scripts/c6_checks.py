"""DERIVE-COLOUR-C6: checks of every computed statement of the derivation.

Exact arithmetic (sympy Rational, Fraction) wherever possible; numerical linear algebra
(numpy, double precision) only for the dimension counts of Lie algebras, where the result is
an integer rank and is cross-checked against the closed formula.

Run:  python -I -B -X utf8 c6_checks.py
Output: c6_checks_output.txt beside this file.
"""
import itertools
import os
import random
from fractions import Fraction as F

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = []
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    LINES.append(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


def is_int(x):
    x = sp.nsimplify(x)
    return x.is_integer


# ---------------------------------------------------------------------------
# 1. The closed cycles of the three commuting flows of C0 (translation, common phase,
#    time), for every band set: the cycle with rates (alpha, beta, gamma) advances the
#    phase of the directed mode m by 2*pi*(alpha*m + beta + gamma*|m|) over one parameter
#    turn 2*pi; it returns the wave exactly iff that number is an integer for every
#    occupied m.  Claim (Lambda): over the full band set m in Z + 1/2 this holds iff
#    alpha, gamma in Z and beta - (alpha+gamma)/2 in Z.  Three bands m = 1/2, -1/2, 3/2
#    already force it.
# ---------------------------------------------------------------------------
half = sp.Rational(1, 2)
bands = [sp.Integer(b) + half for b in range(-6, 6)]


def closes_on(alpha, beta, gamma, ms):
    return all(is_int(alpha * m + beta + gamma * abs(m)) for m in ms)


def in_lambda(alpha, beta, gamma):
    return is_int(alpha) and is_int(gamma) and is_int(beta - (alpha + gamma) / 2)


grid = [sp.Rational(p, q) for q in (1, 2, 3, 4, 6) for p in range(-8, 9)]
grid = sorted(set(grid))
random.seed(20261206)
trials = 0
agree = True
three_force = True
for _ in range(6000):
    a, b, c = (random.choice(grid) for _ in range(3))
    full = closes_on(a, b, c, bands)
    lam = in_lambda(a, b, c)
    three = closes_on(a, b, c, [half, -half, 3 * half])
    trials += 1
    if full != lam:
        agree = False
    if three != lam:
        three_force = False
check("Lambda: full band closing <=> alpha,gamma in Z and beta-(alpha+gamma)/2 in Z",
      agree, f"{trials} rational triples, bands -11/2..11/2")
check("Lambda: the three bands m = 1/2, -1/2, 3/2 already force it", three_force)

# The named cycles of the files, as members of Lambda or not
named = {
    "circuit 2*pi (1,0,0)": (1, 0, 0),
    "double circuit 4*pi (2,0,0)": (2, 0, 0),
    "common phase (0,1,0)": (0, 1, 0),
    "full time return (0,0,2) [period 4*pi/nu]": (0, 0, 2),
    "half time return (0,0,1)": (0, 0, 1),
    "circuit + half common phase (1,1/2,0)": (1, half, 0),
    "half time + half common (0,1/2,1)": (0, half, 1),
    "circuit with half time, + direction (1,0,1)": (1, 0, 1),
    "circuit against half time, - direction (1,0,-1)": (1, 0, -1),
}
expect_in = {
    "circuit 2*pi (1,0,0)": False,
    "double circuit 4*pi (2,0,0)": True,
    "common phase (0,1,0)": True,
    "full time return (0,0,2) [period 4*pi/nu]": True,
    "half time return (0,0,1)": False,
    "circuit + half common phase (1,1/2,0)": True,
    "half time + half common (0,1/2,1)": True,
    "circuit with half time, + direction (1,0,1)": True,
    "circuit against half time, - direction (1,0,-1)": True,
}
for k, (a, b, c) in named.items():
    a, b, c = sp.nsimplify(a), sp.nsimplify(b), sp.nsimplify(c)
    check(f"cycle {k}: closed exactly = {expect_in[k]}", in_lambda(a, b, c) == expect_in[k]
          and closes_on(a, b, c, bands) == expect_in[k])

# The circuit returns -1 on every band (sign return), the half time return also
for m in bands:
    assert sp.exp(2 * sp.pi * sp.I * m).simplify() == -1
    assert sp.exp(2 * sp.pi * sp.I * abs(m)).simplify() == -1
check("circuit through 2*pi and half time return each return the wave times -1 on every band", True)
# circuit + half common phase returns +1
check("circuit 2*pi composed with common phase pi returns the wave exactly",
      all(sp.simplify(sp.exp(2 * sp.pi * sp.I * m) * sp.exp(sp.pi * sp.I)) == 1 for m in bands))

# ---------------------------------------------------------------------------
# 2. Readings of the cycles on random finite waves (exact rationals):
#    action/(2*pi) of cycle (alpha,beta,gamma) = alpha*J + beta*I + gamma*E/nu,
#    J = sum m|b|^2, I = sum |b|^2, E/nu = sum |m||b|^2; and the directional identities
#    J + E/nu = 2E+/nu, E/nu - J = 2E-/nu.
# ---------------------------------------------------------------------------
ok_read = True
for _ in range(300):
    S = random.sample(bands, random.randint(1, 6))
    occ = {m: sp.Rational(random.randint(0, 40), random.randint(1, 9)) for m in S}  # |b_m|^2
    J = sum(m * v for m, v in occ.items())
    I = sum(occ.values())
    Enu = sum(abs(m) * v for m, v in occ.items())
    Ep = sum(m * v for m, v in occ.items() if m > 0)   # E+/nu
    Em = sum(-m * v for m, v in occ.items() if m < 0)  # E-/nu
    a, b, c = (random.choice(grid) for _ in range(3))
    action_over_2pi = sum((a * m + b + c * abs(m)) * v for m, v in occ.items())
    ok_read &= sp.simplify(action_over_2pi - (a * J + b * I + c * Enu)) == 0
    ok_read &= sp.simplify(J + Enu - 2 * Ep) == 0 and sp.simplify(Enu - J - 2 * Em) == 0
    ok_read &= (J == Ep - Em) and (Enu == Ep + Em)
check("cycle action / 2pi = alpha*J + beta*I + gamma*E/nu; J + E/nu = 2E+/nu; E/nu - J = 2E-/nu",
      ok_read, "300 random finite waves, exact")

# ---------------------------------------------------------------------------
# 3. Closings in one unit s on AXW: the double circuit gives 2J in sZ; the circuit with its
#    sign (TRIP-SIGN) gives J in s(Z + 1/2), which implies 2J in sZ and excludes J = 0;
#    III-14's J in sZ is the double-circuit closing in the unit 2s, not in s.
# ---------------------------------------------------------------------------
s = sp.Symbol('s', positive=True)
ok3 = True
for n in range(-6, 7):
    J = (n + half) * s
    ok3 &= is_int(2 * J / s)          # circuit closing => double closing
    ok3 &= (J != 0)                   # excludes zero
for J_over_s in [sp.Rational(p, 2) for p in range(-9, 10)]:
    # every point of the double-circuit lattice is J in (s/2)Z; III-14's lattice is sZ
    ok3 &= is_int(2 * J_over_s)
check("circuit-with-sign lattice s(Z+1/2) is inside the double-circuit lattice (s/2)Z and excludes 0", ok3)
check("III-14's J in sZ differs from the double-circuit (s/2)Z in one unit s: J = s/2 passes 4pi, fails III-14",
      is_int(2 * half) and not is_int(half))

# ---------------------------------------------------------------------------
# 4. If every closed cycle of the mode torus closes (each directed mode's own action
#    I_m = n_m s with n_m in N), then J/s = sum m n_m lies in Z + N/2 with N = sum n_m.
# ---------------------------------------------------------------------------
ok4 = True
for _ in range(500):
    S = random.sample(bands, random.randint(1, 7))
    nm = {m: random.randint(0, 6) for m in S}
    N = sum(nm.values())
    Jos = sum(m * k for m, k in nm.items())
    ok4 &= is_int(Jos - sp.Rational(N, 2))
check("all mode cycles closed: J/s in Z + N/2 (N the total of whole actions)", ok4, "500 random occupations")

# ---------------------------------------------------------------------------
# 5. Exchange counts.  Value maps of V = R^n keeping <,>: so(n), dim n(n-1)/2.
#    With a kept complex structure Jc (n = 2d): u(d), dim d^2.  With a kept complex volume
#    form in addition: su(d), dim d^2 - 1.  Count by the rank of the linear constraints.
# ---------------------------------------------------------------------------

def dim_solution(constraints_fn, n):
    """dimension of {X in R^{n x n} : all linear constraints vanish}"""
    basis = []
    for i in range(n):
        for j in range(n):
            E = np.zeros((n, n)); E[i, j] = 1.0
            basis.append(np.concatenate([c.ravel() for c in constraints_fn(E)]))
    A = np.array(basis).T  # columns = images of basis vectors
    return n * n - np.linalg.matrix_rank(A, tol=1e-9)


def so_constraints(X):
    return [X + X.T]


def complex_structure(d):
    Jc = np.zeros((2 * d, 2 * d))
    for k in range(d):
        Jc[2 * k, 2 * k + 1] = -1.0
        Jc[2 * k + 1, 2 * k] = 1.0
    return Jc


def u_constraints_factory(d):
    Jc = complex_structure(d)
    return lambda X: [X + X.T, X @ Jc - Jc @ X]


def su_constraints_factory(d):
    Jc = complex_structure(d)
    # X commuting with Jc and skew is a skew-Hermitian d x d complex matrix;
    # its complex trace is i * (sum over k of the (2k+1, 2k) entries); su: that sum is zero.
    def f(X):
        tr_im = np.array([sum(X[2 * k + 1, 2 * k] for k in range(d))])
        return [X + X.T, X @ Jc - Jc @ X, tr_im]
    return f


ok5 = True
rows = []
for n in range(1, 11):
    dso = dim_solution(so_constraints, n)
    ok5 &= dso == n * (n - 1) // 2
    rows.append(("so", n, dso))
for d in range(1, 6):
    du = dim_solution(u_constraints_factory(d), 2 * d)
    dsu = dim_solution(su_constraints_factory(d), 2 * d)
    ok5 &= (du == d * d) and (dsu == d * d - 1)
    rows.append(("u", d, du)); rows.append(("su", d, dsu))
check("dim so(n) = n(n-1)/2 (n = 1..10); dim u(d) = d^2, dim su(d) = d^2 - 1 (d = 1..5)", ok5,
      "; ".join(f"{g}({k})={v}" for g, k, v in rows))
# Where 8 occurs among the three families (closed forms; all n, d by the quadratic equations)
nn = sp.Symbol('n'); dd = sp.Symbol('d')
sol_so = sp.solve(sp.Eq(nn * (nn - 1) / 2, 8), nn)
sol_u = sp.solve(sp.Eq(dd ** 2, 8), dd)
sol_su = sp.solve(sp.Eq(dd ** 2 - 1, 8), dd)
check("n(n-1)/2 = 8 has no whole-number root", all(not r.is_integer for r in sol_so), str(sol_so))
check("d^2 = 8 has no whole-number root", all(not r.is_integer for r in sol_u), str(sol_u))
check("d^2 - 1 = 8 has the one positive whole root d = 3", [r for r in sol_su if r > 0] == [3], str(sol_su))
check("C0's values V = R: dim so(1) = 0 (no continuous value map)", dim_solution(so_constraints, 1) == 0)
check("comparison values C^3 = R^6 under the quadratic action alone: dim so(6) = 15; with kept complex "
      "structure 9; with kept volume form 8",
      dim_solution(so_constraints, 6) == 15 and dim_solution(u_constraints_factory(3), 6) == 9
      and dim_solution(su_constraints_factory(3), 6) == 8)

# ---------------------------------------------------------------------------
# 6. Level symmetry: linear canonical maps of g oscillators of one frequency keeping the
#    energy: Lie algebra sp(2g, R) cap so(2g) = u(g), dim g^2.  On C0 each band |m| has
#    g = 2 (the directions m and -m): dim 4, traceless 3.
# ---------------------------------------------------------------------------

def omega_std(g):
    W = np.zeros((2 * g, 2 * g))
    for k in range(g):
        W[k, g + k] = 1.0
        W[g + k, k] = -1.0
    return W


ok6 = True
lv = []
for g in range(1, 6):
    W = omega_std(g)
    dim = dim_solution(lambda X, W=W: [X + X.T, X.T @ W + W @ X], 2 * g)
    ok6 &= dim == g * g
    lv.append(f"g={g}:{dim}")
check("dim(sp(2g,R) cap so(2g)) = g^2 (g = 1..5)", ok6, ", ".join(lv))

# ---------------------------------------------------------------------------
# 7. Point form: a map induced by the Geometry (carrier map and value map) acts by one
#    linear map L on the displacement and the same L on the velocity, so it keeps the set
#    {velocity = 0}.  A rotation by theta of one mode's (x, xdot/omega) has that form
#    iff sin(theta) = 0.  The common phase and the free time evolution rotate every mode,
#    so neither is of point form at any parameter with sin != 0.
# ---------------------------------------------------------------------------
th, l = sp.symbols('theta l', real=True)
R = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
sol = sp.solve(list(R - l * sp.eye(2)), [l, th], dict=True)
ok7 = all(sp.simplify(sp.sin(d[th])) == 0 for d in sol if th in d)
check("rotation of one mode's (x, xdot/omega) is a point map L(+)L only where sin(theta) = 0", ok7, str(sol))
# translation by c on C0: a_m -> e^{-imc} a_m acts identically on displacement and velocity
c = sp.Symbol('c', real=True)
# translation by c on C0 multiplies the directed coefficient a_m by e^{-imc}; the displacement
# w = sqrt2 Re sum a_m e^{im theta} and the velocity p are both shifted by theta -> theta - c:
th2, cc, tt = sp.symbols('theta2 c t', real=True)
mm = sp.Rational(3, 2); nu_ = sp.Symbol('nu', positive=True)
wave = sp.cos(mm * th2 - nu_ * mm * tt)            # one directed line, real part
vel = sp.diff(wave, tt)
shift_w = wave.subs(th2, th2 - cc); shift_p = vel.subs(th2, th2 - cc)
check("translation acts on the displacement and on the velocity by the same map (point form)",
      sp.simplify(sp.diff(shift_w, tt) - shift_p) == 0,
      "the velocity of the translated wave is the translated velocity")

# ---------------------------------------------------------------------------
# 8. The electric cross-check of READ-TURN (SEL-01's TURN-Q): the common-phase closing alone
#    admits I = s, J_Q = s/3 (two circular modes, senses opposite, actions 2s/3 and s/3).
# ---------------------------------------------------------------------------
I_ = F(2, 3) + F(1, 3)
J_ = F(2, 3) - F(1, 3)
check("electric: actions 2s/3 (+) and s/3 (-) give I = s, J_Q = s/3 (common phase closes, J_Q off sZ)",
      I_ == 1 and J_ == F(1, 3))

# ---------------------------------------------------------------------------
# 9. Equal coherent shares (SHARES, UNTRACED for colour): a share of n equal shares carries
#    the reading J/n^2 (S-3's corollary); it passes the double-circuit closing alone iff
#    2J/n^2 in sZ.  Instances: the whole on the lattice (s/2)Z with J = s/2, n = 3: 2J/9 =
#    s/9, fails; J = 9s/2, n = 3: passes.
# ---------------------------------------------------------------------------
ok9 = True
for n_sh in range(1, 7):
    for k in range(1, 40):
        Jwhole = sp.Rational(k, 2)            # J/s on the double-circuit lattice
        Jshare = Jwhole / n_sh ** 2
        passes = is_int(2 * Jshare)
        ok9 &= passes == ((k % (n_sh ** 2)) == 0)
check("share of n equal shares passes 2J_share in sZ iff n^2 divides 2J/s (n = 1..6, 2J/s = 1..39)", ok9)

# ---------------------------------------------------------------------------
# 10. Numbers carried from DEF C-1 (CL2), exact decimal arithmetic: N_eff = 3R/2 at BAI 01.
# ---------------------------------------------------------------------------
Rv = F(2380, 1000); dR = F(60, 1000); syst = F(630, 10000)
Neff = 3 * Rv / 2; dN = 3 * dR / 2; dNs = syst * Neff
check("3R/2 = 3.570, stat 0.090, syst 6.30% of 3.570 = 0.22491 (exact)",
      Neff == F(3570, 1000) and dN == F(90, 1000) and dNs == F(22491, 100000),
      f"{float(Neff)} {float(dN)} {float(dNs)}")

# ---------------------------------------------------------------------------
# 11. Second candidate C+ (periodic circle, one real value, zero mean): translation reading
#     J+ = sum k|b_k|^2 (k in Z \ {0}), E/nu = sum |k||b_k|^2 >= |J+|; occupied zero at E > 0;
#     reflection k -> -k reverses J+ at equal E; double closing not needed (return +1):
#     J+ in sZ, and J+ = 0 passes.  C0's spectrum (half-odd) differs from C+'s (whole).
# ---------------------------------------------------------------------------
ok11 = True
kb = [k for k in range(-6, 7) if k != 0]
for _ in range(300):
    S = random.sample(kb, random.randint(1, 5))
    occ = {k: sp.Rational(random.randint(0, 30), random.randint(1, 7)) for k in S}
    Jp = sum(k * v for k, v in occ.items())
    Enu = sum(abs(k) * v for k, v in occ.items())
    ok11 &= Enu >= abs(Jp)
    refl = {-k: v for k, v in occ.items()}
    ok11 &= sum(k * v for k, v in refl.items()) == -Jp and sum(abs(k) * v for k, v in refl.items()) == Enu
occ0 = {1: sp.Integer(1), -1: sp.Integer(1)}
ok11 &= sum(k * v for k, v in occ0.items()) == 0 and sum(abs(k) * v for k, v in occ0.items()) > 0
check("C+: nu|J+| <= E, reflection reverses J+ at equal E, occupied zero exists", ok11)
ratios_C0 = sorted(set(abs(m) / half for m in bands))[:5]          # omega_j / omega_1 on C0
ratios_Cp = sorted(set(sp.Integer(abs(k)) for k in kb))[:5]          # omega_j / omega_1 on C+
check("C0 and C+ differ in the frequency ratios omega_j/omega_1 (1,3,5,7,9 against 1,2,3,4,5), "
      "which no change of the constants a, v, M alters",
      ratios_C0 == [1, 3, 5, 7, 9] and ratios_Cp == [1, 2, 3, 4, 5], f"{ratios_C0} vs {ratios_Cp}")

# ---------------------------------------------------------------------------
# 12. C0's value maps: a continuous R(t) in O(1) = {+1, -1} with R(0) = 1 is 1 for all t
#     (the image of a connected set under a continuous map is connected) -- checked in Lean
#     (scratch), recorded here.
# ---------------------------------------------------------------------------
check("O(1) = {+1, -1}: the solutions of r^2 = 1", set(sp.solve(sp.Symbol('r') ** 2 - 1)) == {-1, 1})

ok_all = all(r for _, r in RESULTS)
LINES.append("")
LINES.append(f"TOTAL {len(RESULTS)} checks, {'ALL PASS' if ok_all else 'SOME FAIL'}")
out = "\n".join(LINES)
print(out)
with open(os.path.join(HERE, "c6_checks_output.txt"), "w", encoding="utf-8") as fh:
    fh.write(out + "\n")
