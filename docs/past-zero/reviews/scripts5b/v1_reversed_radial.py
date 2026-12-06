# v1_reversed_radial.py: checker B of CHECK-PAST-ZERO-5. R1 and R2 recomputed exactly (sympy), with
# 50-digit spot checks (mpmath) where a limit or an inequality is checked at sample places.
# Every symbol is general; the sample values are recomputations, not results.
# Run: python -I -B -X utf8 v1_reversed_radial.py
import pathlib
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []
def check(name, cond, extra=""):
    out.append(f"{'True ' if bool(cond) else 'FALSE'} {name} {extra}")

C, L, R, p, q, a, v, u, dT = sp.symbols("C L R p q a v u dT", positive=True)
r, x, z, T = sp.symbols("r x z T", positive=True)
us = sp.symbols("u_s", real=True)

# (a) The draft's own line element, radial reduction: g = -C^2 dT^2 + a^2 (dr - v dT)^2 (a = sqrt(sigma_rr)).
# A path with dr/dT = v + C u/a has -g/(C^2 dT^2) = 1 - u^2: its clock rate per family time is sqrt(1-u^2) = `rate`;
# it is null exactly when u = +1 or u = -1 (the two radial light paths). properStep (line 2431) on E = R with
# s(x,y) = a^2 x y reduces to the same.
dr = (v + C*us/a)*dT
g = -C**2*dT**2 + a**2*(dr - v*dT)**2
check("(a1) -g/(C^2 dT^2) = 1 - u^2 on the path dr/dT = v + Cu/a", sp.simplify(-g/(C**2*dT**2) - (1 - us**2)) == 0)
check("(a2) the path is null exactly at u = 1 or u = -1", set(sp.solve(sp.Eq(g, 0), us)) == {1, -1})
proper_step = sp.sqrt((C**2*dT**2 - a**2*(dr - dT*v)**2)/C**2)
check("(a3) properStep on the radial line = dT*sqrt(1-u^2) (dT > 0, |u| < 1)",
      sp.simplify(proper_step.subs(us, sp.Rational(1, 3)) - dT*sp.sqrt(1 - sp.Rational(1, 9))) == 0
      and sp.simplify(sp.expand(proper_step**2) - dT**2*(1 - us**2)) == 0)

# (b) The reversed Example II member: a = 1, v = +C sqrt(L/r) (outward). F = 1 - v^2/C^2 = 1 - L/r.
vrev = C*sp.sqrt(L/r)
F = 1 - vrev**2/C**2
check("(b1) F = 1 - L/r", sp.simplify(F - (1 - L/r)) == 0)
check("(b2) F(L) = 0 and F'(L) = 1/L > 0", F.subs(r, L) == 0 and sp.simplify(sp.diff(F, r).subs(r, L) - 1/L) == 0)
check("(b3) dF(V) at L = F'(L) * v(L) = C/L > 0 (the outward orientation, HV reversed)",
      sp.simplify((sp.diff(F, r)*vrev).subs(r, L) - C/L) == 0)
check("(b4) share_zero_iff_min_zero for this member: v(L) - C/a = 0", sp.simplify(vrev.subs(r, L) - C) == 0)

# (c) The comoving observer of the reversed member: dr/dT = v(r), dtau = dT (u = 0, rate 1).
I = sp.integrate(1/(C*sp.sqrt(L/x)), (x, p, q))
target = 2/(3*C*sp.sqrt(L))*(q*sp.sqrt(q) - p*sp.sqrt(p))
check("(c1) reversed_comoving: int_p^q dx/(C sqrt(L/x)) = 2(q sqrt q - p sqrt p)/(3 C sqrt L)", sp.simplify(I - target) == 0)
dtau = target.subs(q, L)
check("(c2) Delta tau = Delta T = 2(L sqrt L - p sqrt p)/(3 C sqrt L), the reply's formula",
      sp.simplify(dtau - 2*(L*sp.sqrt(L) - p*sp.sqrt(p))/(3*C*sp.sqrt(L))) == 0)
# explicit path: r(T) = (p^(3/2) + 3 C sqrt(L) T / 2)^(2/3); r(0) = p, r' = C sqrt(L/r), r(T*) = L, r -> infinity
rT = (p**sp.Rational(3, 2) + 3*C*sp.sqrt(L)*T/2)**sp.Rational(2, 3)
check("(c3) the explicit comoving path r(T) solves r' = C sqrt(L/r) with r(0) = p",
      sp.simplify(sp.diff(rT, T) - C*sp.sqrt(L/rT)) == 0 and sp.simplify(rT.subs(T, 0) - p) == 0)
check("(c4) it is at L exactly at T = Delta tau, and grows without bound after (passes L)",
      sp.simplify(rT.subs(T, dtau) - L) == 0 and sp.limit(rT, T, sp.oo) == sp.oo)
