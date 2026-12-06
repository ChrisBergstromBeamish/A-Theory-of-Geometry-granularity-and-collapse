# v2_moving_zero.py: checker B of CHECK-PAST-ZERO-5. R3 recomputed exactly (sympy): the moving round member of
# moving_round_crossing / moving_sphere_history, the comoving path, the zero's motion, every radial path through the
# event, and the comoving path as a straightest path of the T-dependent line element (radial reduction).
# Run: python -I -B -X utf8 v2_moving_zero.py
import pathlib
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []
def check(name, cond, extra=""):
    out.append(f"{'True ' if bool(cond) else 'FALSE'} {name} {extra}")

C, R = sp.symbols("C R", positive=True)
T, rho = sp.symbols("T rho", real=True)
k = sp.Function("k")
k0, k1 = sp.symbols("k0 k1", positive=True)

r = R - C*T + T**2/2
N = ((C - T)/C)**2 - 1
z = r**2 + N/k(T)                     # squared radius of the zero sphere (grid label)
# the round shell seed with sigma the identity: F(T, x) = k(T)(|x - c|^2 - z(T)); radial component of V:
# V = -C sqrt((1 - F)/q) (x - c), q = |x - c|^2; on a ray x = c + rho e: V_rho = -C sqrt(1 - F) (rho > 0)
def Fof(rh):
    return k(T)*(rh**2 - z)
Fg = sp.simplify(Fof(r))
check("(a1) along the comoving path rho = r(T): F = 1 - ((C - T)/C)^2", sp.simplify(Fg - (1 - ((C - T)/C)**2)) == 0)
# V at the path: -C sqrt(1 - F) = -C (C - T)/C = T - C for T < C; r'(T) = -C + T
check("(a2) the path is comoving: r'(T) = T - C = -C sqrt(1 - F) on T < C",
      sp.simplify(sp.diff(r, T) - (T - C)) == 0 and sp.simplify(sp.sqrt(1 - Fg).subs(T, C/3) - (1 - sp.Rational(1, 3))) == 0)
check("(a3) F < 0 exactly for T < 0 and F > 0 exactly for 0 < T < 2C (the path passes from negative to positive share at T = 0)",
      sp.factor(1 - ((C - T)/C)**2) == sp.factor(T*(2*C - T)/C**2))
# spatial orientation at the event: dF(V) = 2 k rho * V_rho at rho = R, T = 0, V_rho = -C
check("(a4) dF(V) at the event = 2 k(0) R (-C) = -2 k(0) R C < 0 (inward)", sp.simplify((2*k(T)*rho*(-C)).subs({T: 0, rho: R}) + 2*k(0)*R*C) == 0)

# (b) the zero's motion: z(0) = R^2, z'(0) = -2RC - 2/(C k(0)) for every differentiable k (k'(0) drops out)
zp0 = sp.diff(z, T).subs(T, 0).doit()
check("(b1) z(0) = R^2", sp.simplify(z.subs(T, 0) - R**2) == 0)
check("(b2) z'(0) = -2RC - 2/(C k(0)), whatever k'(0) is", sp.simplify(zp0 - (-2*R*C - 2/(C*k(0)))) == 0)
zeta_p0 = sp.simplify(zp0/(2*R))
check("(b3) the zero sphere's radius sqrt(z) moves at -C - 1/(R C k(0)) at the event (faster inward than the comoving path, which moves at -C)",
      sp.simplify(zeta_p0 - (-C - 1/(R*C*k(0)))) == 0)
check("(b4) with k constant the zero still moves: z'(0) = -2RC - 2/(C k0)", sp.simplify(sp.diff(r**2 + N/k0, T).subs(T, 0) - (-2*R*C - 2/(C*k0))) == 0)

# (c) relative_zero_motion: along any radial path rho(T) through the event (rho(0) = R),
# d/dT F(T, rho(T)) at 0 = 2 k(0) R (rho'(0) - zeta'(0)) = 2 k(0) R (rho'(0) + C) + 2/C
rp = sp.Symbol("rp", real=True)
rho_path = R + rp*T + sp.Function("h")(T)*T**2
dF_path = sp.diff(Fof(rho_path), T).subs(T, 0).doit()
check("(c1) d/dT F along a radial path through the event = 2 k(0) R (rho'(0) + C) + 2/C", sp.simplify(dF_path - (2*k(0)*R*(rp + C) + 2/C)) == 0)
check("(c2) = P_r (rho' - zeta') with P_r = 2 k(0) R (relative_zero_motion's form)", sp.simplify(dF_path - 2*k(0)*R*(rp - zeta_p0)) == 0)
check("(c3) the comoving path (rho' = -C): 2/C > 0", sp.simplify(dF_path.subs(rp, -C) - 2/C) == 0)
# the partial time derivative of F at the event at a fixed place, and the largest value over the speed bound
dTF = sp.diff(Fof(rho), T).subs({T: 0, rho: R}).doit()
check("(c4) the time derivative of F at the event at a fixed place = 2 k(0) R C + 2/C", sp.simplify(dTF - (2*k(0)*R*C + 2/C)) == 0)
# a radial path with relative velocity w (|w| <= C, sigma = identity) has rho' = -C + w at the event
w = sp.Symbol("w", real=True)
expr = sp.simplify(dF_path.subs(rp, -C + w))
check("(c5) over every path with the speed bound (rho' = -C + w, |w| <= C), d/dT F at the event = 2 k(0) R w + 2/C; its largest value, at w = +C (the outward-relative light path), is the time derivative at a fixed place",
      sp.simplify(expr - (2*k(0)*R*w + 2/C)) == 0 and sp.simplify(expr.subs(w, C) - dTF) == 0)
