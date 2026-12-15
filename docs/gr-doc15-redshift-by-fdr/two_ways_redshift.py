"""Two ways of calculating the light climbing out from a black hole (the author's msg_2013, 15 December 2026).
A SKETCH, not a result.

Way 1 (Document 15, unchanged): each step's cost dI = g dl / C^2 with
    g = G m / s^2, m = M/f (the amount read at the place), dl = ds/f (the step on the place's ruler),
    s = the distance to the centre as WE read it (area radius).
    -> dI = (L/2) ds / (f^2 s^2); with f = exp(-I) counted from us: f^2 = 1 - x, x = L/s; 1 + z = (1 - x)^(-1/2).
Way 2 (the photon's own frame, updated at every step): every reading taken at the photon's place,
    as on page 3(a): the amount M/f, the step ds/f, AND the distance to the centre s/f.
    -> g = G (M/f) / (s/f)^2 = G M f / s^2; dI = g (ds/f) / C^2 = (L/2) ds / s^2: the f's cancel.
    -> I = x/2; 1 + z = exp(x/2).
Discrete steps: N steps uniform in u = L/s from x0 down to 0.
    Way 2: each step's cost uses only the frame of that step; the energy kept is the product of (1 - c_k).
    Way 1: each step's cost needs f at that place, which is counted from us, so it is stepped from us inward.
Run: python -I -B -X utf8 two_ways_redshift.py   (needs mpmath)
"""
import mpmath as mp

mp.mp.dps = 40


def way1_exact(x):
    return 1 / mp.sqrt(1 - x)


def way2_exact(x):
    return mp.e ** (x / 2)


def way2_steps(x0, n):
    # the photon climbs from u = x0 to u = 0 (u = L/s, L = 1); frame k reads everything at its own place
    kept = mp.mpf(1)
    for k in range(n):
        u_k = x0 * (1 - mp.mpf(k) / n)          # where the step starts (L/s)
        u_n = x0 * (1 - mp.mpf(k + 1) / n)      # where it ends
        s_k = 1 / u_k
        ds = (1 / u_n - s_k) if u_n > 0 else None
        if ds is None:                          # last step goes to infinity: cost (L/2)/s_k exactly in the limit
            c = u_k / 2
        else:
            f = mp.mpf("0.37") + u_k / 7        # ANY clock rate here gives the same cost: f cancels
            g = (mp.mpf(1) / 2) * (1 / f) / (s_k / f) ** 2   # G (M/f) / (s/f)^2 with G M = L/2 = 1/2, C = 1
            c = g * (ds / f)
        kept *= (1 - c)
    return 1 / kept


def way1_steps(x0, n):
    # f must be known at each place, counted from us: step inward from u = 0 to u = x0
    f = mp.mpf(1)
    for k in range(n):
        u_k = x0 * mp.mpf(k) / n
        u_n = x0 * mp.mpf(k + 1) / n
        du = u_n - u_k
        dI = du / (2 * f ** 2)                  # (L/2) ds/(f^2 s^2) = du/(2 f^2), with u = L/s
        f = f * (1 - dI)
    return 1 / f


def edge_where_info_stops(ratio):
    # where the light arrives at our floor: way 1 x = 1 - (1/ratio)^2; way 2 x = 2 ln(ratio)
    return 1 - 1 / ratio ** 2, 2 * mp.log(ratio)


if __name__ == "__main__":
    print("1 + z for light that starts at x = L/s and reaches us")
    print("x        way 1 (1-x)^(-1/2)        way 2 exp(x/2)")
    for x in ["0.1", "0.25", "0.5", "0.75", "0.9", "0.99", "0.999999", "1"]:
        xv = mp.mpf(x)
        w1 = "no limit" if xv == 1 else mp.nstr(way1_exact(xv), 12)
        print("%-9s%-26s%s" % (x, w1, mp.nstr(way2_exact(xv), 12)))
    print()
    print("discrete steps, x0 = 0.5: way 1 exact %s, way 2 exact %s" % (mp.nstr(way1_exact(mp.mpf("0.5")), 12),
                                                                     mp.nstr(way2_exact(mp.mpf("0.5")), 12)))
    for n in [10, 100, 1000, 10000]:
        print("  N = %-6d way 1 %-16s way 2 %s" % (n, mp.nstr(way1_steps(mp.mpf("0.5"), n), 12),
                                                   mp.nstr(way2_steps(mp.mpf("0.5"), n), 12)))
    print()
    # Document 6's example: 2.22324869 MeV gamma (wavelength 5.57671299e-13 m), 51.1 GHz single photons
    q = mp.mpf("51.1e9") * mp.mpf("5.57671299e-13") / mp.mpf("299792458")
    r = 1 / q
    L = mp.mpf("29532.500761")
    x1, x2 = edge_where_info_stops(r)
    print("where information stops reaching us, E_start/E_floor = %s (Document 6's example):" % mp.nstr(r, 9))
    print("  way 1: s = L/x = %s L = %s m" % (mp.nstr(1 / x1, 12), mp.nstr(L / x1, 15)))
    print("  way 2: s = L/x = %s L = %s m  (x = %s)" % (mp.nstr(1 / x2, 12), mp.nstr(L / x2, 12), mp.nstr(x2, 12)))
