"""DERIVE-RULERS-FDR, script 1: the general statements of the derivation, recomputed exactly (sympy).

Not load bearing: the derivation DERIVE-RULERS-FDR.md carries each statement with its proof; this
script recomputes the identities. No number of bodies, no value and no place is chosen here; every
symbol is general (C, G, f, g, s, the amount M, the reference value N, the unit direction n).
Run: python -I -B -X utf8 rfdr1_general.py
"""
import sympy as sp

results = []


def check(label, cond):
    ok = bool(cond)
    results.append((label, ok))
    print(f"{label}: {ok}")


C, G = sp.symbols("C G", positive=True)
f, g, s, M, N, Y, r = sp.symbols("f g s M N Y r", positive=True)

# ---------------------------------------------------------------------------------------------
# (a) FDR-1. The point amount of a step, read as item 1: at the step's place its clock rate is f
#     and its holding acceleration is g:  f^2 = 1 - 2 G M/(C^2 s)  and  f g s^2 = G M.
# ---------------------------------------------------------------------------------------------
M_of_s = f * g * s**2 / G                                  # law (T) on the balls around it
line = sp.expand(f**2 - (1 - 2 * G * M_of_s / (C**2 * s)))  # its clock at the place
s_sol = sp.solve(sp.Eq(line, 0), s)
sA = C**2 * (1 - f**2) / (2 * f * g)
MA = sp.simplify(M_of_s.subs(s, sA))
check("(a1) for g > 0 the clock condition is linear in s with the one root s_A = C^2(1-f^2)/(2fg)",
      len(s_sol) == 1 and sp.simplify(s_sol[0] - sA) == 0)
check("(a2) its amount M_A = C^4 (1-f^2)^2/(4 G f g)",
      sp.simplify(MA - C**4 * (1 - f**2)**2 / (4 * G * f * g)) == 0)
# s_A > 0 exactly when f < 1 (g > 0, f > 0): sign of (1 - f^2)
check("(a3) s_A > 0 exactly when f < 1 (sign of 1 - f^2, with f, g > 0)",
      sp.simplify(sA * 2 * f * g / C**2 - (1 - f**2)) == 0)
# g = 0: law (T) on the balls gives M = 0; then the clock gives f^2 = 1
Msym = sp.Symbol("Msym", real=True)
eqs_g0 = [sp.Eq(f * 0 * s**2, G * Msym), sp.Eq(f**2, 1 - 2 * G * Msym / (C**2 * s))]
sol_g0 = sp.solve(eqs_g0, [Msym, f], dict=True)
check("(a4) g = 0: the only solutions have M = 0 and f = 1 (none with f < 1)",
      all(d[Msym] == 0 and d[f] == 1 for d in sol_g0) and len(sol_g0) >= 1)
# f = 1 with g > 0: the clock gives M = 0, then law (T) on the balls gives g s^2 = 0: no s > 0
sol_f1 = sp.solve([sp.Eq(1, 1 - 2 * G * Msym / (C**2 * s)), sp.Eq(1 * g * s**2, G * Msym)], [Msym], dict=True)
check("(a5) f = 1 with g > 0: no solution with s > 0", len(sol_f1) == 0)

# ---------------------------------------------------------------------------------------------
# (b) Its step is the arrangement's step: along its own line, with its own rods dl = d(sigma)/f_pa,
#     d ln f_pa / dl = G M/(C^2 sigma^2 f_pa); at sigma = s_A, with M = M_A, this is g/C^2.
# ---------------------------------------------------------------------------------------------
sig = sp.Symbol("sigma", positive=True)
fpa = sp.sqrt(1 - 2 * G * M / (C**2 * sig))
dlnf_dl = sp.simplify(fpa * sp.diff(sp.log(fpa), sig))
at_step = sp.simplify(dlnf_dl.subs(M, MA).subs(sig, sA))
check("(b1) the step point amount's own step per own length at the place is g/C^2",
      sp.simplify(at_step.subs(sp.sqrt(f**2), f) - g / C**2) == 0
      or sp.simplify(sp.powsimp(at_step, force=True) - g / C**2) == 0)
check("(b2) its clock at the place is f", sp.simplify(fpa.subs(M, MA).subs(sig, sA) - f) == 0)

# ---------------------------------------------------------------------------------------------
# (c) The limit g -> 0+ with f < 1 fixed: s_A and M_A have no bound; 2 G M_A/(C^2 s_A) = 1 - f^2.
# ---------------------------------------------------------------------------------------------
t = sp.Symbol("t", positive=True)   # f = 1/(1 + t): every clock rate 0 < f < 1 (factor first: sympy's sign)
check("(c1) s_A -> infinity as g -> 0+ (every 0 < f < 1)",
      sp.limit(sp.factor(sp.simplify(sA.subs(f, 1 / (1 + t)))), g, 0, "+") == sp.oo)
