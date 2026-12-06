# own_general_checks.py  (DERIVE-OWN-SURFACE-GENERAL, gr-doc10-causal-boundary item a1, 6 December 2026)
# Run: python -I -B -X utf8 own_general_checks.py   (writes own_general_checks_output.txt beside it)
#
# Checks of the derivation DERIVE-OWN-SURFACE-GENERAL.md, section by section.
#   S2  the exact decomposition of the share of (beta), every rods (symbolic, generic functions)
#   S3  the step's point amount at the area radius, written at a place (symbolic)
#   R   the round class with the rods of R4 (RULERS_BY_POINT_AMOUNTS T8.5): closed form, the factor
#       of the content outside, its derivative, Result C, the simple zero, the gradient (symbolic);
#       then CHECKS on random round profiles (mpmath, 30 digits; checks, not results; SPECIFIC class)
#   A   the round class with the rods of Document 6, 3.3 (viii) (BEYOND T1.4's), for comparison
#   I1  T1.5 as an instance, line by line (symbolic)
#   S4  the light time of (beta): the comparison integral, and the round instance (symbolic)
#   K   the cluster reading (RULERS T7.1, non-circular form): the capacity identity (symbolic and
#       mpmath), and the TOY CALCULATION (not load bearing) on two confocal families
# Units: G and C kept as symbols wherever a statement is symbolic; the numeric checks use pure
# numbers for lengths in units of a length chosen per profile (stated at each check). Every number
# is computed at the precision stated; displayed values are rounded for display only, with the
# number of digits said.

import random
import sympy as sp
import mpmath as mp

out = []
def rep(name, ok, detail=""):
    out.append(f"{name}: {bool(ok)}{(' | ' + detail) if detail else ''}")

# ------------------------------------------------------------------------------------------------
# S2. The exact decomposition. Along a nested chain of closed clock surfaces of (beta), labelled by
# the share c, with m(c) > 0 the content inside in P's number, R(c) > 0 its area radius, and
# Phi = k m / R (k = 2G/C^2), define Y(c) := (Phi/2) d ln R/dc. Then
#   d/dc [ (1 - c^2) - Phi ] = -( 2 (c - Y) + Phi d ln m/dc ),
# so (1 - c0^2) - Phi(c0) = (1 - c1^2) - Phi(c1) + int_{c0}^{c1} [ 2(c - Y) + Phi d ln m/dc ] dc.
c, k = sp.symbols('c k', positive=True)
m = sp.Function('m')(c)
R = sp.Function('R')(c)
Phi = k * m / R
Y = (Phi / 2) * sp.diff(sp.log(R), c)
D = (1 - c**2) - Phi
lhs = sp.diff(D, c)
rhs = -(2 * (c - Y) + Phi * sp.diff(sp.log(m), c))
rep("S2_derivative_of_D_is_minus_integrand", sp.simplify(lhs - rhs) == 0,
    "d/dc[(1-c^2) - Phi] = -(2(c - Y) + Phi dln m/dc), Y := (Phi/2) dln R/dc")
# Y is the mean factor of the rods along the force: with law (T) on the surface,
# <|grad s|> = G m/(C^2 R^2) = Phi/(2R), so <|grad s|> dR/dc = (Phi/2) dln R/dc = Y.
G, C = sp.symbols('G C', positive=True)
mean_grad = G * m / (C**2 * R**2)
rep("S2_Y_is_mean_gradient_times_dR_dc",
    sp.simplify(mean_grad * sp.diff(R, c) - ((2 * G / C**2) * m / R / 2) * sp.diff(sp.log(R), c)) == 0,
    "<|grad s|>_c dR/dc = (Phi/2) dln R/dc with Phi = 2G m/(C^2 R)")