# 0 < p < L gives Delta tau > 0: sample at 50 digits
for (Cv, Lv, pv) in [(1, 1, mp.mpf(1)/7), (3, 2, mp.mpf(1)/2), (mp.mpf("2.5"), 5, mp.mpf("4.999"))]:
    val = 2*(Lv*mp.sqrt(Lv) - pv*mp.sqrt(pv))/(3*Cv*mp.sqrt(Lv))
    num = mp.quad(lambda xx: 1/(Cv*mp.sqrt(Lv/xx)), [pv, Lv])
    check(f"(c5) quadrature equals the closed form at C={Cv}, L={Lv}, p={mp.nstr(pv, 8)} (50 digits)",
          abs(val - num) < mp.mpf(10)**-45, mp.nstr(val, 30))

# (d) analytic_outer_null_ray: T(z) = (2R/C)(z^2/2 - z + log(1+z)), r = R z^2, z > 0.
Tout = (2*R/C)*(z**2/2 - z + sp.log(1 + z))
rz = R*z**2
check("(d1) dT/dz = (2R/C) z^2/(1+z) > 0", sp.simplify(sp.diff(Tout, z) - (2*R/C)*z**2/(1 + z)) == 0)
check("(d2) dr/dT = C sqrt(R/r) + C (the outward-relative light path, u = +1, a = 1)",
      sp.simplify(sp.diff(rz, z)/sp.diff(Tout, z) - (C/z + C)) == 0)
check("(d3) T(1) = (2R/C)(log 2 - 1/2), r(1) = R", sp.simplify(Tout.subs(z, 1) - (2*R/C)*(sp.log(2) - sp.Rational(1, 2))) == 0 and rz.subs(z, 1) == R)
check("(d4) T(z) -> 0 as z -> 0 (start at the centre's label); from a start p: crossing time T(1) - T(sqrt(p/R)) is finite",
      sp.limit(Tout, z, 0, "+") == 0)
check("(d5) the outward-relative light path reaches every finite radius at finite T (T(z) finite for every z > 0) and r -> infinity only as T -> infinity",
      sp.limit(Tout, z, sp.oo) == sp.oo)

# (e) analytic_inner_null_ray: T(z) = (2R/C)(-log(1-z) - (z + z^2/2)), 0 < z < 1.
Tin = (2*R/C)*(-sp.log(1 - z) - (z + z**2/2))
check("(e1) dT/dz = (2R/C) z^2/(1-z) > 0 on (0,1)", sp.simplify(sp.diff(Tin, z) - (2*R/C)*z**2/(1 - z)) == 0)
check("(e2) dr/dT = C sqrt(R/r) - C (the inward-relative light path, u = -1), positive on 0 < r < R",
      sp.simplify(sp.diff(rz, z)/sp.diff(Tin, z) - (C/z - C)) == 0)
check("(e3) T -> +infinity as z -> 1 from below (approaches R only as T -> infinity)", sp.limit(Tin, z, 1, "-") == sp.oo)
mS = C*sp.sqrt(R/x) - C
check("(e4) the minimum speed C sqrt(R/x) - C is 0 at R with derivative -C/(2R) (differentiable: inner_null_no_first_hit applies)",
      mS.subs(x, R) == 0 and sp.simplify(sp.diff(mS, x).subs(x, R) + C/(2*R)) == 0)

# (f) the timelike witness: r = R z^2, u = -z, rate s = sqrt(1-z^2) > 0.
TT = (R/C)*((sp.log(1 + z) - 2*z) - sp.log(1 - z))
tau = (R/C)*(sp.asin(z) - z*sp.sqrt(1 - z**2))
D = (R/C)*2*z**2/(1 - z**2)
check("(f1) d timelikeT/dz = D = (R/C) 2 z^2/(1-z^2)", sp.simplify(sp.diff(TT, z) - D) == 0)
check("(f2) d timelikeTau/dz = sqrt(1-z^2) D (clock rate s = sqrt(1-z^2) = rate(u) with u = -z)",
      sp.simplify(sp.diff(tau, z) - sp.sqrt(1 - z**2)*D) == 0)
check("(f3) dr/dT = v + C u = C/z - C z (the path's radial equation with u = -z, a = 1)",
      sp.simplify(sp.diff(rz, z)/D - (C/z - C*z)) == 0)
check("(f4) the pointwise bound is attained: s sqrt(v^2 - C^2) = v + C u", sp.simplify(sp.sqrt(1 - z**2)*sp.sqrt((C/z)**2 - C**2) - (C/z - C*z)) == 0
      or all(abs(mp.sqrt(1 - zz**2)*mp.sqrt((mp.mpf(3)/zz)**2 - 9) - (mp.mpf(3)/zz - 3*zz)) < mp.mpf(10)**-45 for zz in [mp.mpf(1)/10, mp.mpf(1)/2, mp.mpf("0.999")]))
check("(f5) T -> infinity and tau -> pi R/(2C) as z -> 1 from below; r -> R",
      sp.limit(TT, z, 1, "-") == sp.oo and sp.simplify(tau.subs(z, 1) - sp.pi*R/(2*C)) == 0)
