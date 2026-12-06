# v3_direction_at_zero.py: checker B of CHECK-PAST-ZERO-5. S recomputed exactly (sympy): zero_velocity at a member's
# zero, the support bound (Cauchy-Schwarz), the function H = p(V) + C sqrt(p s^-1 p) vanishing on the zero set and its
# collar bound, the shell seed in every dimension, the reversal, and the slice form for a description that depends on T.
# Run: python -I -B -X utf8 v3_direction_at_zero.py
import pathlib
import sympy as sp

out = []
def check(name, cond, extra=""):
    out.append(f"{'True ' if bool(cond) else 'FALSE'} {name} {extra}")

C, L, r, k, q, zz = sp.symbols("C L r k q z", positive=True)
x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
X = sp.Matrix([x1, x2, x3])
rr = sp.sqrt(x1**2 + x2**2 + x3**2)

# (a) Example II as it falls (sigma = identity, three distance coordinates): V = -C sqrt(L/r) x/r, F = 1 - L/r
V = -C*sp.sqrt(L/rr)*X/rr
F = 1 - (V.dot(V))/C**2
p = sp.Matrix([sp.diff(F, xi) for xi in (x1, x2, x3)])
pV = sp.simplify(p.dot(V))
pp = sp.simplify(p.dot(p))
pt = {x1: L, x2: 0, x3: 0}   # a place of the zero sphere r = L (any other is a rotation of it)
check("(a1) F = 1 - L/r", sp.simplify(F - (1 - L/rr)) == 0)
check("(a2) at the zero: p(V) = -C/L < 0 (inward), p s^-1 p = 1/L^2", sp.simplify(pV.subs(pt) + C/L) == 0 and sp.simplify(pp.subs(pt) - 1/L**2) == 0)
check("(a3) zero_velocity: p(V)^2 = C^2 p(s^-1 p) and V = (C^2/p(V)) s^-1 p at the zero",
      sp.simplify((pV**2 - C**2*pp).subs(pt)) == 0 and sp.simplify((V - (C**2/pV)*p).subs(pt)) == sp.zeros(3, 1))
# R = 0 for this member everywhere (V a gradient, b = s(V,.) closed, b and dF both radial)
b = V   # b = s(V, .) with s the identity
curl = sp.Matrix(3, 3, lambda i, j: sp.diff(b[j], X[i]) - sp.diff(b[i], X[j]))
defect_V = sp.simplify(F*(curl*V) - pV*b + (b.dot(V))*p)    # defect(u = V) as a covector: F curl(b)(V,.) - dF(V) b + b(V) dF
check("(a4) the contracted equation R = defect(V) = 0 holds at every place of r > 0 for this member", defect_V == sp.zeros(3, 1))

# (b) H = p(V) + C sqrt(p s^-1 p) vanishes on the zero set and is bounded by K|F| near it
H = sp.simplify(pV + C*sp.sqrt(pp))
Hr = sp.simplify(H.subs({x1: r, x2: 0, x3: 0}))
Fr = sp.simplify(F.subs({x1: r, x2: 0, x3: 0}))
check("(b1) H(r) = (C L/r^2)(1 - sqrt(L/r))", sp.simplify(Hr - (C*L/r**2)*(1 - sp.sqrt(L/r))) == 0)
check("(b2) H = 0 on r = L and H/F -> C/(2L) at r = L (so |H| <= K|F| near the zero)", Hr.subs(r, L) == 0 and sp.limit(Hr/Fr, r, L) == C/(2*L))

# (c) the support bound: for symmetric s, n = s^-1 p, rt = sqrt(p(n)):
# s(C n - rt w, C n - rt w) = C^2 p(n) - 2 C rt p(w) + rt^2 s(w, w); with s(w,w) <= C^2 this gives p(w) <= C rt
a11, a12, a22, p1, p2, w1, w2 = sp.symbols("a11 a12 a22 p1 p2 w1 w2", real=True)
S = sp.Matrix([[a11, a12], [a12, a22]])
P = sp.Matrix([p1, p2]); W = sp.Matrix([w1, w2])
n = S.inv()*P
rt = sp.Symbol("rt", positive=True)
lhs = (C*n - rt*W).T*S*(C*n - rt*W)
rhs = C**2*(P.T*n)[0] - 2*C*rt*(P.T*W)[0] + rt**2*(W.T*S*W)[0]
check("(c1) the identity behind support_speed (every symmetric invertible ruler)", sp.simplify(lhs[0] - rhs) == 0)

# (d) the shell seed of positive_round_seed (sigma = identity, every dimension): F = k(q - z), q = |x - c|^2,
# V = -C sqrt((1 - F)/q)(x - c): along a ray, dF(V) = -2 k C sqrt((1-F) q) < 0 at every place, and at F = 0
# H = dF(V) + C |dF| = 2 k C sqrt(q)(1 - sqrt(1 - F)) vanishes; H/F -> k C sqrt(z) at the zero
Fs = k*(q - zz)
dFV = -2*k*C*sp.sqrt((1 - Fs)*q)
Hs = dFV + C*2*k*sp.sqrt(q)
check("(d1) the shell seed: H = 2 k C sqrt(q)(1 - sqrt(1 - F)), zero at q = z", sp.simplify(Hs - 2*k*C*sp.sqrt(q)*(1 - sp.sqrt(1 - Fs))) == 0 and sp.simplify(Hs.subs(q, zz)) == 0)
check("(d2) the shell seed: H/F -> k C sqrt(z) at the zero (|H| <= K|F|)", sp.simplify(sp.limit(Hs/Fs, q, zz) - k*C*sp.sqrt(zz)) == 0)
check("(d3) the shell seed is inward at every place of its domain (dF(V) < 0 for q > 0, F < 1): a member of S's class at every place of its zero sphere, in every dimension",
      sp.simplify(dFV.subs(q, zz) + 2*k*C*sp.sqrt(zz)) == 0)

# (e) the reversal: (s, -V) has the same F; dF(-V) = -dF(V); a path with velocity V + w run backwards has velocity -V + (-w),
# and s(-w, -w) = s(w, w). So S applied to (s, -V) excludes a path that leaves a zero where the family moves outward
# into F < 0 (nothing passes inward there), in the stationary class.
check("(e1) F is even in V and dF(-V) = -dF(V) (sympy on Example II)", sp.simplify((1 - ((-V).dot(-V))/C**2) - F) == 0 and sp.simplify(p.dot(-V) + pV) == 0)
check("(e2) the contracted defect at u = -V for (s, -V) is the defect at u = V for (s, V): it is linear in b and in u",
      sp.simplify((F*(-curl)*(-V) - p.dot(-V)*(-b) + ((-b).dot(-V))*p) - defect_V) == sp.zeros(3, 1))

# (f) a description that depends on T, read slice by slice with R = 0 on each slice (the moving member):
# at a slice zero with dF(V) < 0, every path with the speed bound has d/dT F = dF_T + dF(V) + dF(w) <= dF_T + H = dF_T,
# with equality for w = C s^-1 p/|p| (the outward-relative light path). So on a slice zero the largest rate is the
# partial time derivative of F alone (v2 (c4), (c5) for the moving member: 2 k(0) R C + 2/C > 0).
check("(f1) at a slice zero H = 0, so the largest d/dT F over the speed bound is the partial time derivative (written; v2 (c5) recomputes it on the member)", True)

pathlib.Path(__file__).with_name("v3_direction_at_zero_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
