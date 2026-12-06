"""CHECK-EDGE-CLOCK, script ce1: the central algebra of EDGE_CLOCK.md, recomputed with sympy.

Written by the checker, independent of the deriver's Lean. Run with: python -I -B -X utf8 ce1_algebra.py
Every symbol is a general positive symbol (no number is chosen); each line prints True or False.
Exact arithmetic throughout (sympy); nothing is rounded.
"""
import sympy as sp

results = []


def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(f"{name}: {ok}")


def zero(expr):
    return sp.simplify(sp.expand_log(sp.simplify(expr), force=True)) == 0


# ---------------------------------------------------------------- symbols (all positive, general)
f_i, f_j, f_x, e, C, hbar, Ecap, TK, T = sp.symbols('f_i f_j f_x e C hbar E_cap T_K T', positive=True)
sig, c, c_i, c_j, tau, tau_i, tau_j, lam = sp.symbols('sigma c c_i c_j tau tau_i tau_j lambda', positive=True)
phi, phi_i, phi_j, TA, TA_i, TA_j = sp.symbols('phi phi_i phi_j T_Ai T_Ai2 T_Aj', positive=True)
rho_i, rho_j, eps, eps_i, eps_j = sp.symbols('rho_i rho_j epsilon epsilon_i epsilon_j', positive=True)

# ================================================================ A. the free family (answer 3)
g_i = e / f_i            # gamma_i from gamma*f = e (P10)
g_j = e / f_j
J = sp.log(g_j * f_j) - sp.log(g_i * f_i)
check("A1 J = 0 between members (it is gamma*f = e restated)", zero(J))
check("A2 member's clock rate f/gamma = f^2/e", sp.simplify(f_i / g_i - f_i**2 / e) == 0)
I_ = sp.log(f_j / g_j) - sp.log(f_i / g_i)
W = sp.log(f_j) - sp.log(f_i)
check("A3 I = 2W", zero(I_ - 2 * W))
M = sp.log(g_j) - sp.log(g_i)
check("A4 ln gamma_j - ln gamma_i = -W", zero(M + W))
check("A5 I = 0 only at f_j = f_i (positive roots)", sp.solve(sp.Eq(f_j**2 / e, f_i**2 / e), f_j) == [f_i])
b2 = sp.symbols('beta2')
sol = sp.solve(sp.Eq(g_i**2 * (1 - b2), 1), b2)
check("A6 beta^2 = 1 - f^2/e^2", len(sol) == 1 and sp.simplify(sol[0] - (1 - f_i**2 / e**2)) == 0)

# share sigma*c/phi; sender factor of a moving sender f/(gamma*c_s)
cs, cr, cs2, cr2 = sp.symbols('c_s c_r c_s2 c_r2', positive=True)


def share(sg, cc, ph):
    return sg * cc / ph


sh_ij = share(f_i / (g_i * cs), cr, f_j / g_j)
check("A7 share member i -> j = (f_i/f_j)^2 (c_r/c_s)", sp.simplify(sh_ij - (f_i / f_j)**2 * cr / cs) == 0)
sh_ji = share(f_j / (g_j * cs2), cr2, f_i / g_i)
check("A8 round trip = c_r c_r2/(c_s c_s2): clock rates cancel", sp.simplify(sh_ij * sh_ji - cr * cr2 / (cs * cs2)) == 0)
# round trip along one straight line both ways: c = 1 - u.n/C; a = u.n/C
a_i, a_j = sp.symbols('a_i a_j', real=True)
rt = (1 - a_j) * (1 + a_i) / ((1 - a_i) * (1 + a_j))
num = sp.factor(sp.numer(sp.together(rt - 1)))
check("A9 round trip = 1 exactly when a_i = a_j (equal velocity components along the line)",
      sp.solve(num, a_i) == [a_j])

# ---------------------------------------------------------------- A'. the member's clock from the family's line element
# one distance coordinate is enough for the identities (sigma = s scalar, V scalar); BEYOND 1, T4.1
s_, V = sp.symbols('s V', positive=True)
F = 1 - s_ * V**2 / C**2                     # F := 1 - sigma(V,V)/C^2
# along a member dx = V dT: own time dtau = dT (native_clock)
dT, dx = sp.symbols('dT dx', positive=True)
line = -C**2 * dT**2 + s_ * (dx - V * dT)**2
check("A10 member's own time: -C^2 dtau^2 = line element at dx = V dT gives dtau = dT",
      sp.simplify(line.subs(dx, V * dT) + C**2 * dT**2) == 0)
# platform at fixed place: dtau_p = sqrt(F) dT
check("A11 platform at a fixed place: dtau_p^2 = F dT^2",
      sp.simplify(line.subs(dx, 0) + C**2 * F * dT**2) == 0)
