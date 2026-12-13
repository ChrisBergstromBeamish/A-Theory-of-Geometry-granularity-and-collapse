"""CHECK-RULERS-FDR, script 1: the general statements of the check, exact (sympy).

Not load bearing: CHECK-RULERS-FDR.md carries each statement with its argument; this script
recomputes the identities and limits. Every symbol is general: C, G, f, g, s, the amounts, the
reference value N, the eigenvalues of the second derivatives. No number of bodies, no value and
no place is chosen.
Run: python -I -B -X utf8 crf1_general.py
"""
import sympy as sp

results = []


def check(label, cond):
    ok = bool(cond)
    results.append((label, ok))
    print(f"{label}: {ok}")


C, G = sp.symbols("C G", positive=True)
f, g, s, N, r, Mtot, Min, kap = sp.symbols("f g s N r M_tot M_in kappa", positive=True)
Mp = sp.Symbol("Mp", real=True)            # the step point amount's own complete amount, sign not assumed
Y = sp.Symbol("Y", positive=True)

# ---------------------------------------------------------------------------------------------
# (a) FDR-1 read in the units of a reference with clock value N: the step's point amount has its
#     own clock Y = f/N and the holding acceleration g. With g = 0 the only solutions have amount 0
#     and Y = 1, i.e. N = f: at a place where the forces cancel a point amount at a finite distance
#     exists exactly in the units of the observer at that place.
# ---------------------------------------------------------------------------------------------
Ys = sp.Symbol("Ys", positive=True)
sol = sp.solve([sp.Eq(Ys * 0 * s**2, G * Mp), sp.Eq(Ys**2, 1 - 2 * G * Mp / (C**2 * s))], [Mp, Ys], dict=True)
check("(a1) g = 0: every solution has amount 0 and own clock Y = 1", len(sol) >= 1 and all(d[Mp] == 0 and d[Ys] == 1 for d in sol))
Nsol = sp.solve(sp.Eq(f / N, 1), N)
check("(a2) Y = f/N = 1 exactly when N = f (the observer at the place)", Nsol == [f])
# with g > 0 the member exists exactly when f/N < 1, its distance C^2(1 - Y^2)/(2 Y g) > 0
sN = C**2 * (1 - (f / N)**2) / (2 * (f / N) * g)
check("(a3) g > 0: s_N = C^2 (N^2 - f^2)/(2 N f g), positive exactly when f < N",
      sp.simplify(sN - C**2 * (N**2 - f**2) / (2 * N * f * g)) == 0)

# ---------------------------------------------------------------------------------------------
# (b) The family of T1.5 (every distance s): Y_s = sqrt(1 + q^2) - q, q = s g/C^2.
#     1/Y_s^2 - 1 = 2 q (q + sqrt(1 + q^2)) -> 0 as q -> 0: for every member whose distance s stays
#     bounded near a place where g -> 0, the rods delta + (1/Y^2 - 1) n n tend to delta there
#     (|n n| = 1), whatever n does: the rods have a limit at that place.
# ---------------------------------------------------------------------------------------------
q = sp.Symbol("q", positive=True)
Yq = sp.sqrt(1 + q**2) - q
check("(b1) Y_s solves Y^2 + 2 q Y = 1", sp.simplify(Yq**2 + 2 * q * Yq - 1) == 0)
check("(b2) 1/Y_s^2 - 1 = 2 q (q + sqrt(1 + q^2))", sp.simplify(1 / Yq**2 - 1 - 2 * q * (q + sp.sqrt(1 + q**2))) == 0)
check("(b3) 1/Y_s^2 - 1 -> 0 as q -> 0+", sp.limit(1 / Yq**2 - 1, q, 0, "+") == 0)
check("(b4) dY_s/dq < 0 for q > 0 (Y decreases in s and in g)",
      sp.simplify(sp.diff(Yq, q) + Yq / sp.sqrt(1 + q**2)) == 0)

