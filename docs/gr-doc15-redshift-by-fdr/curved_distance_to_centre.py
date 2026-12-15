# -*- coding: utf-8 -*-
"""The redshift from a still surface with the distance to the centre read along the curved ruler
(the author's msg_2023/msg_2024, 15 December 2026: "Integrate over the curved space, and not flat space" ...
"yes, run it for both stars").

Document 15's step (ours): dI = g dl / C^2, g = G m / s^2, m = M_in / f, dl = ds / f, f = e^(-I) counted from A.
Here s in g is the area radius. This program replaces it by the distance to the centre walked on the curved ruler,
    d(s) = integral from 0 to s of ds'/f(s'),
which passes through the star, so the inside of the star is needed. The inside used (a MODEL, stated):
    uniform amount per volume, the volume taken on the curved ruler, dV = 4 pi s^2 ds / f (main), or flat, dV =
    4 pi s^2 ds (variant); M_in(R) = M, the complete amount; M_in = M outside.
The same law holds inside (each observer's law holds the amount it reads, M_in/f).
Because f is counted from A (outside in) and d from the centre (inside out), the two are solved together by
repetition until f stops changing. A check run with d = s must give Document 15's ours outside: f^2 = 1 - L/s.

Units: lengths in km; L = K M with K = 2 (GM)_sun / (1000 C^2) = 2.95325007610025 km per solar amount.
Run: python -I -B -X utf8 curved_distance_to_centre.py
"""
import numpy as np

K = 2.95325007610025


def cumtrapz(y, x):
    out = np.zeros_like(x)
    out[1:] = np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))
    return out


def grid(R, n_in, n_out, far=1.0e8):
    s_in = np.linspace(0.0, R, n_in)
    s_out = R * np.logspace(0.0, np.log10(far), n_out)[1:]
    return np.concatenate([s_in, s_out])


def solve(M, R, curved_distance, curved_volume, n_in=40001, n_out=200001, rounds=400):
    L = K * M
    s = grid(R, n_in, n_out)
    inside = s <= R
    f = np.ones_like(s)
    for k in range(rounds):
        if curved_distance:
            d = cumtrapz(1.0 / f, s)
        else:
            d = s.copy()
        dv = s ** 2 / f if curved_volume else s ** 2
        V = cumtrapz(dv, s)
        frac = np.where(inside, V / V[inside][-1], 1.0)          # M_in / M
        with np.errstate(divide="ignore", invalid="ignore"):
            integrand = (L / 2.0) * frac / (f * d ** 2) / f      # g/C^2 * (1/f), per ds
        integrand[0] = 0.0                                       # at the centre: M_in ~ s^3, d ~ s, so 0
        cum = cumtrapz(integrand, s)
        tail = (L / 2.0) / d[-1]                                 # beyond the last point: f = 1, M_in = M
        I = (cum[-1] - cum) + tail
        f_new = np.exp(-I)
        change = np.max(np.abs(f_new - f))
        f = 0.5 * f + 0.5 * f_new
        if change < 1e-13:
            break
    iR = np.searchsorted(s, R)
    return {"L": L, "x": L / R, "fR": f[iR], "z": 1.0 / f[iR] - 1.0, "f0": f[0], "dR": (d[iR] if curved_distance else R),
            "rounds": k + 1, "change": change}


STARS = (("4U 1820-30", 1.58, 9.11, "1 + z = 1.72 +/- 0.05"), ("EXO 0748-676", 1.78, 13.7, "z = 0.35"))

if __name__ == "__main__":
    for name, M, R, obs in STARS:
        x = K * M / R
        print("%s: M = %s solar amounts, R = %s km, L = %.9f km, x = L/R = %.12f; observed %s" % (name, M, R, K * M, x, obs))
        print("  Document 15, closed form (area radius): z = %.9f" % ((1 - x) ** -0.5 - 1))
        for label, cd, cv in (("check: area radius (d = s), flat volume", False, False),
                              ("curved distance to the centre, curved volume (main)", True, True),
                              ("curved distance to the centre, flat volume (variant)", True, False)):
            r = solve(M, R, cd, cv)
            print("  %-55s z = %.9f  f(R) = %.9f  f(centre) = %.6f  d(R) = %.6f km (R = %s)  rounds %d, last change %.1e" % (
                label, r["z"], r["fR"], r["f0"], r["dR"], R, r["rounds"], r["change"]))
    # grid check on the main case
    for n_in, n_out in ((20001, 100001), (40001, 200001), (80001, 400001)):
        r = solve(1.58, 9.11, True, True, n_in, n_out)
        print("grid check, 4U 1820-30 main case, %d + %d points: z = %.10f" % (n_in, n_out, r["z"]))
