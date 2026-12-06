# CHECK-PAST-ZERO-5A, script a1: the deformation identities and the two seeds.
# Run: python -I -B -X utf8 a1_deformation.py
# Exact symbolic arithmetic (sympy); no rounded value enters any identity.
import sympy as sp

ok_all = []
def check(name, expr_is_zero):
    ok = bool(expr_is_zero)
    ok_all.append(ok)
    print(f"{name}: {ok}")

# ---------------------------------------------------------------------------
# (a) The deformation of isotropic_profile_deformation, in full matrix form,
#     for a general seed in d = 2, 3, 4: ruler s (symmetric positive matrix,
#     constant here so that the check is pointwise algebra), velocity v,
#     share F = 1 - v.s.v/C^2.  New ruler S = a^2 s, new velocity
#     V = sqrt((1-h)/(1-F))/a * v.  Claims: share(S,V) = h ;
#     beta_new = a^2 k beta ; (J(S)/2) S^{-1} (h' dF) = (J(s)/2) s^{-1} dF
#     exactly when a^d h' = a^2.
# ---------------------------------------------------------------------------
C = sp.symbols('C', positive=True)
a, hh, F, hp = sp.symbols('a h F hprime', real=True)
for d in (2, 3, 4):
    vs = sp.symbols(f'v0:{d}', real=True)
    v = sp.Matrix(vs)
    # a general symmetric ruler
    ent = {}
    for i in range(d):
        for j in range(i, d):
            ent[(i, j)] = sp.Symbol(f's{i}{j}', real=True)
    s = sp.Matrix(d, d, lambda i, j: ent[(min(i, j), max(i, j))])
    Fseed = 1 - (v.T * s * v)[0, 0] / C**2
    k = sp.sqrt((1 - hh) / (1 - Fseed)) / a
    S = a**2 * s
    V = k * v
    Fnew = 1 - (V.T * S * V)[0, 0] / C**2
    check(f"(a1) d={d}: share of (S,V) equals h", sp.simplify(Fnew - hh) == 0)
    bnew = S * V
    check(f"(a2) d={d}: new beta = a^2 k beta", sp.simplify(bnew - a**2 * k * (s * v)) == sp.zeros(d, 1))
    # J(S) = sqrt(det S) = a^d sqrt(det s)
    detS = sp.factor((S).det())
    check(f"(a3) d={d}: det S = a^(2d) det s", sp.simplify(detS - a**(2 * d) * s.det()) == 0)
    # current: (J/2) * ruler^{-1} * (derivative of share); new share derivative = h' dF
    dF = sp.Matrix(sp.symbols(f'p0:{d}', real=True))
    Xold = (sp.sqrt(s.det()) / 2) * s.inv() * dF
    Xnew = (a**d * sp.sqrt(s.det()) / 2) * S.inv() * (hp * dF)
    diff = sp.simplify((Xnew - Xold).subs(hp, a**2 / a**d))
    check(f"(a4) d={d}: currents equal when a^d h' = a^2", diff == sp.zeros(d, 1))
    # and only then (for a nonzero current): the ratio is a^(d-2) h'
    ratio = sp.simplify((Xnew[0] / Xold[0]))
    check(f"(a5) d={d}: ratio new/old current = a^(d-2) h'", sp.simplify(ratio - a**(d - 2) * hp) == 0)

# ---------------------------------------------------------------------------
# (b) smooth_profiles: h(y) = int_0^y exp((2-d)B), a = exp B => a^d h' = a^2,
#     symbolically for every d.
# ---------------------------------------------------------------------------
dd = sp.symbols('d', positive=True, integer=True)
Bv = sp.symbols('B', real=True)
lhs = sp.exp(Bv)**dd * sp.exp((2 - dd) * Bv)
check("(b1) every d: exp(B)^d * exp((2-d)B) = exp(B)^2", sp.simplify(sp.powsimp(lhs, force=True) - sp.exp(2 * Bv)) == 0)
check("(b2) d = 2: h' = 1, so h(y) = y", sp.simplify(sp.exp((2 - 2) * Bv) - 1) == 0)

