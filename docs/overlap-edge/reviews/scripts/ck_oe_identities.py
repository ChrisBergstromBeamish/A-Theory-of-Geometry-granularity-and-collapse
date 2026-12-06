# CHECK-OVERLAP-EDGE, script ck_oe: the checker's own recomputation of the central identities of
# OVERLAP_EDGE.md (sympy, exact). Written independently of the deriver's oe1_identities.py.
# Run: python -I -B -X utf8 ck_oe_identities.py > ck_oe_identities_output.txt
# Every quantity is a symbol or an undefined function. Where a line uses a family of functions
# (lines marked FAMILY), the family has symbolic constants only and serves as an independent
# exact check of an identity proved in general elsewhere; it carries nothing.
import sympy as sp

results = []
def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(f"{name}: {ok}")

T, Ts, Tr, C = sp.symbols('T T_s T_r C', positive=True)
fP, fQ, fx, m, M = sp.symbols('f_P f_Q f_x m M', positive=True)

# ---------- OE-1 ----------
# (i) pointwise integrand: (1/C) * exp(ln(fP/f)) * (C f) = fP
check("OE1_i_integrand", sp.simplify((1/C)*sp.exp(sp.log(fP/fx))*(C*fx) - fP) == 0)
# (iii) pointwise bound: M/(C m) * (C f) - M = M (f - m)/m >= 0 when f >= m > 0, M >= 0
fsym = sp.symbols('f', positive=True)
check("OE1_iii_bound_factor", sp.simplify(M/(C*m)*(C*fsym) - M - M*(fsym - m)/m) == 0)
# (iii) the bound needs a bounded rods' length: f = fP = 1 on [Ts, Tr] gives tau_P = Tr - Ts,
#       which has no bound as Tr - Ts grows, with the clock rate never below 1.
tauP_flat = sp.integrate(1, (T, Ts, Tr))
check("OE1_iii_unbounded_without_f_to_zero", sp.limit(tauP_flat.subs(Ts, 0), Tr, sp.oo) == sp.oo)

# (iv) / M5: scaling P's clock rate by c at every moment leaves share * time unchanged
c, fxs, gTr, Ig = sp.symbols('c f_xs g_Tr I_g', positive=True)
# Ig = the integral of g over the flight; the integral of c*g is c*Ig (linearity, mathematics)
lhs = (fxs/(c*gTr)) * (c*Ig)
rhs = (fxs/gTr) * Ig
check("M5_scale_invariance", sp.simplify(lhs - rhs) == 0)
# M5 for P in motion (R6.6, second line): share = f(x)/f(x_P) * gamma (1 - u n / C), P's clock f(x_P)/gamma.
#   With constant gamma and f(x_P) over the flight, share * tau_P = f(x) (1 - u n/C) (Tr - Ts):
#   the clock rate cancels; the direction factor (1 - u n / C) does not.
fxP, gam, un = sp.symbols('f_xP gamma u_n', positive=True)
share_moving = fx/fxP*gam*(1 - un/C)
tau_moving = (fxP/gam)*(Tr - Ts)
check("M5_moving_direction_factor_stays",
      sp.simplify(share_moving*tau_moving - fx*(1 - un/C)*(Tr - Ts)) == 0)
# OE-1 (iv)'s share fxs/fP(Tr), with fP = f(x_P)/gamma for P in motion, is the moving share only for u.n = 0
check("OE1_iv_share_for_moving_P_is_transverse_only",
      sp.simplify((fx/(fxP/gam)) - share_moving.subs(un, 0)) == 0 and
      sp.simplify((fx/(fxP/gam)) - share_moving) != 0)

