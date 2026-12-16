"""Document 4: every number on the page, from one program.

Run:  python -I -B -X utf8 doc4_numbers.py        (needs mpmath: pip install mpmath)

The example is the neutron star 4U 1820-30, with the inputs of Document 15's program fdr_redshift_steps.py
(its amount 1.58 solar amounts and its radius 9.11 km as its sources print them, Document 12, section 4.8;
G M_sun = 1.3271244e20 m^3 s^-2; C = 299792458 m/s, exact by definition).

What the page takes from Document 15 (DERIVED there, for a round body every part of which is still, each
observer's law holding the amount it reads): the clock rate of an observer on a platform at area radius s,
f(s)^2 = 1 - L/s, L = 2 G M / C^2. Nothing below depends on that formula except the values of f: every
statement the tables show holds for every clock rate (conservedOn_fixed_iff; constant_runs_a_machine_that_creates_energy).

1. Each observer's reading of the star's amount, converted to the units of A (the observer at infinite distance):
     ours (A3.3):          m = M/f,  converted  f * m = M          at every place
     Einstein's one number: m = M,    converted  f * M              too small by M (1 - f) where f < 1
2. The light's climb (Document 15's step table): read on each platform E(s) = eps * f(R)/f(s); in A's units
   f(s) * E(s) = f(R) * eps at every step.
3. The probe-and-light cycle between a = the surface and b = A (f_b -> 1, the limit the published toy also takes;
   at every finite b the same formula holds with f_b):
     y = W/C^2 = ln(f_b/f_a), also by quadrature of (L/2) ds / (s^2 (1 - L/s)) from R out to infinite distance;
     ours, delivered in A's units:  L1 (f_b - f_a) mu C^2, L3 -(f_b - f_a)(mu C^2 - eps), L5 -(f_b - f_a) eps: sum 0;
     one number at one scale sigma = 1, created: L1 +y mu C^2, L3 -y (mu C^2 - eps), L4 -(1 - e^-y) eps:
     sum (y - 1 + e^-y) eps.
   Check against the published toy: f_a = 1/2, f_b = 1 gives ln 2 - 1/2 = 0.193147180559945309417232121458.
4. The graph: the star's amount in A's units from each observer's law, against the distance from the centre.
5. The printed uncertainties (Document 15: 1.58 +/- 0.06 solar amounts, 9.11 +/- 0.4 km): every value above is at
   the printed central inputs. Over the printed ranges, x = L/R runs from (1.52, 9.51 km) to (1.64, 8.71 km); the
   gain g(x) = -ln f - 1 + f with f = sqrt(1 - x) rises with x (dg/dx = (1 - sqrt(1 - x)) / (2 (1 - x)) > 0 for
   0 < x < 1), so its range is its values at those two corners; all four corners are printed as a check.
Numbers are carried at 50 digits; the page shows six significant digits unless it says otherwise.
"""
from mpmath import mp, mpf, sqrt, log, exp, quad, inf, nstr

mp.dps = 50

GM_SUN = mpf("1.3271244e20")       # m^3 s^-2, as Document 15's program
C = mpf(299792458)                  # m/s, exact
AMOUNT = mpf("1.58")                # solar amounts, 4U 1820-30
R = mpf("9.11")                     # km
L = 2 * GM_SUN * AMOUNT / (1000 * C ** 2)   # km
X = L / R


def f(s):
    """Clock rate of the observer on a platform at area radius s (km), as a share of A's (Document 15)."""
    return sqrt(1 - L / s)


def show(v, n=12):
    return nstr(v, n)


