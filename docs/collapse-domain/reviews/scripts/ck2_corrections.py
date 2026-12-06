"""CHECK-COLLAPSE-DOMAIN, script ck2: the checker's own symbolic checks behind the corrections.

Symbolic only (sympy); no numeral picks a case: every quantity is a symbol.
Run: python -I -B -X utf8 ck2_corrections.py > ck2_corrections_output.txt
"""
import sympy as sp

results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


hbar, G, C = sp.symbols('hbar G C', positive=True)
nA, nB = sp.symbols('n_A n_B', positive=True)

# (a) C-b on O-i, written with A1 and A2 for BOTH particles (the derivation's R1.3 says hbar cancels
#     from every candidate condition written so). O-i(A|B) = 4 pi (G/C^4) E_B f_x K, with K the
#     double mean of the rods' kernel over the two shares (a reciprocal length) and f_x the clock-rate
#     factor of B's amount (A3.2). With E_B = n_B hbar wbar_B (A1, A2) and the product n_A hbar of C-b:
#     condition  n_A hbar O-i >= hbar  <=>  n_A O-i >= 1, and n_A O-i still holds hbar.
wB, fx, K = sp.symbols('wbar_B f_x K', positive=True)
Oi = 4 * sp.pi * (G / C**4) * (nB * hbar * wB) * fx * K
lhs = nA * Oi                      # the condition is lhs >= 1
check("a_Cb_Oi_condition_holds_hbar", sp.simplify(sp.diff(lhs, hbar)) != 0)
check("a_Cb_Oi_hbar_only_as_G_hbar_over_C3",
      sp.simplify(lhs - 4 * sp.pi * nA * nB * (G * hbar / C**3) * (wB / C) * fx * K) == 0)

# (b) O-i does not fall at every separation: the class of shell-shaped shares. For B's amount spread
#     uniformly over a sphere of any radius R (flat rulers, kernel 1/(4 pi r)), the mean of 1/|y - y'|
#     over the shell, at a place y at distance a from its centre, is (polar integral, u = cos theta)
#     ((R + a) - |R - a|)/(2 a R): 1/R for every a < R (no change with a), 1/a for every a > R.
a, R, u, q = sp.symbols('a R u q', positive=True)
mean_shell = sp.integrate(sp.Rational(1, 2) / sp.sqrt(R**2 + a**2 - 2 * a * R * u), (u, -1, 1))
def root_factor(e):
    """Factor the radicand of every square root, so that sqrt((q + k)^2) = q + k for positive symbols."""
    return sp.simplify(e.replace(lambda x: x.is_Pow and x.exp == sp.Rational(1, 2),
                                 lambda x: sp.sqrt(sp.factor(x.base))))


inside = root_factor(sp.simplify(mean_shell.subs(a, R / (1 + q))))     # every a < R, q > 0
outside = root_factor(sp.simplify(mean_shell.subs(a, R * (1 + q))))    # every a > R, q > 0
check("b_inside_shell_mean_is_1_over_R_for_every_a", sp.simplify(inside - 1 / R) == 0)
check("b_outside_shell_mean_is_1_over_a", sp.simplify(outside - 1 / (R * (1 + q))) == 0)

# (c) The equality case of Cauchy-Schwarz (C-b on O-iii at the least whole action): proportional
#     coefficient sequences, b_A,j = lam b_B,j for every j, have the same mean frequency
#     wbar = sum w_j |b_j|^2 / sum |b_j|^2; with Q_A = Q_B also |lam| = 1, so E_A = E_B.
N = sp.symbols('N', integer=True, positive=True)
j = sp.symbols('j', integer=True)
w = sp.IndexedBase('w')
bb = sp.IndexedBase('bb')          # |b_B,j|^2
lam2 = sp.symbols('lam2', positive=True)  # |lam|^2
wbar_A = sp.Sum(w[j] * lam2 * bb[j], (j, 1, N)) / sp.Sum(lam2 * bb[j], (j, 1, N))
wbar_B = sp.Sum(w[j] * bb[j], (j, 1, N)) / sp.Sum(bb[j], (j, 1, N))
check("c_proportional_waves_same_mean_frequency",
      sp.simplify(sp.factor_terms(wbar_A.doit()) - wbar_B.doit()) == 0
      or sp.simplify((wbar_A - wbar_B).doit().rewrite(sp.Add)) == 0
      or sp.simplify(sp.Sum(w[j] * bb[j], (j, 1, N)).doit() * lam2 / (lam2 * sp.Sum(bb[j], (j, 1, N)).doit())
                     - wbar_B.doit()) == 0)
QB = sp.symbols('Q_B', positive=True)
check("c_equal_action_gives_unit_factor", sp.solve(sp.Eq(lam2 * QB, QB), lam2) == [1])

# (d) R4.1 rechecked: MCS (32) at r = 0, eta = 0, Delta t = T_H, Q = n hbar, E = E0 s reads
#     T_H >= n hbar/(E0 s), i.e. E0 s T_H - n hbar >= 0; D8 with eps = hbar/T_H reads E0 s - hbar/T_H >= 0.
n, E0, s, TH = sp.symbols('n E0 s T_H', positive=True)
mcs32 = E0 * s * TH - n * hbar
d8 = (E0 * s - hbar / TH) * TH
check("d_R41_same_inequality_at_least_action", sp.simplify(mcs32.subs(n, 1) - d8) == 0)
check("d_R41_differs_by_n_minus_1_hbar", sp.simplify(mcs32 - d8 + (n - 1) * hbar) == 0)

# (e) R4.2 widened: with a top frequency, E = sum w_j |b_j|^2 <= w_max Q = n hbar w_max; a bound
#     n <= n_max on the whole number of a quantum of light (in place of n = 1) gives
#     kappa = ln(E_cap/eps) <= ln(n_max w_max T_H), hbar cancelling.
nmax, wmax = sp.symbols('n_max w_max', positive=True)
kappa_bound = sp.log((nmax * hbar * wmax) / (hbar / TH))
check("e_kappa_bound_with_n_max", sp.simplify(sp.expand_log(kappa_bound - sp.log(nmax * wmax * TH), force=True)) == 0)

# (f) C-b on O-i at the least whole action for A, inside D0-K's own hypothesis f > 0 at every place:
#     1 - f = u_B + u_rest with u_rest >= 0 gives u_B - 1 = -f - u_rest < 0 at every place, so the
#     share-weighted mean of u_B over A's wave (shares summing to one) is below one.
fpos = sp.symbols('f', positive=True)
urest = sp.symbols('u_rest', nonnegative=True)
uB_expr = 1 - fpos - urest
check("f_uB_minus_one_negative_where_f_positive", (uB_expr - 1).is_negative)

print("SUMMARY:", "all True" if all(v for _, v in results) else "FAILURES: " + ", ".join(k for k, v in results if not v))