check("(c2) M_A -> infinity as g -> 0+ (every 0 < f < 1)",
      sp.limit(sp.factor(sp.simplify(MA.subs(f, 1 / (1 + t)))), g, 0, "+") == sp.oo)
check("(c3) 2 G M_A/(C^2 s_A) = 1 - f^2 for every g > 0", sp.simplify(2 * G * MA / (C**2 * sA) - (1 - f**2)) == 0)

# ---------------------------------------------------------------------------------------------
# (d) The rods it lends, laid into one common grid (P7): h = 1 + (1/f^2 - 1) n n.
#     det h = 1/f^2; h^-1 = 1 + (f^2 - 1) n n; with grad f along n:
#     sqrt(det h) h^-1 grad f = f grad f = (1/2) grad(f^2)  (law (T) becomes (1/2) Lap(f^2) = 4 pi (G/C^2) rho);
#     g = C^2 |d ln f|_h = C^2 |grad f| (grid norm); s_A = (1 - F)/|grad F|; L_A := 2 G M_A/C^2 = (1-F)^2/|grad F|.
# ---------------------------------------------------------------------------------------------
th, ph, a = sp.symbols("theta phi a", real=True)
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
I3 = sp.eye(3)
h = I3 + (1 / f**2 - 1) * n * n.T
hinv = I3 + (f**2 - 1) * n * n.T
check("(d1) det h = 1/f^2", sp.simplify(h.det() - 1 / f**2) == 0)
check("(d2) h^-1 = 1 + (f^2 - 1) n n", sp.simplify(h * hinv - I3) == sp.zeros(3, 3))
gradf = a * n
vec = sp.sqrt(1 / f**2) * hinv * gradf
check("(d3) sqrt(det h) h^-1 grad f = f grad f", sp.simplify(vec - f * gradf) == sp.zeros(3, 1))
normh2 = sp.simplify((gradf / f).T * hinv * (gradf / f))[0]
check("(d4) |d ln f|_h^2 = |grad f|^2 (so g = C^2 |grad f|)", sp.simplify(normh2 - a**2) == 0)
F = sp.Symbol("F", positive=True)
gF = sp.Symbol("gF", positive=True)    # |grad F| = 2 f |grad f|
g_grid = C**2 * gF / (2 * sp.sqrt(F))  # g = C^2 |grad f| with f = sqrt(F)
sA_grid = sp.simplify(sA.subs(f, sp.sqrt(F)).subs(g, g_grid))
LA_grid = sp.simplify(2 * G * MA.subs(f, sp.sqrt(F)).subs(g, g_grid) / C**2)
check("(d5) in the grid s_A = (1 - F)/|grad F|", sp.simplify(sA_grid - (1 - F) / gF) == 0)
check("(d6) in the grid L_A = 2 G M_A/C^2 = (1 - F)^2/|grad F|", sp.simplify(LA_grid - (1 - F)**2 / gF) == 0)

# ---------------------------------------------------------------------------------------------
# (e) For one point amount L = 2 G M/C^2 at the grid's origin, F = 1 - L/|x|: the step point amount
#     at every place is that point amount itself (s_A = |x|, L_A = L, y_A = 0).
# ---------------------------------------------------------------------------------------------
x1, x2, x3, L = sp.symbols("x1 x2 x3 L", positive=True)
X = sp.Matrix([x1, x2, x3])
rr = sp.sqrt(x1**2 + x2**2 + x3**2)
F1 = 1 - L / rr
grad1 = sp.Matrix([sp.diff(F1, v) for v in (x1, x2, x3)])
ng = sp.sqrt(sp.simplify(sum(c**2 for c in grad1)))
sA1 = sp.simplify((1 - F1) / ng)
LA1 = sp.simplify((1 - F1)**2 / ng)
yA1 = sp.simplify(X - sA1 * grad1 / ng)
check("(e1) one point amount: s_A = |x|", sp.simplify(sA1 - rr) == 0)
check("(e2) one point amount: L_A = L", sp.simplify(LA1 - L) == 0)
check("(e3) one point amount: the step point amount sits at the point amount", yA1 == sp.zeros(3, 1))

# ---------------------------------------------------------------------------------------------
# (f) Law (T) on these rods, (1/2) Lap F = 4 pi (G/C^2) rho, holds off the elements for
#     F = 1 - sum_k L_k/|x - y_k| (each term is harmonic off its element), every N elements.
# ---------------------------------------------------------------------------------------------
y1, y2, y3 = sp.symbols("y1 y2 y3", real=True)
term = 1 / sp.sqrt((x1 - y1)**2 + (x2 - y2)**2 + (x3 - y3)**2)
lap = sum(sp.diff(term, v, 2) for v in (x1, x2, x3))
check("(f1) every element's term 1/|x - y| has zero Laplacian off the element", sp.simplify(lap) == 0)

