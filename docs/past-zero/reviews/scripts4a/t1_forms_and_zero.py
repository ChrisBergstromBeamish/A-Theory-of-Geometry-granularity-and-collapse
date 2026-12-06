"""CHECK-PAST-ZERO-4A, t1: the forms, the regular zero, the contracted and the
full spatial equation, recomputed in exact symbolic arithmetic (sympy).

Conventions of the draft (line 27, 55): curlV b x u (z) = u^i z^j (d_i b_j - d_j b_i);
defect F b x u (z) = F curl(u)(z) - dF(u) b(z) + b(u) dF(z); R = defect at u = V.
Every check prints True when it holds. Run: python -I -B -X utf8 t1_forms_and_zero.py
"""
import pathlib
import sympy as sp

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


d = 3
X = sp.symbols("x1:4", real=True)
C = sp.symbols("C", positive=True)


def defect_matrix(F, b):
    """D[i][j] = defect(e_i)(e_j) for fields F (scalar) and b (list) of X."""
    D = sp.zeros(d, d)
    for i in range(d):
        for j in range(d):
            D[i, j] = F * (sp.diff(b[j], X[i]) - sp.diff(b[i], X[j])) - sp.diff(F, X[i]) * b[j] + b[i] * sp.diff(F, X[j])
    return D


# (a) generic sigma and V: the defect is alternating, and R = D^T-contraction with V
sig = sp.Matrix(d, d, lambda i, j: sp.Function(f"s{min(i, j)}{max(i, j)}")(*X))
V = sp.Matrix([sp.Function(f"v{i}")(*X) for i in range(d)])
b = list(sig * V)
F = 1 - (V.T * sig * V)[0, 0] / C**2
D = defect_matrix(F, b)
say("(a1) defect is alternating, generic sigma and V, d = 3:", sp.simplify(D + D.T) == sp.zeros(d, d))
say("(a2) b(V) = C^2 (1 - F) identically:", sp.simplify(sum(b[i] * V[i] for i in range(d)) - C**2 * (1 - F)) == 0)

# (b) at a place with F = 0: R(z) = -dF(V) b(z) + b(V) dF(z) with b(V) = C^2
p = sp.Matrix(sp.symbols("p1:4", real=True))
bb = sp.Matrix(sp.symbols("b1:4", real=True))
Vv = sp.Matrix(sp.symbols("w1:4", real=True))
pV = (p.T * Vv)[0, 0]
R0 = -pV * bb + C**2 * p          # R at F = 0 with b(V) = C^2
# R0 = 0 and p != 0 force pV != 0 (else C^2 p = 0) and b = C^2 p / pV
say("(b1) R = 0 at F = 0 with pV = 0 gives C^2 p = 0:", sp.simplify(R0.subs(pV, 0) - C**2 * p) == sp.zeros(3, 1))
bsol = C**2 * p / pV
say("(b2) b = (C^2/dF(V)) dF solves R = 0 at F = 0:", sp.simplify((-pV * bsol + C**2 * p)) == sp.zeros(3, 1))

# (c) zero_HZ_iff_contracted: at F = 0, the full defect is b wedge dF terms only;
#     R = 0 (with b(V) = C^2 != 0) makes b parallel to dF, so b ^ dF = 0 and the full defect is zero.
Dfull0 = sp.Matrix(3, 3, lambda i, j: -p[i] * bsol[j] + bsol[i] * p[j])
say("(c) at F = 0, R = 0 gives the full defect zero (b parallel to dF):", sp.simplify(Dfull0) == sp.zeros(3, 3))

# (d) rotating_defect: sigma = identity, V = v cos(x3) e1 + v sin(x3) e2, 0 < v < C
v = sp.symbols("v", positive=True)
Vr = [v * sp.cos(X[2]), v * sp.sin(X[2]), 0]
Fr = 1 - (Vr[0]**2 + Vr[1]**2) / C**2
Dr = defect_matrix(sp.simplify(Fr), Vr)
Rr = sp.simplify(Dr.T * sp.Matrix(Vr))   # R(z) = sum_i V^i D[i][z]
say("(d1) rotating velocity: F = 1 - v^2/C^2 constant:", sp.simplify(Fr - (1 - v**2 / C**2)) == 0)
say("(d2) R = 0 at every place:", sp.simplify(sp.Matrix([sum(Vr[i] * Dr[i, j] for i in range(3)) for j in range(3)])) == sp.zeros(3, 1))
W = [-v * sp.sin(X[2]), v * sp.cos(X[2]), 0]
val = sp.simplify(sum(W[j] * Dr[2, j] for j in range(3)))
say("(d3) full defect(e3)(W) =", val, "; equals F v^2, nonzero for 0 < v < C:", sp.simplify(val - (1 - v**2 / C**2) * v**2) == 0)

# (e) defect_tangents: an alternating D with D(V, .) = 0 satisfies D(u, w) = D(Pu, Pw),
#     P u = u - (p(u)/p(V)) V, for any p with p(V) != 0
a12, a13, a23 = sp.symbols("a12 a13 a23", real=True)
Dg = sp.Matrix([[0, a12, a13], [-a12, 0, a23], [-a13, -a23, 0]])
sol = sp.solve(list(Dg.T * Vv), [a12, a13], dict=True)  # impose D(V,.) = 0 (rank-2 system)
Dg2 = Dg.subs(sol[0])
P = sp.eye(3) - Vv * p.T / pV
u = sp.Matrix(sp.symbols("u1:4", real=True))
w = sp.Matrix(sp.symbols("z1:4", real=True))
lhs = (u.T * Dg2 * w)[0, 0]
rhs = ((P * u).T * Dg2 * (P * w))[0, 0]
say("(e) D(V, .) = 0 gives D(u, w) = D(Pu, Pw):", sp.simplify(lhs - rhs) == 0)

# (f) zero_velocity: sigma V = (C^2/p(V)) p  =>  p(V)^2 = C^2 p(sigma^-1 p)
S = sp.Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 4]])     # a positive definite symmetric example
pv = sp.symbols("pv", real=True)
Vz = (C**2 / pv) * S.inv() * p
eq = sp.simplify((p.T * Vz)[0, 0] - pv)              # p(V) = pv must hold
pv_sq = sp.solve(sp.Eq((p.T * Vz)[0, 0], pv), pv)
say("(f) p(V)^2 = C^2 p(S^-1 p) for both roots:",
    all(sp.simplify(r**2 - C**2 * (p.T * S.inv() * p)[0, 0]) == 0 for r in pv_sq), "; roots differ only in sign:",
    sp.simplify(pv_sq[0] + pv_sq[1]) == 0)

# (g) ruler_blocks: s(u, w) = b(u) b(w)/b(v) + s(Pu, Pw), b = s v, P z = z - (b(z)/b(v)) v
Sg = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"S{min(i, j)}{max(i, j)}", real=True))
vv = sp.Matrix(sp.symbols("q1:4", real=True))
bv = Sg * vv
bvv = (vv.T * Sg * vv)[0, 0]
Pb = sp.eye(3) - vv * bv.T / bvv
lhs = (u.T * Sg * w)[0, 0]
rhs = (bv.T * u)[0, 0] * (bv.T * w)[0, 0] / bvv + ((Pb * u).T * Sg * (Pb * w))[0, 0]
say("(g1) ruler_blocks identity, generic symmetric s:", sp.simplify(lhs - rhs) == 0)
say("(g2) b(Pu) = 0:", sp.simplify((bv.T * (Pb * u))[0, 0]) == 0)

p_ = pathlib.Path(__file__).with_name("t1_forms_and_zero_output.txt")
p_.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