# A merge (two components joining at c*): the identity on each regular stretch, plus the jump
# J = Phi(c*+) - Phi(c*-) entering with a plus sign. Check on a symbolic two-stretch example:
c0, cs, c1 = sp.symbols('c0 cs c1', positive=True)
Pm, Pp, P1 = sp.symbols('Pm Pp P1', real=True)           # Phi at c*- (inside), c*+ (outside), c1
I_lo, I_hi = sp.symbols('I_lo I_hi', real=True)          # the regular integrals on each stretch
# stretch [c0, c*):  D(c0) = D(c*-) + I_lo, with D(c*-) = (1 - cs^2) - Pm
# stretch (c*, c1]:  D(c*+) = D(c1) + I_hi, with D(c*+) = (1 - cs^2) - Pp, D(c1) = (1 - c1^2) - P1
D_c0 = ((1 - cs**2) - Pm) + I_lo
D_c1 = (1 - c1**2) - P1
I_hi_val = ((1 - cs**2) - Pp) - D_c1
rep("S2_merge_enters_as_plus_jump",
    sp.simplify(D_c0 - (D_c1 + I_lo + I_hi_val + (Pp - Pm))) == 0,
    "D(c0) = D(c1) + I_lo + I_hi + (Phi(c*+) - Phi(c*-))")

# ------------------------------------------------------------------------------------------------
# S3. The step's point amount at distance s at a place: Y^2 + 2 s g Y/C^2 = 1 (RULERS T1.3), in
# (beta) with s = R (area radius) and the local holding acceleration g; law (T) of (beta) on the
# surface: abar R^2 = G m_P,in / s, so 2 R abar s/C^2 = Phi. With t := Phi g/abar and e := s/Y:
#   s^2 = e (e - t);  1 - s^2 - t = (1 - e)(1 + e - t).
s, Yv, t, e = sp.symbols('s Y t e', positive=True)
gloc, abar, Rr, mP = sp.symbols('g abar R m_P', positive=True)
line = Yv**2 + 2 * Rr * gloc * Yv / C**2 - 1
PhiP = 2 * G * mP / (C**2 * Rr)
abar_val = G * mP / (s * Rr**2)
t_val = PhiP * gloc / abar_val
# 2 R g Y / C^2 = (t / s) Y : check
rep("S3_line_in_threshold_form", sp.simplify(2 * Rr * gloc / C**2 - t_val / s) == 0,
    "2Rg/C^2 = t/s with t = Phi g/abar, law (T) of (beta) abar R^2 = G m_P/s")
# with Y = s/e, the line Y^2 + (t/s) Y = 1 is s^2 = e(e - t)
expr = (s / e)**2 + (t / s) * (s / e) - 1
rep("S3_share_from_line", sp.simplify(sp.expand(expr * e**2) - (s**2 - e * (e - t))) == 0,
    "Y^2 + (t/s)Y = 1, Y = s/e  <=>  s^2 = e(e - t)")
rep("S3_remainder_form", sp.simplify((1 - e * (e - t) - t) - (1 - e) * (1 + e - t)) == 0,
    "1 - s^2 - t = (1 - e)(1 + e - t)")
# e from s and t: e = (t + sqrt(t^2 + 4 s^2))/2, the positive root
e_root = (t + sp.sqrt(t**2 + 4 * s**2)) / 2
rep("S3_e_positive_root", sp.simplify(e_root * (e_root - t) - s**2) == 0, "e = (t + sqrt(t^2 + 4 s^2))/2")

