"""What we don't understand yet: the few numbers this page states that are not printed on an earlier page.

Run:  python -I -B -X utf8 numbers.py        (needs mpmath)

Every input is a published value, named with its source:
  G M_sun = 1.3271244e20 m^3 s^-2, C = 299792458 m/s, 4U 1820-30: 1.58 solar amounts, 9.11 km;
  EXO 0748-676: 1.78 solar amounts, 13.7 km (Document 15, fdr_redshift_steps.py, the same inputs).
The clock rate of a still, round body (Document 15): f^2 = 1 - L/s, L = 2 G M / C^2, s the area radius.

It prints:
 1. L and 1.5 L for 4U 1820-30, and its surface R in units of L (is the sphere at 1.5 L inside the star?);
 2. the redshift read at infinite distance of light leaving a still surface at s = 1.5 L: 1 + z = 1/f = sqrt(3);
 3. the same for EXO 0748-676 (L, 1.5 L, R/L);
 4. the share of each star's printed amount that our line needs on top (from Document 15's two closed forms:
    the amount at which (1 - L/R)^(-1/2) equals the observed 1 + z, with R the printed radius), to check the
    29.24 % and 17.62 % that Document 15's hidden_light_output.txt prints.
Numbers are carried at 50 digits; display rounding is said where it is made.
"""
from mpmath import mp, mpf, sqrt, nstr

mp.dps = 50
GM_SUN = mpf("1.3271244e20")
C = mpf(299792458)


def L_km(m_solar):
    return 2 * GM_SUN * m_solar / C ** 2 / 1000


def main():
    stars = [("4U 1820-30", mpf("1.58"), mpf("9.11"), mpf("0.72")),
             ("EXO 0748-676", mpf("1.78"), mpf("13.7"), mpf("0.35"))]
    for name, m, r, z_obs in stars:
        L = L_km(m)
        print("%s: L = %s km; 1.5 L = %s km; surface R = %s km = %s L (15 digits shown)"
              % (name, nstr(L, 15), nstr(L * 3 / 2, 15), nstr(r, 6), nstr(r / L, 15)))
        print("   is the sphere at 1.5 L inside the star? %s" % (L * 3 / 2 < r))
        # amount needed: (1 - L'/R)^(-1/2) = 1 + z_obs  =>  L' = R (1 - (1 + z_obs)^-2)
        L_need = r * (1 - 1 / (1 + z_obs) ** 2)
        m_need = m * L_need / L
        print("   amount our line needs for 1 + z = %s: %s solar amounts, %s %% more than printed (15 digits shown)"
              % (nstr(1 + z_obs, 4), nstr(m_need, 15), nstr((m_need / m - 1) * 100, 15)))
    f15 = sqrt(1 - mpf(1) / (mpf(3) / 2))
    print("light leaving a still surface at s = 1.5 L: f = %s, 1 + z = 1/f = %s; sqrt(3) = %s (40 digits shown)"
          % (nstr(f15, 40), nstr(1 / f15, 40), nstr(sqrt(3), 40)))
    assert abs(1 / f15 - sqrt(3)) < mpf(10) ** -45


if __name__ == "__main__":
    main()
