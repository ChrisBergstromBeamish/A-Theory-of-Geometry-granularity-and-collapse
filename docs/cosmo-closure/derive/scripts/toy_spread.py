"""TOY CALCULATION (not load bearing). COSMO-CLOSURE part A, step 4.

The author (msg_1381): "The wave function spreads out in the past and future. ... it's probably worth
doing a sample calculation so we can see it."  The author (msg_1399): "Remember that the universe is
granular. The math will break if we try to do this over a consinious universe."

What this toy does: one wave, narrowest at tau = 0 (the moment of the present collapse, a choice of the
toy), carried forward (tau > 0) and backward (tau < 0) by ONE kernel taken from standard physics.

IMPORT (the kernel, named exactly): free evolution of a scalar wave in momentum space,
    psi(p, tau) = psi(p, 0) exp(-i E(p) tau / hbar),   E(p) = sqrt(C^2 |p|^2 + E0^2),
with E0 the rest energy (E0 = 0 for a quantum of light, spin and polarization left out), and the
position read as x = i hbar grad_p (for E0 > 0: the positive-energy free Klein-Gordon evolution with the
Newton-Wigner position; for E0 = 0: the positive-frequency part of the free scalar wave equation).
Backward in time, tau < 0, the toy runs the same import's inverse. (AP1, 13 Nov: "A forward kernel does
not determine a backward kernel." Nothing on file fixes the backward kernel; the toy simply takes the
import's own inverse.)

MATHEMATICS used on the import: [x_j, E(p)] = i hbar dE/dp_j gives x_j(tau) = x_j(0) + v_j(p) tau with
v = C^2 p / E(p), exactly. For the toy's initial state (a real Gaussian in momentum, centred at p0, width
sp on each axis, sp = hbar / (2 sigma0); in position a minimum-width Gaussian of width sigma0 at x = 0):
<x_j>(0) = 0 and the symmetrised cross term <x_j v_j + v_j x_j> = 0, so for EVERY real tau
    sigma_j(tau)^2 = sigma0^2 + tau^2 Var(v_j)          (exact under the import)
and sigma_j(-tau) = sigma_j(tau): the spread grows the same way into the past and into the future.

Also printed, for the particle with rest energy: the source's own form (ORH section 06, the free
Schrodinger kernel): sigma(tau) = sigma0 sqrt(1 + (tau/t_d)^2), t_d = 2 m sigma0^2 / hbar, m = E0/C^2.

WHERE A CONTINUUM IS ASSUMED (msg_1399), every place:
 K1 positions x and momenta p take every real value (x = i hbar grad_p needs a continuous p);
 K2 tau is a continuous real variable and the kernel exp(-i E tau/hbar) acts at every real tau
    (no least step: registry 2.2 and the Minimum Collapse Step put a least step where this toy has none);
 K3 the Gaussian momentum distribution has unbounded support, so the wave carries arbitrarily high
    momenta and frequencies (no top frequency, no largest energy of a quantum E_cap);
 K4 sigma0 may be any positive real (no least length);
 K5 every average is an integral over all of momentum space (an infinite, continuous sum of modes);
 K6 the variance identity uses derivatives in a continuous p.
Granularity enters nowhere in this toy. The author's words say this is where the math will break;
the toy therefore shows only the FORM of the spreading under the import, nothing about our universe.

Chosen plain numbers (each a choice of the toy, exact as chosen):
  sigma0 = 1 micrometre = 1e-6 m;  the quantum of light: E = 2 eV, moving along z;
  the particle with rest energy: the electron, at rest on average (p0 = 0).
Constants, read at the source (CODATA 2022, Rev. Mod. Phys. 97, 025002 (2025)):
  Table XXXII: c = 299 792 458 m s-1 (exact); h = 6.626 070 15e-34 J Hz-1 (exact), hbar = h/(2 pi)
  (exact by definition, computed here to 50 digits); e = 1.602 176 634e-19 C (exact), so 1 eV is exact.
  Table XXXIII, p. 025002-45: electron mass energy equivalent in MeV, m_e c^2 = 0.510 998 950 69(16) MeV,
  relative standard uncertainty 3.1e-10.
Arithmetic: mpmath at 50 significant digits throughout; values are displayed to 12 significant digits
(display only) and stored at full working precision in toy_spread_results.json.

Run: python -I -B -X utf8 toy_spread.py
"""
import json
import mpmath as mp

mp.mp.dps = 50

h = mp.mpf('6.62607015e-34')
hbar = h / (2 * mp.pi)
C = mp.mpf(299792458)
eV = mp.mpf('1.602176634e-19')
MeV = eV * 10**6
E0_e = mp.mpf('0.51099895069') * MeV           # electron rest energy, J
u_E0_e = mp.mpf('0.00000000016') * MeV         # its standard uncertainty, J
E_gamma = 2 * eV                                # chosen
sigma0 = mp.mpf('1e-6')                          # chosen, m
sp_ = hbar / (2 * sigma0)                        # momentum width per axis