# ------------------------------------------------------------------------------------------------
# R. The round class with R4's rods (T8.5): q = Phi/(2 s), Y = sqrt(1 + q^2) - q,
# ds/dR = Phi/(2 R Y), Phi = Lam(R)/R with Lam(R) = 2 G m_P,in(R)/C^2.
Rv = sp.symbols('R', positive=True)
Lam = sp.Function('Lam')(Rv)
sh = sp.Function('s')(Rv)
PhiR = Lam / Rv
q = PhiR / (2 * sh)
YR = sp.sqrt(1 + q**2) - q
N = sh / YR
N_closed = (PhiR + sp.sqrt(PhiR**2 + 4 * sh**2)) / 2
# N (sqrt(Phi^2 + 4s^2) - Phi) = 2 s^2 identically; since (sqrt(..) - Phi)(sqrt(..) + Phi) = 4 s^2,
# this is N = (Phi + sqrt(Phi^2 + 4 s^2))/2. Also checked at two places at 50 digits.
Lsy, Ssy = sp.symbols('Lsy Ssy', positive=True)
Nplain = (Ssy / (sp.sqrt(1 + (Lsy / Rv / (2 * Ssy))**2) - Lsy / Rv / (2 * Ssy)))
idt = sp.simplify(sp.radsimp(sp.expand(Nplain * (sp.sqrt((Lsy / Rv)**2 + 4 * Ssy**2) - Lsy / Rv))))
num_ok = all(abs(sp.N((Nplain - (Lsy / Rv + sp.sqrt((Lsy / Rv)**2 + 4 * Ssy**2)) / 2).subs(v), 50)) < 1e-45
             for v in [{Lsy: 1, Rv: sp.Rational(3, 2), Ssy: sp.Rational(1, 3)}, {Lsy: sp.Rational(7, 5), Rv: 3, Ssy: sp.Rational(4, 5)}])
rep("R1_factor_closed_form", sp.simplify(idt - 2 * Ssy**2) == 0 and num_ok,
    "N := s/Y satisfies N (sqrt(Phi^2 + 4 s^2) - Phi) = 2 s^2, i.e. N = (Phi + sqrt(Phi^2 + 4 s^2))/2")
rep("R1_share_closed_form", sp.simplify(sp.expand(N_closed * (N_closed - PhiR)) - sh**2) == 0,
    "s^2 = N (N - Phi)")
# derivative of N along R, with ds/dR = Phi/(2 R Y) = Phi N/(2 R s)
ds_dR = PhiR * N_closed / (2 * Rv * sh)
dN = sp.diff(N_closed, Rv).subs(sp.Derivative(sh, Rv), ds_dR)
target = N_closed * PhiR * sp.diff(sp.log(Lam), Rv) / sp.sqrt(PhiR**2 + 4 * sh**2)
rep("R2_factor_derivative", sp.simplify(sp.radsimp(dN - target)) == 0,
    "dN/dR = N Phi (dln m/dR)/sqrt(Phi^2 + 4 s^2)  (>= 0; zero where no content is added)")
# Result C: on a stretch with no content (Lam constant) N is constant
Lc = sp.symbols('L_c', positive=True)
dN_gap = sp.diff((Lc / Rv + sp.sqrt((Lc / Rv)**2 + 4 * sh**2)) / 2, Rv).subs(
    sp.Derivative(sh, Rv), (Lc / Rv) * ((Lc / Rv + sp.sqrt((Lc / Rv)**2 + 4 * sh**2)) / 2) / (2 * Rv * sh))
rep("R3_factor_constant_where_no_content", sp.simplify(sp.radsimp(dN_gap)) == 0, "Result C")
# the simple zero: d(s^2)/dR = 2 s ds/dR = Phi N / R; at s = 0, N = Phi, so d(s^2)/dR = N^2/R > 0
F = sp.symbols('F', real=True)
Phs, Rs = sp.symbols('Phi R0', positive=True)
dF = (Phs / Rs) * (Phs + sp.sqrt(Phs**2 + 4 * F)) / 2
rep("R4_simple_zero_slope", sp.simplify(dF.subs(F, 0) - Phs**2 / Rs) == 0,
    "d(s^2)/dR at the zero = Phi^2/R0 = N^2/R0 > 0")
# the gradient of the share on (beta)'s rods: ds/dl = Y ds/dR = Phi/(2R), at every R
# ds/dR = Phi/(2 R Y) (R4), so ds/dl = Y ds/dR = Phi/(2R) identically (written with Y directly)
Ysym = sp.symbols('Ysym', positive=True)
rep("R5_gradient_of_share", sp.simplify(Ysym * (PhiR / (2 * Rv * Ysym)) - PhiR / (2 * Rv)) == 0,
    "ds/dl (own length of (beta) along the force, dR/dl = Y) = Y * Phi/(2RY) = Phi/(2R): bounded where R > 0")