# ---------------------------------------------------------------------------------------------
# (c) Reading R2b: the whole distribution's total amount, as the observer at the step's place reads
#     it (m = M_tot/f, A3.3), as the step's point amount on the line of the force at the distance
#     where its step is the arrangement's (T1.3: m_s = g s^2/G). Then s = sqrt(G M_tot/(f g)),
#     q = s g/C^2 = sqrt(G M_tot g/f)/C^2 -> 0 as g -> 0: Y -> 1, the rods have a limit (delta) at
#     every place where the forces cancel; 1/Y^2 - 1 ~ 2 q ~ sqrt(g): not differentiable there.
# ---------------------------------------------------------------------------------------------
s_tot = sp.sqrt(G * Mtot / (f * g))
check("(c1) m_s = g s^2/G = M_tot/f at s = sqrt(G M_tot/(f g))", sp.simplify(g * s_tot**2 / G - Mtot / f) == 0)
q_tot = sp.simplify(s_tot * g / C**2)
check("(c2) q = sqrt(G M_tot g/f)/C^2", sp.simplify(q_tot - sp.sqrt(G * Mtot * g / f) / C**2) == 0)
check("(c3) q -> 0 as g -> 0+, so Y -> 1 (rods -> delta)", sp.limit(q_tot, g, 0, "+") == 0)
ratio = sp.limit((1 / Yq**2 - 1).subs(q, q_tot) / sp.sqrt(g), g, 0, "+")
check("(c4) (1/Y^2 - 1)/sqrt(g) -> 2 sqrt(G M_tot/f)/C^2, not zero: rods continuous, not differentiable",
      sp.simplify(ratio - 2 * sp.sqrt(G * Mtot / f) / C**2) == 0)

# ---------------------------------------------------------------------------------------------
# (d) R2b on a round arrangement. Law (T) on the ball through the place: f g r^2 = G M_in (A's units).
#     Outside all content (M_in = M_tot, f^2 = 1 - 2 G M_tot/(C^2 r)): s = r and Y = f, R4 and item 1.
#     Inside (M_in < M_tot): s = r sqrt(M_tot/M_in) > r, and since Y decreases in s (b4), Y_R2b < Y_R4
#     (R4: the member s = r, T8.5): R2b is not R4 inside round content.
# ---------------------------------------------------------------------------------------------
g_round = G * Min / (f * r**2)
s_round = sp.simplify(s_tot.subs(g, g_round))
check("(d1) R2b on a round arrangement: s = r sqrt(M_tot/M_in)", sp.simplify(s_round - r * sp.sqrt(Mtot / Min)) == 0)
check("(d2) outside all content (M_in = M_tot): s = r", sp.simplify(s_round.subs(Min, Mtot) - r) == 0)
f_out = sp.sqrt(1 - 2 * G * Mtot / (C**2 * r))
g_out = G * Mtot / (f * r**2)
line_at_f = (Y**2 + 2 * r * g_out * Y / C**2 - 1).subs(Y, f).subs(f, f_out)
check("(d3) outside: Y = f solves the line with s = r (item 1 = R4 = R2b there)", sp.simplify(line_at_f) == 0)
check("(d4) inside (M_in < M_tot): s/r = sqrt(M_tot/M_in) > 1, so Y_R2b < Y_R4 by (b4)",
      sp.simplify((s_round / r)**2 - Mtot / Min) == 0)

# ---------------------------------------------------------------------------------------------
# (e) Reading R2d: the total amount placed where its own clock equals f (s = L_tot/(1 - f^2),
#     L_tot = 2 G M_tot/C^2). Its rods are item 1's (Y = f). Its holding acceleration at the place is
#     g_c = C^2 (1 - f^2)^2/(2 f L_tot), not the arrangement's g in general, and its step, in the grid
#     of P7, is the 1-form psi(F) grad F/|grad F| . dx with psi(F) = (1 - F)^2/(2 F L_tot).
#     Identity: curl(psi(F) grad F/|grad F|) = psi(F) grad(1/|grad F|) x grad F, zero exactly where
#     |grad F| is the same along each surface of equal clock rate. So its sum of steps depends on the
#     path wherever |grad F| changes along a surface of equal clock rate (DERIVE-RULERS-FDR worked
#     example (7) has such a surface).
# ---------------------------------------------------------------------------------------------
Ltot = sp.Symbol("L_tot", positive=True)
s_c = Ltot / (1 - f**2)
g_c = sp.simplify(G * (C**2 * Ltot / (2 * G)) / (f * s_c**2))
check("(e1) R2d: its own clock at s = L_tot/(1 - f^2) is f", sp.simplify(sp.sqrt(1 - Ltot / s_c) - f) == 0)
check("(e2) R2d: its holding acceleration is C^2 (1 - f^2)^2/(2 f L_tot)",
      sp.simplify(g_c - C**2 * (1 - f**2)**2 / (2 * f * Ltot)) == 0)
x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
Ff = sp.Function("F")(x1, x2, x3)
psi = sp.Function("psi")
grad = sp.Matrix([sp.diff(Ff, v) for v in (x1, x2, x3)])
nrm = sp.sqrt(sum(c**2 for c in grad))
V = psi(Ff) * grad / nrm


def curl(W):
    return sp.Matrix([sp.diff(W[2], x2) - sp.diff(W[1], x3),
                      sp.diff(W[0], x3) - sp.diff(W[2], x1),
                      sp.diff(W[1], x1) - sp.diff(W[0], x2)])


