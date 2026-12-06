"""CHECK-PAST-ZERO-1, script c1: the cancellation that removes F from the regional law.

(a) flux_cancel, pointwise algebra, every symmetric sigma, every V, every covector p (n = 3 labels):
    hypothesis  F k = p(V) b - b(V) p          (b = sigma V, F = 1 - sigma(V,V)/C^2)
    conclusion  F^-1 P p = sigma^-1 (p - k/C^2)  (P p = sigma^-1 p - V p(V)/C^2)
    and the converse: the conclusion, solved for k, gives the hypothesis back (so the two are one
    statement: flux_cancel alone is a rearrangement).
(b) shared_time_curl: with b = C^2 F dw (every F, every w, every point),
    F (iota_u db)(z) = dF(u) b(z) - dF(z) b(u), with (iota_u db)(z) = D_u b(z) - D_z b(u).
(c) the whole pointwise chain of exterior_iff on a member with variable rulers, F not constant and
    V not parallel to dF: sigma(x) a symmetric positive-definite matrix of polynomials, w a polynomial,
    F the positive root of C^2 |dw|^2_{sigma^-1} F^2 + F - 1 = 0 (so that the share of the velocity
    V = sigma^-1 b, b = C^2 F dw, is F, exactly), then at a point, 50 digits:
      a := C^2 P(d sqrt F)/sqrt F  equals (C^2/2) Q, Q = sigma^-1(dF - iota_V db / C^2)
      X := (J/sqrt F) P(d sqrt F)  equals (J/2) Q,  J = sqrt(det sigma)
      div X equals div((J/2) Q)  (second derivatives)
      and the reply's derivation through P(dF)/F = Q.
Run: python -I -B -X utf8 c1_flux_cancel.py
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
results = []


def rec(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


C = sp.symbols("C", positive=True)
# ---------- (a) pointwise algebra ----------
s11, s12, s13, s22, s23, s33 = sp.symbols("s11 s12 s13 s22 s23 s33")
S = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
V = sp.Matrix(sp.symbols("V1:4"))
p = sp.Matrix(sp.symbols("p1:4"))  # covector components
k = sp.Matrix(sp.symbols("k1:4"))
b = S * V
F = 1 - (V.T * S * V)[0] / C**2
Sinv = S.inv()
pV = (p.T * V)[0]
bV = (b.T * V)[0]
Pp = Sinv * p - V * pV / C**2
k_hyp = (pV * b - bV * p) / F
concl_lhs = Pp / F
concl_rhs = Sinv * (p - k_hyp / C**2)
rec("(a1) flux_cancel: hypothesis gives the conclusion (every sigma, V, p)",
    sp.simplify(concl_lhs - concl_rhs) == sp.zeros(3, 1))
# converse: solve conclusion for k
sol = sp.solve(list(Pp / F - Sinv * (p - k / C**2)), list(k), dict=True)
k_sol = sp.Matrix([sol[0][ki] for ki in k])
rec("(a2) flux_cancel converse: the conclusion forces F k = p(V) b - b(V) p (one statement)",
    sp.simplify(F * k_sol - (pV * b - bV * p)) == sp.zeros(3, 1))
rec("(a3) b(V) = (1 - F) C^2 (used in the rearrangement)", sp.simplify(bV - (1 - F) * C**2) == 0)

# ---------- (b) shared_time_curl ----------
x, y, z = sp.symbols("x y z")
X3 = [x, y, z]
Ff = sp.Function("F")(x, y, z)
wf = sp.Function("w")(x, y, z)
bf = [C**2 * Ff * sp.diff(wf, q) for q in X3]  # covector b_j
dF = [sp.diff(Ff, q) for q in X3]
u = sp.symbols("u1:4")
zz = sp.symbols("z1:4")
Db = [[sp.diff(bf[j], X3[i]) for j in range(3)] for i in range(3)]  # Db[i][j] = d_i b_j
iota_uz = sum(u[i] * zz[j] * (Db[i][j] - Db[j][i]) for i in range(3) for j in range(3))
lhs = Ff * iota_uz
rhs = sum(dF[i] * u[i] for i in range(3)) * sum(bf[j] * zz[j] for j in range(3)) - \
    sum(dF[i] * zz[i] for i in range(3)) * sum(bf[j] * u[j] for j in range(3))
rec("(b) shared_time_curl: F iota_u db (z) = dF(u) b(z) - dF(z) b(u) for every F, w, u, z",
    sp.simplify(sp.expand(lhs - rhs)) == 0)

# ---------- (c) the chain on a member with variable rulers ----------
# sigma(x): symmetric, positive definite near the point; w: polynomial
sig = sp.Matrix([[2 + x**2 / 5 + y / 7, sp.Rational(1, 3) + x * y / 11, sp.Rational(1, 5) * z],
                 [sp.Rational(1, 3) + x * y / 11, 3 + y**2 / 6, sp.Rational(1, 4) + x * z / 9],
                 [sp.Rational(1, 5) * z, sp.Rational(1, 4) + x * z / 9, sp.Rational(5, 2) + z**2 / 8]])
w = (x / 3 + y**2 / 5 + x * z / 7 + y * z / 4) / C
Cv = sp.Rational(3, 2)  # a value for C used only inside this numerical identity check (it carries nothing)
sigi = sig.inv()
dw = sp.Matrix([sp.diff(w, q) for q in X3])
q2 = (dw.T * sigi * dw)[0]  # |dw|^2 in sigma^-1
Fm = (-1 + sp.sqrt(1 + 4 * C**2 * q2)) / (2 * C**2 * q2)  # positive root of C^2 q2 F^2 + F - 1 = 0
bm = C**2 * Fm * dw
Vm = sigi * bm
share = 1 - (Vm.T * sig * Vm)[0] / C**2
pt = {x: sp.Rational(3, 10), y: sp.Rational(-1, 7), z: sp.Rational(2, 5), C: Cv}


def ev(e):
    return sp.N(e.subs(pt), 50)


rec("(c0) the member's share 1 - sigma(V,V)/C^2 equals F (50 digits)", abs(ev(share - Fm)) < 1e-45)
# ingredients as functions of place (exact expressions in x, y, z, C)
dFm = sp.Matrix([sp.diff(Fm, q) for q in X3])
Dbm = [[sp.diff(bm[j], X3[i]) for j in range(3)] for i in range(3)]
iotaV = sp.Matrix([sum(Vm[i] * (Dbm[i][j] - Dbm[j][i]) for i in range(3)) for j in range(3)])
Q = sigi * (dFm - iotaV / C**2)
sqF = sp.sqrt(Fm)
dsq = sp.Matrix([sp.diff(sqF, q) for q in X3])


def Pop(cov):
    return sigi * cov - Vm * (cov.T * Vm)[0] / C**2


a_plat = C**2 * Pop(dsq) / sqF
J = sp.sqrt(sig.det())
Xp = (J / sqF) * Pop(dsq)
Yf = (J / 2) * Q
diffs_a = [abs(ev(a_plat[i] - C**2 / 2 * Q[i])) for i in range(3)]
diffs_X = [abs(ev(Xp[i] - Yf[i])) for i in range(3)]
rec("(c1) a = C^2 P(d sqrt F)/sqrt F equals (C^2/2) Q at the point (50 digits)", max(diffs_a) < 1e-40)
rec("(c2) X = (J/sqrt F) P(d sqrt F) equals (J/2) Q at the point (50 digits)", max(diffs_X) < 1e-40)
rec("(c3) the reply's step P(dF)/F = Q at the point", max(abs(ev(Pop(dFm)[i] / Fm - Q[i])) for i in range(3)) < 1e-40)
divX = sum(sp.diff(Xp[i], X3[i]) for i in range(3))
divY = sum(sp.diff(Yf[i], X3[i]) for i in range(3))
rec("(c4) div X equals div((J/2)Q) at the point (second derivatives, 50 digits)", abs(ev(divX - divY)) < 1e-35)
# the member is not a degenerate one
Vn = [ev(Vm[i]) for i in range(3)]
dFn = [ev(dFm[i]) for i in range(3)]
cross = [Vn[1] * dFn[2] - Vn[2] * dFn[1], Vn[2] * dFn[0] - Vn[0] * dFn[2], Vn[0] * dFn[1] - Vn[1] * dFn[0]]
rec("(c5) the member has V not parallel to dF (|V x dF| > 0)", max(abs(c) for c in cross) > 1e-3)
rec("(c6) the member has 0 < F < 1 at the point", 0 < ev(Fm) < 1)
print("    F at the point =", ev(Fm))
print("SUMMARY all True:", all(r for _, r in results))