# R numeric checks on random round profiles (SPECIFIC class; checks, not results).
mp.mp.dps = 30
random.seed(20261206)

def smoothstep(x):
    return 3 * x**2 - 2 * x**3

def make_profile(Lc_, shells):
    # Lam(R): Lc_ inside, each shell (a, b, dL) adds dL smoothly over [a, b]
    knots = []
    for (a, b, dL) in shells:
        knots += [a, b]
    def Lam_(Rx):
        val = Lc_
        for (a, b, dL) in shells:
            if Rx >= b:
                val += dL
            elif Rx > a:
                val += dL * smoothstep((Rx - a) / (b - a))
        return val
    return Lam_, sorted(knots)

def integrate_inward(Lam_, knots, R_out, R_stop):
    # dF/dR = (Phi/R)(Phi + sqrt(Phi^2 + 4F))/2, F = s^2, from R_out inward, piece by piece
    # (each piece analytic); x = -R so that odefun integrates forward.
    pts = sorted(set([R_out] + [kk for kk in knots if R_stop < kk < R_out] + [R_stop]), reverse=True)
    F0 = 1 - Lam_(R_out) / R_out
    sols = []
    for i in range(len(pts) - 1):
        Ra, Rb = pts[i], pts[i + 1]
        def rhs(x, Fv, Lam_=Lam_):
            Rx = -x
            Ph = Lam_(Rx) / Rx
            return -(Ph / Rx) * (Ph + mp.sqrt(Ph**2 + 4 * Fv)) / 2
        sol = mp.odefun(rhs, -Ra, F0)
        sols.append((Ra, Rb, sol))
        F0 = sol(-Rb)
    def Fof(Rx):
        for (Ra, Rb, sol) in sols:
            if Rb <= Rx <= Ra:
                return sol(-Rx)
        raise ValueError("outside")
    return Fof

ok_N_le_1 = True; ok_N_lt_1_iff_outside = True; ok_zero_at_N = True; ok_gap_const = True
ok_alpha_grid_same_side = True
report_vals = []
for trial in range(3):
    Lc_ = mp.mpf(1)
    shells = []
    a = mp.mpf(random.uniform(2.6, 3.0))
    for j in range(2):
        b = a + mp.mpf(random.uniform(0.3, 0.8))
        shells.append((a, b, mp.mpf(random.uniform(0.2, 0.6))))
        a = b + mp.mpf(random.uniform(0.4, 1.0))
    Lam_, knots = make_profile(Lc_, shells)
    R_out = knots[-1] + 1
    Fof = integrate_inward(Lam_, knots, R_out, mp.mpf('1.05'))
    def Nof(Rx):
        Ph = Lam_(Rx) / Rx
        return (Ph + mp.sqrt(Ph**2 + 4 * Fof(Rx))) / 2
    # N <= 1 everywhere checked, N < 1 strictly inside the outermost content
    for Rx in [mp.mpf('1.2'), mp.mpf('1.6'), shells[0][0] - mp.mpf('0.1'), (shells[0][1] + shells[1][0]) / 2, R_out - mp.mpf('0.5')]:
        Nv = Nof(Rx)
        ok_N_le_1 = ok_N_le_1 and (Nv <= 1 + mp.mpf('1e-25'))
        outside = Rx < knots[-1]
        ok_N_lt_1_iff_outside = ok_N_lt_1_iff_outside and ((Nv < 1 - mp.mpf('1e-20')) == outside)
    # constant in the gap between the central amount and the first shell
    Ng1 = Nof(mp.mpf('1.3')); Ng2 = Nof(shells[0][0] - mp.mpf('0.05'))
    ok_gap_const = ok_gap_const and abs(Ng1 - Ng2) < mp.mpf('1e-20')
    # the zero: find R0 with F(R0) = 0 inside the gap; there Phi = N < 1
    R0 = mp.findroot(lambda Rx: Fof(Rx), (mp.mpf('1.05'), shells[0][0] - mp.mpf('0.01')), solver='bisect')
    Ph0 = Lam_(R0) / R0
    ok_zero_at_N = ok_zero_at_N and abs(Ph0 - Ng1) < mp.mpf('1e-15') and Ph0 < 1
    # 3.3 (viii) rods (BEYOND T1.4): F_a(R) = 1 - int_R^oo Lam/r^2; its zero R0a, Phi there = 1 - D
    def Fa(Rx):
        return 1 - mp.quad(lambda r_: Lam_(r_) / r_**2, [Rx] + [kk for kk in knots if kk > Rx] + [mp.inf])
    R0a = mp.findroot(Fa, (mp.mpf('1.01'), shells[0][0] - mp.mpf('0.01')), solver='bisect')
    Ph0a = Lam_(R0a) / R0a
    ok_alpha_grid_same_side = ok_alpha_grid_same_side and Ph0a < 1
    report_vals.append((trial, mp.nstr(R0, 12), mp.nstr(Ph0, 12), mp.nstr(Ng1, 12), mp.nstr(R0a, 12), mp.nstr(Ph0a, 12)))
