# mirror_lift_checks.py: the checks of DERIVE-MIRROR-LIFT (row R581, attr-handedness C2).
# Not load bearing: the derivation is algebra; this script recomputes it (sympy, exact).
# Run: python -I -B -X utf8 mirror_lift_checks.py   (output: mirror_lift_checks_output.txt beside it)
import os
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "mirror_lift_checks_output.txt")
LINES = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


I = sp.I
sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])]


def cplx(name):
    x, y = sp.symbols(name + "_r " + name + "_i", real=True)
    return x + I * y


def bloch(u):
    return [sp.expand((u.H * s * u)[0]) for s in sig]


say("DERIVE-MIRROR-LIFT checks (sympy, exact)")

# 1. Cayley-Hamilton for every 2x2 matrix: w*w = tr(w) w - det(w) 1; so with det w = 1,
#    w*w = 1 <=> tr(w) w = 2 * 1 <=> w = +-1.
a, b, c, d = sp.symbols("a b c d")
w = sp.Matrix([[a, b], [c, d]])
ch = sp.simplify(w * w - (w.trace() * w - w.det() * sp.eye(2)))
say("1. Cayley-Hamilton w^2 = tr(w) w - det(w) 1 for every 2x2 w:", ch == sp.zeros(2, 2))
# solve w^2 = 1, det w = 1 over C
sol = sp.solve([sp.expand((w * w - sp.eye(2))[i]) for i in range(4)] + [a * d - b * c - 1], [a, b, c, d], dict=True)
say("   solutions of w^2 = 1 with det w = 1:", sol)

# 2. the lowest doublet's winding under right translation by w (first column (al, be) of w)
z1, z2, u1, u2, al, be = [cplx(n) for n in ("z1", "z2", "u1", "u2", "al", "be")]
z = sp.Matrix([z1, z2])
zp = sp.Matrix([-sp.conjugate(z2), sp.conjugate(z1)])
U = sp.Matrix.hstack(z, zp)                         # a point of K = SU(2) (det = |z|^2)
u = sp.Matrix([u1, u2])
wSU = sp.Matrix([[al, -sp.conjugate(be)], [be, sp.conjugate(al)]])   # every element of SU(2) (|al|^2+|be|^2 = 1)
Phi = lambda Umat, uu: sp.sqrt(2) * (Umat[:, 0].H * uu)[0]
Phi_perp = lambda Umat, uu: sp.sqrt(2) * (Umat[:, 1].H * uu)[0]
lhs = sp.expand(Phi(U * wSU, u))
rhs = sp.expand(sp.conjugate(al) * Phi(U, u) + sp.conjugate(be) * Phi_perp(U, u))
say("2. Phi_u(U w) = conj(al) Phi_u(U) + conj(be) Phi'_u(U) for every U, w, u:", sp.simplify(lhs - rhs) == 0)
chi = sp.symbols("chi", real=True)
t = sp.Matrix([[sp.exp(I * chi), 0], [0, sp.exp(-I * chi)]])
c1 = sp.simplify(Phi(U * t, u) - sp.exp(-I * chi) * Phi(U, u))
c2 = sp.simplify(Phi_perp(U * t, u) - sp.exp(I * chi) * Phi_perp(U, u))
say("   right character: Phi_u(U t) = e^{-i chi} Phi_u(U):", c1 == 0, "; Phi'_u(U t) = e^{+i chi} Phi'_u(U):", c2 == 0)
# w in the right circle (be = 0) keeps the winding; w = +-1 are in it
th = sp.symbols("theta", real=True)
wT = sp.Matrix([[sp.exp(I * th), 0], [0, sp.exp(-I * th)]])
kept = sp.simplify(Phi(U * t * wT, u) - sp.exp(-I * chi) * Phi(U * wT, u))
say("   w in the right circle: Phi_u((U t) w) = e^{-i chi} Phi_u(U w):", kept == 0)
wW = sp.Matrix([[0, -1], [1, 0]])
rev = sp.simplify(Phi(U * t * wW, u) - sp.exp(I * chi) * Phi(U * wW, u))
say("   w the half-turn [[0,-1],[1,0]]: the character is reversed (e^{+i chi}):", rev == 0)
for sgn in (1, -1):
    say("   w = %+d: Phi_u(U w) = Phi_{%+d u}(U):" % (sgn, sgn), sp.simplify(Phi(U * (sgn * sp.eye(2)), u) - Phi(U, sgn * u)) == 0)

