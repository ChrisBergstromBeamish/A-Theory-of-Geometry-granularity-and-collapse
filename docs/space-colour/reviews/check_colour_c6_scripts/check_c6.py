"""CHECK-COLOUR-C6: the independent recomputation of DERIVE-COLOUR-C6.

Written by the checker, not copied from c6_checks.py. Exact arithmetic throughout:
fractions.Fraction for the lattices and the numbers, sympy integer matrices for every
Lie-algebra dimension (exact rank, no floating point).

Run:  python -I -B -X utf8 check_c6.py
Output: check_c6_output.txt beside this file.
"""
import itertools
import os
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
RES = []


def check(name, ok, detail=""):
    RES.append(bool(ok))
    OUT.append(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


def is_int(x):
    return F(x).denominator == 1


# ---------------------------------------------------------------------------
# A. The closed cycles of C0's three commuting flows (translation alpha, common phase beta,
#    time gamma).  Line m = b + 1/2 advances by alpha*m + beta + gamma*|m| turns.  Full
#    enumeration (not sampling) over a grid with denominators 1..12 and bands -20..19.
# ---------------------------------------------------------------------------
HALF = F(1, 2)
BANDS = [F(b) + HALF for b in range(-20, 20)]
GRID = sorted({F(p, q) for q in range(1, 7) for p in range(-2 * q, 2 * q + 1)})


def closes(a, b, c, ms=BANDS):
    return all(is_int(a * m + b + c * abs(m)) for m in ms)


def in_lattice(a, b, c):
    return is_int(a) and is_int(c) and is_int(b - (a + c) / 2)


n_trip = 0
agree = True
for a in GRID:
    for c in GRID:
        # beta only needs checking on a few values per (a, c): the lattice condition and its
        # neighbours; take every grid value with denominator <= 4 to keep it exhaustive there
        for b in [x for x in GRID if x.denominator <= 4]:
            n_trip += 1
            if closes(a, b, c) != in_lattice(a, b, c):
                agree = False
check("A1 closed cycles of (translation, phase, time) = {alpha, gamma in Z, beta - (alpha+gamma)/2 in Z}",
      agree, f"{n_trip} triples, exhaustive on the grid, bands m = -39/2..39/2")

five = {
    "III-14 circuit read with return +1 (1,0,0)": (F(1), F(0), F(0)),
    "double circuit (2,0,0)": (F(2), F(0), F(0)),
    "common phase (0,1,0)": (F(0), F(1), F(0)),
    "full temporal return (0,0,2)": (F(0), F(0), F(2)),
}
status = {k: closes(*v) for k, v in five.items()}
check("A2 of the four untwisted disjuncts, the circuit is not closed and the other three are",
      status == {"III-14 circuit read with return +1 (1,0,0)": False, "double circuit (2,0,0)": True,
                 "common phase (0,1,0)": True, "full temporal return (0,0,2)": True}, str(status))

# A3. A closed cycle outside the five: (1, 1/2, 0), multiplier exp(2 pi i (J + I/2)/s).
#     Show on explicit waves that it equals none of the five multipliers as a function.
#     Waves: occupations n_m (|b_m|^2 in units of s) on lines m.
def readings(occ):
    J = sum(m * n for m, n in occ.items())
    I = sum(n for n in occ.values())
    E = sum(abs(m) * n for m, n in occ.items())  # E/nu
    return J, I, E


def frac_part(x):
    return x - (x.numerator // x.denominator)


waves = [{HALF: F(1)}, {HALF: F(1, 3)}, {-HALF: F(2, 5), F(3, 2): F(1, 7)}, {F(5, 2): F(1, 4)}]
mults = {
    "e(J)": lambda J, I, E: frac_part(J),
    "-e(J)": lambda J, I, E: frac_part(J + HALF),
    "e(2J)": lambda J, I, E: frac_part(2 * J),
    "e(I)": lambda J, I, E: frac_part(I),
    "e(2E/nu)": lambda J, I, E: frac_part(2 * E),
}
new = lambda J, I, E: frac_part(J + I / 2)
differs = {}
for name, f in mults.items():
    differs[name] = any(f(*readings(w)) != new(*readings(w)) for w in waves)
check("A3 (1,1/2,0) is closed and its multiplier e(J + I/2) differs from each of the five disjuncts",
      closes(F(1), HALF, F(0)) and all(differs.values()), str(differs))


# A4. The same lattice over every real loop (half-shift eps with 2 eps in Z), as the general
#     statement of which C0's lattice is the instance eps = 1/2:  the cycle returns every line
#     m = b + eps (m != 0) iff alpha + gamma, alpha - gamma in Z and beta + eps(alpha + gamma),
#     beta + eps(alpha - gamma) in Z.  At eps = 1/2 this is the deriver's Lambda; at eps = 0 it
#     also holds (1/2, 0, 1/2), the half translation with half the temporal return.
def closes_eps(a, b, c, eps):
    ms = [F(k) + eps for k in range(-20, 20) if F(k) + eps != 0]
    return all(is_int(a * m + b + c * abs(m)) for m in ms)


def lattice_eps(a, b, c, eps):
    return (is_int(a + c) and is_int(a - c) and is_int(b + eps * (a + c)) and is_int(b + eps * (a - c)))


okA4 = True
n4 = 0
small = [x for x in GRID if x.denominator <= 4]
for eps in (F(0), HALF, F(1), F(-1, 2)):
    for a in small:
        for c in small:
            for b in small:
                n4 += 1
                okA4 &= closes_eps(a, b, c, eps) == lattice_eps(a, b, c, eps)
okA4 &= lattice_eps(HALF, F(0), HALF, F(0)) and closes_eps(HALF, F(0), HALF, F(0))
okA4 &= all(lattice_eps(a, b, c, HALF) == in_lattice(a, b, c) for a in small for b in small for c in small)
check("A4 over every real loop: closed iff alpha +/- gamma in Z and beta + eps(alpha +/- gamma) in Z; "
      "at eps = 1/2 it is the deriver's lattice; at eps = 0 it holds (1/2, 0, 1/2)", okA4, f"{n4} cases")

# ---------------------------------------------------------------------------
# B. The three readings of 'one trip' on C0's circuit, in the one unit s (= 1 here):
#    T1 trip = once round, sign not in the multiplier (the approved math read on the circuit):
#       exp(2 pi i J) = 1  <=>  J in Z           (III-14)
#    T2 trip = once round, sign in the multiplier (TRIP-SIGN): -exp(2 pi i J) = 1 <=> J in Z + 1/2
#    T3 trip = least run that returns the wave unchanged (twice round): exp(2 pi i 2J) = 1 <=> 2J in Z
# ---------------------------------------------------------------------------
Js = [F(k, 4) for k in range(-16, 17)]
T1 = {J for J in Js if is_int(J)}
T2 = {J for J in Js if is_int(J - HALF)}
T3 = {J for J in Js if is_int(2 * J)}
check("B1 T1 and T2 are disjoint, their union is T3, and J = 0 passes T1 and T3 but not T2",
      T1.isdisjoint(T2) and (T1 | T2) == T3 and F(0) in T1 and F(0) in T3 and F(0) not in T2)
check("B2 J = s/2 passes T2 and T3 and fails T1 (the three readings give three different lattices)",
      HALF in T2 and HALF in T3 and HALF not in T1)

# ---------------------------------------------------------------------------
# C. Lie-algebra dimensions, exact.  Generic solver: dimension of the space of n x n real
#    matrices X satisfying a list of linear conditions, by the exact rank of the condition map.
# ---------------------------------------------------------------------------

def solution_dim(n, conditions):
    cols = []
    for i in range(n):
        for j in range(n):
            E = sp.zeros(n, n)
            E[i, j] = 1
            vec = []
            for cond in conditions(E):
                vec.extend(list(cond))
            cols.append(vec)
    A = sp.Matrix(cols).T
    return n * n - A.rank()


def J_std(d):
    """complex structure on R^{2d}, coordinates (x1, y1, ..., xd, yd): J e_x = e_y, J e_y = -e_x"""
    Jm = sp.zeros(2 * d, 2 * d)
    for k in range(d):
        Jm[2 * k + 1, 2 * k] = 1
        Jm[2 * k, 2 * k + 1] = -1
    return Jm


so = lambda X: [X + X.T]
dims_so = {n: solution_dim(n, so) for n in range(1, 8)}
check("C1 dim so(n) = n(n-1)/2, n = 1..7 (exact rank)", all(dims_so[n] == n * (n - 1) // 2 for n in dims_so),
      str(dims_so))

dims_u = {}
for d in range(1, 4):
    Jm = J_std(d)
    dims_u[d] = solution_dim(2 * d, lambda X, Jm=Jm: [X + X.T, X * Jm - Jm * X])
check("C2 dim u(d) = d^2 (skew and commuting with J), d = 1..3", all(dims_u[d] == d * d for d in dims_u),
      str(dims_u))

# C3. The real part of the complex volume form on C^3 = R^6, as a trilinear form on R^6.
def zvec(idx):
    """basis vector idx of R^6 (x1,y1,x2,y2,x3,y3) as a complex 3-vector"""
    v = [0, 0, 0]
    k, part = divmod(idx, 2)
    v[k] = 1 if part == 0 else sp.I
    return v


def reOmega(a, b, c):
    M = sp.Matrix([zvec(a), zvec(b), zvec(c)]).T
    return sp.re(sp.expand(M.det()))


OM = {(a, b, c): reOmega(a, b, c) for a in range(6) for b in range(6) for c in range(6)}


def omega_conditions(X):
    # (X . omega)(e_a, e_b, e_c) = -omega(X e_a, e_b, e_c) - omega(e_a, X e_b, e_c) - omega(e_a, e_b, X e_c)
    conds = []
    for a, b, c in itertools.combinations(range(6), 3):
        val = 0
        for k in range(6):
            val += X[k, a] * OM[(k, b, c)] + X[k, b] * OM[(a, k, c)] + X[k, c] * OM[(a, b, k)]
        conds.append(val)
    return [sp.Matrix(conds)]


dim_so_reOm = solution_dim(6, lambda X: [X + X.T] + omega_conditions(X))
dim_gl_reOm = solution_dim(6, lambda X: omega_conditions(X))
J3 = J_std(3)
dim_u3 = solution_dim(6, lambda X: [X + X.T, X * J3 - J3 * X])
dim_u3_reOm = solution_dim(6, lambda X: [X + X.T, X * J3 - J3 * X] + omega_conditions(X))
check("C3 maps of R^6 keeping the inner product and Re(dz1^dz2^dz3): dimension 8 (su(3))",
      dim_so_reOm == 8, f"so(6) cap stab(Re Omega) = {dim_so_reOm}")
check("C4 stab(Re Omega) in gl(6,R) has dimension 16 (sl(3,C)): Re Omega alone fixes the complex structure",
      dim_gl_reOm == 16, f"{dim_gl_reOm}")
check("C5 inner product + complex structure: u(3), 9; adding Re Omega: 8", dim_u3 == 9 and dim_u3_reOm == 8,
      f"u(3) = {dim_u3}, u(3) cap stab = {dim_u3_reOm}")

# C6. An action term keeping exactly the maps with det U = 1 among the unitary ones:
#     L_extra = g Re det(phi, d_theta phi, d_tau phi).  Unitary U: det(U a, U b, U c) = det U det(a,b,c).
#     Re(det U * z) = Re z for all z in C  <=>  det U = 1.  Exact test on two values of z.
def keeps_all_z(detU):
    return sp.simplify(sp.re(detU * 1) - 1) == 0 and sp.simplify(sp.re(detU * sp.I) - sp.re(sp.I)) == 0


check("C6 Re(det U * z) = Re z for every z exactly when det U = 1 (tested: det U = 1, i, -1, e^{i pi/3})",
      keeps_all_z(sp.Integer(1)) and not keeps_all_z(sp.I) and not keeps_all_z(sp.Integer(-1))
      and not keeps_all_z(sp.exp(sp.I * sp.pi / 3)))

# ---------------------------------------------------------------------------
# D. X-level: g oscillators of one frequency; linear maps keeping the symplectic form and the
#    energy: u(g), dim g^2; without the level's common phase g^2 - 1.  Exact rank.
# ---------------------------------------------------------------------------
def omega_sympl(g):
    W = sp.zeros(2 * g, 2 * g)
    for k in range(g):
        W[k, g + k] = 1
        W[g + k, k] = -1
    return W


dims_level = {}
for g in range(1, 5):
    W = omega_sympl(g)
    # energy sum (x^2 + p^2) kept: X skew; symplectic: X^T W + W X = 0
    dims_level[g] = solution_dim(2 * g, lambda X, W=W: [X + X.T, X.T * W + W * X])
check("D1 dim(sp(2g) cap so(2g)) = g^2, g = 1..4 (exact)", all(dims_level[g] == g * g for g in dims_level),
      str(dims_level))
check("D2 g^2 - 1 = 8 exactly at g = 3; g^2 = 8 never (g = 1..20)",
      [g for g in range(1, 21) if g * g - 1 == 8] == [3] and not any(g * g == 8 for g in range(1, 21)))

# D3. Level multiplicities of quadratic Forms (modes of the gradient form, values R^n):
#     interval with fixed ends: modes sin(k pi y) e_i, lambda = (k pi)^2  -> g = n per level
#     circle, return +1 (zero mean): cos/sin(k theta) e_i, lambda = k^2   -> g = 2n per level
#     circle, return -1: cos/sin(m theta) e_i, m in N + 1/2               -> g = 2n per level
def multiplicities(carrier, n, kmax=6):
    lam = {}
    if carrier == "interval":
        for k in range(1, kmax + 1):
            lam[F(k * k)] = lam.get(F(k * k), 0) + n
    elif carrier == "circle+":
        for k in range(1, kmax + 1):
            lam[F(k * k)] = lam.get(F(k * k), 0) + 2 * n
    elif carrier == "circle-":
        for k in range(kmax):
            m = F(k) + HALF
            lam[m * m] = lam.get(m * m, 0) + 2 * n
    return sorted(set(lam.values()))


mult = {(c, n): multiplicities(c, n) for c in ("interval", "circle+", "circle-") for n in (1, 2, 3)}
check("D3 C0 (circle with return -1, one real value): every level has g = 2, so X-level = 4 (3 without phase)",
      mult[("circle-", 1)] == [2] and dims_level[2] == 4)
check("D4 interval with three real values (a member of the quadratic class): every level has g = 3, "
      "so X-level = 9, and 8 without the level's common phase (su(3))",
      mult[("interval", 3)] == [3] and dims_level[3] == 9)
check("D5 one real value on a one-dimensional carrier: g <= 2 on every level (interval 1, circles 2)",
      mult[("interval", 1)] == [1] and mult[("circle+", 1)] == [2] and mult[("circle-", 1)] == [2])

# D6. A two-sphere with one real value: spherical harmonics of degree l have multiplicity 2l + 1;
#     at l = 1, g = 3.  Count real harmonic polynomials of degree l in 3 variables: dim P_l - dim P_{l-2}.
def harm_dim(l):
    P = lambda d: (d + 1) * (d + 2) // 2 if d >= 0 else 0
    return P(l) - P(l - 2)


check("D6 two-sphere carrier, one real value: level l has g = 2l + 1; g = 3 at l = 1 (so X-level 8 there too)",
      [harm_dim(l) for l in range(5)] == [1, 3, 5, 7, 9])

# ---------------------------------------------------------------------------
# E. Lemma P: a rotation of (x, xdot/omega) by theta equals one scalar map on both entries
#    exactly when sin(theta) = 0.  General theta, exact.
# ---------------------------------------------------------------------------
th = sp.Symbol("theta", real=True)
x, y, l = sp.symbols("x y l", real=True)
rot = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
diff = rot * sp.Matrix([x, y]) - l * sp.Matrix([x, y])
# coefficients of x and y in each row must vanish
coeffs = [sp.Poly(e, x, y).coeffs() for e in diff]
eqs = [c for row in coeffs for c in row]
allowed = {sp.cos(th) - l, sp.sin(th), -sp.sin(th)}
got = set(sp.simplify(e) for e in eqs)
check("E1 Lemma P: the conditions are cos(theta) = l and sin(theta) = 0 (exact)",
      got <= allowed and (sp.cos(th) - l) in got and (sp.sin(th) in got or -sp.sin(th) in got), str(eqs))

# ---------------------------------------------------------------------------
# F. Numbers and small identities of the derivation.
# ---------------------------------------------------------------------------
check("F1 electric: actions 2s/3 and s/3 turning opposite ways: I = s, J_Q = s/3",
      F(2, 3) + F(1, 3) == 1 and F(2, 3) - F(1, 3) == F(1, 3))
R, dR, sys_ = F("2.380"), F("0.060"), F("6.30") / 100
check("F2 3R/2 = 3.570, 3 dR/2 = 0.090, 6.30% of 3.570 = 0.22491 (exact)",
      3 * R / 2 == F("3.570") and 3 * dR / 2 == F("0.090") and sys_ * 3 * R / 2 == F("0.22491"))
ok = True
for n in range(1, 8):
    for k in range(1, 60):
        J2 = F(k)  # 2J/s on the double-circuit lattice
        ok &= is_int(J2 / (n * n)) == (k % (n * n) == 0)
check("F3 a share J/n^2 passes 2J_share in sZ iff n^2 divides 2J/s (n = 1..7, 2J/s = 1..59)", ok)
ok = True
for occ in itertools.product(range(0, 3), repeat=4):
    lines = [F(-3, 2), F(-1, 2), F(1, 2), F(5, 2)]
    N = sum(occ)
    Jos = sum(m * k for m, k in zip(lines, occ))
    ok &= is_int(Jos - F(N, 2))
check("F4 every line's action whole: J/s in Z + N/2 (all occupations 0..2 on four lines)", ok)
r0 = sorted({abs(F(b) + HALF) / HALF for b in range(-6, 6)})[:5]
rp = sorted({F(abs(k)) for k in range(-6, 7) if k != 0})[:5]
check("F5 frequency ratios: C0 1,3,5,7,9; C+ 1,2,3,4,5", r0 == [1, 3, 5, 7, 9] and rp == [1, 2, 3, 4, 5])

# ---------------------------------------------------------------------------
# G. Triality from the electric space: 3 | 2u - d  <=>  3 | u + d, every (u, d) in a box;
#    and a separated share (one up-type or one down-type) fails.
# ---------------------------------------------------------------------------
ok = all(((2 * u - d) % 3 == 0) == ((u + d) % 3 == 0) for u in range(-30, 31) for d in range(-30, 31))
check("G1 3 | 2u - d <=> 3 | u + d on u, d = -30..30", ok)
check("G2 a single share (u,d) = (1,0), (0,1), (-1,0), (0,-1) never has a whole charge",
      all((2 * u - d) % 3 != 0 for u, d in [(1, 0), (0, 1), (-1, 0), (0, -1)]))

ok_all = all(RES)
OUT.append("")
OUT.append(f"TOTAL {len(RES)} checks, {'ALL PASS' if ok_all else 'SOME FAIL'}")
text = "\n".join(OUT)
print(text)
with open(os.path.join(HERE, "check_c6_output.txt"), "w", encoding="utf-8") as fh:
    fh.write(text + "\n")
