"""Document 15: the redshift of light from a still surface, calculated step by step by the integral of f . dr.

Run:  python fdr_redshift_steps.py        (needs mpmath: pip install mpmath)

Light leaves the surface of a round, still body and is read at infinite distance. x = L/R, L = 2 G M / C^2.
    ln(1 + z) = I = (1/C^2) * integral, from the surface to infinite distance, of g dl
    g  = G m / s^2   the acceleration that holds a body still at area radius s; m is the amount in the law there
    dl = ds / f      one step outward on the ruler of the place; f = e^(-I) is the clock rate there
In x = L/s:  dI/dx = (m / M) / (2 f),  starting from I = 0 at infinite distance (x = 0).
    ours:      m = M / f   (each observer's law holds the amount as that observer reads it)   dI/dx = e^(2I) / 2
    textbook:  m = M       (Einstein's one fixed number in every observer's law)               dI/dx = e^(I) / 2
    not drawn: m = M / f^2 (the amount read once more in the place's units)                    dI/dx = e^(3I) / 2
The integrals are taken numerically (a Taylor integrator at 50 digits) and set against the closed forms
    ours (1 - x)^(-1/2),  textbook 1 / (1 - x/2),  amount read once more (1 - 3x/2)^(-1/3).
The two stars' x come from their printed amounts and radii (Document 12, section 4.8):
    4U 1820-30:   M = 1.58 solar amounts, R = 9.11 km;   EXO 0748-676: M = 1.78, R = 13.7 km;
    G M_sun = 1.3271244e20 m^3 s^-2, C = 299792458 m s^-1.
"""
from mpmath import mp, mpf, odefun, exp, sqrt, cbrt, nstr

mp.dps = 50
K = 2 * mpf("1.3271244e20") / (1000 * mpf(299792458) ** 2)   # L in km per solar amount
STARS = [("4U 1820-30", mpf("1.58"), mpf("9.11"), "1 + z = 1.72 +/- 0.05 (99.7 %)"),
         ("EXO 0748-676", mpf("1.78"), mpf("13.7"), "z = 0.35 (no uncertainty printed)")]
STEPS = {"ours (m = M/f)": (lambda x, I: exp(2 * I) / 2, lambda x: 1 / sqrt(1 - x)),
         "textbook (m = M)": (lambda x, I: exp(I) / 2, lambda x: 1 / (1 - x / 2)),
         "amount read once more (m = M/f^2), not drawn": (lambda x, I: exp(3 * I) / 2, lambda x: 1 / cbrt(1 - 3 * x / 2))}


def main():
    for name, m, r, observed in STARS:
        x = K * m / r
        print("%s: x = L/R = %s; observed %s" % (name, nstr(x, 15), observed))
        for label, (step, closed) in STEPS.items():
            I = odefun(step, 0, 0)(x)
            z = exp(I) - 1
            zc = closed(x) - 1
            assert abs(z - zc) < mpf(10) ** -30, label
            print("   %-46s I = %s   z = %s   (closed form %s)" % (label, nstr(I, 12), nstr(z, 12), nstr(zc, 12)))
    print("Where the integral has no value: ours at x = 1 (R = L); textbook nowhere for x < 2; "
          "amount read once more at x = 2/3 (R = 1.5 L).")


if __name__ == "__main__":
    main()