# 3. left rotation by g: Phi_u(g^{-1} U) = Phi_{g u}(U) for g in SU(2)
g = sp.Matrix([[al, -sp.conjugate(be)], [be, sp.conjugate(al)]])
N = sp.expand(al * sp.conjugate(al) + be * sp.conjugate(be))
ginv_unnorm = g.H  # g^{-1} = g^H / N; on SU(2) (N = 1) g^{-1} = g^H
left = sp.simplify(Phi(ginv_unnorm * U, u) - Phi(U, g * u))
say("3. Phi_u(g^H U) = Phi_{g u}(U) (g^{-1} = g^H on SU(2)):", left == 0)

# 4. the readings: bloch(g u) = R(g) bloch(u), R(g)_{ij} = (1/2) tr(sigma_j g^H sigma_i g)
R = sp.Matrix(3, 3, lambda i, j: sp.expand(sp.Rational(1, 2) * (sig[j] * g.H * sig[i] * g).trace()))
Rreal = all(sp.simplify(sp.im(sp.expand_complex(R[i, j]))) == 0 for i in range(3) for j in range(3))
say("4. R(g) real:", Rreal)
bg = bloch(g * u)
bu = bloch(u)
ident = all(sp.simplify(sp.expand(bg[i] - sum(R[i, j] * bu[j] for j in range(3)))) == 0 for i in range(3))
say("   bloch(g u) = R(g) bloch(u) for every u and every g = [[al, -conj be],[be, conj al]] (no normalization):", ident)
RRt = sp.simplify(sp.expand(R * R.T - N ** 2 * sp.eye(3)))
say("   R R^T = (|al|^2+|be|^2)^2 1:", RRt == sp.zeros(3, 3))
detR = sp.simplify(sp.expand(R.det() - N ** 3))
say("   det R = (|al|^2+|be|^2)^3:", detR == 0)
# the turn about z by g = diag(e^{-i th/2}, e^{i th/2})
gz = sp.Matrix([[sp.exp(-I * th / 2), 0], [0, sp.exp(I * th / 2)]])
Rz = sp.Matrix(3, 3, lambda i, j: sp.simplify(sp.Rational(1, 2) * (sig[j] * gz.H * sig[i] * gz).trace()))
say("   R(diag(e^{-i th/2}, e^{i th/2})) =", Rz.tolist())
# bloch(-u) = bloch(u)
say("   bloch(-u) = bloch(u):", all(sp.simplify(x - y) == 0 for x, y in zip(bloch(-u), bu)))

# 5. the mirror: R = eps R(g0) (eps = +-1, |al|^2+|be|^2 = 1), the doublet u -> w g0 u (w = +-1):
#    S' = (Q/2) bloch(w g0 u) equals (det R) R S with S = (Q/2) bloch(u)
Q = sp.symbols("Q", positive=True)
ok = True
for eps in (1, -1):
    for wsg in (1, -1):
        Rm = eps * R
        Sp = [Q / 2 * x for x in bloch(wsg * (g * u))]
        S = sp.Matrix([Q / 2 * x for x in bu])
        # det(eps R(g0)) = eps^3 det R(g0) = eps^3 N^3 (check 4); N = 1 on SU(2), so det R = eps^3 there.
        # The identity checked, with no normalization used: (Q/2) bloch(w g0 u) = eps^3 (eps R(g0)) S.
        ok = ok and all(sp.simplify(sp.expand(Sp[i] - eps ** 3 * (Rm * S)[i])) == 0 for i in range(3))
say("5. for eps, w in {+1, -1}: (Q/2) bloch(w g0 u) = eps^3 (eps R(g0)) S identically; with det(eps R(g0))"
    " = eps^3 N^3 = eps^3 on SU(2) (check 4) this is S' = (det R) R S:", ok)

# 6. the handed reading: h' = (det R) h (as in handed_reading (ii)) on the same data
p1, p2, p3 = sp.symbols("p1 p2 p3", real=True)
p = sp.Matrix([p1, p2, p3])
ok6 = True
for eps in (1, -1):
    Rm = eps * R
    S = sp.Matrix([Q / 2 * x for x in bu])
    Sp = Rm * S * eps ** 3  # (det R) R S with det R = eps^3 * N^3 = eps^3 on SU(2)
    hp = sp.expand((Sp.T * (Rm * p))[0])
    h = sp.expand((S.T * p)[0])
    # (R S).(R p) = N^2 S.p ; with N = 1: h' = eps^3 * eps^2 h = eps h
    expr = sp.expand(hp - eps ** 3 * eps ** 2 * N ** 2 * h)
    ok6 = ok6 and sp.simplify(expr) == 0
say("6. with S' = eps^3 (eps R(g0)) S: S'.(eps R(g0) p) = eps^3 eps^2 N^2 (S.p) identically; on SU(2)"
    " (N = 1) this is h' = (det R) h:", ok6)

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")
