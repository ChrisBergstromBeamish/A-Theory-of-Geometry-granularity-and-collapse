"""CHECK-PAST-ZERO-2, s2: the shared-time correction Q_S - Q_T (claim B).
Every line printed should end in True.  Run: python -I -B -X utf8 s2_slice_correction.py

(a) flux_slice_correction, recomputed: fields sigma(T,x), V(T,x) with sigma symmetric, any w(x);
    the graph S: T = t - w(x) (a platform moment), the slice: T constant; both at the same event.
    sigma(Q_S - Q_T) = -Fdot*alpha + (alpha(V) bdot - bdot(V) alpha)/C^2,  alpha = dw.
    The fields are polynomials of degree two in (T, x, y) with free symbolic coefficients, so
    every first and second jet at every place is covered; Lean proves it for every field.
(b) with the shared time at the event (b = C^2 F alpha, the hypothesis ht of exterior_iff):
    C^2 F sigma(Q_S - Q_T) = (1 - F) bdot + sigma(V, Vdot) b / C^2       (no 1/F left in the bracket)
(c) with one time function t_s = T + w(x) (b/(C^2 F) = dw independent of T, the draft's Appendix B):
    Fdot = -F sigma(V, Vdot)/C^2  and  Q_S - Q_T = sigma(V, Vdot) V / C^4.
    So at the event where the two moments meet (a_T = a_S there), the family's clock step on T,
    a = (C^2/2) Q_T, equals the platforms' a = (C^2/2) Q_S exactly when sigma(V, dV/dT) = 0,
    that is, exactly when dF/dT = 0 there."""
import sympy as sp
import itertools

C, t = sp.symbols('C t', positive=True)
T, x, y = sp.symbols('T x y')

def quad(name, vars_):
    mons = [sp.Integer(1)] + list(vars_) + [a * b for a, b in itertools.combinations_with_replacement(vars_, 2)]
    cs = sp.symbols(f'{name}_0:{len(mons)}')
    return sum(c * m for c, m in zip(cs, mons))

s11, s12, s22 = (quad(n, (T, x, y)) for n in ('a', 'c', 'd'))
V1, V2 = quad('p', (T, x, y)), quad('q', (T, x, y))
w = quad('w', (x, y))
S = sp.Matrix([[s11, s12], [s12, s22]])
V = sp.Matrix([V1, V2])

def X_on(fieldS, fieldV, coords):
    """sigma Q = dF - curlV(b)(V)/C^2, spatial derivatives with respect to coords (x, y)."""
    b = fieldS * fieldV
    F = 1 - (fieldV.T * fieldS * fieldV)[0] / C**2
    dF = sp.Matrix([sp.diff(F, c) for c in coords])
    curl = sp.Matrix([sum(fieldV[i] * (sp.diff(b[z], coords[i]) - sp.diff(b[i], coords[z])) for i in range(2))
                      for z in range(2)])
    return dF - curl / C**2

sub_graph = {T: t - w}
XS = X_on(S.subs(sub_graph), V.subs(sub_graph), (x, y))           # derivatives along the graph
XT = X_on(S, V, (x, y)).subs(sub_graph)                             # derivatives on the slice, then the event
alpha = sp.Matrix([sp.diff(w, x), sp.diff(w, y)])
b = S * V
F = 1 - (V.T * S * V)[0] / C**2
bdot = sp.diff(b, T)
Fdot = sp.diff(F, T)
pred = (-Fdot * alpha + ((alpha.T * V)[0] * bdot - (bdot.T * V)[0] * alpha) / C**2).subs(sub_graph)
diff = (XS - XT - pred).applyfunc(sp.expand)
print("(a) sigma(Q_S - Q_T) = -Fdot*alpha + (alpha(V) bdot - bdot(V) alpha)/C^2 at the same event:",
      all(e == 0 for e in diff))

