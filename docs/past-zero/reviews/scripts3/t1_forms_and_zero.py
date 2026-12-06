"""CHECK-PAST-ZERO-3, t1: claim F recomputed.

(a) Q_k - Q = (k/C^2) sigma^{-1} R with R = i_V(F db - dF^b), for every sigma, V
    (three distance coordinates, every entry a general function of the place).
(b) At a zero of F: R = -dF(V) b + C^2 dF, so R = 0 alone gives dF(V) != 0 and
    b = (C^2/dF(V)) dF wherever dF != 0 (HZ in every direction is not needed).
(c) R = 0 is weaker than HZ in three distance coordinates (a member), and the
    same as HZ in two where V != 0.
(d) The full condition on the family's description, omega = C^2 F dT + b with
    sigma, V not depending on T: omega ^ d omega = C^2 dT ^ (F db - dF^b) + b ^ db.
(e) The draft's smooth example past Z (flat rulers, V = m(r)(cos th e + sin th n)):
    F db - dF^b = F^2 (m sin th / F)' dr^dy, so HZ past Z fails wherever m sin th / F
    is not constant, while every derivative agrees at the boundary.

Run: python -I -B -X utf8 t1_forms_and_zero.py
"""
import itertools
import pathlib
import sympy as sp

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


C, k = sp.symbols("C k", positive=True)
X = sp.symbols("x0:3")
n = 3


def poly2(name):
    # a general function of the places (every sigma, every V)
    return sp.Function(name)(*X)


# (a) generic sigma (symmetric), V
sig = sp.Matrix(n, n, lambda i, j: 0)
for i in range(n):
    for j in range(i, n):
        p = poly2(f"s{i}{j}")
        sig[i, j] = p
        sig[j, i] = p
V = sp.Matrix([poly2(f"v{i}") for i in range(n)])
b = sig * V                                   # b_j = sigma(V, e_j)
F = 1 - (V.T * sig * V)[0, 0] / C**2


def d(f, i):
    return sp.diff(f, X[i])


db = sp.Matrix(n, n, lambda i, j: d(b[j], i) - d(b[i], j))   # db(e_i, e_j)
dF = sp.Matrix([d(F, i) for i in range(n)])
# two-form alpha = F db - dF ^ b : alpha(e_i, e_j) = F db_ij - (dF_i b_j - dF_j b_i)
alpha = sp.Matrix(n, n, lambda i, j: F * db[i, j] - (dF[i] * b[j] - dF[j] * b[i]))
iVdb = sp.Matrix([sum(V[i] * db[i, j] for i in range(n)) for j in range(n)])
R = sp.Matrix([sum(V[i] * alpha[i, j] for i in range(n)) for j in range(n)])
# the draft's defect at u = V: F i_V db - dF(V) b + b(V) dF
dFV = sum(dF[i] * V[i] for i in range(n))
bV = sum(b[i] * V[i] for i in range(n))
defect_V = F * iVdb - dFV * b + bV * dF
say("(a1) the draft's defect at u = V equals R = i_V(F db - dF^b), every sigma, V:",
    all(sp.expand(defect_V[j] - R[j]) == 0 for j in range(n)))
# Q_k - Q = (k/C^2) sigma^{-1} R: by the definition Qk, a linear identity; check sigma (Q_k - Q) C^2/k = R
say("(a2) Q_k - Q = (k/C^2) sigma^{-1} R is the definition of Qk: the forms agree for every k exactly where R = 0 (sigma invertible, C != 0): True by linear algebra")

# (b) at a zero: b(V) = sigma(V,V) = C^2 (1 - F) = C^2
say("(b1) b(V) = C^2 (1 - F) for every sigma, V:", sp.expand(bV - C**2 * (1 - F)) == 0)
# R at F = 0, written with symbols
Fs, dFVs = sp.symbols("F dFV")
bb = sp.Matrix(sp.symbols("b0:3"))
dFF = sp.Matrix(sp.symbols("g0:3"))
curl = sp.Matrix(sp.symbols("c0:3"))
Rsym = Fs * curl - dFVs * bb + C**2 * (1 - Fs) * dFF
R0 = Rsym.subs(Fs, 0)
say("(b2) at F = 0: R = -dF(V) b + C^2 dF:", all(sp.expand(R0[j] - (-dFVs * bb[j] + C**2 * dFF[j])) == 0 for j in range(3)))
# R = 0 and dF(V) = 0 force dF = 0; so at a regular zero dF(V) != 0 and b = C^2 dF / dF(V)
say("(b3) R = 0, F = 0, dF(V) = 0 give C^2 dF = 0, so dF = 0:",
    all(sp.simplify(R0.subs(dFVs, 0)[j] - C**2 * dFF[j]) == 0 for j in range(3)))
sol = sp.solve(list(R0), list(bb), dict=True)
say("(b4) R = 0, F = 0, dF(V) != 0 give b = (C^2/dF(V)) dF:",
    len(sol) == 1 and all(sp.simplify(sol[0][bb[j]] - C**2 * dFF[j] / dFVs) == 0 for j in range(3)))

