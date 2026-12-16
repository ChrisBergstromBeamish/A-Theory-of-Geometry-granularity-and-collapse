"""Document 6, Every Observer Has Its Own Edge: the numbers on the page (three reading paths).

Run:  python -I -B -X utf8 causal_boundary_paths_numbers.py      (needs mpmath: pip install mpmath)
Its output is saved beside it as causal_boundary_paths_results.txt.

Every number on the page comes from here, or from causal_boundary_numbers.py (the earlier page's
program, whose table this program also recomputes, so that the two can be compared line by line).

The calculation, as the page states it.
  * Light of own energy E0 (read by the observer on a platform where it starts, at x) reaches an
    observer P on a platform with E0 * f_x / f_P in P's own units (A3.2 and the bridge between two
    places; f the clock rate as a share of A's, A the observer at infinite distance).
  * P registers it exactly when that is at least P's floor eps_P (the registration statement):
        ln(f_P / f_x) <= ln(E0 / eps_P),
    a fixed value of the integral of f . dr from x up to P (W/C^2 = ln(f_P/f_x)), measured from P.
  * Round body every part of which is still (Document 15): f(s)^2 = 1 - L/s, s the area radius,
    L = 2 G M / C^2. In A's labels (s and L), P's edge lies at
        s = L / (1 - (f_P * eta)^2),   eta = eps_P / E0.
  * The closed-surface check: the light's energy in A's units, f(s) E(s), is the same at every step;
    in P's units it is f(s) E(s) / f_P, also the same at every step.

Exact values stay exact: eta = 1/3 and 4/27 (the hydrogen receivers), f_P^2 = 1/2 (a platform at 2 L).
Inputs, with their sources:
  G M_sun = 1.3271244e20 m^3 s^-2   the IAU 2015 nominal solar parameter (exact by definition), as in
                                     causal_boundary_numbers.py
  C = 299792458 m/s                  exact (SI)
  h = 6.62607015e-34 J s, e = 1.602176634e-19 C   exact (SI), so h in eV s is exact
  I = 13.598287 eV                   the companion's hydrogen value ("How far can we redshift light
                                     and still see it?", path C, eq. (7)), every digit it gives
  lambda = 5.57671299e-13 m          the neutron-capture gamma line (Dewey and Kessler), as on the
                                     earlier page
  51.1 GHz, 3 kHz                    the registered light of the earlier page (Gleyzes et al. 2007;
                                     Gurnett et al. 1993), nominal frequencies
"""
from fractions import Fraction as Fr

from mpmath import mp, mpf, sqrt, log, nstr

mp.dps = 50

G_M_SUN = mpf("1.3271244e20")
C = mpf(299792458)
H_EV_S = mpf("6.62607015e-34") / mpf("1.602176634e-19")
I_H = mpf("13.598287")
LAM_GAMMA = mpf("5.57671299e-13")

DIGITS = 12


def show(x, n=DIGITS):
    return nstr(x, n)


def edge_over_L(eta, fP2):
    """The edge, as a multiple of L, for a floor ratio eta and an observer with f_P^2 = fP2 (exact)."""
    return 1 / (1 - fP2 * eta * eta)


def f_of(s_over_L):
    return sqrt(1 - 1 / mpf(s_over_L))