def main():
    print("4U 1820-30: L = %s km; x = L/R = %s" % (show(L, 15), show(X, 15)))
    I_published = mpf("0.358924122525")      # Document 15, results.txt
    fR = f(R)
    print("f(R) = %s; -ln f(R) = %s (Document 15 prints I = 0.358924122525)" % (show(fR, 15), show(-log(fR), 15)))
    assert abs(-log(fR) - I_published) < mpf("1e-12")

    places = [("the surface", R), ("s = 2.5 L", mpf("2.5") * L), ("s = 3 L", 3 * L),
              ("s = 5 L", 5 * L), ("s = 10 L", 10 * L)]

    print("\n1. The star's amount, as each observer on a platform reads it, and converted to A's units (share of M)")
    print("   %-12s %-12s %-12s %-14s %-12s %-14s %-12s" % ("place", "s (km)", "f", "read m/M=1/f", "ours f*m/M", "one number f", "short 1-f"))
    for name, s in places:
        fs = f(s)
        m_read = 1 / fs
        print("   %-12s %-12s %-12s %-14s %-12s %-14s %-12s" % (
            name, show(s, 9), show(fs, 9), show(m_read, 9), show(fs * m_read, 9), show(fs, 9), show(1 - fs, 9)))
    print("   %-12s %-12s %-12s %-14s %-12s %-14s %-12s" % ("A", "infinite", "1", "1", "1", "1", "0"))

    print("\n2. The light's climb (light leaves the surface with eps, read there)")
    print("   %-12s %-12s %-14s %-14s" % ("place", "f", "E/eps read", "f*E/eps (A's)"))
    for name, s in places:
        fs = f(s)
        E = fR / fs
        print("   %-12s %-12s %-14s %-14s" % (name, show(fs, 9), show(E, 9), show(fs * E, 9)))
    print("   %-12s %-12s %-14s %-14s" % ("A", "1", show(fR, 9), show(fR, 9)))

    print("\n3. The probe-and-light cycle, a = the surface, b = A (f_b = 1)")
    fa, fb = fR, mpf(1)
    y = log(fb / fa)
    y_quad = quad(lambda s: (L / 2) / (s ** 2 * (1 - L / s)), [R, 10 * R, 100 * R, inf])
    print("   y = ln(f_b/f_a) = %s; by quadrature %s; difference %s" % (show(y, 30), show(y_quad, 30), nstr(abs(y - y_quad), 3)))
    assert abs(y - y_quad) < mpf("1e-40")
    d = fb - fa
    print("   ours, delivered in A's units (coefficients): L1 +%s mu C^2; L3 -%s (mu C^2 - eps); L5 -%s eps" % (show(d, 15), show(d, 15), show(d, 15)))
    ours_total_mu = d - d
    ours_total_eps = d - d
    print("   ours, the cycle: %s mu C^2 + %s eps" % (show(ours_total_mu), show(ours_total_eps)))
    light_loss = 1 - exp(-y)
    print("   one number (sigma = 1), created: L1 +%s mu C^2; L3 -%s (mu C^2 - eps); L4 -%s eps" % (show(y, 15), show(y, 15), show(light_loss, 15)))
    gain = y - 1 + exp(-y)
    print("   one number, the cycle: %s eps   (30 digits: %s)" % (show(gain, 15), show(gain, 30)))
    print("   per unit of the light's energy: winch net, ours %s; winch net, one number %s; top-up %s" % (
        show(d, 15), show(y, 15), show(light_loss, 15)))
    toy = log(2) - mpf(1) / 2
    print("   check, the published toy f_a = 1/2: ln 2 - 1/2 = %s" % show(toy, 30))
    assert nstr(toy, 30) == "0.193147180559945309417232121458"

    print("\n4. The graph (x = 70 + 6.6 s, s in km from 0 to 100; y = 360 - (v - 0.6) * 340/0.45)")

    def px(s):
        return 70 + mpf("6.6") * s

    def py(v):
        return 360 - (v - mpf("0.6")) * 340 / mpf("0.45")

    pts = []
    n = 240
    for k in range(n + 1):
        s = R + (100 - R) * k / n
        pts.append("%s,%s" % (nstr(px(s), 6), nstr(py(f(s)), 6)))
    print('   one number: d="M' + " L".join(pts) + '"')
    print("   ours: y = %s from x = %s to %s" % (nstr(py(1), 6), nstr(px(R), 6), nstr(px(100), 6)))
    for name, s in places:
        print("   point %-12s x = %s  y(one number) = %s  f = %s" % (name, nstr(px(s), 6), nstr(py(f(s)), 6), nstr(f(s), 6)))
    print("   f at 100 km = %s" % show(f(100), 9))

    print("\n5. The printed uncertainties: 1.58 +/- 0.06 solar amounts, 9.11 +/- 0.4 km (values above at the centre)")

    def at(amount, radius):
        x = 2 * GM_SUN * amount / (1000 * C ** 2) / radius
        fr = sqrt(1 - x)
        return x, fr, -log(fr) - 1 + fr

    corners = []
    for amount in (mpf("1.52"), mpf("1.64")):
        for radius in (mpf("8.71"), mpf("9.51")):
            x, fr, g = at(amount, radius)
            corners.append((x, fr, g))
            print("   amount %s, R %s km: x = %s, f(R) = %s, 1 - f(R) = %s, gain = %s eps" % (
                nstr(amount, 3), nstr(radius, 3), show(x, 15), show(fr, 15), show(1 - fr, 15), show(g, 15)))
    gs = [c[2] for c in corners]
    fs = [c[1] for c in corners]
    print("   gain: central %s eps; range %s eps to %s eps" % (show(gain, 15), show(min(gs), 15), show(max(gs), 15)))
    print("   f(R): central %s; range %s to %s" % (show(fR, 15), show(min(fs), 15), show(max(fs), 15)))
    print("   short with the one number on the surface, 1 - f(R): central %s; range %s to %s" % (
        show(1 - fR, 15), show(1 - max(fs), 15), show(1 - min(fs), 15)))
    assert min(gs) == at(mpf("1.52"), mpf("9.51"))[2] and max(gs) == at(mpf("1.64"), mpf("8.71"))[2]


if __name__ == "__main__":
    main()
