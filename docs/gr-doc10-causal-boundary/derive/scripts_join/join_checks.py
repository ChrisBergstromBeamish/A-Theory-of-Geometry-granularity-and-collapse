"""DERIVE-JOIN: exact checks of the join of the two surfaces (own surface, registration edge).

Run: python -I -B -X utf8 join_checks.py   (sympy, exact; mpmath at 60 digits only for a display line)
Every line prints NAME: True/False; the last line is SUMMARY.
No number of the arrangement is used: every symbol is general (t, rho, L, R, f, abar, ...).
There is no difference between inside and outside L: L is the value 2G M / C^2 only.
"""
import sympy as sp

results = []


def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(f"{name}: {ok}")


t, R, Lin, fx, eps, Ecap, G, C, Min, abar = sp.symbols(
    't R Lin f_x epsilon E_cap G C M_in abar', positive=True)
rho = sp.symbols('rho', positive=True)

# --- JOIN-0: each surface as a threshold on the observer's clock rate --------------------------
phi = Lin / R                     # own surface threshold, R6.6b: t*R <= Lin  <=>  t <= Lin/R
psi = Ecap / eps * fx             # registration edge threshold, D9: Ecap*fx <= eps*t <=> psi <= t
check('J0_own_threshold', sp.simplify((t * R - Lin) / R - (t - phi)) == 0)        # same sign, R>0
check('J0_edge_threshold', sp.simplify((Ecap * fx - eps * t) / eps - (psi - t)) == 0)  # eps>0
check('J0_relation_is_OE4', sp.simplify((phi - psi) * R * eps - (Lin * eps - Ecap * fx * R)) == 0)
# law (T): abar R^2 = G Min / fx, Lin = 2 G Min / C^2  =>  Lin/R = fx * 2 abar R / C^2
lawT_Min = sp.solve(sp.Eq(abar * R**2, G * Min / fx), Min)[0]
LinT = 2 * G * lawT_Min / C**2
check('J0_lawT_form', sp.simplify(LinT / R - fx * 2 * abar * R / C**2) == 0)
check('J0_relation_lawT', sp.simplify((LinT / R - psi) - fx * (2 * abar * R / C**2 - Ecap / eps)) == 0)

# --- One point amount (T1.4's clock in the vacuum part; SPECIFIC, the round class) -------------
r, L = sp.symbols('r L', positive=True)
F = sp.Function('F')   # F = f^2
sol = sp.dsolve(sp.Eq(F(r).diff(r), L / r**2), F(r))
C1 = sp.Symbol('C1')
f2 = sol.rhs
# f -> 1 at infinite distance fixes the constant
const = sp.solve(sp.Eq(sp.limit(f2, r, sp.oo), 1), C1)[0]
f2 = sp.simplify(f2.subs(C1, const))
check('I_T14_clock_one_point', sp.simplify(f2 - (1 - L / r)) == 0)
s = sp.symbols('s', positive=True)            # the clock rate labelling a surface of the vacuum part
Rs = L / (1 - s**2)                           # area radius of the surface of clock rate s
check('I_phi_is_1_minus_s2', sp.simplify(L / Rs - (1 - s**2)) == 0)