D = 12  # displayed significant digits

def maxwell_avg(fun):
    """<fun(s)> for s = |p|/sp, p an isotropic 3D Gaussian of unit width per axis."""
    w = lambda s: mp.sqrt(2 / mp.pi) * s**2 * mp.exp(-s**2 / 2)
    return mp.quad(lambda s: w(s) * fun(s), [0, 1, 3, 6, 12, mp.inf])

def var_vx_massive(E0):
    """Var(v_x) for p0 = 0: v_x = C^2 p_x / E(p); <p_x^2/(C^2p^2+E0^2)> = (1/3)<p^2/(C^2 p^2 + E0^2)>."""
    k = C * sp_ / E0
    I = maxwell_avg(lambda s: k**2 * s**2 / (1 + k**2 * s**2))
    return C**2 * I / 3

def light_moments(E):
    """Exact moments of v = C p/|p| for a 3D Gaussian centred at p0 = E/C along z, width sp per axis.
    s = p_perp/sp (Rayleigh), z = p_z/sp ~ N(a, 1), a = p0/sp. Closed forms of the s-integral:
      <s^2/(s^2+z^2)>_s = 1 - (z^2/2) e^{z^2/2} E1(z^2/2)
      <1/sqrt(s^2+z^2)>_s = sqrt(pi/2) e^{z^2/2} erfc(|z|/sqrt 2)"""
    a = (E / C) / sp_
    nz = lambda z: mp.exp(-(z - a)**2 / 2) / mp.sqrt(2 * mp.pi)
    def perp(z):
        if z == 0:
            return mp.mpf(1)
        x = z**2 / 2
        return 1 - x * mp.exp(x) * mp.e1(x)
    def inv_r(z):
        return mp.sqrt(mp.pi / 2) * mp.exp(z**2 / 2) * mp.erfc(abs(z) / mp.sqrt(2))
    pts = sorted([a - 40, mp.mpf(0), a - 10, a - 3, a, a + 3, a + 10])
    pts = [-mp.inf] + pts + [mp.inf]
    s2 = mp.quad(lambda z: nz(z) * perp(z), pts)          # <p_perp^2/p^2>
    mz = mp.quad(lambda z: nz(z) * z * inv_r(z), pts)     # <p_z/|p|>
    var_vx = C**2 * s2 / 2
    var_vz = C**2 * ((1 - s2) - mz**2)
    return a, var_vx, var_vz, C * mz

def sigma(var, tau):
    return mp.sqrt(sigma0**2 + tau**2 * var)

taus_named = [('-1 s', mp.mpf(-1)), ('-1 us', mp.mpf('-1e-6')), ('-1 ns', mp.mpf('-1e-9')), ('-1 ps', mp.mpf('-1e-12')),
              ('0', mp.mpf(0)),
              ('+1 ps', mp.mpf('1e-12')), ('+1 ns', mp.mpf('1e-9')), ('+1 us', mp.mpf('1e-6')), ('+1 s', mp.mpf(1))]

out = {"display_digits": D, "working_digits": mp.mp.dps, "sigma0_m": str(sigma0)}

print("TOY CALCULATION (not load bearing)")
print("sigma0 =", mp.nstr(sigma0, D), "m ; momentum width per axis sp = hbar/(2 sigma0) =", mp.nstr(sp_, D), "kg m/s")
print()

# ---- particle with rest energy: the electron, at rest on average
var_e = var_vx_massive(E0_e)
var_e_hi = var_vx_massive(E0_e + u_E0_e)
var_e_lo = var_vx_massive(E0_e - u_E0_e)
tau_e = sigma0 / mp.sqrt(var_e)
u_tau_e = abs(sigma0 / mp.sqrt(var_e_hi) - sigma0 / mp.sqrt(var_e_lo)) / 2
m_e = E0_e / C**2
t_d_schr = 2 * m_e * sigma0**2 / hbar
u_t_d = 2 * (u_E0_e / C**2) * sigma0**2 / hbar
print("(1) A PARTICLE WITH REST ENERGY: the electron, E0 =", mp.nstr(E0_e / MeV, 12), "MeV (CODATA 2022)")
print("    k = C sp / E0 =", mp.nstr(C * sp_ / E0_e, D))
print("    exact under the import: tau_d := sigma0 / sqrt(Var v_x) =", mp.nstr(tau_e, D), "s,  u =", mp.nstr(u_tau_e, 3), "s")
print("    source's form (Schrodinger kernel): t_d = 2 m sigma0^2/hbar  =", mp.nstr(t_d_schr, D), "s,  u =", mp.nstr(u_t_d, 3), "s")
print("    relative difference (tau_d - t_d)/t_d =", mp.nstr((tau_e - t_d_schr) / t_d_schr, 6))
print("    {:>7} | {:>20} | {:>20} | {:>9}".format("tau", "sigma(tau) exact, m", "sigma(tau) Schr., m", "sigma/sigma0"))
rows_e = []
for name, t in taus_named:
    se = sigma(var_e, t)
    ss = sigma0 * mp.sqrt(1 + (t / t_d_schr)**2)
    rows_e.append({"tau": name, "sigma_exact_m": mp.nstr(se, 50), "sigma_schrodinger_m": mp.nstr(ss, 50)})
    print("    {:>7} | {:>20} | {:>20} | {:>9}".format(name, mp.nstr(se, D), mp.nstr(ss, D), mp.nstr(se / sigma0, 6)))
