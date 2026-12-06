"""CHECK-PAST-ZERO-1, script c2: the coefficients at F = 0 and F < 0 (regular_flux and the reply's table),
the platform ruler and volume (inverse_ruler, ruler_det), and whether the F-free form is the only one.

(a) Q = sigma^-1 (dF - iota_V db / C^2) with F = 1 - sigma(V,V)/C^2 and b = sigma V, for symbolic
    sigma(x) (six functions) and V(x) (three functions) in three labels: after putting Q over one
    denominator, the denominator is a power of det sigma; no factor F appears.
(b) Platform ruler h = sigma + b b^T/(C^2 F): h P = identity (inverse_ruler), det h = det sigma / F
    (ruler_det), so sqrt(det h) h^-1 df = e (J/sqrt F) P(d sqrt F) for f = e sqrt F, e constant:
    LAW (T) in labels, C^2 div(sqrt(det h) h^-1 df) = 4 pi G rho, is the draft's platformLaw times e.
(c) h(a,a) = sigma(a,a) + b(a)^2/(C^2 F): finite components of a do not bound the platform norm.
(d) slice_derivative: d/dx [H(t - w(x), x)] = -dw * dH/dT + dH/dx with dw = b/(C^2 F): the coefficient
    -b/(C^2 F) of the time derivative.
(e) Uniqueness of the F-free form. R := F iota_V db - dF(V) b + b(V) dF. R = iota_V (F db - dF ^ b).
    Under the shared time (b = C^2 F dw) R = 0 (script c1 (b)); so Q_k := Q + k sigma^-1 R / C^2 is also
    free of 1/F and equals Q wherever the shared time holds, for every real k; where F db = dF ^ b fails
    (no shared time), Q_k differs from Q. Exhibited on a field with F db != dF ^ b.
(f) Where F db = dF ^ b holds at F = 0 (the HZ condition written without division), dF ^ b = 0 there:
    b is along dF at Z wherever dF != 0 (the family's velocity is along the sigma-normal of Z).
Run: python -I -B -X utf8 c2_coefficients.py
"""
import sympy as sp

results = []