# ---------------------------------------------------------------------------
# (c) The radial seeds with Euclidean rulers, d general.  Velocity m(t)(x-c),
#     t = |x-c|^2, share F = 1 - m^2 t/C^2, Q = grad F (curl zero), X = Q/2.
#     div(k(t)(x-c)) = d k + 2 t k'.
# ---------------------------------------------------------------------------
t, L, kk, z, G = sp.symbols('t L k z G', positive=True)
r = sp.symbols('r', positive=True)
# positive_round_seed: m = -C sqrt((1 - k(t - z))/t), F = k(t - z)
m_pos = -C * sp.sqrt((1 - kk * (t - z)) / t)
F_pos = sp.simplify(1 - m_pos**2 * t / C**2)
check("(c1) positive seed: F = k(t - z)", sp.simplify(F_pos - kk * (t - z)) == 0)
# grad F = 2 F'(t) (x-c), so X = Q/2 = F'(t) (x-c) = k (x-c);  div = d k
Kpos = sp.diff(F_pos, t)
check("(c2) positive seed: current coefficient k(t) = k (constant)", sp.simplify(Kpos - kk) == 0)
div_pos = dd * Kpos + 2 * t * sp.diff(Kpos, t)
check("(c3) positive seed: div = d k", sp.simplify(div_pos - dd * kk) == 0)
rho = C**2 * dd * kk / (4 * sp.pi * G)
check("(c4) positive seed: density C^2 d k/(4 pi G) > 0 for C,k,G > 0", sp.simplify(rho).is_positive)
# radial component of the velocity: m * r = -C sqrt(1 - F)
check("(c5) positive seed: radial velocity -C sqrt(1-F)", sp.simplify((m_pos * sp.sqrt(t)).subs(t, r**2) - (-C * sp.sqrt(1 - kk * (r**2 - z)))) == 0)
# Example II: m = -C sqrt(L) t^(-3/4), F = 1 - L t^(-1/2), K = (L/2) t^(-3/2)
m_in = -C * sp.sqrt(L) * t**sp.Rational(-3, 4)
F_in = sp.simplify(1 - m_in**2 * t / C**2)
check("(c6) Example II: F = 1 - L/r", sp.simplify(F_in.subs(t, r**2) - (1 - L / r)) == 0)
Kin = sp.diff(F_in, t)
check("(c7) Example II: K(t) = (L/2) t^(-3/2)", sp.simplify(Kin - L / 2 * t**sp.Rational(-3, 2)) == 0)
div_in = dd * Kin + 2 * t * sp.diff(Kin, t)
check("(c8) Example II: div = (d-3) K, zero in d = 3", sp.simplify(div_in - (dd - 3) * Kin) == 0)
# the gradient: phi = -2 C sqrt(L) t^(1/4); grad phi = 2 phi'(t) (x-c)
phi = -2 * C * sp.sqrt(L) * t**sp.Rational(1, 4)
check("(c9) Example II: V = grad(-2 C sqrt(L r))", sp.simplify(2 * sp.diff(phi, t) - m_in) == 0)
# outward total of the current X = K(t)(x-c) across the sphere of radius r in d = 3: K r * 4 pi r^2
outward = sp.simplify((Kin * sp.sqrt(t)).subs(t, r**2) * 4 * sp.pi * r**2)
check("(c10) Example II, d=3: outward total of the current across every sphere about c = 2 pi L (independent of r)", sp.simplify(outward - 2 * sp.pi * L) == 0)
# so an enclosing balance C^2 * (outward total) = 4 pi G M gives M = C^2 L/(2G) for every member
# (the members' current is pointwise identical, (a4)), a relation the draft does not state.
print("note (c10'): enclosing balance C^2 * 2 pi L = 4 pi G M  <=>  M = C^2 L /(2 G)")

# ---------------------------------------------------------------------------
# (d) The marks of inward_matched: b = -1/2, F(r) >= -1/2 <=> r >= 2L/3, F(L/2) = -1.
# ---------------------------------------------------------------------------
Fr = 1 - L / r
check("(d1) F(2L/3) = -1/2", sp.simplify(Fr.subs(r, 2 * L / 3) + sp.Rational(1, 2)) == 0)
check("(d2) F(L/2) = -1 < -1/2", sp.simplify(Fr.subs(r, L / 2) + 1) == 0)
# positive family marks: b = -kz/2 ; F >= b <=> t >= z/2 ; F at t = z/4 is -3kz/4 < b
Ft = kk * (t - z)
check("(d3) positive family: F(z/2) = -kz/2 = b", sp.simplify(Ft.subs(t, z / 2) + kk * z / 2) == 0)
check("(d4) positive family: F(z/4) = -3kz/4 < b", sp.simplify(Ft.subs(t, z / 4) + 3 * kk * z / 4) == 0)
# the positive family's exterior U = {z < t < z + 1/k}: F runs over (0, 1); domain ends at F = 1
check("(d5) positive family: F = 1 at t = z + 1/k (outer edge of D), velocity zero there",
      sp.simplify(Ft.subs(t, z + 1 / kk) - 1) == 0 and sp.simplify((-C * sp.sqrt(1 - Ft)).subs(t, z + 1 / kk)) == 0)

print("ALL a1 checks True:", all(ok_all))