sym_e = max(abs(sigma(var_e, t) - sigma(var_e, -t)) for _, t in taus_named)
print("    largest |sigma(tau) - sigma(-tau)| over the table:", mp.nstr(sym_e, 3), "m (time symmetry)")
out["electron"] = {"E0_J": mp.nstr(E0_e, 50), "u_E0_J": mp.nstr(u_E0_e, 50), "var_vx": mp.nstr(var_e, 50),
                   "tau_d_exact_s": mp.nstr(tau_e, 50), "u_tau_d_exact_s": mp.nstr(u_tau_e, 10),
                   "t_d_schrodinger_s": mp.nstr(t_d_schr, 50), "u_t_d_schrodinger_s": mp.nstr(u_t_d, 10),
                   "rows": rows_e}
print()

# ---- a quantum of light, E = 2 eV, moving along z
a, var_x, var_z, mean_vz = light_moments(E_gamma)
tau_perp = sigma0 / mp.sqrt(var_x)
tau_par = sigma0 / mp.sqrt(var_z)
tau_parax = 2 * E_gamma * sigma0**2 / (hbar * C**2)
print("(2) A QUANTUM OF LIGHT: E = 2 eV (chosen), moving along z ; p0/sp =", mp.nstr(a, D))
print("    mean speed along z <v_z> =", mp.nstr(mean_vz, D), "m/s  (C =", mp.nstr(C, 12), "m/s)")
print("    across the motion: tau_perp := sigma0/sqrt(Var v_x) =", mp.nstr(tau_perp, D), "s")
print("    along the motion:  tau_par  := sigma0/sqrt(Var v_z) =", mp.nstr(tau_par, D), "s")
print("    for comparison, 2 E sigma0^2/(hbar C^2) (the massive form with m -> E/C^2) =", mp.nstr(tau_parax, D), "s")
print("    {:>7} | {:>22} | {:>22}".format("tau", "sigma_perp(tau), m", "sigma_par(tau), m"))
rows_g = []
for name, t in taus_named:
    sx = sigma(var_x, t); sz = sigma(var_z, t)
    rows_g.append({"tau": name, "sigma_perp_m": mp.nstr(sx, 50), "sigma_par_m": mp.nstr(sz, 50)})
    print("    {:>7} | {:>22} | {:>22}".format(name, mp.nstr(sx, D), mp.nstr(sz, D)))
sym_g = max(abs(sigma(var_x, t) - sigma(var_x, -t)) for _, t in taus_named)
print("    largest |sigma_perp(tau) - sigma_perp(-tau)| over the table:", mp.nstr(sym_g, 3), "m (time symmetry)")
out["light_2eV"] = {"E_J": mp.nstr(E_gamma, 50), "p0_over_sp": mp.nstr(a, 50), "var_vx": mp.nstr(var_x, 50),
                    "var_vz": mp.nstr(var_z, 50), "mean_vz": mp.nstr(mean_vz, 50),
                    "tau_perp_s": mp.nstr(tau_perp, 50), "tau_par_s": mp.nstr(tau_par, 50),
                    "massive_form_with_E_s": mp.nstr(tau_parax, 50), "rows": rows_g}
print()
print("    ratio tau_perp(light 2 eV) / tau_d(electron) =", mp.nstr(tau_perp / tau_e, D),
      "; E_gamma/E0 =", mp.nstr(E_gamma / E0_e, D))

# cross-check of the light moments by a direct 2D quadrature (lower precision)
mp.mp.dps = 25
a2 = (E_gamma / C) / sp_
w2 = lambda s, z: s * mp.exp(-s**2 / 2) * mp.exp(-(z - a2)**2 / 2) / mp.sqrt(2 * mp.pi)
chk = mp.quad(lambda s, z: w2(s, z) * s**2 / (s**2 + z**2), [0, 2, 6, 15], [a2 - 12, a2, a2 + 12])
print("    cross-check <p_perp^2/p^2> by 2D quadrature:", mp.nstr(chk, 15), " closed form:", mp.nstr(2 * var_x / C**2, 15))
mp.mp.dps = 50

with open("toy_spread_results.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("\nfull-precision values written to toy_spread_results.json\nEND toy_spread.py")