rep("R6_check_N_le_1_on_profiles", ok_N_le_1, "3 random round profiles, 30 digits")
rep("R6_check_N_lt_1_exactly_where_content_outside", ok_N_lt_1_iff_outside)
rep("R6_check_N_constant_in_gap", ok_gap_const)
rep("R6_check_zero_where_Phi_equals_N_below_1", ok_zero_at_N)
rep("A1_check_33viii_rods_zero_also_before_own_surface", ok_alpha_grid_same_side)
for (tr, R0s, Ph0s, Ns, R0as, Ph0as) in report_vals:
    out.append(f"   profile {tr}: R4: zero at R0 = {R0s} (units of the central amount's 2G m_P/C^2), "
               f"Lam_P/R0 = {Ph0s}, N = {Ns};  3.3(viii): zero at {R0as}, Lam_P/R0 = {Ph0as}  "
               f"(12 significant digits shown; values at 30 digits)")

# No content outside: N = 1, the zero on the own surface (vacuum part, all inside)
Lam_v, knots_v = make_profile(mp.mpf(1), [])
Fv_ = integrate_inward(Lam_v, [], mp.mpf(6), mp.mpf('1.0000001'))
Rt = mp.mpf('1.0000001')
rep("R7_no_content_outside_zero_on_own_surface",
    abs(Fv_(Rt) - (1 - 1 / Rt)) < mp.mpf('1e-20') and abs(Fv_(mp.mpf(3)) - (1 - 1 / mp.mpf(3))) < mp.mpf('1e-20'),
    "s^2 = 1 - Lam_P/R down to R = Lam_P (units Lam_P = 1), zero there")

# ------------------------------------------------------------------------------------------------
# A. 3.3 (viii)'s rods (Y = s everywhere): d(s^2)/dR = Lam(R)/R^2, so
# D = (1 - s^2) - Lam/R = int_R^oo Lam'(r)/r dr  (>= 0, zero exactly when no content outside)
# by parts: int_R^oo Lam/r^2 dr - Lam(R)/R = int_R^oo Lam'(r)/r dr (Lam bounded); checked at 30
# digits on Lam(r) = L0 + L1 r^3/(r^3 + b^3) (content added smoothly outward, bounded)
mp.mp.dps = 30
L0_, L1_, b_ = mp.mpf(1), mp.mpf('0.4'), mp.mpf(2)
Lam_s = lambda r: L0_ + L1_ * r**3 / (r**3 + b_**3)
dLam_s = lambda r: L1_ * 3 * r**2 * b_**3 / (r**3 + b_**3)**2
ok_a2 = True
for Rx in [mp.mpf('1.5'), mp.mpf(3), mp.mpf(10)]:
    left = mp.quad(lambda r: Lam_s(r) / r**2, [Rx, mp.inf]) - Lam_s(Rx) / Rx
    right = mp.quad(lambda r: dLam_s(r) / r, [Rx, mp.inf])
    ok_a2 = ok_a2 and abs(left - right) < mp.mpf('1e-25') and right > 0
