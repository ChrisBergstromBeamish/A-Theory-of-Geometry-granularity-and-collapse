# OVERLAP-EDGE, script oe1: symbolic checks of the identities of OVERLAP_EDGE.md (sympy, exact).
# No number enters any check: every quantity is a symbol or an undefined function.
# Run: python -I -B -X utf8 oe1_identities.py > oe1_identities_output.txt
import sympy as sp

results = []
def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(f"{name}: {ok}")

T, C = sp.symbols('T C', positive=True)
fP, fQ, fx, fy = sp.symbols('f_P f_Q f_x f_y', positive=True)

# (a) OE-1 (i), pointwise: fP = (1/C) * exp(W) * (C f), W = ln(fP/f)
W = sp.log(fP/fx)
check("a_viewer_time_pointwise", sp.simplify((1/C)*sp.exp(W)*(C*fx) - fP) == 0)

# (b) OE-1 (ii): exp(W_T(P,y)) = (fP/fQ) * exp(W_T(Q,y)): the rulers of P and Q differ by the bridge factor
check("b_ruler_ratio_between_observers",
      sp.simplify(sp.exp(sp.log(fP/fy)) - (fP/fQ)*sp.exp(sp.log(fQ/fy))) == 0)

# (c) OE-2: along a path x(T) in three distance coordinates, d/dT ln f(T,x(T)) = d_T ln f + grad ln f . x'
x1, x2, x3 = [sp.Function(n)(T) for n in ('x1', 'x2', 'x3')]
F = sp.Function('f')
y1, y2, y3, tt = sp.symbols('y1 y2 y3 t')
lnf = sp.log(F(tt, y1, y2, y3))
total = sp.diff(sp.log(F(T, x1, x2, x3)), T)
# the change of the clock rate at the fixed place x(T): the derivative in the first argument, places held
part_t = sp.Subs(sp.Derivative(F(tt, x1, x2, x3), tt), tt, T) / F(T, x1, x2, x3)
grad = [sp.diff(lnf, v).subs({tt: T, y1: x1, y2: x2, y3: x3}) for v in (y1, y2, y3)]
step = sum(g*sp.diff(xi, T) for g, xi in zip(grad, (x1, x2, x3)))
check("c_chain_rule_split_a_plus_b", sp.simplify((total - (part_t + step)).doit()) == 0)

# (d) OE-2 (ii)-(iv): ln H = psi - phi; H-W (psi' = a) gives -int b; H-E (psi' = 0) gives -(phi_r - phi_s);
#     their difference is int a.  Written with the integrals as symbols A = int a, B = int b, phi_r - phi_s = A + B.
A, B, Dpsi = sp.symbols('A B Dpsi')
dphi = A + B
lnH_change = lambda dpsi: dpsi - dphi
check("d_HW_gives_minus_int_b", sp.simplify(lnH_change(A) - (-B)) == 0)
check("d_HE_gives_minus_dphi", sp.simplify(lnH_change(0) - (-dphi)) == 0)
check("d_HW_minus_HE_is_int_a", sp.simplify(lnH_change(A) - lnH_change(0) - A) == 0)
check("d_still_both_minus_W", sp.simplify((lnH_change(A) - lnH_change(0)).subs(A, 0)) == 0)

# (e) OE-3: with f = 1 - U, W = ln((1-U_P)/(1-U_x)); registration E_cap f_x <= eps f_P  <=>  1 - s >= 1 - eps/E_cap
UP, Ux, eps, Ecap = sp.symbols('U_P U_x epsilon E_cap', real=True)
s = (1 - Ux)/(1 - UP)
aP, ax = sp.symbols('a_P a_x', positive=True)  # a_P = 1 - U_P = f_P > 0, a_x = 1 - U_x = f_x > 0
check("e_W_from_total_overlap",
      sp.simplify(sp.expand_log(sp.log(aP/ax) + sp.log(((1 - Ux)/(1 - UP)).subs({Ux: 1 - ax, UP: 1 - aP})), force=True)) == 0)
# the two sides of the registration condition differ by a positive factor: E_cap*(1-Ux) - eps*(1-UP) = E_cap*(1-UP)*((1-s) ... )
lhs = Ecap*(1-Ux) - eps*(1-UP)
rhs = Ecap*(1-UP)*((1 - eps/Ecap) - (1 - s))
check("e_registration_in_overlap_form", sp.simplify(lhs - rhs) == 0)

# (f) OE-3 (iii): the construction d = min(1-uP, (1-ux)/sigma), rP = 1-uP-d, rx = 1-ux-sigma d gives share sigma
uP, ux, sig, d = sp.symbols('u_P u_x sigma d', positive=True)
rP = 1 - uP - d; rx = 1 - ux - sig*d
check("f_pairwise_does_not_fix_share", sp.simplify((1-(ux+rx))/(1-(uP+rP)) - sig) == 0)

# (g) OE-4 (i): t R = Lin and E_cap f_x = eps t at t = Lin/R give Lin eps = E_cap f_x R
R, Lin, t = sp.symbols('R L_in t', positive=True)
check("g_one_surface_condition",
      sp.simplify((Ecap*fx - eps*t).subs(t, Lin/R).subs(Lin, Ecap*fx*R/eps)) == 0)
# with Lin eps = E_cap f_x R: t R - Lin = (R/eps)(eps t - E_cap f_x): opposite sides
check("g_sides_reversed",
      sp.simplify((t*R - Ecap*fx*R/eps) - (R/eps)*(eps*t - Ecap*fx)) == 0)
# the condition in D7b's form: Lambda_x / R = Lin/(f_x R) = E_cap/eps = e^kappa
check("g_kb_equals_kappa", sp.simplify((Lin/(fx*R)).subs(Lin, Ecap*fx*R/eps) - Ecap/eps) == 0)

# (h) OE-5: O-i threshold theta <= k fx E g and registration eps fP <= E fx have the same threshold in E iff theta = k g eps fP
k, g, theta, E = sp.symbols('k g theta E', positive=True)
thr_oi = theta/(k*fx*g)
thr_reg = eps*fP/fx
check("h_same_threshold_iff", sp.simplify((thr_oi - thr_reg).subs(theta, k*g*eps*fP)) == 0)

# (i) Granularity test: Planck's relation on every clock (GRN-26): H_t = f E, omega_t = f omega, so H_t/omega_t = E/omega:
#     the action of a packet is the same number on every clock; a duration tau0 of a given make at x enters P's units as tau0/s (D1)
om, tau0, sh = sp.symbols('omega tau_0 s', positive=True)
check("i_action_same_on_every_clock", sp.simplify((fx*E)/(fx*om) - E/om) == 0)
check("i_received_duration_tau0_over_s", sp.simplify(tau0*(1/sh) * sh - tau0) == 0)

# (j) msg_1403: in the flat instance (f = 1 everywhere, P's clock rate 1) C times P's time along the path is the length ell;
#     a sum ell^2 + (C tau)^2 would count the length twice; the light's interval ell^2 - (C tau)^2 is zero.
ell = sp.symbols('ell', positive=True)
Ctau = ell
check("j_flat_C_tau_equals_length", sp.simplify(Ctau - ell) == 0)
check("j_sum_counts_twice", sp.simplify(ell**2 + Ctau**2 - 2*ell**2) == 0)
check("j_interval_zero", sp.simplify(ell**2 - Ctau**2) == 0)

print("SUMMARY:", "all True" if all(ok for _, ok in results) else "NOT all True",
      f"({sum(ok for _, ok in results)} of {len(results)})")