# ---------- OE-2 ----------
# the chain rule in three distance coordinates, written independently
y1, y2, y3, t = sp.symbols('y1 y2 y3 t')
X = [sp.Function(n)(T) for n in ('X1', 'X2', 'X3')]
F = sp.Function('F')
total = sp.diff(sp.log(F(T, *X)), T)
# the change at the fixed place: the derivative in the first argument, the place held at X(T)
a_part = sp.Subs(sp.Derivative(F(t, *X), t), t, T) / F(T, *X)
b_part = sum(sp.diff(sp.log(F(t, y1, y2, y3)), yi).subs({t: T, y1: X[0], y2: X[1], y3: X[2]})*sp.diff(Xi, T)
             for yi, Xi in zip((y1, y2, y3), X))
check("OE2_chain_rule_a_plus_b", sp.simplify((total - a_part - b_part).doit()) == 0)

# FAMILY (independent exact check): ln f(T, y) = alpha*T*y along y = v*T (a depends on the place)
alpha, v = sp.symbols('alpha v', real=True)
phi = alpha*T*(v*T)
a_T = alpha*(v*T)          # d_T ln f at the fixed place y = v T
b_T = alpha*T*v            # d_y ln f * y'
check("OE2_family_phi_prime_is_a_plus_b", sp.simplify(sp.diff(phi, T) - (a_T + b_T)) == 0)
A_int = sp.integrate(a_T, (T, Ts, Tr)); B_int = sp.integrate(b_T, (T, Ts, Tr))
dphi = phi.subs(T, Tr) - phi.subs(T, Ts)
lnS_HW = -B_int            # H-W: psi' = a
lnS_HE = -dphi             # H-E: psi' = 0
check("OE2_family_HW_minus_HE_is_int_a", sp.simplify(lnS_HW - lnS_HE - A_int) == 0)
check("OE2_family_int_a_not_zero_when_clock_changes", sp.simplify(A_int) != 0)
# general symbols: with phi_r - phi_s = A + B, H-W minus H-E = A
A, B = sp.symbols('A B')
check("OE2_general_difference", sp.simplify((-B) - (-(A + B)) - A) == 0)

# ---------- OE-3 ----------
UP, Ux, eps, Ecap = sp.symbols('U_P U_x epsilon E_cap', real=True)
s = (1 - Ux)/(1 - UP)
# (ii): E_cap (1-Ux) - eps (1-UP) = E_cap (1-UP) * [ (1 - eps/E_cap) - (1 - s) ]  (positive factor)
check("OE3_ii_registration_overlap_form",
      sp.simplify(Ecap*(1 - Ux) - eps*(1 - UP) - Ecap*(1 - UP)*((1 - eps/Ecap) - (1 - s))) == 0)
# (iii): both branches of d = min(1 - uP, (1 - ux)/sigma) meet the constraints and give sigma
uP, ux, sig = sp.symbols('u_P u_x sigma', positive=True)
for name, d in (("d_eq_1_minus_uP", 1 - uP), ("d_eq_(1-ux)/sigma", (1 - ux)/sig)):
    rP = 1 - uP - d; rx = 1 - ux - sig*d
    check(f"OE3_iii_share_{name}", sp.simplify((1 - (ux + rx))/(1 - (uP + rP)) - sig) == 0)
# the constraints: rP = 1-uP-d >= 0 and rx = 1-ux-sigma d >= 0 hold because d is the minimum;
# uP+rP = 1-d < 1 and ux+rx = 1-sigma d < 1 because d > 0 (read off; no symbol test needed)

# THE CHECKER'S ADDITION: R6.6b written with the total overlap (D0-K substituted into D7b).
# Inside P's own-length surface: (1-UP) R <= L, L = 2G M_inside/C^2;  Lambda_x = L/(1-Ux).
R, L = sp.symbols('R L', positive=True)
Lam_x = L/(1 - Ux)
expr = (1 - R/Lam_x) - (1 - s)          # threshold minus P's own deficit
check("R66b_overlap_form_positive_factor",
      sp.simplify(expr - (1 - Ux)*(L - (1 - UP)*R)/((1 - UP)*L)) == 0)

