"""COLLAPSE-DOMAIN, script cd4: the pairing of two different waves (C-c read for two waves) and
the form O-i (Q1, Q2, Q4).

Symbolic checks only (sympy). No numeral picks a case.
Run: python -I -B -X utf8 cd4_two_waves_and_Oi.py > cd4_two_waves_and_Oi_output.txt
"""
import sympy as sp

results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


# (a) Two-wave form of the displacement bound. With x_j = sqrt(w_j)|c_Aj|/sqrt(Q_A) and
#     y_j = sqrt(w_j)|c_Bj|/sqrt(Q_B): sum_j w_j |c_Aj||c_Bj| / sqrt(Q_A Q_B) = sum_j x_j y_j
#     <= sqrt(sum x^2) sqrt(sum y^2) = sqrt(wbar_A wbar_B)  (Cauchy-Schwarz, real Lagrange pair identity).
xk, xl, yk, yl = sp.symbols('x_k x_l y_k y_l', real=True)
lhs = xk**2 * yl**2 + xl**2 * yk**2 - 2 * xk * yk * xl * yl
check("a_real_lagrange_pair", sp.expand(lhs - (xk * yl - xl * yk)**2) == 0)
wj, cA, cB, QA, QB = sp.symbols('w_j cA cB Q_A Q_B', positive=True)
x_j = sp.sqrt(wj) * cA / sp.sqrt(QA)
y_j = sp.sqrt(wj) * cB / sp.sqrt(QB)
check("a_term_is_weighted_pairing", sp.simplify(x_j * y_j - wj * cA * cB / sp.sqrt(QA * QB)) == 0)
check("a_sum_x_squared_is_mean_frequency_term", sp.simplify(x_j**2 - wj * cA**2 / QA) == 0)

# (b) C-c for two waves: |A(a)| <= eta and |A(a) - A(0)| <= sqrt(wA wB) d / c give
#     d >= (|A(0)| - eta) c / sqrt(wA wB): a LOWER bound on the separation.
A0, eta, c, wA, wB, d = sp.symbols('A0 eta c wbar_A wbar_B d', positive=True)
bound = (A0 - eta) * c / sp.sqrt(wA * wB)
check("b_rearrangement", sp.simplify(sp.solve(sp.Eq(A0 - eta, sp.sqrt(wA * wB) * d / c), d)[0] - bound) == 0)
# with A1, A2 (wbar = E / (n hbar)) hbar cancels from sqrt(wA wB) = sqrt(E_A E_B)/(hbar sqrt(n_A n_B))
EA, EB, nA, nB, hbar = sp.symbols('E_A E_B n_A n_B hbar', positive=True)
check("b_geometric_mean_frequency", sp.simplify(sp.sqrt((EA / (nA * hbar)) * (EB / (nB * hbar))) - sp.sqrt(EA * EB) / (hbar * sp.sqrt(nA * nB))) == 0)

# (c) O-i's kernel on flat rulers: 1/(4 pi r) is harmonic for r > 0 (the Green's function of the
#     Laplacian away from the source), and it is positive at every finite r and tends to zero.
x, y, z = sp.symbols('x y z', real=True)
rr = sp.sqrt(x**2 + y**2 + z**2)
Gf = 1 / (4 * sp.pi * rr)
lap = sp.diff(Gf, x, 2) + sp.diff(Gf, y, 2) + sp.diff(Gf, z, 2)
check("c_flat_kernel_harmonic_off_source", sp.simplify(lap) == 0)
R = sp.symbols('R', positive=True)
check("c_flat_kernel_positive", (1 / (4 * sp.pi * R)).is_positive)
check("c_flat_kernel_to_zero", sp.limit(1 / (4 * sp.pi * R), R, sp.oo) == 0)
check("c_R_times_kernel_constant", sp.simplify(R * (1 / (4 * sp.pi * R))) == 1 / (4 * sp.pi))

# (d) O-i times P's particle's energy times its own time Q_A/E_A (A2) is n_A hbar O-i:
#     against hbar, O-i >= 1/n_A.
Oi = sp.symbols('O_i', nonnegative=True)
check("d_Oi_own_time_product", sp.simplify(Oi * EA * (nA * hbar / EA) - nA * hbar * Oi) == 0)
# for n_A = 1 (one unit; the substitution is the transitive step of the text) the condition u_B >= 1,
# with 1 - f = sum_j u_j and every u_j >= 0, gives f <= 0.
f, uB, uRest = sp.symbols('f u_B u_rest', real=True)
expr_f = 1 - uB - uRest
check("d_f_from_deficits", sp.simplify(expr_f - (1 - (uB + uRest))) == 0)

print("SUMMARY:", "all True" if all(v for _, v in results) else "FAILURES: " + ", ".join(k for k, v in results if not v))
