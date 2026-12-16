"""The closed-surface check for the star of X-PSI's shipped example, taken round and still
(the case the NICER calculation uses outside the star).

Run: python -I -B -X utf8 closed_surface_example_star.py  (needs mpmath; output saved beside it)

Inputs (Document 9, 3.7, the example's values as the repository gives them):
  L = 2 x 1.4 x 1476.62512 m = 64602349/15625 m exactly; R = 12 km (the surface's area radius).
Formulas (Document 9, 3.2 (ii); Document 15, path C):
  the clock rate of the observer on a platform at area radius s: f(s)^2 = 1 - L/s;
  per step outward the light gives up the share g dl/C^2 of its energy read on the platform,
  g dl/C^2 = (G M/C^2) ds/(f^2 s^2) = (L/2) ds/(s^2 - L s).
The light's energy read on the platform at s, E(s), is found here by numerical quadrature of
that share from R to s, not from a closed form. The check: f(s) E(s) in A's units is the same
at every step, so the energy inside a closed surface round the star, its light and the
telescope does not change.
"""
from mpmath import mp, mpf, sqrt, quad, exp, inf, nstr

mp.dps = 60

L = mpf(64602349) / 15625          # m, exactly 2 x 1.4 x 1476.62512 m
R = mpf(12000)                     # m


def f(s):
    if s == inf:
        return mpf(1)
    return sqrt(1 - L / s)


def share(s):
    # the share of its energy the light gives up per unit of s, read on the platform there
    return (L / 2) / (s * s - L * s)


def energy_ratio(s):
    # E(s)/E0 by quadrature of the share from R to s
    if s == R:
        return mpf(1)
    return exp(-quad(share, [R, s]))


DOC9_F_R = mpf("0.809601222001712807856077898161")
DOC9_SHIFT = mpf("0.235176001251001546587856312283")

print("L =", nstr(L, 30), "m ; R =", nstr(R, 30), "m ; L/R =", nstr(L / R, 30))
print("f(R) here           :", nstr(f(R), 30))
print("f(R), Document 9 3.7:", nstr(DOC9_F_R, 30), " difference", nstr(f(R) - DOC9_F_R, 5))
print("1/f(R) - 1 here     :", nstr(1 / f(R) - 1, 30), " Document 9:", nstr(DOC9_SHIFT, 30))
print()
print("s/R ; s (km) ; f(s) ; E(s)/E0 (quadrature) ; f(s) E(s)/E0 ; minus f(R)")
for k in [mpf(1), mpf(5) / 4, mpf(3) / 2, mpf(2), mpf(5), mpf(10), inf]:
    s = R * k if k != inf else inf
    e = energy_ratio(s)
    fe = f(s) * e
    skm = nstr(s / 1000, 30) if s != inf else "infinite distance"
    print(nstr(k, 6), ";", skm, ";", nstr(f(s), 30), ";", nstr(e, 30), ";", nstr(fe, 30), ";", nstr(fe - f(R), 5))