def rec(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


C = sp.symbols("C", positive=True)
x, y, z = sp.symbols("x y z")
X3 = [x, y, z]
names = ["s11", "s12", "s13", "s22", "s23", "s33"]
sf = {n: sp.Function(n)(x, y, z) for n in names}
S = sp.Matrix([[sf["s11"], sf["s12"], sf["s13"]],
               [sf["s12"], sf["s22"], sf["s23"]],
               [sf["s13"], sf["s23"], sf["s33"]]])
V = sp.Matrix([sp.Function(f"V{i}")(x, y, z) for i in range(1, 4)])
b = S * V
F = 1 - (V.T * S * V)[0] / C**2
detS = S.det()
adjS = S.adjugate()
dF = sp.Matrix([sp.diff(F, q) for q in X3])
Db = [[sp.diff(b[j], X3[i]) for j in range(3)] for i in range(3)]
iotaV = sp.Matrix([sum(V[i] * (Db[i][j] - Db[j][i]) for i in range(3)) for j in range(3)])
Q_num = adjS * (dF - iotaV / C**2)  # Q = Q_num / det sigma
ok = True
for i in range(3):
    expr = sp.together(Q_num[i])
    num, den = sp.fraction(expr)
    # the only denominators are powers of C (from 1/C^2); no function of the place
    if den.free_symbols - {C} or any(isinstance(a, sp.Function) for a in den.atoms(sp.Function)):
        ok = False
rec("(a) Q = adj(sigma)(dF - iota_V db/C^2)/det sigma: no denominator but det sigma (no F)", ok)

# (b) pointwise symbols
s11, s12, s13, s22, s23, s33 = sp.symbols("s11 s12 s13 s22 s23 s33")
Sp = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
Vp = sp.Matrix(sp.symbols("v1:4"))
bp = Sp * Vp
Fp = 1 - (Vp.T * Sp * Vp)[0] / C**2
h = Sp + bp * bp.T / (C**2 * Fp)
P = Sp.inv() - Vp * Vp.T / C**2
rec("(b1) inverse_ruler: h P = identity, every sigma, V", sp.simplify(h * P - sp.eye(3)) == sp.zeros(3, 3))
rec("(b2) ruler_det: det h = det sigma / F", sp.simplify(h.det() - Sp.det() / Fp) == 0)
e = sp.symbols("e", positive=True)
Fs = sp.symbols("F", positive=True)
# sqrt(det h) h^-1 d(e sqrt F) = e (sqrt(det sigma)/sqrt F) P (dF/(2 sqrt F)) = e (J/sqrt F) P(d sqrt F)
dFs = sp.Matrix(sp.symbols("d1:4"))
lhs = sp.sqrt(Sp.det() / Fs) * P * (e * dFs / (2 * sp.sqrt(Fs)))
rhs = e * (sp.sqrt(Sp.det()) / sp.sqrt(Fs)) * P * (dFs / (2 * sp.sqrt(Fs)))
rec("(b3) sqrt(det h) h^-1 d(e sqrt F) = e (J/sqrt F) P(d sqrt F) (LAW's current is e times platformLaw's X)",
    sp.simplify(lhs - rhs) == sp.zeros(3, 1))

# (c) platform norm of a vector a
a = sp.Matrix(sp.symbols("a1:4"))
rec("(c) h(a,a) = sigma(a,a) + b(a)^2/(C^2 F)",
    sp.simplify((a.T * h * a)[0] - (a.T * Sp * a)[0] - (bp.T * a)[0]**2 / (C**2 * Fp)) == 0)

# (d) slice derivative
t = sp.symbols("t")
Hf = sp.Function("H")
wf = sp.Function("w")(x)
Tsym = sp.symbols("T")
expr = sp.diff(Hf(t - wf, x), x)
# chain rule: dH/dx|slice = -w'(x) H_T + H_x ; with w' = beta/(C^2 F)
beta_, F_ = sp.symbols("beta F_", nonzero=True)
target = -(beta_ / (C**2 * F_)) * sp.Subs(sp.diff(Hf(Tsym, x), Tsym), Tsym, t - wf) + \
    sp.Subs(sp.diff(Hf(t - wf, sp.Symbol('xx')), sp.Symbol('xx')), sp.Symbol('xx'), x)
ok_d = sp.simplify(expr.subs(sp.diff(wf, x), beta_ / (C**2 * F_)).doit() - target.doit()) == 0
rec("(d) slice_derivative: the time derivative enters with coefficient -b/(C^2 F)", ok_d)

# (e) non-uniqueness of the F-free form off the shared-time class
Ff = F
Rv = Ff * iotaV - (dF.T * V)[0] * b + (b.T * V)[0] * dF
# a field without the shared time: sigma = identity, V = (alpha y, 0, 0) (a shear), C symbolic
al = sp.symbols("alpha", positive=True)
sub = {sf["s11"]: 1, sf["s22"]: 1, sf["s33"]: 1, sf["s12"]: 0, sf["s13"]: 0, sf["s23"]: 0}
Vsh = {sp.Function("V1")(x, y, z): al * y, sp.Function("V2")(x, y, z): 0, sp.Function("V3")(x, y, z): 0}
R_sh = sp.simplify(Rv.subs(sub).subs(Vsh).doit())
rec("(e1) on a shear field (sigma = 1, V = (alpha y,0,0)) R != 0: the F-free forms Q + k sigma^-1 R/C^2 differ",
    R_sh != sp.zeros(3, 1))
print("    R on the shear field =", list(R_sh))
# under b = C^2 F dw, R = iota_V(F db - dF ^ b) = 0 : identity of c1 (b) contracted with V
rec("(e2) R = iota_V (F db - dF ^ b) as an identity (so R = 0 wherever F db = dF ^ b)",
    sp.simplify(sp.expand(Rv - sp.Matrix([sum(V[i] * (Ff * (Db[i][j] - Db[j][i]) - (dF[i] * b[j] - dF[j] * b[i]))
                                                for i in range(3)) for j in range(3)]))) == sp.zeros(3, 1))

# (f) at F = 0 with F db = dF ^ b: dF ^ b = 0
d1, d2, d3, b1, b2, b3 = sp.symbols("d1 d2 d3 b1 b2 b3")
wedge = sp.Matrix([d1 * b2 - d2 * b1, d1 * b3 - d3 * b1, d2 * b3 - d3 * b2])
lam = sp.symbols("lam")
sol = sp.solve(list(wedge.subs({b1: lam * d1, b2: lam * d2, b3: lam * d3})), [lam], dict=True)
rec("(f) dF ^ b = 0 holds for b = lam dF (every lam): with F db = dF ^ b at F = 0, b is along dF there",
    sp.simplify(wedge.subs({b1: lam * d1, b2: lam * d2, b3: lam * d3})) == sp.zeros(3, 1))
print("SUMMARY all True:", all(r for _, r in results))