gr_inv = sp.Matrix([sp.diff(1 / nrm, v) for v in (x1, x2, x3)])
rhs = psi(Ff) * gr_inv.cross(grad)
check("(e3) curl(psi(F) grad F/|grad F|) = psi(F) grad(1/|grad F|) x grad F, for every F and psi",
      sp.simplify(curl(V) - rhs) == sp.zeros(3, 1))

# ---------------------------------------------------------------------------------------------
# (f) FDR-4, the own distances from a place x0 where the forces cancel, item 1's rods: along the
#     ray u the ratio (own distance/grid distance)^2 tends to q(u) = 1 + kappa (u.Hu)^2/(u.H^2 u),
#     kappa = 1/F0 - 1 > 0. In an eigenbasis of H: for eigenvalues h1, h2,
#     q(e1) + q(e2) - q((e1+e2)/sqrt2) - q((e1-e2)/sqrt2) = kappa (h1 - h2)^2/(h1^2 + h2^2),
#     zero exactly when h1 = h2, while every quadratic form gives zero. So q is a quadratic form exactly
#     when H is a multiple of the identity; then q = 1 + kappa for every u (the rods delta/F0 give every
#     distance from x0), and a small grid circle about x0 has the own circumference 2 pi eps (the rods
#     across n = u are delta) against the own radius eps/f0: the ratio 2 pi f0 (a cone).
# ---------------------------------------------------------------------------------------------
h1, h2, h3 = sp.symbols("h1 h2 h3", real=True, nonzero=True)
H = sp.diag(h1, h2, h3)


def qform(u):
    u = sp.Matrix(u)
    u = u / sp.sqrt((u.T * u)[0])
    return 1 + kap * ((u.T * H * u)[0])**2 / ((u.T * H * H * u)[0])


diffq = sp.simplify(qform([1, 0, 0]) + qform([0, 1, 0]) - qform([1, 1, 0]) - qform([1, -1, 0]))
check("(f1) q(e1) + q(e2) - q((e1+e2)/sqrt2) - q((e1-e2)/sqrt2) = kappa (h1 - h2)^2/(h1^2 + h2^2)",
      sp.simplify(diffq - kap * (h1 - h2)**2 / (h1**2 + h2**2)) == 0)
lam = sp.Symbol("lambda", positive=True)
check("(f2) with h1 = -2 lambda, h2 = lambda (DERIVE-RULERS-FDR worked example (6)): (9/5) kappa",
      sp.simplify(diffq.subs({h1: -2 * lam, h2: lam}) - sp.Rational(9, 5) * kap) == 0)
cI = sp.Symbol("c", real=True, nonzero=True)
a_, b_, c_ = sp.symbols("a b c", real=True)
u_gen = sp.Matrix([a_, b_, c_])
q_iso = 1 + kap * ((u_gen.T * (cI * sp.eye(3)) * u_gen)[0])**2 / ((u_gen.T * (cI**2 * sp.eye(3)) * u_gen)[0] * (u_gen.T * u_gen)[0])
check("(f3) H = c 1: q(u) = 1 + kappa for every direction u (the rods (1 + kappa) delta = delta/F0)",
      sp.simplify(q_iso - (1 + kap)) == 0)
F0 = sp.Symbol("F0", positive=True)
eps = sp.Symbol("epsilon", positive=True)
circ = 2 * sp.pi * eps            # rods across n = u are delta: the grid circumference
rad = eps / sp.sqrt(F0)           # own radius: the rods along n = u are 1/f0 = 1/sqrt(F0)
check("(f4) H = c 1: own circumference over own radius = 2 pi f0 (not 2 pi for F0 < 1): no rods at x0",
      sp.simplify(circ / rad - 2 * sp.pi * sp.sqrt(F0)) == 0)

# ---------------------------------------------------------------------------------------------
# (g) LC-4 by substitution from RULERS_BY_POINT_AMOUNTS T1.3 (own complete amount M_s = Y_s m_s) and
#     T8.5 (on a round arrangement, at s = r, m_s = M_in/f): M_s = M_in/N with N := f/Y_s.
# ---------------------------------------------------------------------------------------------
m_s = Min / f
M_s = Y * m_s
check("(g1) T1.3 with T8.5: M_s = Y M_in/f = M_in/N with N = f/Y (FDR-5 (ii), LC-4)",
      sp.simplify(M_s - Min / (f / Y)) == 0)

print()
print("SUMMARY:", "all True" if all(ok for _, ok in results) else "NOT ALL TRUE",
      f"({sum(ok for _, ok in results)} of {len(results)})")
