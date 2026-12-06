"""FIX-DERIVE-COLOUR-C6: the gradient slot (CHECK-COLOUR-C6, section 7, item 3).

Question: does "not eight" still hold on the approved colour row (one real value on a
connected one-dimensional carrier, msg_1070's table; `values7 .colour = R`) when the `grad`
slot of `FreezeGeoDefs.QuadraticForm` is its wider form (any Hermitian nonnegative form),
and not only the gradient form of FREEZE-GEO-DEFS 1.1 item 4's words?

Everything here is exact: sympy integers and rationals, exact trigonometric integrals,
exact matrix ranks. No floating point.

Run:  python -I -B -X utf8 fix_c6_slot.py
"""
import itertools
import sys

import sympy as sp

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))


def lie_dim(N, conditions):
    """Dimension of {X real N x N : every linear condition f(X) = 0}, exact."""
    xs = sp.symbols("x0:%d" % (N * N))
    X = sp.Matrix(N, N, xs)
    eqs = []
    for f in conditions:
        M = f(X)
        eqs.extend(list(M))
    A, _ = sp.linear_eq_to_matrix(eqs, xs)
    return N * N - A.rank()


def antisym(X):
    return X + X.T


def commutes_with(B):
    return lambda X: X * B - B * X


def keeps_form(B):
    return lambda X: X.T * B + B * X


def complex_structure(n):
    """J0 on R^(2n) = C^n, coordinates (Re z1, Im z1, ..., Re zn, Im zn)."""
    J = sp.zeros(2 * n, 2 * n)
    for k in range(n):
        J[2 * k, 2 * k + 1] = -1
        J[2 * k + 1, 2 * k] = 1
    return J


def real_diag_on_complex(entries):
    """A Hermitian diagonal map of C^n, as a real 2n x 2n matrix."""
    n = len(entries)
    A = sp.zeros(2 * n, 2 * n)
    for k, a in enumerate(entries):
        A[2 * k, 2 * k] = a
        A[2 * k + 1, 2 * k + 1] = a
    return A


