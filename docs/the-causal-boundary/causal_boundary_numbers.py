"""Document 6, The Causal Boundary: the numbers on the page.

Run:  python causal_boundary_numbers.py        (needs mpmath: pip install mpmath)

Light leaves a still surface at distance R from the centre of a black hole and climbs out to an observer.
From the f . dr steps of Document 15: the clock at distance s runs at f = sqrt(1 - L/s), L = 2 G M / C^2 (the edge),
and light that starts with energy E0 where the clock runs at f_x reaches an observer whose clock runs at f_P with
    E0 * f_x / f_P.
An observer registers it only if it arrives with at least that observer's floor (the smallest energy it can register):
    E0 * f_x / f_P >= floor,   that is   ln(f_P / f_x) <= ln(E0 / floor):  one fixed value of f . dr.
So the observer's causal boundary for that light is where f_x = f_P * floor / E0:
    R = L / (1 - (f_P * floor / E0)^2),      R - L = L q^2 / (1 - q^2)  with  q = f_P * floor / E0.
For us at infinite distance f_P = 1.

The last part uses two measurements to show how small floor/E0 can be:
    a gamma line that has been produced: wavelength 5.57671299e-13 m (neutron capture; Dewey and Kessler);
    light that has been registered: single microwave photons near 51.1 GHz (Gleyzes et al. 2007), and radio
    signals near 3 kHz (Gurnett et al. 1993; measured as signal power, not photon by photon).
With a registered frequency nu and a produced wavelength lam:  floor/E0 <= nu * lam / C.
"""
from mpmath import mp, mpf, sqrt, log, nstr

mp.dps = 30
G_M_SUN = mpf("1.3271244e20")      # m^3 s^-2
C = mpf(299792458)                 # m s^-1
LAM_GAMMA = mpf("5.57671299e-13")  # m


def edge_km(solar):
    return 2 * G_M_SUN * solar / C ** 2 / 1000


def boundary(L, ratio, f_P=mpf(1)):
    return L / (1 - (f_P * ratio) ** 2)


def main():
    L = edge_km(10)
    print("A black hole of 10 Suns: the edge (Schwarzschild's surface) L = %s km" % nstr(L, 12))
    print("floor/E0   f.dr value     our boundary (us)          from a platform at 2 L")
    for r in ("0.5", "0.1", "0.01", "0.001"):
        r = mpf(r)
        f2 = sqrt(1 - mpf(1) / 2)
        print("%-9s  %-13s  %-10s L = %-12s km   %-10s L = %s km" % (
            nstr(r, 4), nstr(log(1 / r), 8), nstr(boundary(1, r), 10), nstr(boundary(L, r), 10),
            nstr(boundary(1, r, f2), 10), nstr(boundary(L, r, f2), 10)))
    print("Largest redshift that still arrives: 1 + z = E0/floor (for us).")
    print()
    print("How small the ratio can be, from light that has been produced and light that has been registered:")
    for label, nu in (("single photons near 51.1 GHz", mpf("51.1e9")), ("radio near 3 kHz", mpf(3000))):
        q = nu * LAM_GAMMA / C
        print("  %-30s floor/E0 <= %s   f.dr value >= %s   boundary within %s m of the edge (10 Suns, for us)" % (
            label, nstr(q, 6), nstr(log(1 / q), 6), nstr(L * 1000 * q ** 2 / (1 - q ** 2), 6)))


if __name__ == "__main__":
    main()