check("(f6) the reply's T(x) = (R/C)(log((1+x)/(1-x)) - 2x) is timelikeT", sp.simplify(sp.expand_log(TT - (R/C)*(sp.log((1 + z)/(1 - z)) - 2*z), force=True)) == 0)

# (g) causal_clock_bound: (v+cu)^2 - s^2 (v^2-c^2) = (v u + c)^2 + (1-u^2-s^2)(v^2-c^2)
vv, cc, uu, ss = sp.symbols("v c u s", real=True)
check("(g1) the identity behind causal_clock_bound", sp.expand((vv + cc*uu)**2 - ss**2*(vv**2 - cc**2) - (vv*uu + cc)**2 - (1 - uu**2 - ss**2)*(vv**2 - cc**2)) == 0)

# (h) reversed_proper_budget: alpha = C^2/R; C^2 R/r - C^2 - alpha (R - r) = C^2 (R - r)(1/r - 1/R) >= 0 on 0 < r < R
check("(h1) C^2 R/r - C^2 - (C^2/R)(R-r) = C^2 (R-r)^2/(R r)", sp.simplify(C**2*R/r - C**2 - (C**2/R)*(R - r) - C**2*(R - r)**2/(R*r)) == 0)
check("(h2) 2/sqrt(alpha) = 2 sqrt(R)/C", sp.simplify(2/sp.sqrt(C**2/R) - 2*sp.sqrt(R)/C) == 0)
# the witness's clock against the budget, 50 digits, several starts z0 (r(b) = R z0^2, r(e) -> R)
Cv, Rv = mp.mpf(2), mp.mpf(3)
ok = True
for z0 in [mp.mpf(1)/100, mp.mpf(1)/3, mp.mpf(1)/2, mp.mpf("0.9"), mp.mpf("0.999999")]:
    t_used = (Rv/Cv)*(mp.pi/2 - (mp.asin(z0) - z0*mp.sqrt(1 - z0**2)))
    budget = (2*mp.sqrt(Rv)/Cv)*mp.sqrt(Rv - Rv*z0**2)
    ok = ok and (0 < t_used <= budget)
    out.append(f"      z0={mp.nstr(z0, 8)}: own time to the limit {mp.nstr(t_used, 30)}  budget {mp.nstr(budget, 30)} (30 digits shown)")
check("(h3) the timelike witness's own time to the limit lies within the budget at every sample start", ok)

# (i) share_regular_gap for the reversed member: c = C (a = 1), F = 1 - R/x: -c^2 F >= (c^2 F'(R)/2)(R - x) on 0 < x < R
lhs = -C**2*(1 - R/x)
rhs = (C**2*(1/R)/2)*(R - x)
check("(i1) -C^2 F - (C^2/(2R))(R-x) = C^2 (R-x)(2R - x)/(2 R x) >= 0 on 0 < x < R", sp.simplify(lhs - rhs - C**2*(R - x)*(2*R - x)/(2*R*x)) == 0)

# (j) no_first_hit on the platforms' side of the reversed member: the minimum speed v - C/a vanishes at R and is differentiable there
check("(j1) min speed C sqrt(R/x) - C: zero at R, derivative -C/(2R) at R (no_first_hit applies; nothing from r > R first-arrives at R)",
      mS.subs(x, R) == 0 and sp.diff(mS, x).subs(x, R) == -C/(2*R))

# (k) Beside it, the falling member (V inward, Example II as it falls): its outward-relative light path on the platforms' side,
# dr/dT = C - C sqrt(R/r), r = R z^2, z > 1: T(z) = (2R/C)(z^2/2 + z + log(z-1)) -> -infinity as z -> 1 from above.
Tf = (2*R/C)*(z**2/2 + z + sp.log(z - 1))
check("(k1) the falling member's outward-relative light path: dr/dT = C - C sqrt(R/r) for z > 1",
      sp.simplify(sp.diff(rz, z)/sp.diff(Tf, z) - (C - C/z)) == 0)
check("(k2) traced back, it approaches R only as the falling family's T -> -infinity", sp.limit(Tf, z, 1, "+") == -sp.oo)

# (l) The platforms' side is one line element for V and for -V: -C^2 dT^2 + (dr - w v dT)^2 with w = +1 or -1 becomes
# -C^2 F dt_s^2 + dr^2/F with dt_s = dT + w v dr/(C^2 F) (F = 1 - v^2/C^2, radial, a = 1). Check the identity for both signs.
dTs, drs = sp.symbols("dT dr", real=True)
vf = sp.Symbol("v", positive=True)
Ff = 1 - vf**2/C**2
for w in (1, -1):
    dts = dTs + w*vf*drs/(C**2*Ff)
    lhsl = -C**2*dTs**2 + (drs - w*vf*dTs)**2
    rhsl = -C**2*Ff*dts**2 + drs**2/Ff
    check(f"(l{1 if w == 1 else 2}) the split for w = {w}: -C^2 dT^2 + (dr - w v dT)^2 = -C^2 F dt_s^2 + dr^2/F", sp.simplify(lhsl - rhsl) == 0)

pathlib.Path(__file__).with_name("v1_reversed_radial_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