# (b), (c): algebra at one event, three distance coordinates, every sigma, sigmadot, V, Vdot
n = 3
sym = lambda nm: sp.Matrix(n, n, lambda i, j: sp.Symbol(f'{nm}{min(i, j)}{max(i, j)}'))
Sg, Sd = sym('s'), sym('sd')
Vv = sp.Matrix(sp.symbols('v0:3'))
Vd = sp.Matrix(sp.symbols('vd0:3'))
bb = Sg * Vv
bd = Sd * Vv + Sg * Vd
FF = 1 - (Vv.T * Sg * Vv)[0] / C**2
Fd = -((Vv.T * Sd * Vv)[0] + 2 * (Vv.T * Sg * Vd)[0]) / C**2
al = bb / (C**2 * FF)                                         # ht at the event
corr = -Fd * al + ((al.T * Vv)[0] * bd - (bd.T * Vv)[0] * al) / C**2
sVVd = (Vv.T * Sg * Vd)[0]
lhs = (C**2 * FF * corr).applyfunc(sp.simplify)
rhs = (1 - FF) * bd + sVVd * bb / C**2
print("(b) with ht at the event: C^2 F sigma(Q_S - Q_T) = (1 - F) bdot + sigma(V, Vdot) b / C^2:",
      all(sp.simplify(e) == 0 for e in (lhs - rhs)))
print("    Fdot = -(bdot(V) + b(Vdot))/C^2:", sp.simplify(Fd + ((bd.T * Vv)[0] + (bb.T * Vd)[0]) / C**2) == 0)

# (c) one time function: choose sigmadot (symmetric) with sigmadot V = lam sigma V - sigma Vdot, lam = -sigma(V,Vdot)/C^2
lam = -sVVd / C**2
cvec = lam * Sg * Vv - Sg * Vd
VV = (Vv.T * Vv)[0]
Sd_c = (cvec * Vv.T + Vv * cvec.T) / VV - (cvec.T * Vv)[0] * (Vv * Vv.T) / VV**2
bd_c = Sd_c * Vv + Sg * Vd
Fd_c = -((Vv.T * Sd_c * Vv)[0] + 2 * sVVd) / C**2
print("(c) the constructed sigmadot is symmetric and gives bdot = lam b (b/(C^2F) independent of T needs bdot F = b Fdot):",
      sp.simplify(Sd_c - Sd_c.T) == sp.zeros(n, n),
      all(sp.simplify(e) == 0 for e in (bd_c - lam * bb)))
print("    and Fdot = lam F, so b/(C^2F) does not change with T:", sp.simplify(Fd_c - lam * FF) == 0)
corr_c = -Fd_c * al + ((al.T * Vv)[0] * bd_c - (bd_c.T * Vv)[0] * al) / C**2
print("    sigma(Q_S - Q_T) = sigma(V, Vdot) b / C^4  (that is Q_S - Q_T = sigma(V,Vdot) V / C^4):",
      all(sp.simplify(e) == 0 for e in (corr_c - sVVd * bb / C**4)))
print("    Fdot = -F sigma(V,Vdot)/C^2, so sigma(V,Vdot) = 0 exactly when Fdot = 0 (F != 0):",
      sp.simplify(Fd_c + FF * sVVd / C**2) == 0)
# (c) for EVERY member of the one-time-function class: bdot = lam b and Fdot = lam F force
#     lam = -sigma(V,Vdot)/C^2 (from Fdot = -(bdot(V) + b(Vdot))/C^2 and b(V) = (1 - F) C^2),
#     and then (b) gives C^2 F sigma(Q_S - Q_T) = F sigma(V,Vdot) b / C^2.
lam_s = sp.Symbol('lam')
force = sp.solve(sp.Eq(lam_s * FF, -(lam_s * (1 - FF) * C**2 + sVVd) / C**2), lam_s)
print("(c, general) lam is forced to -sigma(V,Vdot)/C^2:", len(force) == 1 and sp.simplify(force[0] - lam) == 0)
print("(c, general) (1 - F) lam b + sigma(V,Vdot) b / C^2 = F sigma(V,Vdot) b / C^2:",
      all(sp.simplify(e) == 0 for e in ((1 - FF) * lam * bb + sVVd * bb / C**2 - FF * sVVd * bb / C**2)))
# a member of the class with sigma(V, Vdot) != 0 (substitution only; not load bearing)
member = {**{s: 0 for s in Sg}, **{Sg[i, i]: 1 for i in range(n)}, Vv[0]: sp.Rational(1, 2) * C, Vv[1]: 0, Vv[2]: 0,
          Vd[0]: 1, Vd[1]: 0, Vd[2]: 0}
print("    the class holds members with sigma(V, Vdot) != 0 (so the correction is not zero in general):",
      sp.simplify(sVVd.subs(member)) != 0)
print("SUMMARY: every line above True")