# ---------------------------------------------------------------------------------------------
# (g) The units of the matching. Read the clock rate of the step in the units of a reference whose
#     clock value in A's units is N (clock rates f/N): the matched point amount lends the factor
#     N/f along the force. For one point amount (F = 1 - L/r, r the area radius), the own distance
#     between the spheres r1 < r2 is N times the distance with N = 1, while their areas are the same:
#     different lengths between the same two surfaces of given area unless N = 1.
# ---------------------------------------------------------------------------------------------
r1, r2 = sp.symbols("r1 r2", positive=True)
fr = sp.sqrt(1 - L / r)
d_A = sp.Integral(1 / fr, (r, r1, r2))
d_N = sp.Integral(N / fr, (r, r1, r2))
check("(g1) own distance between the same two spheres, matched in units N: N times A's",
      sp.simplify(d_N - N * d_A) == 0)
YN = f / N
sN = C**2 * (1 - YN**2) / (2 * YN * g)
check("(g2) matched in units N the point amount exists with s > 0 exactly where f < N (sign of N^2 - f^2)",
      sp.simplify(sN * 2 * f * g / (C**2 * N) - (N**2 - f**2) / N**2) == 0)

# ---------------------------------------------------------------------------------------------
# (h) FDR-5. R4's line, Y^2 + 2 r g Y/C^2 = 1 (Y = dr/dl, r the area radius), with law (T) on the
#     balls, f g r^2 = G M_in, is exactly item 1 carried out in the units of the reference with
#     clock value N = f/Y: the point amount M_in/N at the area radius r has the clock f/N = Y there,
#     and its holding acceleration is g.
# ---------------------------------------------------------------------------------------------
Min = f * g * r**2 / G
Nref = f / Y
R4_line = Y**2 + 2 * r * g * Y / C**2 - 1
matched_clock = (f / Nref)**2 - (1 - 2 * G * (Min / Nref) / (C**2 * r))
check("(h1) R4's line minus the matched clock in units N = f/Y is zero identically",
      sp.simplify(R4_line - matched_clock) == 0)
check("(h2) its holding acceleration: (f/N) g r^2 = G (M_in/N)", sp.simplify((f / Nref) * g * r**2 - G * Min / Nref) == 0)
# at the centre of a round arrangement whose density has a value there: M_in ~ k r^3, f -> f0 > 0
k, f0 = sp.symbols("k f0", positive=True)
q = G * k * r**3 / (C**2 * r * f0)    # q = G M_in/(C^2 r f) with M_in = k r^3
Ycentre = sp.sqrt(1 + q**2) - q
check("(h3) at the centre Y -> 1 (the step point amount is empty; N -> f0, the observer there)",
      sp.limit(Ycentre, r, 0, "+") == 1)

# ---------------------------------------------------------------------------------------------
# (i) Item 1's rods at a place where the forces cancel with F0 < 1: along a ray u the direction n
#     tends to m = H u/|H u|; two rays with H u = e1 and H u' = e2 give two different limits.
#     (R7-1 and RULERS_DERIVATION step 7 (ii) carry the general proof; this is its last line.)
# ---------------------------------------------------------------------------------------------
F0 = sp.Symbol("F0", positive=True)
e1 = sp.Matrix([1, 0, 0])
e2 = sp.Matrix([0, 1, 0])
lim1 = I3 + (1 / F0 - 1) * e1 * e1.T
lim2 = I3 + (1 / F0 - 1) * e2 * e2.T
check("(i1) the two ray limits differ exactly by (1/F0 - 1)(e1 e1 - e2 e2), not zero for F0 != 1",
      sp.simplify(lim1 - lim2 - (1 / F0 - 1) * (e1 * e1.T - e2 * e2.T)) == sp.zeros(3, 3))

# ---------------------------------------------------------------------------------------------
# (j) The rods of item 1 are bounded: for every unit v, 1 <= v.h.v = 1 + (1/F - 1)(n.v)^2 <= 1/F.
#     So the own length of every path is between its grid length and its grid length over min f:
#     the lengths of paths that meet places where the forces cancel only at isolated places are defined.
# ---------------------------------------------------------------------------------------------
c = sp.Symbol("c", real=True)  # c = n.v in [-1, 1]
vhv = 1 + (1 / F - 1) * c**2
check("(j1) v.h.v - 1 = (1/F - 1) c^2 >= 0 for 0 < F <= 1", sp.simplify(vhv - 1 - (1 / F - 1) * c**2) == 0)
check("(j2) 1/F - v.h.v = (1/F - 1)(1 - c^2) >= 0 for c^2 <= 1",
      sp.simplify((1 / F - vhv) - (1 / F - 1) * (1 - c**2)) == 0)

print()
print("SUMMARY:", "all True" if all(ok for _, ok in results) else "NOT ALL TRUE",
      f"({sum(ok for _, ok in results)} of {len(results)})")