# ---------- OE-4 ----------
Lin, tt, abar, G, Min = sp.symbols('L_in t abar G M_in', positive=True)
# (i) on the own-length surface t = Lin/R; on the registration edge t = E_cap fx/eps
t_own = Lin/R; t_reg = Ecap*fx/eps
check("OE4_i_same_t_iff_relation", sp.simplify((t_own - t_reg).subs(Lin, Ecap*fx*R/eps)) == 0)
check("OE4_i_converse", sp.solve(sp.Eq(t_own, t_reg), Lin) == [Ecap*fx*R/eps])
# (ii) sides reversed under the relation: t R - Lin = (R/eps)(eps t - E_cap fx)
check("OE4_ii_sides_reversed",
      sp.simplify((tt*R - Lin).subs(Lin, Ecap*fx*R/eps) - (R/eps)*(eps*tt - Ecap*fx)) == 0)
# D7b: Lambda_x / R = 2 abar R / C^2, with abar R^2 = G M_in / f_x and Lambda_x = 2 G M_in/(C^2 f_x)
Lam = 2*G*Min/(C**2*fx)
check("OE4_D7b_ratio", sp.simplify((Lam/R).subs(Min, abar*R**2*fx/G) - 2*abar*R/C**2) == 0)
# the relation is Lambda_x / R = E_cap/eps = e^kappa
kappa = sp.log(Ecap/eps)
check("OE4_relation_is_e_kappa",
      sp.simplify((Lin/(fx*R)).subs(Lin, Ecap*fx*R/eps) - sp.exp(kappa)) == 0)
# THE CHECKER'S NOTE: where Lin is the same on a stretch of clock surfaces, the relation
# Lin eps = E_cap f R holds on every surface of the stretch exactly when f R is the same there.
fx_rel = sp.solve(sp.Eq(Lin*eps, Ecap*fx*R), fx)
check("OE4_relation_on_a_stretch_means_fR_same",
      len(fx_rel) == 1 and sp.simplify(fx_rel[0]*R - Lin*eps/Ecap) == 0)

# ---------- OE-5 ----------
k, gk, theta, E = sp.symbols('k g theta E', positive=True)
thr_Oi = theta/(k*fx*gk); thr_reg = eps*fP/fx
check("OE5_same_threshold_iff", sp.solve(sp.Eq(thr_Oi, thr_reg), theta) == [k*gk*eps*fP])

# ---------- Q6: (alpha) and (beta) in the round class (TOY CHECK, SPECIFIC; not load bearing) ----------
r, Lr = sp.symbols('r L_r', positive=True)
f2 = 1 - Lr/r                              # f^2 in the vacuum part of the round class (BEYOND T1.4)
s_alpha2 = f2/fP**2                        # (alpha): the place's clock rate in P's units, squared
s_beta2 = 1 - (Lr/fP)/r                    # (beta): P's one-number calculation, Lambda_P = L/f_P
check("Q6_alpha_zero_only_at_r_eq_L_for_every_P", sp.solve(sp.Eq(s_alpha2, 0), r) == [Lr])
check("Q6_beta_zero_at_own_surface", sp.solve(sp.Eq(s_beta2, 0), r) == [Lr/fP])
# (beta)'s time to reach its own surface: int dR / s_beta^2 has no bound at R = Lambda_P (simple zero)
Rv, Lam_P, R0 = sp.symbols('R Lambda_P R_0', positive=True)
integrand = 1/(1 - Lam_P/Rv)
prim = sp.integrate(integrand, Rv)
e_small = sp.Symbol('e_small', positive=True)
check("Q6_beta_time_without_bound_at_simple_zero",
      sp.limit(prim.subs(Rv, Lam_P + e_small), e_small, 0, '+') in (-sp.oo, sp.oo))

print("SUMMARY:", "all True" if all(ok for _, ok in results) else "NOT all True",
      f"({sum(ok for _, ok in results)} of {len(results)})")
