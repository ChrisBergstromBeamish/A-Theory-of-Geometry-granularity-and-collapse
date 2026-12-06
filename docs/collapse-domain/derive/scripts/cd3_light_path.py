"""COLLAPSE-DOMAIN, script cd3: the pairing along the light's own path (Q3, Q5).

Symbolic checks only (sympy). No numeral picks a case. Three distance coordinates and one time
coordinate (the specific case the author allows).
Run: python -I -B -X utf8 cd3_light_path.py > cd3_light_path_output.txt
"""
import sympy as sp

results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


C, dt, w = sp.symbols('C Delta_t omega', positive=True)
alpha = sp.symbols('alpha', real=True)

# (a) A light mode (|k| = w/C) at angle alpha to the path n, displacement dx = C dt n:
#     theta = k.dx - w dt = w dt (cos alpha - 1): zero for the mode along n, for every dt.
k_vec = (w / C) * sp.Matrix([sp.cos(alpha), sp.sin(alpha), 0])
n_vec = sp.Matrix([1, 0, 0])
dx = C * dt * n_vec
theta = (k_vec.T * dx)[0] - w * dt
check("a_theta_light_mode", sp.simplify(theta - w * dt * (sp.cos(alpha) - 1)) == 0)
check("a_theta_zero_along_path", sp.simplify(theta.subs(alpha, 0)) == 0)

# (b) Any mode (k_x, k_y, k_z, w): theta along the null displacement is -nu dt with
#     nu = w - C k.n; with A5 (|k| <= w/C), nu >= w - C|k| >= 0.
kx, ky, kz = sp.symbols('k_x k_y k_z', real=True)
theta_gen = kx * C * dt - w * dt
nu = w - C * kx
check("b_theta_is_minus_nu_dt", sp.simplify(theta_gen + nu * dt) == 0)
kabs = sp.sqrt(kx**2 + ky**2 + kz**2)
check("b_nu_at_least_w_minus_C_abs_k", sp.simplify((nu - (w - C * kabs)) - C * (kabs - kx)) == 0)

# (c) The phase is the same number for every observer: boost along n with speed beta C.
rap = sp.symbols('rapidity', positive=True)   # beta = tanh(rapidity), 0 < beta < 1
beta = sp.tanh(rap)
g = 1 / sp.sqrt(1 - beta**2)
# event displacement (C dt, dx, 0, 0) with dx = C dt; covector (w/C, kx, ky, kz) with phase k.x - w t
ct, X = C * dt, C * dt
ct_p = g * (ct - beta * X)
X_p = g * (X - beta * ct)
w_p = g * (w - beta * C * kx)
kx_p = g * (kx - beta * w / C)
theta_p = kx_p * X_p - (w_p / C) * ct_p
check("c_phase_invariant", sp.simplify(theta_p - theta_gen) == 0)
D = sp.exp(-rap)   # = sqrt((1 - beta)/(1 + beta))
check("c_D_is_doppler_factor", sp.simplify((g * (1 - beta)).rewrite(sp.exp) - D) == 0)
check("c_own_time_scales_by_D", sp.simplify((ct_p / C).rewrite(sp.exp) - D * dt) == 0)
nu_p = w_p - C * kx_p
check("c_nu_scales_by_one_over_D", sp.simplify((nu_p).rewrite(sp.exp) - nu / D) == 0)
check("c_own_time_to_zero_as_beta_to_one", sp.limit(D * dt, rap, sp.oo) == 0)

# (d) Along the light's path: d_plus = r + C|dt| = 2 C dt, while the interval r^2 - C^2 dt^2 = 0.
r = C * dt
check("d_dplus_on_null", sp.simplify(r + C * dt - 2 * C * dt) == 0)
check("d_interval_zero_on_null", sp.simplify(r**2 - C**2 * dt**2) == 0)

# (e) Any product with the light's own time is zero for every source.
E = sp.symbols('E', positive=True)
check("e_product_with_own_time_zero", sp.limit(E * D * dt, rap, sp.oo) == 0)

# (f) The mean of nu over a packet: sum p_j (w_j - C k_j.n) = E/Q - C P_n / Q, term by term.
bj2, wj, kjn, Q = sp.symbols('b_j2 w_j k_jn Q', positive=True)
term = (bj2 / Q) * (wj - C * kjn)
check("f_nu_bar_term", sp.simplify(term - ((wj * bj2) / Q - C * (kjn * bj2) / Q)) == 0)

print("SUMMARY:", "all True" if all(v for _, v in results) else "FAILURES: " + ", ".join(k for k, v in results if not v))