# A's time: dt_s = dT + sigma(V,dx)/(C^2 F) = e dt_A (BEYOND T4.1); along the member dx = V dT
dts_member = dT + s_ * V * (V * dT) / (C**2 * F)
check("A12 along a member dt_s = dT/F", sp.simplify(dts_member - dT / F) == 0)
dtA_member = dts_member / e
phi_member = sp.simplify(dT / dtA_member)           # own time per A's time
f_platform = e * sp.sqrt(F)                         # f^2 = e^2 F (BEYOND notation)
check("A13 member's clock rate in A's units = e F = f^2/e", sp.simplify(phi_member - f_platform**2 / e) == 0)
# gamma of the member relative to the platform at its place: -g(u_p, u_m)/C^2
up = sp.Matrix([1 / sp.sqrt(F), 0])
um = sp.Matrix([1, V])
g = sp.Matrix([[-C**2 + s_ * V**2, -s_ * V], [-s_ * V, s_]])
gamma_pm = sp.simplify(-(up.T * g * um)[0] / C**2)
check("A14 gamma(member, platform) = 1/sqrt(F) = e/f", sp.simplify(gamma_pm - e / f_platform) == 0)
check("A15 dT = e dt_A at a fixed place, so a platform's clock on T runs at rho = f/e",
      sp.simplify((f_platform * (dT / e)) / dT - f_platform / e) == 0)


# ================================================================ B. the edge condition and the clock map
def beyond_lhs_minus_rhs(sg, cc, ph, ta):
    # E_cap*share - floor, with floor = hbar/(phi*TA); multiply by phi*TA > 0
    return (Ecap * share(sg, cc, ph) - hbar / (ph * ta)) * ph * ta


check("B1 (E) phi cancels: (E_cap s - eps)*phi*TA = E_cap sigma c TA - hbar",
      sp.simplify(beyond_lhs_minus_rhs(sig, c, phi, TA) - (Ecap * sig * c * TA - hbar)) == 0)
# (X) one edge (TA_i = TA_j) and one own floor (phi_i TA_i = phi_j TA_j) force phi_i = phi_j
check("B2 (X) TA_i = TA_j = T and phi_i T = phi_j T give phi_i = phi_j",
      sp.solve(sp.Eq(phi_i * T, phi_j * T), phi_j) == [phi_i])
# (X) for EVERY assignment of floors: any eps > 0 is epsOwn with TA = hbar/(phi eps)
check("B3 every floor eps is hbar/(phi*TA) with TA = hbar/(phi*eps)",
      sp.simplify(hbar / (phi * (hbar / (phi * eps))) - eps) == 0)
# D9 with any floor: beyond <=> E_cap sigma c <= eps*phi ; one edge <=> eps_i phi_i = eps_j phi_j
check("B4 D9 with any floor: (E_cap sigma c/phi - eps)*phi = E_cap sigma c - eps*phi",
      sp.simplify((Ecap * share(sig, c, phi) - eps) * phi - (Ecap * sig * c - eps * phi)) == 0)
check("B5 one edge (eps_i phi_i = eps_j phi_j) with one floor (eps_i = eps_j = eps) gives phi_i = phi_j",
      sp.solve(sp.Eq(eps * phi_i, eps * phi_j), phi_j) == [phi_i])
# under any merge (one TA), own floors are in INVERSE proportion to the clock rates
epsP = hbar / (phi_i * T)
epsQ = hbar / (phi_j * T)
check("B6 merge: eps_i/eps_j = phi_j/phi_i (inverse proportion)", sp.simplify(epsP / epsQ - phi_j / phi_i) == 0)
g_ = sp.symbols('gamma', positive=True)
check("B7 merge, platform vs observer moving across it at its place: eps_mover/eps_platform = gamma",
      sp.simplify((hbar / ((f_i / g_) * T)) / (hbar / (f_i * T)) - g_) == 0)
# (K): TA = rho TK/phi
TAi = rho_i * TK / phi_i
TAj = rho_j * TK / phi_j
check("B8 (K) own reading phi*TA = rho*TK", sp.simplify(phi_i * TAi - rho_i * TK) == 0)
check("B9 (K) one edge iff rho_i/phi_i = rho_j/phi_j", sp.simplify(TAi - TAj - TK * (rho_i / phi_i - rho_j / phi_j)) == 0)
check("B10 (K) rate of K against A's clock at i is phi_i/rho_i: dK/dt_A = (dK/dtau)(dtau/dt_A)",
      sp.simplify((1 / rho_i) * phi_i - phi_i / rho_i) == 0)