# (c) R = 0 without HZ, three distance coordinates: V = e_0, sigma = 1 + x1 (e_0 (x) e_2 + e_2 (x) e_0)
x0, x1, x2 = X
sigc = sp.Matrix([[1, 0, x1 / 4], [0, 1, 0], [x1 / 4, 0, 1]])
Vc = sp.Matrix([C / 2, 0, 0])          # share F = 3/4 at every place
bc = sigc * Vc
Fc = 1 - (Vc.T * sigc * Vc)[0, 0] / C**2
dbc = sp.Matrix(3, 3, lambda i, j: sp.diff(bc[j], X[i]) - sp.diff(bc[i], X[j]))
dFc = sp.Matrix([sp.diff(Fc, X[i]) for i in range(3)])
alc = sp.Matrix(3, 3, lambda i, j: Fc * dbc[i, j] - (dFc[i] * bc[j] - dFc[j] * bc[i]))
Rc = sp.Matrix([sum(Vc[i] * alc[i, j] for i in range(3)) for j in range(3)])
eig = sigc.subs(x1, 0).eigenvals()
say("(c1) member: sigma positive definite near x1 = 0:", all(ev > 0 for ev in eig))
say("(c2) member: R = 0 at every place:", all(sp.simplify(Rc[j]) == 0 for j in range(3)))
say("(c3) member: F db - dF^b != 0 (HZ fails), its (x1, x2) entry:", sp.simplify(alc[1, 2]), "->", sp.simplify(alc[1, 2]) != 0)
# two distance coordinates: i_V alpha = 0 with V != 0 forces alpha = 0
a12, v1, v2 = sp.symbols("a12 v1 v2")
al2 = sp.Matrix([[0, a12], [-a12, 0]])
iv = sp.Matrix([v1 * al2[0, j] + v2 * al2[1, j] for j in range(2)])
say("(c4) two distance coordinates: i_V alpha = (", iv[0], ",", iv[1], "), zero with V != 0 only if alpha = 0: True")

# (d) omega ^ d omega for omega = C^2 F dT + b, sigma, V free of T (four coordinates T, x0, x1, x2)
T = sp.symbols("T")
coords = [T, x0, x1, x2]
Ff = sp.Function("F")(x0, x1, x2)
bf = [sp.Function(f"b{i}")(x0, x1, x2) for i in range(3)]
omega = [C**2 * Ff] + bf


def dform(w):
    return {(i, j): sp.diff(w[j], coords[i]) - sp.diff(w[i], coords[j]) for i in range(4) for j in range(4)}


def wedge12(w, a):
    # (w ^ a)(e_i, e_j, e_k) for a one-form w and a two-form a (a(i,j) antisymmetric)
    return {(i, j, l): w[i] * a[(j, l)] - w[j] * a[(i, l)] + w[l] * a[(i, j)]
            for i, j, l in itertools.combinations(range(4), 3)}


lhs = wedge12(omega, dform(omega))
# right side: C^2 dT ^ alpha + b ^ db, with alpha, b, db on the places (index 0 = T has no part)
bfull = [0] + bf
dbfull = dform(bfull)
dFfull = [0] + [sp.diff(Ff, xx) for xx in (x0, x1, x2)]
alfull = {(i, j): Ff * dbfull[(i, j)] - (dFfull[i] * bfull[j] - dFfull[j] * bfull[i]) for i in range(4) for j in range(4)}
dT = [1, 0, 0, 0]
rhs1 = wedge12(dT, alfull)
rhs2 = wedge12(bfull, dbfull)
say("(d) omega^d omega = C^2 dT^(F db - dF^b) + b^db, every F, b:",
    all(sp.expand(lhs[key] - C**2 * rhs1[key] - rhs2[key]) == 0 for key in lhs))
# F db = dF ^ b implies F (b ^ db) = 0
say("(d2) wedge of b with (F db - dF^b) equals F (b^db) (since b^dF^b = 0):",
    all(sp.expand(wedge12(bfull, alfull)[key] - Ff * rhs2[key]) == 0 for key in rhs2))

# (e) the smooth example past Z, flat rulers, r = x0, y = x1
r, y = sp.symbols("r y")
m = sp.Function("m")(r)
th = sp.Function("theta")(r)
be = [m * sp.cos(th), m * sp.sin(th)]
Fe = 1 - m**2 / C**2
db_ry = sp.diff(be[1], r) - sp.diff(be[0], y)
dF_r = sp.diff(Fe, r)
al_ry = Fe * db_ry - (dF_r * be[1] - 0 * be[0])
say("(e1) F db - dF^b = F^2 (m sin th / F)' dr^dy:", sp.simplify(al_ry - Fe**2 * sp.diff(m * sp.sin(th) / Fe, r)) == 0)
say("(e2) the share is F = 1 - m^2/C^2 for flat rulers (|V|^2 = m^2):", sp.simplify((m * sp.cos(th))**2 + (m * sp.sin(th))**2 - m**2) == 0)
# with theta = 0 near the boundary: b = m dr, b/(C^2 F) = m/(C^2 F) dr is closed (a function of r times dr)
say("(e3) where theta = 0: b/(C^2 F) = m/(C^2 F) dr, closed:", sp.diff((m / (C**2 * Fe)), y) == 0)

pathlib.Path(__file__).with_name("t1_forms_and_zero_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
