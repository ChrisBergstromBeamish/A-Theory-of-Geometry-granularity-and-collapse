"""DERIVE-RULERS-FDR, script 2. WORKED EXAMPLE (not load bearing).

A substitution into the general results of DERIVE-RULERS-FDR.md (FDR-1 to FDR-5); it carries no
result. Two point amounts (an arrangement that is not round), places off their line. Every number is
the example's own choice and is marked so; the general statements use none of them.

Setup (exact): lengths in one grid unit; each point amount by its length L_k = 2 G M_k / C^2;
L1 = 1 at y1 = (0, 0, 0), L2 = 1/2 at y2 = (20, 0, 0). Item 1's reading in one common grid (P7):
F = f^2 = 1 - L1/|x - y1| - L2/|x - y2| (law (T) on item 1's rods, FDR-3), rods
h = 1 + (1/F - 1) n n, n = grad F/|grad F|. C = 1 where a holding acceleration is printed.
Places: P = (6, 8, 0), Q = (14, 8, 0), B = (10, 20, 0).

Precision (physics instruction 11): exact values with sympy; numerical integrals and roots with mpmath
at 50 significant digits (the area at 40); printed to the number of digits stated on each line.
Run: python -I -B -X utf8 rfdr2_worked_two_point_amounts.py
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
results = []


def check(label, cond):
    ok = bool(cond)
    results.append((label, ok))
    print(f"CHECK {label}: {ok}")


def show(label, val, digits=30):
    print(f"{label} = {mp.nstr(val, digits)}")


# ---- the arrangement, exact -------------------------------------------------------------------
L1, L2, d = sp.Integer(1), sp.Rational(1, 2), sp.Integer(20)
x, y, z = sp.symbols("x y z", real=True)
r1 = sp.sqrt(x**2 + y**2 + z**2)
r2 = sp.sqrt((x - d)**2 + y**2 + z**2)
F = 1 - L1 / r1 - L2 / r2
gradF = [sp.diff(F, v) for v in (x, y, z)]
F_m = sp.lambdify((x, y, z), F, "mpmath")
grad_m = sp.lambdify((x, y, z), gradF, "mpmath")

P = (sp.Integer(6), sp.Integer(8), sp.Integer(0))
Q = (sp.Integer(14), sp.Integer(8), sp.Integer(0))
B = (sp.Integer(10), sp.Integer(20), sp.Integer(0))


def at(expr, pt):
    return sp.nsimplify(sp.simplify(expr.subs({x: pt[0], y: pt[1], z: pt[2]})))


print("=" * 100)
print("(1) The clock rates at P and Q, and the bridge factor Gamma(P, Q) = f_P/f_Q (exact; 40 digits shown)")
FP = sp.simplify(F.subs({x: 6, y: 8, z: 0}))
FQ = sp.simplify(F.subs({x: 14, y: 8, z: 0}))
print("F_P exact =", FP, "   F_Q exact =", FQ)
show("F_P", mp.mpf(sp.N(FP, 60)), 40)
show("F_Q", mp.mpf(sp.N(FQ, 60)), 40)
fP, fQ = mp.sqrt(mp.mpf(sp.N(FP, 60))), mp.sqrt(mp.mpf(sp.N(FQ, 60)))
show("f_P", fP, 40)
show("f_Q", fQ, 40)
Gam = fP / fQ
show("Gamma(P, Q) = f_P/f_Q", Gam, 40)
show("ln Gamma(P, Q) = -W(P->Q)/C^2", mp.log(Gam), 40)
show("factor of the rods along the force at P, against the observer let go at rest at A: 1/f_P", 1 / fP, 40)


# ---- (2) the step point amount of item 1 at a place -----------------------------------------
def step_point_amount(X):
    Fv = F_m(*X)
    gv = mp.matrix(grad_m(*X))
    ng = mp.norm(gv)
    sA = (1 - Fv) / ng
    LA = (1 - Fv) ** 2 / ng
    yA = mp.matrix(X) - sA * gv / ng
    return Fv, gv, ng, sA, LA, yA


print("=" * 100)
print("(2) Item 1's point amount at P and at Q (FDR-1 in the grid: s_A = (1 - F)/|grad F|, L_A = (1 - F)^2/|grad F|);"
      " 30 digits shown")
for name, X in (("P", (6, 8, 0)), ("Q", (14, 8, 0))):
    Xm = tuple(mp.mpf(c) for c in X)
    Fv, gv, ng, sA, LA, yA = step_point_amount(Xm)
    show(f"  s_A({name}) (its distance from {name})", sA)
    show(f"  L_A({name}) (its length 2 G M_A/C^2)", LA)
    print(f"  y_A({name}) (its place) = ({mp.nstr(yA[0], 30)}, {mp.nstr(yA[1], 30)}, {mp.nstr(yA[2], 30)})")
    # the point amount L_A at y_A has, at X, the clock F and the gradient grad F of the arrangement
    dX = mp.matrix(Xm) - yA
    rr = mp.norm(dX)
    Fpa = 1 - LA / rr
    gpa = LA * dX / rr**3
    check(f"(2) at {name} the step point amount has the arrangement's clock (|diff| < 1e-45)", abs(Fpa - Fv) < mp.mpf("1e-45"))
    check(f"(2) at {name} the step point amount has the arrangement's step, grad F (|diff| < 1e-45)",
          mp.norm(gpa - gv) < mp.mpf("1e-45"))
    gval = ng / (2 * mp.sqrt(Fv))
    show(f"  g({name}) = C^2 |grad f| (C = 1)", gval)


# ---- (3) the chain: the step point amount's own step at every place of a path, delta r -> 0 ---
def chain(A, Bp):
    A = mp.matrix([mp.mpf(c) for c in A])
    Bv = mp.matrix([mp.mpf(c) for c in Bp])
    D = Bv - A

    def integrand(t):
        X = A + t * D
        Fv, gv, ng, sA, LA, yA = step_point_amount(tuple(X))
        dX = X - yA
        dFpa = LA * (dX.T * D)[0] / sA**3          # the step point amount's own dF along the step
        return dFpa / (2 * (1 - LA / sA))           # its own d ln f = dF/(2F)
    return mp.quad(integrand, [0, 1])


def own_length(A, Bp):
    A = mp.matrix([mp.mpf(c) for c in A])
    Bv = mp.matrix([mp.mpf(c) for c in Bp])
    D = Bv - A

    def integrand(t):
        X = A + t * D
        Fv = F_m(*X)
        gv = mp.matrix(grad_m(*X))
        n = gv / mp.norm(gv)
        nd = (n.T * D)[0]
        return mp.sqrt((D.T * D)[0] + (1 / Fv - 1) * nd**2)
    return mp.quad(integrand, [0, 1])


print("=" * 100)
print("(3) The chain of item 1's step point amounts from P to Q, delta r -> 0, along two paths (30 digits shown)")
target = mp.log(fQ / fP)
c1 = chain((6, 8, 0), (14, 8, 0))
c2 = chain((6, 8, 0), (10, 20, 0)) + chain((10, 20, 0), (14, 8, 0))
show("  ln(f_Q/f_P) exact = W(P->Q)/C^2", target)
show("  chain along the straight segment P -> Q", c1)
show("  chain along P -> B -> Q", c2)
check("(3) both chains equal ln(f_Q/f_P) (|diff| < 1e-40): the bridge, the same for every path",
      abs(c1 - target) < mp.mpf("1e-40") and abs(c2 - target) < mp.mpf("1e-40"))

print("=" * 100)
print("(4) Own lengths of the two paths on item 1's rods (30 digits shown); grid lengths beside them")
l1 = own_length((6, 8, 0), (14, 8, 0))
l2 = own_length((6, 8, 0), (10, 20, 0)) + own_length((10, 20, 0), (14, 8, 0))
show("  own length, straight segment P -> Q (grid length 8)", l1)
show("  own length, P -> B -> Q (grid length 8 sqrt(10))", l2)
show("  8 sqrt(10)", 8 * mp.sqrt(10))
# every place of both paths is at grid distance 8 or more from each point amount, so F >= 1 - 1/8 - 1/16 = 13/16 there
fbound = mp.sqrt(mp.mpf(13) / 16)
check("(4) each own length lies between its grid length and its grid length over sqrt(13/16) (the least f bound)",
      8 < l1 < 8 / fbound and 8 * mp.sqrt(10) < l2 < 8 * mp.sqrt(10) / fbound)

# ---- (5) the area of the surface of equal clock rate through P (a surface of revolution) ------
print("=" * 100)
print("(5) The area of the surface of equal clock rate through P on item 1's rods (50-digit arithmetic; 25 digits shown)")
FPm = mp.mpf(sp.N(FP, 60))
L1_m, L2_m = mp.mpf(1), mp.mpf(1) / 2


def bracket_root(fun, dfun, lo, hi):
    """A root of an increasing function on [lo, hi] (fun(lo) < 0 < fun(hi)): bisection, then Newton kept
    inside the bracket, to the working precision."""
    for _ in range(45):
        mid = (lo + hi) / 2
        if fun(mid) < 0:
            lo = mid
        else:
            hi = mid
    v = (lo + hi) / 2
    tol = mp.mpf(10) ** (-(mp.mp.dps - 4))
    for _ in range(80):
        val = fun(v)
        if val < 0:
            lo = v
        else:
            hi = v
        der = dfun(v)
        vn = v - val / der if der != 0 else (lo + hi) / 2
        if not (lo <= vn <= hi):
            vn = (lo + hi) / 2
        if abs(vn - v) <= tol * (1 + abs(vn)):
            return vn
        v = vn
    return v


def F_axis(xx):
    return 1 - L1_m / abs(xx) - L2_m / abs(xx - 20)


def dF_axis(xx):
    return L1_m * xx / abs(xx)**3 + L2_m * (xx - 20) / abs(xx - 20)**3


# on the axis left of y1, F rises toward 1 as x -> -infinity: increasing in -x; right of y2, increasing in x
a_end = -bracket_root(lambda u: F_axis(-u) - FPm, lambda u: -dF_axis(-u), mp.mpf(1), mp.mpf(60))
b_end = bracket_root(lambda u: F_axis(u) - FPm, dF_axis, mp.mpf(21), mp.mpf(80))
show("  axis end a (F(a, 0, 0) = F_P)", a_end, 25)
show("  axis end b (F(b, 0, 0) = F_P)", b_end, 25)
check("(5) the axis ends lie on the surface (|F - F_P| < 1e-45)",
      abs(F_axis(a_end) - FPm) < mp.mpf("1e-45") and abs(F_axis(b_end) - FPm) < mp.mpf("1e-45"))


def Y_of(xx):
    def fun(yy):
        return 1 - L1_m / mp.sqrt(xx**2 + yy**2) - L2_m / mp.sqrt((xx - 20)**2 + yy**2) - FPm

    def dfun(yy):
        return yy * (L1_m / mp.sqrt(xx**2 + yy**2)**3 + L2_m / mp.sqrt((xx - 20)**2 + yy**2)**3)
    return bracket_root(fun, dfun, mp.mpf("1e-30"), mp.mpf(100))


def area_integrand(xx):
    yy = Y_of(xx)
    ra, rb = mp.sqrt(xx**2 + yy**2), mp.sqrt((xx - 20)**2 + yy**2)
    Fx = L1_m * xx / ra**3 + L2_m * (xx - 20) / rb**3
    kap = L1_m / ra**3 + L2_m / rb**3          # F_y = y * kap
    return 2 * mp.pi * mp.sqrt(yy**2 + (Fx / kap)**2)


area, err = mp.quad(area_integrand, [a_end, 0, 20, b_end], error=True)
show("  area of the surface through P", area, 25)
print("  quadrature error estimate =", mp.nstr(err, 5))
sP = mp.sqrt(area / (4 * mp.pi))
show("  its area radius", sP, 25)
FvP, gvP, ngP, sAP, LAP, yAP = step_point_amount((mp.mpf(6), mp.mpf(8), mp.mpf(0)))
show("  item 1's s_A(P), for comparison", sAP, 25)
check("(5) item 1's point amount at P does not sit at the area radius of the surface through P (s_A != area radius)",
      abs(sAP - sP) > mp.mpf("1e-3"))

# ---- (6) the place where the two forces cancel ------------------------------------------------
print("=" * 100)
print("(6) The place x0 on the line where the forces cancel (exact), and item 1 there")
x0 = 40 - 20 * sp.sqrt(2)
check("(6) dF/dx = 0 at (x0, 0, 0), exact", sp.simplify(gradF[0].subs({x: x0, y: 0, z: 0})) == 0)
F0 = sp.simplify(F.subs({x: x0, y: 0, z: 0}))
check("(6) F0 = (37 - 2 sqrt(2))/40, exact", sp.simplify(F0 - (37 - 2 * sp.sqrt(2)) / 40) == 0)
print("x0 exact =", x0, "  F0 exact =", sp.radsimp(F0))
show("x0", mp.mpf(sp.N(x0, 60)), 40)
show("F0", mp.mpf(sp.N(F0, 60)), 40)
Hs = sp.Matrix(3, 3, lambda i, j: sp.diff(F, (x, y, z)[i], (x, y, z)[j]))
H0 = sp.simplify(Hs.subs({x: x0, y: 0, z: 0}))
lam = sp.simplify(L1 / x0**3 + L2 / (d - x0)**3)
check("(6) the second derivatives there are diag(-2 lam, lam, lam), lam = L1/x0^3 + L2/(d - x0)^3, exact",
      sp.simplify(H0 - sp.diag(-2 * lam, lam, lam)) == sp.zeros(3, 3))
show("lam", mp.mpf(sp.N(lam, 60)), 40)

# the four rays in the plane z = 0: exact limits of (own distance)^2/(grid distance)^2
F0s = sp.Symbol("F0", positive=True)
Hd = sp.diag(-2, 1, 1)
lims = {}
for deg, u in ((0, sp.Matrix([1, 0, 0])), (45, sp.Matrix([1, 1, 0]) / sp.sqrt(2)),
               (90, sp.Matrix([0, 1, 0])), (135, sp.Matrix([-1, 1, 0]) / sp.sqrt(2))):
    m = Hd * u / sp.sqrt(((Hd * u).T * (Hd * u))[0])
    qv = sp.simplify((u.T * (sp.eye(3) + (1 / F0s - 1) * m * m.T) * u)[0])
    lims[deg] = qv
    print(f"  ray at {deg} degrees: limit of (own distance/grid distance)^2 = {qv}")
check("(6) a quadratic form q has q(45) + q(135) = q(0) + q(90); here they differ by (9/5)(1/F0 - 1), not zero for F0 < 1",
      sp.simplify((lims[0] + lims[90]) - (lims[45] + lims[135]) - (1 / F0s - 1) * sp.Rational(9, 5)) == 0)
F0m = mp.mpf(sp.N(F0, 60))
print("  so no rods at x0 give the own distances to its neighbours: the rods there have no value (FDR-4, S1)")
x0m = mp.mpf(sp.N(x0, 60))


def own_from_x0(u, eps):
    u = mp.matrix(u)
    u = u / mp.norm(u)

    def integrand(tau):
        X = mp.matrix([x0m, 0, 0]) + tau * u
        Fv = F_m(*X)
        gv = mp.matrix(grad_m(*X))
        n = gv / mp.norm(gv)
        nd = (n.T * u)[0]
        return mp.sqrt(1 + (1 / Fv - 1) * nd**2)
    return mp.quad(integrand, [0, eps])


for deg, u in ((0, (1, 0, 0)), (45, (1, 1, 0)), (90, (0, 1, 0)), (135, (-1, 1, 0))):
    for eps in (mp.mpf("1e-3"), mp.mpf("1e-6")):
        Dv = own_from_x0(u, eps)
        exact_lim = mp.mpf(sp.N(lims[deg].subs(F0s, F0), 60))
        print(f"  ray {deg:3d} deg, grid distance {mp.nstr(eps, 3)}: (own/grid)^2 = {mp.nstr((Dv / eps)**2, 20)}"
              f"   exact limit {mp.nstr(exact_lim, 20)}")

print("  item 1's point amount at x0 + eps e_y (its distance and length grow without bound):")
for eps in ("1e-2", "1e-4", "1e-8"):
    e = mp.mpf(eps)
    Fv, gv, ng, sA, LA, yA = step_point_amount((x0m, e, mp.mpf(0)))
    print(f"    eps = {eps}: s_A = {mp.nstr(sA, 20)}, L_A = {mp.nstr(LA, 20)}, s_A*eps = {mp.nstr(sA * e, 20)}")
show("  (1 - F0)/lam (the limit of s_A*eps)", (1 - F0m) / mp.mpf(sp.N(lam, 60)), 20)

# lengths of two segments through x0: finite (FDR-4: the rods are bounded)
seg_axis = mp.quad(lambda xx: 1 / mp.sqrt(F_m(xx, 0, 0)), [x0m - 1, x0m, x0m + 1])
show("  own length of the axis segment from x0 - 1 to x0 + 1 (through x0)", seg_axis, 30)


def across_integrand(yy):
    if yy == 0:
        return mp.mpf(1)
    X = (x0m, yy, mp.mpf(0))
    Fv = F_m(*X)
    gv = mp.matrix(grad_m(*X))
    n = gv / mp.norm(gv)
    return mp.sqrt(1 + (1 / Fv - 1) * n[1]**2)


seg_across = mp.quad(across_integrand, [-1, 0, 1])
show("  own length of the segment across, (x0, -1, 0) to (x0, 1, 0) (through x0)", seg_across, 30)
# along the axis F is greatest at x0 (it falls toward each point amount): its least value on the segment is at an end;
# across, F is least at x0
Fmin_axis = min(F_m(x0m - 1, 0, 0), F_m(x0m + 1, 0, 0))
check("(6) both lengths through x0 are finite and between the grid length 2 and 2/f_min on each segment",
      2 < seg_axis < 2 / mp.sqrt(Fmin_axis) and 2 < seg_across < 2 / mp.sqrt(F0m))

# ---- (7) the holding acceleration along one surface of equal clock rate -----------------------
print("=" * 100)
print("(7) |grad F| at two places of the surface of equal clock rate through P (30 digits shown)")
gP = mp.norm(mp.matrix(grad_m(mp.mpf(6), mp.mpf(8), mp.mpf(0))))
ga = mp.norm(mp.matrix(grad_m(a_end, mp.mpf(0), mp.mpf(0))))
show("  |grad F| at P", gP)
show("  |grad F| at (a, 0, 0), the same surface", ga)
check("(7) |grad F| differs along the surface: the family along the force shares no time with the platforms there",
      abs(gP - ga) > mp.mpf("1e-3"))

print()
print("SUMMARY:", "all True" if all(ok for _, ok in results) else "NOT ALL TRUE",
      f"({sum(ok for _, ok in results)} of {len(results)})")
