"""CHECK-PAST-ZERO-4A, t4: the reversal and the moving regular zero, recomputed exactly.

moving_regular_zero (draft line 1316): z(T) = z0 + C T; sigma(T,x) = sigma0(x - z(T)),
V(T,x) = V0(x - z(T)), with the p = 0 member sigma0(r) = exp(4r), V0(r) = C exp(-3r/2),
F = 1 - exp(r). Every check prints True when it holds.
Run: python -I -B -X utf8 t4_reversal_and_moving_zero.py
"""
import pathlib
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


T, x, y, z0 = sp.symbols("T x y z0", real=True)
C = sp.symbols("C", positive=True)
dT, dx, dy = sp.symbols("dT dx dy", real=True)

# (a) sign symmetry in three coordinates, generic sigma and V: F, the contracted curl and R unchanged;
#     the full defect changes sign
X = sp.symbols("x1:4", real=True)
sig = sp.Matrix(3, 3, lambda i, j: sp.Function(f"s{min(i, j)}{max(i, j)}")(*X))
V = sp.Matrix([sp.Function(f"v{i}")(*X) for i in range(3)])


def fields(Vv):
    b = sig * Vv
    F = 1 - (Vv.T * sig * Vv)[0, 0] / C**2
    D = sp.Matrix(3, 3, lambda i, j: F * (sp.diff(b[j], X[i]) - sp.diff(b[i], X[j])) - sp.diff(F, X[i]) * b[j] + b[i] * sp.diff(F, X[j]))
    return b, F, D


b1, F1, D1 = fields(V)
b2, F2, D2 = fields(-V)
say("(a1) F(-V) = F(V):", sp.simplify(F1 - F2) == 0)
say("(a2) full defect(-V) = -full defect(V):", sp.simplify(D1 + D2) == sp.zeros(3, 3))
R1 = D1.T * V
R2 = D2.T * (-V)
say("(a3) R(-V), contracted with -V, equals R(V):", sp.simplify(R1 - R2) == sp.zeros(3, 1))

# (b) the moving member, exactly
r = x - z0 - C * T
F = 1 - sp.exp(r)
V0 = lambda s: C * sp.exp(-sp.Rational(3, 2) * s)
s0 = lambda s: sp.exp(4 * s)
Vx = V0(r)
at0 = {x: z0 + C * T}
say("(b1) V at the zero = C:", sp.simplify(Vx.subs(at0) - C) == 0)
say("(b2) F = 0 at x = z0 + C T:", sp.simplify(F.subs(at0)) == 0)
say("(b3) dF(V) = -C at the zero:", sp.simplify((sp.diff(F, x) * Vx).subs(at0) + C) == 0)
say("(b4) partial_T F = C at the zero:", sp.simplify(sp.diff(F, T).subs(at0) - C) == 0)
say("(b5) partial_T F + dF(V) = 0 at the zero (the path dx/dT = V stays on F = 0):",
    sp.simplify((sp.diff(F, T) + sp.diff(F, x) * Vx).subs(at0)) == 0)
say("(b6) share of the member = 1 - exp(r): 1 - s0 V0^2/C^2 = F:", sp.simplify(1 - s0(r) * Vx**2 / C**2 - F) == 0)
say("(b7) the description depends on T at fixed x (partial_T sigma != 0):", sp.simplify(sp.diff(s0(r), T)) != 0)

# (c) the same line element in the grid y = x - z0 - C T: dx = dy + C dT
line_x = -C**2 * dT**2 + s0(r) * (dx - Vx * dT)**2
line_y = -C**2 * dT**2 + s0(y) * (dy - (V0(y) - C) * dT)**2
sub = line_x.subs(dx, dy + C * dT).subs(x, y + z0 + C * T)
say("(c1) the moving member is the T-independent description sigma0(y), velocity V0(y) - C, in the grid y:",
    sp.simplify(sp.expand(sub - line_y)) == 0)
Fy = 1 - s0(y) * (V0(y) - C)**2 / C**2
say("(c2) its share relative to the grid y at y = 0 (the moving zero): F_y(0) =", sp.simplify(Fy.subs(y, 0)),
    "; equals 1:", sp.simplify(Fy.subs(y, 0) - 1) == 0)
say("(c3) the family member on the moving zero has velocity V0(0) - C = 0 relative to the grid y:",
    sp.simplify(V0(0) - C) == 0)
# the zero of F_y for y > 0: exp(2y)(1 - exp(-3y/2)) = 1, i.e. w^4 - w - 1 = 0 with w = exp(y/2)
w = sp.symbols("w", positive=True)
say("(c4) F_y = 0 for y > 0 is w^4 - w - 1 = 0 with w = exp(y/2):",
    sp.simplify(sp.expand((1 - Fy).subs(y, 2 * sp.log(w)) * w**0) - sp.expand((w**4 * (1 - w**-3))**2)) == 0)
wr = mp.findroot(lambda t: t**4 - t - 1, mp.mpf("1.22"))
yr = 2 * mp.log(wr)
say("(c5) root: w =", mp.nstr(wr, 40), "; y = 2 ln w =", mp.nstr(yr, 40))
Fy_f = sp.lambdify(y, Fy.subs(C, 1), "mpmath")
say("(c6) F_y there (should be 0):", mp.nstr(Fy_f(yr), 10), "; F_y(y) < 0 just past it:", Fy_f(yr + mp.mpf("1e-10")) < 0)
# the y-grid family crosses its zero: dF_y/dy * (V0 - C) at the root, C = 1
dFy = sp.lambdify(y, (sp.diff(Fy, y) * (V0(y) - C)).subs(C, 1), "mpmath")
say("(c7) dF_y(V') at that zero (C = 1, a recomputation, not a result):", mp.nstr(dFy(yr), 30), "; nonzero:", dFy(yr) != 0)
# for y < 0: exp(y/2) - exp(2y) = 1 has no root (the left side is at most 3/8^(4/3)...)
wn = sp.symbols("wn", positive=True)
mx = sp.maximum(wn - wn**4, wn, sp.Interval(0, 1))
say("(c8) for y < 0, max of w - w^4 on (0,1) =", sp.nsimplify(mx), "< 1, so F_y has no zero with y < 0:", mx < 1)

# (d) time_reflected_interval: -(C t)^2 + s(u + t v)^2 = -(C(-t))^2 + s(u - (-t) v)^2
t_, uu_, vv_, ss = sp.symbols("t u v s", real=True)
say("(d) interval with -V at increment t equals interval with V at increment -t:",
    sp.simplify((-(C * t_)**2 + ss * (uu_ - t_ * (-vv_))**2) - (-(C * (-t_))**2 + ss * (uu_ - (-t_) * vv_)**2)) == 0)

p_ = pathlib.Path(__file__).with_name("t4_reversal_and_moving_zero_output.txt")
p_.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