def main():
    out = []
    p = out.append

    L_km = 2 * G_M_SUN * 10 / C ** 2 / 1000
    p("1. A black hole of 10 Suns")
    p("   L = 2 G M / C^2 = %s km  (Schwarzschild's surface, where the clock rate reaches zero)" % show(L_km, 14))
    p("")

    p("2. The hydrogen example (the companion's leading model, recoil left out)")
    E_A = 3 * I_H / 4
    eps2 = I_H / 4
    eps3 = I_H / 9
    p("   I = %s eV" % show(I_H))
    p("   photon from level 2 to 1: E0 = 3I/4 = %s eV" % show(E_A))
    p("   receiver prepared on level 2 needs I/4 = %s eV;  eta = 1/3 exactly" % show(eps2))
    p("   receiver prepared on level 3 needs I/9 = %s eV;  eta = 4/27 exactly" % show(eps3))
    p("   the extra energy given beforehand, level 2 to level 3: 5I/36 = %s eV" % show(5 * I_H / 36))
    p("   largest redshift registered: level 2, 1 + z = 3 (z = 2); level 3, 1 + z = 27/4 (z = 5.75)")
    p("")

    p("3. Each observer's edge, from the formula s = L / (1 - f_P^2 eta^2)")
    rows = [("A, at infinite distance", Fr(1)), ("on a platform at 3 L", Fr(2, 3)),
            ("on a platform at 2 L", Fr(1, 2)), ("on a platform at 1.5 L", Fr(1, 3))]
    for name, fP2 in rows:
        for label, eta in (("level 2, eta = 1/3", Fr(1, 3)), ("level 3, eta = 4/27", Fr(4, 27))):
            r = edge_over_L(eta, fP2)
            rv = mpf(r.numerator) / r.denominator
            p("   %-26s %-20s s = %s L = %s L = %s km   (outside L by %s km)" % (
                name, label, r, show(rv), show(rv * L_km), show((rv - 1) * L_km)))
    p("   Measured from each observer, every edge above lies at the same value of the integral of")
    p("   f . dr, W/C^2 = ln(1/eta):  ln 3 = %s,  ln(27/4) = %s" % (show(log(3)), show(log(mpf(27) / 4))))
    for name, fP2 in rows[1:]:
        for eta in (Fr(1, 3), Fr(4, 27)):
            r = edge_over_L(eta, fP2)
            fx = f_of(mpf(r.numerator) / r.denominator)
            fP = sqrt(mpf(fP2.numerator) / fP2.denominator)
            p("     check, %-24s eta = %-5s  ln(f_P/f_x) = %s" % (name, eta, show(log(fP / fx))))
    p("")

    p("4. The closed-surface check, for A: light of E0 = 3I/4 from A's level-2 edge, s = 9L/8")
    s0 = mpf(9) / 8
    f0 = f_of(s0)
    p("   f at the start = %s  (exactly 1/3)" % show(f0))
    p("   %-12s %-14s %-16s %-14s %-16s" % ("s/L", "s (km)", "f(s)", "E read there", "f(s) E(s) (A)"))
    for s in (s0, mpf(3) / 2, mpf(2), mpf(5), mpf(10)):
        f = f_of(s)
        E = f0 * E_A / f
        p("   %-12s %-14s %-16s %-14s %-16s" % (show(s, 6), show(s * L_km, 9), show(f), show(E, 9), show(f * E, 9)))
    p("   %-12s %-14s %-16s %-14s %-16s" % ("infinite", "-", "1", show(f0 * E_A, 9), show(f0 * E_A, 9)))
    p("   arrives with %s eV = I/4, exactly what the level-2 receiver needs" % show(f0 * E_A))
    p("")

    p("5. The closed-surface check, for P on a platform at 2 L: light of E0 = 3I/4 from P's level-2 edge, s = 18L/17")
    fP = sqrt(mpf(1) / 2)
    s0 = mpf(18) / 17
    f0 = f_of(s0)
    p("   f_P = %s;  f at the start = %s  (exactly 1/sqrt(18))" % (show(fP), show(f0)))
    p("   %-12s %-14s %-16s %-14s %-16s %-16s" % ("s/L", "s (km)", "f(s)", "E read there", "f E (A's units)", "f E / f_P (P's)"))
    for s in (s0, mpf(5) / 4, mpf(3) / 2, mpf(2)):
        f = f_of(s)
        E = f0 * E_A / f
        p("   %-12s %-14s %-16s %-14s %-16s %-16s" % (show(s, 6), show(s * L_km, 9), show(f), show(E, 9),
                                                     show(f * E, 9), show(f * E / fP, 9)))
    p("   reaches P with %s eV in P's units = I/4: P's level-2 receiver registers it, just" % show(f0 * E_A / fP))
    p("   the same light, reaching A, arrives with %s eV: below A's level-2 need of %s eV" % (show(f0 * E_A), show(eps2)))
    p("")

    p("6. The earlier page's table (recomputed): floor / starting energy, edge for A and for P at 2 L")
    for r in ("0.5", "0.1", "0.01", "0.001"):
        eta = mpf(r)
        a = 1 / (1 - eta ** 2)
        b = 1 / (1 - eta ** 2 / 2)
        p("   %-6s  W/C^2 = %-12s  A: %s L = %s km   P at 2 L: %s L = %s km" % (
            r, show(log(1 / eta), 9), show(a, 10), show(a * L_km, 10), show(b, 10), show(b * L_km, 10)))
    p("")

    p("7. The best observers so far (for A, 10 Suns). 51.1 GHz and 3 kHz are NOMINAL (3 digits and 1 digit, no")
    p("   uncertainty printed): the page shows results from them at 3 and at 1 significant digit; full values here.")
    E_g = H_EV_S * C / LAM_GAMMA
    p("   light produced: the neutron-capture line, E = hC/lambda = %s eV" % show(E_g))
    for label, nu in (("single photons near 51.1 GHz", mpf("51.1e9")), ("radio near 3 kHz", mpf(3000))):
        q = nu * LAM_GAMMA / C
        p("   %-30s h nu = %s eV;  eta <= %s;  W/C^2 >= %s;  edge within %s m of L" % (
            label, show(H_EV_S * nu, 8), show(q, 8), show(log(1 / q), 8), show(L_km * 1000 * q ** 2 / (1 - q ** 2), 8)))
    p("")

    p("8. The bridge: the speed that escapes to A from a platform at s, f * gamma = 1, so v^2/C^2 = 1 - f^2 = L/s")
    for s in (mpf(9) / 8, mpf(2), mpf(1)):
        p("   s = %s L:  v/C = %s" % (show(s, 6), show(sqrt(1 / s))))
    p("   the floor ratio going to zero: the edge of every observer goes to s = L")
    for eta in ("1e-3", "1e-6", "1e-9"):
        e = mpf(eta)
        p("     eta = %-5s  A: %s L   P at 2 L: %s L" % (eta, show(1 / (1 - e ** 2), 20), show(1 / (1 - e ** 2 / 2), 20)))
    p("")

    p("9. The rope, for the light of section 4 (from 9L/8, f = 1/3)")
    f0 = mpf(1) / 3
    p("   bill as A reads it: E0 (1 - f) = %s eV  (2/3 of E0)" % show(E_A * (1 - f0)))
    p("   the same bill read where the light starts: E0 (1/f - 1) = %s eV  (2 E0)" % show(E_A * (1 / f0 - 1)))
    p("")

    p("10. The graph, on logarithmic scales: how far outside L each observer's edge lies, (s - L)/L = q^2/(1 - q^2)")
    p("    with q = f_P eta, against eta. Plot box x 70..716 for log10 eta -3..0; y 18..498 for log10 (s - L)/L 1..-7")
    from mpmath import log10

    def X(eta):
        return 70 + 646 * (log10(eta) + 3) / 3

    def Y(v):
        return 18 + 480 * (1 - log10(v)) / 8

    def gap(eta, fP2):
        q2 = fP2 * eta * eta
        return q2 / (1 - q2)

    # Every line is drawn for 0.001 <= eta <= ETA_END < 1 and stops there (an open end): at eta = 1 the light
    # would reach the observer with all its energy, the edge would be the observer's own place, and conjunct
    # (own) excludes that. The open circles at eta = 1 mark the platform observers' own places.
    ETA_END = mpf("0.9")
    p("   lines drawn for eta from 0.001 to %s (open end); the hover readout covers the same range" % show(ETA_END, 3))
    p("   x at the open end: %.2f" % float(X(ETA_END)))
    for name, fP2 in rows:
        F = mpf(fP2.numerator) / fP2.denominator
        pts = []
        n = 150
        top = log10(ETA_END)
        for k in range(n + 1):
            eta = mpf(10) ** (mpf(-3) + (top + 3) * mpf(k) / n)
            pts.append((X(eta), Y(gap(eta, F))))
        d = "M" + " L".join("%.2f,%.2f" % (float(a), float(b)) for a, b in pts)
        p("   PATH %s | %s" % (name, d))
        p("   END %-26s eta = %s  (s - L)/L = %s  s/L = %s  x = %.2f  y = %.2f" % (
            name, show(ETA_END, 3), show(gap(ETA_END, F), 6), show(1 + gap(ETA_END, F), 6),
            float(X(ETA_END)), float(Y(gap(ETA_END, F)))))
    for name, fP2 in rows:
        F = mpf(fP2.numerator) / fP2.denominator
        for eta in (Fr(1, 3), Fr(4, 27)):
            e = mpf(eta.numerator) / eta.denominator
            g = gap(e, F)
            p("   DOT %-26s eta = %-5s  x = %.2f  y = %.2f  (s - L)/L = %s" % (name, eta, float(X(e)), float(Y(g)), show(g, 6)))
    for s in (3, 2, mpf(3) / 2):
        p("   OWN PLACE s/L = %s  (s - L)/L = %s  x = %.2f  y = %.2f" % (show(s, 3), show(s - 1, 3), float(X(1)), float(Y(s - 1))))
    for t in range(-3, 1):
        p("   TICK x eta = 10^%d at %.2f" % (t, float(X(mpf(10) ** t))))
    for t in range(-7, 2):
        p("   TICK y (s - L)/L = 10^%d at %.2f" % (t, float(Y(mpf(10) ** t))))
    p("   horizontal shift between the curves on the eta axis, log10(1/f_P) decades:")
    for name, fP2 in rows[1:]:
        F = mpf(fP2.numerator) / fP2.denominator
        p("     %-24s log10(1/f_P) = %s  = (W from P to A)/(C^2 ln 10)  -> %.2f px" % (
            name, show(-log10(sqrt(F)), 9), float(646 * -log10(sqrt(F)) / 3)))
    p("   table under the graph, (s - L)/L and s/L, six digits:")
    for eta in (Fr(1, 2), Fr(1, 3), Fr(4, 27), Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
        cells = []
        for name, fP2 in rows:
            r = edge_over_L(eta, fP2)
            v = mpf(r.numerator) / r.denominator
            cells.append("%s (%s)" % (show(v - 1, 6), show(v, 9)))
        p("   eta = %-6s  %s" % (eta, "  ".join(cells)))

    text = "\n".join(out)
    print(text)


if __name__ == "__main__":
    main()
