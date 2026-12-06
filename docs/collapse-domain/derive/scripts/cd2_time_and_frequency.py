"""COLLAPSE-DOMAIN, script cd2: one moment against space and time; the share in the phases;
positive frequencies (Q1, Q2, Q5).

Symbolic checks only (sympy). No numeral picks a case.
Run: python -I -B -X utf8 cd2_time_and_frequency.py > cd2_time_and_frequency_output.txt
"""
import sympy as sp

results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


t, T = sp.symbols('t T', positive=True)
w, dw = sp.symbols('omega Delta_omega', real=True)
bA, bB = sp.symbols('b_A b_B')

# (a) Two waves in one basis with the same frequency on the mode: the term of the spatial pairing
#     at moment t does not depend on t (free evolution keeps the pairing).
termA = bA * sp.exp(-sp.I * w * t)
termB = bB * sp.exp(-sp.I * w * t)
pair_t = sp.conjugate(termB) * termA
check("a_same_frequency_term_constant_in_t", sp.simplify(sp.diff(sp.simplify(pair_t), t)) == 0)

# (b) Different frequencies on the mode: the term is conj(b_B) b_A exp(i dw t); its average over a
#     window of length T is (exp(i dw T) - 1)/(i dw T) times conj(b_B) b_A, which goes to zero as
#     T grows when dw != 0, and is exactly 1 when dw = 0.
dwp = sp.symbols('dw', positive=True)
avg = sp.integrate(sp.exp(sp.I * dwp * t), (t, 0, T)) / T
check("b_window_average_formula", sp.simplify(avg - (sp.exp(sp.I * dwp * T) - 1) / (sp.I * dwp * T)) == 0)
# |exp(i th) - 1|^2 = 2 - 2 cos th <= 4, so |average| <= 2/(dw T), which goes to zero as T grows.
th = sp.symbols('th', real=True)
check("b_numerator_bounded", sp.simplify(sp.expand_complex(sp.Abs(sp.exp(sp.I * th) - 1)**2) - (2 - 2 * sp.cos(th))) == 0)
check("b_window_average_to_zero", sp.limit(2 / (dwp * T), T, sp.oo) == 0)
check("b_matched_average_is_one", sp.simplify(sp.integrate(sp.exp(0 * t), (t, 0, T)) / T) == 1)
# its exact zeros on a finite window: dw T = 2 pi m
m = sp.symbols('m', integer=True, positive=True)
check("b_window_zero_at_2pi_m", sp.simplify(sp.exp(sp.I * 2 * sp.pi * m) - 1) == 0)

# (c) The observed particle's own phase, read on P's clock in a still arrangement:
#     d(tau_x) = s dt_P (Document 6, D1: a duration enters P's units times 1/s, so a frequency times s),
#     so the phase w_own * tau_x = w_own * s * t_P.
s, wown, tP = sp.symbols('s omega_own t_P', positive=True)
tau_x = sp.integrate(s, (sp.symbols('u'), 0, tP))
check("c_frequency_in_P_units_is_s_times_own", sp.simplify(wown * tau_x - (s * wown) * tP) == 0)
# the same make at P and at x: frequency mismatch (s - 1) w_own, zero exactly when s = 1 (W = 0)
check("c_mismatch_zero_iff_s_is_one", sp.solve(sp.Eq((s - 1) * wown, 0), s) == [1])

# (d) The shells: a mode with a positive rest frequency w0 (w^2 = C^2 k^2 + w0^2) lies strictly
#     inside the light's shell w = C|k|: w - C|k| = w0^2 / (w + C|k|) > 0.
C, k, w0 = sp.symbols('C k w0', positive=True)
wm = sp.sqrt(C**2 * k**2 + w0**2)
check("d_inside_minus_light_identity", sp.simplify((wm - C * k) - w0**2 / (wm + C * k)) == 0)
check("d_inside_strictly", sp.simplify(w0**2 / (wm + C * k)).is_positive)

# (e) Positive frequencies (A2): |exp(-i w t)| for complex t = tr + i ti with ti <= 0 is exp(w ti) <= 1,
#     so a sum over w >= 0 with summable weights is bounded and analytic in the lower half-plane.
tr = sp.symbols('t_r', real=True)
ti = sp.symbols('t_i', nonpositive=True)
wpos = sp.symbols('w_pos', nonnegative=True)
modulus = sp.Abs(sp.exp(-sp.I * wpos * (tr + sp.I * ti)))
check("e_modulus_formula", sp.simplify(modulus - sp.exp(wpos * ti)) == 0)
check("e_bounded_by_one", sp.simplify(sp.exp(wpos * ti) <= 1) in (sp.true, True) or (wpos * ti).is_nonpositive)

print("SUMMARY:", "all True" if all(v for _, v in results) else "FAILURES: " + ", ".join(k for k, v in results if not v))
