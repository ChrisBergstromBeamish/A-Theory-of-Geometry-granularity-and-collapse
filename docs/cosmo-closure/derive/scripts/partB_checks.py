"""COSMO-CLOSURE part B: the algebra of the candidate's items, checked (sympy, exact).

Every line checks one step named in PART_B_CLOSURE.md. The premises of each step are named there,
with their labels; this script only does the mathematics on them.
Run: python -I -B -X utf8 partB_checks.py
"""
import sympy as sp

hbar, Ecap, eps, T, TH, Tmin, z, eta, C, E, s, sig_x, sig_p, F, w, wmax = sp.symbols(
    'hbar E_cap epsilon T T_H T_min z eta C E s sigma_x sigma_p F omega omega_max', positive=True)

print("Item 1. D9 edge E_cap*s = eps with eps = hbar/T_H and T = T_H:  E_cap*s(T_H)*T_H = hbar")
print("   with T_min := hbar/E_cap this is s(T_H)*T_H = T_min:",
      sp.simplify((Ecap * s * TH - hbar).subs(Ecap, hbar / Tmin) / (hbar / Tmin) - (s * TH - Tmin)) == 0)
sol = sp.solve(sp.Eq(TH / (1 + z), Tmin), z)
print("   with s = 1/(1+z):  1 + z_edge =", sp.simplify(1 + sol[0]))

print("Item 5. kappa = ln(E_cap/eps) with E_cap = hbar/T_min, eps = hbar/T_H :",
      sp.simplify(sp.log((hbar / Tmin) / (hbar / TH))), " (= ln(T_H/T_min))")

print("Item 4. sigma_x*sigma_p >= hbar/2, sigma_p <= E*s/C (UNTRACED premise), sigma_x = C*T (HINT):")
print("   sigma_x >= hbar/(2 sigma_p) >= hbar*C/(2 E s); with sigma_x = C T:  E*s*T >=",
      sp.simplify((hbar / 2)), " (factor 1/2 against item 1's hbar)")

print("(c). One quantum (A1 with n = 1: Q = hbar) in one mode (A2: E = omega*Q): E = hbar*omega")
print("   MCS (32): |dt| >= (1-eta)Q/E = (1-eta)/omega ; with omega <= omega_max: >= (1-eta)/omega_max")
print("   E_cap := hbar*omega_max ; omega_max = 2 pi F :")
Tfloor = (1 - eta) / wmax
print("   T_min = (1-eta_max)/omega_max =", sp.simplify(Tfloor.subs(wmax, 2 * sp.pi * F)),
      "; and = (1-eta_max)*hbar/E_cap:", sp.simplify(Tfloor - (1 - eta) * hbar / (hbar * wmax)) == 0)
print("   1/F =", sp.simplify((2 * sp.pi * Tfloor / (1 - eta)).subs(wmax, 2 * sp.pi * F)), "* ... check: 1/F - 2 pi T_min/(1-eta) =",
      sp.simplify(1 / F - 2 * sp.pi * Tfloor.subs(wmax, 2 * sp.pi * F) / (1 - eta)))
print("   E_cap = hbar*2*pi*F = h*F with h = 2 pi hbar:", sp.simplify(hbar * 2 * sp.pi * F - (2 * sp.pi * hbar) * F) == 0)

print("(c'). Any packet (A1: Q = sum|b_j|^2, A2: E = sum omega_j |b_j|^2) with every omega_j <= omega_max:")
b1, b2, b3, w1, w2, w3 = sp.symbols('b1 b2 b3 w1 w2 w3', positive=True)
Q = b1 + b2 + b3            # b_j stand for |b_j|^2 > 0
Ep = w1 * b1 + w2 * b2 + w3 * b3
print("   omega_max*Q - E = sum (omega_max - omega_j)|b_j|^2 :",
      sp.expand(wmax * Q - Ep - ((wmax - w1) * b1 + (wmax - w2) * b2 + (wmax - w3) * b3)) == 0,
      " -> >= 0, so Q/E >= 1/omega_max for every n")
print("   MCS's own route: Q >= hbar and E <= E_D_cap give Q/E >= hbar/E_D_cap; a packet of n quanta at")
print("   omega_max has E = n*hbar*omega_max, so hbar/E_D_cap can be as small as (1/n)*(1/omega_max).")

print("Two roots. g(T) = s(T)*T, g(0) = 0, g'(0) = s(0) = 1:")
tau = sp.symbols('tau', positive=True)
for name, sT in [("s = exp(-T/tau)", sp.exp(-T / tau)), ("s = 1/(1+T/tau)", 1 / (1 + T / tau)),
                 ("s = 1/(1+(T/tau)^2)", 1 / (1 + (T / tau)**2))]:
    g = sT * T
    crit = sp.solve(sp.diff(g, T), T)
    lim = sp.limit(g, T, sp.oo)
    print(f"   {name}: critical points {crit}; max g = {[sp.simplify(g.subs(T, c)) for c in crit]}; g(T->oo) = {lim}")
print("END partB_checks.py")
