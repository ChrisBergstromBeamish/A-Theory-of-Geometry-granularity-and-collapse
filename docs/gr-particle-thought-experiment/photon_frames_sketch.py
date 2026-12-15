"""3(a), The thought experiment with the particle moving away from the black hole (15 December 2026): the photon
escaping, frame by frame, with the ruler, the scale and the clock of each frame. NOT a derivation and not a result:
it only evaluates, step by step, the f . dr steps of Document 15 (g = G m/s^2 with m = M/f; dl = ds/f;
ln(1 + z) = I; f^2 = 1 - L/s).

Run: python -I -B -X utf8 photon_frames_sketch.py        (needs mpmath: pip install mpmath)
Units: L = 1 (L = 2 G M / C^2); lam_inf = 1 is the photon's wavelength as we receive it at infinite distance.
Per frame (the platform where the photon is, clock rate f):
  clock : f                      (that platform's clock against ours)
  ruler : a rod there spans f of area radius (dl = ds / f)
  scale : amounts read there are 1/f of ours: the black hole M/f, the photon E_inf/f
  the photon's ruler (its wavelength there): lam = lam_inf * f
  the black hole's own length there: Lam = L / f           (2 G (M/f) / C^2)
  distance from L along the rulers: ell = L (f/(1 - f^2) + artanh f)
  rulers of the photon back to L, counted one by one (each at its own size): n = integral of dl / lam
       = (s - L + L ln((s - L)/L)) / lam_inf + const: without bound at L
"""
from mpmath import mp, mpf, atanh, log, nstr

mp.dps = 30
L = mpf(1)
lam_inf = mpf(1)


def row(f):
    s = L / (1 - f ** 2)
    lam = lam_inf * f
    Lam = L / f
    ell = L * (f / (1 - f ** 2) + atanh(f))
    return s, lam, Lam, lam * Lam, Lam / lam, ell, ell / lam


print("f (clock)   s/L           photon ruler   BH amount   BH own length  ruler*length  length in rulers  dist from L   dist in rulers")
f = mpf("0.01")
while f < 1:
    s, lam, Lam, prod, ratio, ell, ellr = row(f)
    print("%-10s  %-12s  %-13s  %-10s  %-13s  %-12s  %-16s  %-12s  %s" % (
        nstr(f, 4), nstr(s, 8), nstr(lam, 6), nstr(1 / f, 6), nstr(Lam, 6), nstr(prod, 6), nstr(ratio, 6), nstr(ell, 6), nstr(ellr, 8)))
    f *= 2
print()
print("Near L the photon's distance from L, in its own rulers, is 2 L / lam_inf at every step:", nstr(2 * L / lam_inf, 6))
print()
print("Where the received ruler would pass a largest ruler lam_max (a fixed value kappa = ln(lam_max/lam_0) of the")
print("integral of f . dr), for light sent with ruler lam_0 from a still surface: R = L / (1 - (lam_0/lam_max)^2)")
for ratio in ("0.5", "0.1", "1e-3", "1e-33"):
    r = mpf(ratio)
    print("   lam_0/lam_max = %-6s  kappa = %-10s  R/L = 1 + %s" % (ratio, nstr(-log(r), 8), nstr(1 / (1 - r ** 2) - 1, 8)))