print("== S1. Item 4's words: the isotropic gradient form keeps every map of V keeping its inner product")
for n in range(1, 5):
    d_o = lie_dim(n, [antisym])
    check("S1a dim o(%d) = n(n-1)/2 = %d" % (n, n * (n - 1) // 2), d_o == n * (n - 1) // 2, "got %d" % d_o)
for n in range(1, 4):
    J = complex_structure(n)
    d_u = lie_dim(2 * n, [antisym, commutes_with(J)])
    check("S1b dim u(%d) = n^2 = %d" % (n, n * n), d_u == n * n, "got %d" % d_u)

print("== S2. The slot: an anisotropic grad, q(u,u) = integral of <grad u, A grad u> with A positive, not a multiple of 1")
J4 = complex_structure(4)
A4 = real_diag_on_complex([1, 1, 2, 2])
d = lie_dim(8, [antisym, commutes_with(J4), keeps_form(A4)])
check("S2a C^4, A = diag(1,1,2,2): maps keeping V's inner product and q: u(2)+u(2), dim 8", d == 8, "got %d" % d)
A8 = sp.diag(1, 1, 1, 1, 2, 2, 3, 3)
d = lie_dim(8, [antisym, keeps_form(A8)])
check("S2b R^8, A = diag(1,1,1,1,2,2,3,3): o(4)+o(2)+o(2), dim 8", d == 8, "got %d" % d)
# the same anisotropic q on the approved row's values: V = R has no anisotropic A
d = lie_dim(1, [antisym])
check("S2c V = R (the approved row): o(1) = 0 for every action; no anisotropic A exists on one real value", d == 0)

print("== S3. The approved row on the slot: one real value on the twisted loop (C0's carrier)")
th = sp.symbols("theta", real=True)
half = sp.Rational(1, 2)
ms = [half, 3 * half, 5 * half]          # bands |m| = 1/2, 3/2, 5/2 (truncation for the check only)
modes = []                                # (label, function, |m|)
for m in ms:
    modes.append(("cos %s" % m, sp.sqrt(2) * sp.cos(m * th), m))
    modes.append(("sin %s" % m, sp.sqrt(2) * sp.sin(m * th), m))


def pair(f, g):
    """L2 pairing on the marked circle, measure d theta / 2 pi on [0, 2 pi]."""
    return sp.simplify(sp.integrate(f * g, (th, 0, 2 * sp.pi)) / (2 * sp.pi))


# antiperiodic return of every mode: w(theta + 2 pi) = - w(theta)
ok = all(sp.simplify(f.subs(th, th + 2 * sp.pi) + f) == 0 for _, f, _ in modes)
check("S3a every mode returns times -1 after 2 pi (the twisted loop)", ok)
G = sp.Matrix(len(modes), len(modes), lambda i, j: pair(modes[i][1], modes[j][1]))
check("S3b the modes are orthonormal (exact Gram matrix = identity)", G == sp.eye(len(modes)))

# C0's own form (item 4's words, `formC` = `circleGrad`): q0(f, g) = pair(f', g')
Q0 = sp.Matrix(len(modes), len(modes),
               lambda i, j: pair(sp.diff(modes[i][1], th), sp.diff(modes[j][1], th)))
lam0 = [m ** 2 for _, _, m in modes]
check("S3c C0's gradient form is diagonal on the modes with lambda = m^2", Q0 == sp.diag(*lam0))


def levels(lams):
    out = {}
    for lam in lams:
        out[lam] = out.get(lam, 0) + 1
    return out


lv0 = levels(lam0)
check("S3d C0: every level holds g = 2 oscillators (cos, sin of one band)", all(g == 2 for g in lv0.values()),
      str(lv0))

# The slot's wider form: q1(f, g) = sum_j lam1_j x_j(f) x_j(g), lam1 = C0's except that
# cos(3 theta/2) is put at 1/4 (finitely many eigenvalues changed: the energy sum keeps C0's tail).
lam1 = list(lam0)
lam1[2] = sp.Rational(1, 4)               # index 2 is cos(3 theta / 2)
coef = sp.symbols("c0:%d" % len(modes))
f_gen = sum(c * f for c, (_, f, _) in zip(coef, modes))
coef2 = sp.symbols("e0:%d" % len(modes))
g_gen = sum(c * f for c, (_, f, _) in zip(coef2, modes))


def q1(f, g):
    return sp.expand(sum(l * pair(e, f) * pair(e, g) for l, (_, e, _) in zip(lam1, modes)))


Q1 = sp.Matrix(len(modes), len(modes), lambda i, j: q1(modes[i][1], modes[j][1]))
check("S3e the slot's form is symmetric (Hermitian over R)", Q1 == Q1.T)
check("S3f the slot's form is nonnegative (every eigenvalue >= 0)", all(l >= 0 for l in lam1))
ok = all(sp.simplify(q1(modes[j][1], g_gen) - lam1[j] * pair(modes[j][1], g_gen)) == 0
         for j in range(len(modes)))
check("S3g eigen relation q1(e_j, psi) = lambda_j <e_j, psi> on the span (IsSpectral.eigen)", ok)
ok = sp.simplify(q1(f_gen, f_gen) - sum(l * c ** 2 for l, c in zip(lam1, coef))) == 0
check("S3h energy relation q1(phi, phi) = sum lambda_j x_j^2 (ModesComplete.energy, on the span)", ok)
lv1 = levels(lam1)
check("S3i the slot's form has a level with g = 3 (cos 1/2, sin 1/2, cos 3/2 at lambda = 1/4)",
      lv1[sp.Rational(1, 4)] == 3, str(lv1))
check("S3j the slot's form is not C0's gradient form (item 4's words give lambda(cos 3/2) = 9/4)",
      Q1 != Q0)

print("== S4. X-level on a level of g oscillators: sp(2g, R) and so(2g), exact")


def omega(g):
    W = sp.zeros(2 * g, 2 * g)
    for k in range(g):
        W[2 * k, 2 * k + 1] = 1
        W[2 * k + 1, 2 * k] = -1
    return W


for g in range(1, 5):
    dl = lie_dim(2 * g, [antisym, keeps_form(omega(g))])
    check("S4a dim(sp(2g) and so(2g)) = g^2 at g = %d" % g, dl == g * g, "got %d" % dl)
dl3 = lie_dim(6, [antisym, keeps_form(omega(3))])
# the level's common phase is X = omega(3) itself (it rotates every oscillator alike)
W3 = omega(3)
check("S4b the level's common phase lies in the level's group", (W3 + W3.T) == sp.zeros(6, 6)
      and (W3.T * W3 + W3 * W3) == sp.zeros(6, 6))
check("S4c at g = 3: X-level 9, and 8 without the level's common phase", dl3 == 9 and dl3 - 1 == 8)
check("S4d g^2 = 8 has no whole root (with the level's phase counted, X-level is never 8)",
      all(g * g != 8 for g in range(0, 100)) and sp.solve(sp.Symbol("g") ** 2 - 8) == [-2 * sp.sqrt(2), 2 * sp.sqrt(2)])
check("S4e g^2 - 1 = 8 exactly at g = 3 among the whole numbers",
      [g for g in range(0, 100) if g * g - 1 == 8] == [3])

print("== S5. Every multiplicity g occurs on the slot (equalise g eigenvalues of the modes)")
for g in range(1, 6):
    lam = [sp.Integer(k + 1) for k in range(6)]
    for k in range(g):
        lam[k] = sp.Integer(1)
    check("S5 g = %d: a level with g oscillators" % g, levels(lam)[1] == g)

print("== S6. X-value on the approved row is 0 for every action; X-turn <= 1 (argument in the text)")
check("S6 o(1) = 0", lie_dim(1, [antisym]) == 0)

n_fail = sum(1 for _, ok in RESULTS if not ok)
print("RESULT: %d checks, %s" % (len(RESULTS), "ALL PASS" if n_fail == 0 else "%d FAIL" % n_fail))
sys.exit(0 if n_fail == 0 else 1)