qq = sp.sqrt(rho**2 + 4)
tJ = (qq - rho) / 2
tS = rho * tJ
check('I_tJ_root', sp.simplify(sp.expand(tJ**2 + rho * tJ - 1)) == 0)
check('I_tStar_root', sp.simplify(sp.expand(tS**2 + rho**2 * tS - rho**2)) == 0)
check('I_tStar_is_1_minus_tJ2', sp.simplify(tS - (1 - tJ**2)) == 0)
# the joined surface's area radius equals the joined observer's own surface L/t*
check('I_RJ_is_own_surface', sp.simplify(Rs.subs(s, tJ) - L / tS) == 0)
# the root factorisation that gives uniqueness for t > 0
check('I_factor', sp.simplify(sp.expand((t - tS) * (t + tS + rho**2) - (t**2 + rho**2 * t - rho**2))) == 0)
# exact bounds: rho^2 (1 - t*) = t*^2, so 1 - t* = t*^2/rho^2 <= 1/rho^2 (t* < 1)
check('I_one_minus_tStar', sp.simplify(rho**2 * (1 - tS) - tS**2) == 0)
check('I_tStar_lt_1', sp.simplify(sp.expand((2 + rho**2)**2 - rho**2 * (rho**2 + 4))) == 4)
# the limits as E_cap/eps grows without bound (exact limits; no estimate)
check('I_limit_tStar_to_1', sp.limit(tS, rho, sp.oo) == 1)
check('I_limit_tJ_to_0', sp.limit(tJ, rho, sp.oo) == 0)
check('I_limit_rho_tJ_to_1', sp.limit(rho * tJ, rho, sp.oo) == 1)
# rho = 1 (E_cap = eps, kappa = 0): the joined observer lies on its joined surface
check('I_rho1_tStar_eq_tJ', sp.simplify(tS.subs(rho, 1) - tJ.subs(rho, 1)) == 0)
# the joined observer lies outside its own surface exactly when t*^2 + t* - 1 > 0,
# and t*^2 + t* - 1 = (rho^2 - 1)(1 - t*) by the root equation
check('I_observer_outside_own_surface', sp.simplify(sp.expand(tS**2 + tS - 1 - (rho**2 - 1) * (1 - tS))) == 0)

# U and D in the instance, the inclusion conditions:
#   inside(t) = (0, sqrt(1-t)], beyond(t) = (0, t/rho]; U <=> sqrt(1-t) <= t/rho <=> rho^2(1-t) <= t^2
check('I_U_condition', sp.simplify((t**2 - rho**2 * (1 - t)) - (t**2 + rho**2 * t - rho**2)) == 0)

# --- JOIN-2: on a vacuum stretch of the round class, f*R increases strictly with R --------------
c, Lc = sp.symbols('c L_c', positive=True)
# with the same amount inside, d(f^2)/dR = Lc/R^2  =>  f^2 = c - Lc/R
fR2 = sp.expand((c - Lc / R) * R**2)                 # (f R)^2 = c R^2 - Lc R
d = sp.diff(fR2, R)                                  # = 2cR - Lc = 2R (f^2 + Lc/(2R))
check('J2_round_fR_increasing', sp.simplify(d - 2 * R * ((c - Lc / R) + Lc / (2 * R))) == 0)

# --- Observers in motion: the edge for quanta arriving along n_P --------------------------------
fxP, gam, cdir = sp.symbols('f_xP gamma c_dir', positive=True)   # c_dir = 1 - u.n/C > 0
share_moving = fx / fxP * gam * cdir     # CB-L3 (M) with the sender on its platform
tP = fxP / gam                           # the moving observer's clock rate (moving_observer_reads)
# beyond <=> Ecap*share <= eps  <=>  rho_eff*fx <= tP with rho_eff = (Ecap/eps)*c_dir
lhs = Ecap * share_moving - eps
rhs = (Ecap / eps * cdir * fx - tP) * eps * gam / fxP
check('M_edge_threshold_moving', sp.simplify(lhs - rhs) == 0)

# --- The overlap route (D0-K): the same two thresholds on the observer's overlap deficit ---------
UP, Ux = sp.symbols('U_P U_x', positive=True)
sh = (1 - Ux) / (1 - UP)
Lam_x = Lin / (1 - Ux)
# own: (1-UP) R <= Lin  <=>  1 - sh <= 1 - R/Lam_x  (W7);  edge: 1 - sh >= 1 - eps/Ecap (OE-3)
check('O_own_overlap_form', sp.simplify(((1 - R / Lam_x) - (1 - sh)) - (1 - Ux) * (Lin - (1 - UP) * R) / ((1 - UP) * Lin)) == 0)
check('O_join_same_relation', sp.simplify((R / Lam_x - eps / Ecap).subs(Lin, Ecap / eps * (1 - Ux) * R)) == 0)

# --- display only: t* and t_J at a symbolic-free sample of rho is NOT computed (number test) ----

print('SUMMARY:', 'all True' if all(ok for _, ok in results) else 'NOT all True',
      f'({sum(ok for _, ok in results)} of {len(results)})')