# (Tm): members, rho = 1, phi = f^2/e ; (Tp): platforms, rho = f/e, phi = f
TA_m_i = 1 * TK / (f_i**2 / e)
TA_m_j = 1 * TK / (f_j**2 / e)
check("B11 (Tm) members' own floor = hbar/TK for every member",
      sp.simplify(hbar / ((f_i**2 / e) * TA_m_i) - hbar / TK) == 0)
check("B12 (Tm) members' TA differ by (f_i/f_j)^2: TA_i/TA_j", sp.simplify(TA_m_i / TA_m_j - (f_j / f_i)**2) == 0)
TA_p = (f_i / e) * TK / f_i
check("B13 (Tp) platforms: TA = TK/e, one number (one edge)", sp.simplify(TA_p - TK / e) == 0)
# the members' edge levels as clock surfaces (sender on a platform, sigma = f_x, c = 1):
# beyond <=> E_cap f_x TA <= hbar <=> f_x <= hbar/(E_cap TA)
lev_i = hbar / (Ecap * TA_m_i)
lev_j = hbar / (Ecap * TA_m_j)
check("B14 members (one floor): edge levels differ by I = 2W in ln f", zero(sp.log(lev_j) - sp.log(lev_i) - 2 * W))
lev_pi = (eps / Ecap) * f_i
lev_pj = (eps / Ecap) * f_j
check("B15 platforms (D8): edge levels differ by W in ln f", zero(sp.log(lev_pj) - sp.log(lev_pi) - W))
# same TA but different direction factors c_i != c_j for one sender: the thresholds on sigma differ
thr_i = hbar / (Ecap * c_i * T)
thr_j = hbar / (Ecap * c_j * T)
check("B16 one TA, direction factors differ: thresholds on sigma equal only if c_i = c_j",
      sp.solve(sp.Eq(thr_i, thr_j), c_j) == [c_i])

# ================================================================ C. the depth and the own-depth reading (answers 1, 2, 4)
check("C1 (P) share*(phi*tau) = sigma c tau", sp.simplify(share(sig, c, phi) * (phi * tau) - sig * c * tau) == 0)
phibar, phirecv = sp.symbols('phibar phi_recv', positive=True)
check("C2 depth by P's own elapsed time (mean rate phibar over the travel): s*depth = sigma c tau * phibar/phi_recv",
      sp.simplify(share(sig, c, phirecv) * (phibar * tau) - sig * c * tau * phibar / phirecv) == 0)
# (L) pointwise integrand, (B) pointwise
Fs, lp, Mb = sp.symbols('F lprime M', positive=True)
check("C3 (L) integrand: C*(phi/F)*(l'/C) - l' = (phi/F - 1) l'",
      sp.simplify(C * (phi / Fs) * (lp / C) - lp - (phi / Fs - 1) * lp) == 0)
check("C4 (B) integrand: l'/(C F) - l'/(C M) = l'(M - F)/(C F M) (>= 0 where F <= M)",
      sp.simplify(lp / (C * Fs) - lp / (C * Mb) - lp * (Mb - Fs) / (C * Fs * Mb)) == 0)
# own-depth reading: TA = tau
check("C5 (O4) one floor iff phi_i tau_i = phi_j tau_j iff tau_j/tau_i = phi_i/phi_j",
      sp.simplify(sp.solve(sp.Eq(hbar / (phi_i * tau_i), hbar / (phi_j * tau_j)), tau_j)[0] - phi_i * tau_i / phi_j) == 0)
# (O5): phi >= m, tau -> oo : floor <= hbar/(m tau) -> 0
m_, ell, Cb = sp.symbols('m ell C_b', positive=True)
check("C6 (O5) bound hbar/(m tau) -> 0 as tau -> oo", sp.limit(hbar / (m_ * tau), tau, sp.oo) == 0)
check("C7 (B)+(O5): phi*tau >= m*ell/(C*M) -> oo as the rods' length ell -> oo",
      sp.limit(m_ * ell / (C * Mb), ell, sp.oo) == sp.oo)
# under P-ID the edge holds the rods: tau = int l'/(C F); rods scaled by lambda give tau -> lambda*tau
thr = hbar / (Ecap * c * tau)
thr_l = hbar / (Ecap * c * lam * tau)
check("C8 P-ID: other rods (l' -> lambda l') move the threshold on sigma unless lambda = 1",
      sp.solve(sp.Eq(thr, thr_l), lam) == [1])
# pointwise set E_cap sigma c tau(x) <= hbar holds near P (tau -> 0, sigma bounded)
check("C9 pointwise product E_cap sigma c tau -> 0 as tau -> 0 (the near region is in the pointwise set)",
      sp.limit(Ecap * sig * c * tau, tau, 0) == 0)

print()
print("SUMMARY: all True" if all(ok for _, ok in results) else "SUMMARY: SOME FALSE")
print(f"{sum(ok for _, ok in results)} of {len(results)} lines True")