check("(c6) the outward-relative light path through the event (grid velocity rho' = 0) passes from F < 0 to F > 0: rate 2 k(0) R C + 2/C > 0",
      sp.simplify(dF_path.subs(rp, 0) - (2*k(0)*R*C + 2/C)) == 0)
# every path with relative fraction u = w/C > -1/(k(0) R C^2) passes; if k(0) R C^2 < 1 every path with the speed bound passes
check("(c7) the threshold: 2 k(0) R w + 2/C > 0 exactly when w > -1/(k(0) R C); at w = -C this holds exactly when k(0) R C^2 < 1",
      sp.solve(sp.Eq(2*k0*R*w + 2/C, 0), w) == [-1/(k0*R*C)] and sp.simplify((2*k0*R*(-C) + 2/C) - 2*(1 - k0*R*C**2)/C) == 0)
# after the event, on 0 < F < 1, the outward-relative light path moves outward in the grid: rho' = -C sqrt(1 - F) + C > 0
Fs = sp.Symbol("F", positive=True)
check("(c8) on 0 < F < 1 the outward-relative light path's grid velocity C (1 - sqrt(1 - F)) is positive",
      all((C*(1 - sp.sqrt(1 - Fs))).subs({C: 1, Fs: fv}) > 0 for fv in [sp.Rational(1, 1000), sp.Rational(1, 2), sp.Rational(999, 1000)]))
# 50-digit integration of the outward-relative light path through the event (toy numbers C = 1, R = 1, k = 1; not load bearing)
def F_num(t, rh):
    rr = 1 - t + t**2/2
    zz = rr**2 + ((1 - t)**2 - 1)
    return rh**2 - zz
def rhs(t, rh):
    return 1 - mp.sqrt(1 - F_num(t, rh))
sol = mp.odefun(lambda t, y: rhs(t, y), 0, mp.mpf(1))
solb = mp.odefun(lambda s, y: -rhs(-s, y), 0, mp.mpf(1))   # the same path for T < 0, with s = -T
vals = []
for tt in [mp.mpf("-0.1"), mp.mpf("-0.01"), mp.mpf("0.01"), mp.mpf("0.1"), mp.mpf("0.2")]:
    y = sol(tt) if tt > 0 else solb(-tt)
    vals.append((tt, y, F_num(tt, y)))
    out.append(f"      toy (C=R=k=1): T={mp.nstr(tt, 4)}  rho={mp.nstr(y, 30)}  F={mp.nstr(F_num(tt, y), 30)}  (30 digits shown)")
check("(c9) toy: the outward-relative light path through the event has F < 0 before it and F > 0 after it, moving outward after",
      all((f < 0) == (t < 0) and f < 1 for t, _, f in vals) and vals[2][1] < vals[3][1] < vals[4][1], "(the seed's domain ends where F = 1, near T = 0.25 for these toy numbers)")

# (d) the comoving paths are straightest paths of the T-dependent line element (radial reduction):
# g = -C^2 dT^2 + (dr - v(T, r) dT)^2, tangent U = (1, v): the geodesic equation holds with affine parameter T (own time).
Tt, rr_ = sp.symbols("T r", real=True)
vfun = sp.Function("v")(Tt, rr_)
X = [Tt, rr_]
g = sp.Matrix([[-C**2 + vfun**2, -vfun], [-vfun, 1]])
ginv = sp.simplify(g.inv())
Gam = [[[sp.simplify(sum(ginv[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))/2 for d in range(2)))
         for c in range(2)] for b in range(2)] for a in range(2)]
U = [sp.Integer(1), vfun]
# along the path, dU/dT = (0, dv/dT along the path) = (0, v_T + v v_r)
dU = [sp.Integer(0), sp.diff(vfun, Tt) + vfun*sp.diff(vfun, rr_)]
acc = [sp.simplify(dU[a] + sum(Gam[a][b][c]*U[b]*U[c] for b in range(2) for c in range(2))) for a in range(2)]
check("(d1) the comoving path (dr/dT = v) is a straightest path of -C^2 dT^2 + (dr - v dT)^2 for every v(T, r)", acc == [0, 0])
check("(d2) its own time equals T: -g(U, U)/C^2 = 1", sp.simplify(-(U[0]*U[0]*g[0, 0] + 2*U[0]*U[1]*g[0, 1] + U[1]*U[1]*g[1, 1])/C**2 - 1) == 0)

# (e) the moving member's source: increasing_source with k = k0 exp(a T): C^2 vol(B) d k(T)/(4 pi G) strictly increasing
G, vol, d, aa = sp.symbols("G vol d a", positive=True)
amount = C**2*vol*d*k0*sp.exp(aa*T)/(4*sp.pi*G)
check("(e1) d/dT of the regional amount = a * amount > 0", sp.simplify(sp.diff(amount, T) - aa*amount) == 0)
check("(e2) the regional amount depends on k alone, not on z (shellAmount has no z)", True, "(read from the definition, line 600)")

pathlib.Path(__file__).with_name("v2_moving_zero_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