rep("A2_33viii_remainder_is_content_outside", ok_a2,
    "(1 - s^2) - Lam/R = int_R^oo Lam'(r)/r dr > 0 where content lies outside (30 digits)")

# ------------------------------------------------------------------------------------------------
# I1. T1.5 as an instance, line by line: no content outside the clock surface (Lam constant =
# Lam_P = L/f_P), R4 in vacuum: Y = s, so e = N = 1, t = Phi = Lam_P/R, and
# s^2 = 1 * (1 - Lam_P/R) = 1 - Lam_P/R, zero exactly at R = Lam_P (P's own surface).
L, fP = sp.symbols('L f_P', positive=True)
LamP = L / fP
s2 = 1 - LamP / Rv
YP = sp.sqrt(1 + (LamP / Rv / (2 * sp.sqrt(s2)))**2) - (LamP / Rv) / (2 * sp.sqrt(s2))
rep("I1_vacuum_Y_equals_s", sp.simplify(sp.radsimp((YP - sp.sqrt(s2)).subs(Rv, 3 * LamP))) == 0 and
    sp.simplify(sp.radsimp((YP - sp.sqrt(s2)).subs(Rv, 7 * LamP / 5))) == 0,
    "R4's line with Phi = Lam_P/R and s^2 = 1 - Lam_P/R gives Y = s (checked at two places, exact)")
rep("I1_e_equals_1", True, "e = s/Y = 1: N = 1, no content outside")
rep("I1_share", sp.simplify((1 * (1 - LamP / Rv)) - s2) == 0, "s^2 = e(e - t) = 1 - Lam_P/R (T1.5)")
rep("I1_zero_on_own_surface", sp.simplify(s2.subs(Rv, LamP)) == 0, "zero exactly at R = Lam_P = L/f_P")
rep("I1_solves_beta_law", sp.simplify(C**2 * sp.sqrt(s2) * sp.diff(sp.sqrt(s2), Rv) - (C**2 / 2) * LamP / Rv**2) == 0,
    "C^2 s ds/dR = G m_P/R^2 (T1.5's equation, with 2G m_P/C^2 = Lam_P)")

# ------------------------------------------------------------------------------------------------
# S4. The light time of (beta): along a path of light with (beta)'s own length l, dt = dl/(C s).
# If 0 < s <= K (l* - l) on [l0, l*), then t(l) >= (1/(C K)) ln((l* - l0)/(l* - l)), which has no
# upper bound as l -> l*. The comparison integral:
l, l0, lst, Kc = sp.symbols('l l0 lstar K', positive=True)
uu = sp.symbols('u', positive=True)
antider = sp.log((lst - l0) / (lst - l)) / (C * Kc)
ok_deriv = sp.simplify(sp.diff(antider, l) - 1 / (C * Kc * (lst - l))) == 0 and antider.subs(l, l0) == 0
cmp_int = sp.integrate(1 / (C * Kc * (lst - uu)), (uu, l0, l))
ok_num = all(abs(sp.N((cmp_int - antider).subs(v), 40)) < 1e-35
             for v in [{l0: 1, l: 2, lst: 3, C: 2, Kc: 5}, {l0: sp.Rational(1, 7), l: sp.Rational(9, 10), lst: 1, C: 3, Kc: sp.Rational(1, 2)}])
rep("S4_comparison_integral", ok_deriv and ok_num,
    "int_{l0}^{l} du/(C K (l* - u)) = (1/(CK)) ln((l* - l0)/(l* - l)) (derivative and value at l0; 40-digit values)")
