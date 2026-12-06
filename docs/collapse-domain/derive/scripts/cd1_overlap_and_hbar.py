"""COLLAPSE-DOMAIN, script cd1: the overlap forms and where Planck's constant enters (Q1, Q4).

Symbolic checks only (sympy). No numeral picks a case: every quantity is a symbol.
Run: python -I -B -X utf8 cd1_overlap_and_hbar.py > cd1_overlap_and_hbar_output.txt
"""
import sympy as sp

results = []


def check(name, expr_is_true):
    results.append((name, bool(expr_is_true)))
    print(f"{name}: {bool(expr_is_true)}")


# (a) Cauchy-Schwarz through the Lagrange identity, term by term, for complex coefficients.
# (sum_k |a_k|^2)(sum_l |b_l|^2) - |sum_k conj(a_k) b_k|^2 = 1/2 sum_{k,l} |a_k b_l - a_l b_k|^2.
# The double sums split into pairs (k,l); each pair's contribution is checked as an identity in
# eight real symbols, so the identity holds for every number of modes.
ar_k, ai_k, ar_l, ai_l, br_k, bi_k, br_l, bi_l = sp.symbols('ar_k ai_k ar_l ai_l br_k bi_k br_l bi_l', real=True)
a_k = ar_k + sp.I * ai_k
a_l = ar_l + sp.I * ai_l
b_k = br_k + sp.I * bi_k
b_l = br_l + sp.I * bi_l
abs2 = lambda z: sp.expand(z * sp.conjugate(z))
lhs_pair = (abs2(a_k) * abs2(b_l) + abs2(a_l) * abs2(b_k)
            - (sp.conjugate(a_k) * b_k * a_l * sp.conjugate(b_l)
               + sp.conjugate(a_l) * b_l * a_k * sp.conjugate(b_k)))
rhs_pair = abs2(a_k * b_l - a_l * b_k)
check("a_lagrange_pair_identity", sp.simplify(sp.expand(lhs_pair - rhs_pair)) == 0)

# (b) Under A1 for both packets (Q = n hbar), the unnormalised pairing is S = sqrt(Q_A Q_B) * A.
hbar, nA, nB, Anorm = sp.symbols('hbar n_A n_B A', positive=True)
QA, QB = nA * hbar, nB * hbar
S = sp.sqrt(QA * QB) * Anorm
check("b_S_over_hbar_is_sqrt_nAnB_times_A", sp.simplify(S / hbar - sp.sqrt(nA * nB) * Anorm) == 0)

# (c) C-b(iii): |S| >= hbar  <=>  |A| >= 1/sqrt(nA nB); hbar is a common positive factor.
check("c_Cb_iii_hbar_factors_out", sp.simplify((S - hbar) - hbar * (sp.sqrt(nA * nB) * Anorm - 1)) == 0)

# (d) C-a: E0 s >= eps with E0 = n hbar wbar (A1, A2) and eps = hbar / T_H (msg_317, HINT):
#     E0 s - eps = hbar (n wbar s - 1/T_H); same sign as n wbar s T_H - 1.
n, wbar, s, TH = sp.symbols('n wbar s T_H', positive=True)
E0 = n * hbar * wbar
eps = hbar / TH
check("d_Ca_hbar_factors_out", sp.simplify((E0 * s - eps) - (hbar / TH) * (n * wbar * s * TH - 1)) == 0)

# (e) C-c: (1 - eta) Q c / E with Q = n hbar, E = n hbar wbar equals (1 - eta) c / wbar.
eta, c = sp.symbols('eta c', positive=True)
check("e_Cc_minimum_step_hbar_cancels", sp.simplify((1 - eta) * (n * hbar) * c / (n * hbar * wbar) - (1 - eta) * c / wbar) == 0)

# (f) With an energy cap E <= E_cap: wbar = E/(n hbar) <= E_cap/(n hbar) <= E_cap/hbar for n >= 1.
Ecap, E = sp.symbols('E_cap E', positive=True)
check("f_cap_to_mean_frequency", sp.simplify(E / (n * hbar) - (E / hbar) / n) == 0)

# (g) A top frequency w_max bounds the energy of a packet of action n hbar: per term
#     (w_max - w_j)|b_j|^2 >= 0, so E = sum w_j |b_j|^2 <= w_max sum |b_j|^2 = n hbar w_max.
wmax, wj, bj2 = sp.symbols('w_max w_j b_j2', nonnegative=True)
term = wmax * bj2 - wj * bj2
check("g_top_frequency_term", sp.simplify(term - bj2 * (wmax - wj)) == 0)

# (h) The action is the same number in every observer's units: an energy enters P's units times s,
#     a duration times 1/s (Document 6, D1).
tau = sp.symbols('tau', positive=True)
check("h_action_invariant_under_share", sp.simplify((E * s) * (tau / s) - E * tau) == 0)

# (i) O-i with the observed particle's energy written by A1 and A2:
#     (4 pi G / C^4) E_B = 4 pi n_B (G hbar / C^3) (wbar_B / C).
G, C, wB = sp.symbols('G C wbar_B', positive=True)
EB = nB * hbar * wB
check("i_Oi_holds_G_hbar_over_C3", sp.simplify(4 * sp.pi * G / C**4 * EB - 4 * sp.pi * nB * (G * hbar / C**3) * (wB / C)) == 0)

# (j) The un-normalised density form of O-ii: Q_A Q_B rho = n_A n_B hbar^2 rho.
rho = sp.symbols('rho', nonnegative=True)
check("j_Oii_unnormalised", sp.simplify(QA * QB * rho - nA * nB * hbar**2 * rho) == 0)

print("SUMMARY:", "all True" if all(v for _, v in results) else "FAILURES: " + ", ".join(k for k, v in results if not v))