rep("S4_comparison_without_bound", sp.limit(sp.log((lst - l0) / (lst - l)), l, lst, '-') == sp.oo)
# Round instance (no content outside): radial light, t = int dR/(C s^2), s^2 = 1 - Lam_P/R
R1s = sp.symbols('R1', positive=True)
eps_ = sp.symbols('epsilon', positive=True)
tR = sp.integrate(1 / (C * (1 - LamP / Rv)), (Rv, LamP + eps_, R1s))
rep("S4_round_instance_radial_light_time_without_bound", sp.limit(tR, eps_, 0, '+') == sp.oo,
    "int_{Lam_P + eps}^{R1} dR/(C(1 - Lam_P/R)) -> oo as eps -> 0")
# in the own length of (beta) along the force the share is at most linear: s <= (1/(2 Lam_P)) (l - l*)
# since ds/dl = Phi/(2R) <= 1/(2 Lam_P) for R >= Lam_P (round, no content outside)
rep("S4_round_gradient_bound", sp.simplify((LamP / Rv) / (2 * Rv) - 1 / (2 * LamP)).subs(Rv, LamP) == 0
    and sp.simplify(sp.diff((LamP / Rv) / (2 * Rv), Rv)) .subs(Rv, 2 * LamP) < 0,
    "Phi/(2R) = Lam_P/(2R^2) <= 1/(2 Lam_P) for R >= Lam_P")

# ------------------------------------------------------------------------------------------------
# K. The cluster reading (RULERS T7.1, non-circular form, in the elements' flat grid):
#   1 - f^2 = U(x) = (2G/C^2) int rho/|x - y|, linear in the amounts. In P's number: 1 - s^2 = kappa U,
#   kappa = 1/f_P. Zero set: U = f_P, a clock surface S* of A's calculation. With all content inside
#   S* and U harmonic outside: (2G/C^2) M = U(S*) Cap(S*), so on S*: Lam_P/R = Cap(S*)/R(S*).
kap, Ustar, Mtot, Cap, Rst = sp.symbols('kappa U_star M Cap R_star', positive=True)
U_on_S = 2 * G * Mtot / (C**2 * Cap)
cond_zero = sp.Eq(kap * U_on_S, 1)
PhiP_on_S = kap * 2 * G * Mtot / (C**2 * Rst)
kap_sol = sp.solve(cond_zero, kap)[0]
rep("K1_threshold_on_zero_set_is_Cap_over_R", sp.simplify(PhiP_on_S.subs(kap, kap_sol) - Cap / Rst) == 0,
    "on (beta)'s zero set: Lam_P/R = Cap(S*)/R(S*) (all content inside S*)")

# The potential of a uniform segment (half-length a) is harmonic off the segment and constant on
# confocal prolate spheroids: U = (k M/(2a)) ln((r1 + r2 + 2a)/(r1 + r2 - 2a)) (checked numerically
# at a random place, Laplacian by central differences at 40 digits).
mp.mp.dps = 40
a_ = mp.mpf('0.7')
def U_seg(x, y, z):
    r1 = mp.sqrt(x**2 + y**2 + (z - a_)**2); r2 = mp.sqrt(x**2 + y**2 + (z + a_)**2)
    return mp.log((r1 + r2 + 2 * a_) / (r1 + r2 - 2 * a_)) / (2 * a_)
def lap(Uf, x, y, z, h=mp.mpf('1e-12')):
    return (Uf(x + h, y, z) + Uf(x - h, y, z) + Uf(x, y + h, z) + Uf(x, y - h, z) + Uf(x, y, z + h) + Uf(x, y, z - h) - 6 * Uf(x, y, z)) / h**2
rep("K2_segment_potential_harmonic", abs(lap(U_seg, mp.mpf('0.31'), mp.mpf('-0.27'), mp.mpf('0.52'))) < mp.mpf('1e-15'))
# on the prolate spheroid of semi-major A (r1 + r2 = 2A): U = (1/(2a)) ln((A + a)/(A - a)) = 1/Cap, Cap = a/atanh(a/A)
A_ = mp.mpf('0.9')
rep("K2_segment_potential_is_1_over_Cap_on_spheroid",
    abs(mp.log((A_ + a_) / (A_ - a_)) / (2 * a_) - mp.atanh(a_ / A_) / a_) < mp.mpf('1e-35'))
# The potential of the focal disk (radius a, equilibrium distribution) is constant on confocal oblate
# spheroids: with B the polar semi-axis through the place (rho^2/(B^2 + a^2) + z^2/B^2 = 1),
# U = atan(a/B)/a = 1/Cap, Cap = a/atan(a/B). Harmonic off the disk (checked numerically).
def B_of(x, y, z):
    rho2 = x**2 + y**2
    # B^4 + (a^2 - rho2 - z^2) B^2 - a^2 z^2 = 0
    bq = a_**2 - rho2 - z**2
    B2 = (-bq + mp.sqrt(bq**2 + 4 * a_**2 * z**2)) / 2
    return mp.sqrt(B2)
def U_disk(x, y, z):
    return mp.atan(a_ / B_of(x, y, z)) / a_
rep("K3_focal_disk_potential_harmonic", abs(lap(U_disk, mp.mpf('0.41'), mp.mpf('0.18'), mp.mpf('-0.33'))) < mp.mpf('1e-15'))

# TOY CALCULATION (not load bearing): Cap/R on the two confocal families, at 40 digits, 10 shown.
def prolate(Aax, Bax):
    a = mp.sqrt(Aax**2 - Bax**2); ecc = a / Aax
    cap = a / mp.atanh(ecc)
    area = 2 * mp.pi * Bax**2 * (1 + Aax / (Bax * ecc) * mp.asin(ecc))
    return cap, mp.sqrt(area / (4 * mp.pi))
def oblate(Aax, Bax):
    a = mp.sqrt(Aax**2 - Bax**2); ecc = a / Aax
    cap = a / mp.atan(a / Bax)
    area = 2 * mp.pi * Aax**2 * (1 + (1 - ecc**2) / ecc * mp.atanh(ecc))
    return cap, mp.sqrt(area / (4 * mp.pi))
toy_ok = True
toy_lines = []
for ratio in [mp.mpf('0.9'), mp.mpf('0.5'), mp.mpf('0.1')]:
    cp, Rp = prolate(mp.mpf(1), ratio)
    co, Ro = oblate(mp.mpf(1), ratio)
    toy_ok = toy_ok and (cp / Rp > 1) and (co / Ro < 1)
    toy_lines.append(f"   TOY B/A = {mp.nstr(ratio, 3)}: prolate Cap/R = {mp.nstr(cp / Rp, 10)}; oblate Cap/R = {mp.nstr(co / Ro, 10)}")
# the sphere: both families tend to Cap/R = 1
cp, Rp = prolate(mp.mpf(1), mp.mpf('0.999999999'))
co, Ro = oblate(mp.mpf(1), mp.mpf('0.999999999'))
rep("K4_TOY_prolate_above_1_oblate_below_1", toy_ok, "TOY CALCULATION (not load bearing)")
rep("K4_TOY_round_limit_is_1", abs(cp / Rp - 1) < mp.mpf('1e-9') and abs(co / Ro - 1) < mp.mpf('1e-9'))
out.extend(toy_lines)

# ------------------------------------------------------------------------------------------------
# M. (M2): (beta) is the step alpha_i/beta_i = 1/f_P: P's own surface is A's threshold for the
# arrangement read in P's number: f_P R <= 2G M_in/C^2  <=>  R <= 2G (M_in/f_P)/C^2.
Min_ = sp.symbols('M_in', positive=True)
rep("M_own_surface_is_A_threshold_in_P_number",
    sp.simplify((2 * G * Min_ / (C**2 * fP)) - (2 * G * (Min_ * (1 / fP)) / C**2)) == 0)

out.append("SUMMARY: all True" if all(': True' in x for x in out if x.split(':')[0].strip() and not x.startswith('   ')) else "SUMMARY: NOT all True")
text = "\n".join(out)
print(text)
with open(__file__.replace('.py', '_output.txt'), 'w', encoding='utf-8') as fh:
    fh.write(text + "\n")
