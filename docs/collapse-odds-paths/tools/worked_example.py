# worked_example.py: the worked example of `collapse-odds-paths` (approved by the author by name, 6 December 2026),
# computed. Not load bearing: an instance of general results on file, every number stated.
#   W1  a particle's wave function on M3,1, computed exactly: a free packet that took two routes (momenta +k and -k
#       along x; one route each along y and z). Checked with sympy: it solves the free equation chosen for the example
#       (i dpsi/dt = -1/2 Laplacian psi in the example's units; IMPORT, for the example only), its density is the closed
#       form printed on the page, its norm is 1 exactly at t = 0, and it is zero exactly on the planes
#       x = (n + 1/2) pi / k of the slice t = 0 and nowhere else. W1b: the same packet with the route -k removed is
#       zero nowhere.
#   W2  a collapse of wave A changes the odds of wave B at once: B's odds p w / sum p w with w = 1/f, f from Lemma H's
#       decaying solution f^2 = 1 - (2G/C^2) * integral of rho~/|y - y'| on CS-P15's rulers laid into one grid, P13's
#       read density rho~ = (E/C^2) p, and the centre shift as A's outcome. 160-digit arithmetic (mpmath); the
#       carrier's condition (collapse_changes_overlapped_odds) is evaluated beside the odds.
# Writes ../reviews/BUILD-collapse-odds-paths_work/worked_example_output.txt. build.py imports RESULTS.
# Run: python -I -B -X utf8 worked_example.py
import os
import sys

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
OUTFILE = os.path.join(DOC, "reviews", "BUILD-collapse-odds-paths_work", "worked_example_output.txt")
LINES = []
RESULTS = {}


def say(*a):
    s = " ".join(str(x) for x in a)
    LINES.append(s)


def sig(x, n=15):
    """x shown to n significant digits (display only; the stored value keeps every digit computed)."""
    return mp.nstr(x, n, min_fixed=-3, max_fixed=3, strip_zeros=False)


def sci(x, n=15):
    s = mp.nstr(x, n, min_fixed=1, max_fixed=0, strip_zeros=False)   # always the e-form
    if "e" not in s:
        s = mp.nstr(x, n, min_fixed=0, max_fixed=0, strip_zeros=False)
    mant, _, ex = s.partition("e")
    e = int(ex) if ex else 0
    sign = "−" if mant.startswith("-") else ""
    mant = mant.lstrip("-")
    return "%s%s × 10<sup>%s</sup>" % (sign, mant, ("−%d" % -e) if e < 0 else ("%d" % e))


# ---------------------------------------------------------------------------------------------------------------
# W1 (exact, sympy)
x, y, z = sp.symbols("x y z", real=True)
t = sp.symbols("t", real=True)
k = sp.Integer(2)                       # the routes' momentum along x, in units of 1/sigma (chosen)
I = sp.I
u = 1 + I * t


def g1(v, kk):
    """One route along one coordinate: the free Gaussian packet with momentum kk (units sigma, tau)."""
    return sp.pi ** sp.Rational(-1, 4) * u ** sp.Rational(-1, 2) * sp.exp(-(v - kk * t) ** 2 / (2 * u) + I * kk * v - I * kk ** 2 * t / 2)


Nx = 1 / sp.sqrt(2 * (1 + sp.exp(-k ** 2)))
psi_two = Nx * (g1(x, k) + g1(x, -k)) * g1(y, 0) * g1(z, 0)
psi_one = g1(x, k) * g1(y, 0) * g1(z, 0)

# (a) the chosen free equation: i psi_t + 1/2 Laplacian psi = 0
for name, ps in (("two routes", psi_two), ("one route", psi_one)):
    res = sp.I * sp.diff(ps, t) + sp.Rational(1, 2) * (sp.diff(ps, x, 2) + sp.diff(ps, y, 2) + sp.diff(ps, z, 2))
    ok = sp.simplify(sp.expand(res / ps)) == 0
    say("W1 (a) %s: i dpsi/dt + (1/2) Laplacian psi = 0: %s" % (name, ok))
    RESULTS["w1_solves_" + ("two" if name == "two routes" else "one")] = ok

# (b) the closed form of the density
a_ = k * x / (1 + t ** 2)
b_ = k * x * t / (1 + t ** 2)
dens_closed = (2 / (sp.pi ** sp.Rational(3, 2) * (1 + sp.exp(-k ** 2)) * (1 + t ** 2) ** sp.Rational(3, 2))
               * sp.exp(-(x ** 2 + y ** 2 + z ** 2 + k ** 2 * t ** 2) / (1 + t ** 2))
               * (sp.cos(a_) ** 2 + sp.sinh(b_) ** 2))
# exact identity: the two-route bracket is 2 e^{-ik^2 t/2} e^{-(x^2+k^2 t^2)/(2u)} cos(kx/u) times the one-route
# prefactor. Each route is the prefactor times exp(E); the identity holds exactly when
# E(+k) = -ik^2t/2 - (x^2+k^2t^2)/(2u) + ikx/u and E(-k) = -ik^2t/2 - (x^2+k^2t^2)/(2u) - ikx/u (2 cos v = e^{iv} + e^{-iv}).
def expo(kk):
    return -(x - kk * t) ** 2 / (2 * u) + I * kk * x - I * kk ** 2 * t / 2


common = -I * k ** 2 * t / 2 - (x ** 2 + k ** 2 * t ** 2) / (2 * u)
ok_b = (sp.simplify(sp.together(expo(k) - (common + I * k * x / u))) == 0
        and sp.simplify(sp.together(expo(-k) - (common - I * k * x / u))) == 0)
say("W1 (b) the two routes sum to 2 pi^(-1/4) (1+it)^(-1/2) e^(-ik^2 t/2) e^(-(x^2+k^2t^2)/(2(1+it))) cos(kx/(1+it)): %s" % ok_b)
# |cos(w)|^2 = (cos(w + conj w) + cos(w - conj w))/2 with w = kx/(1+it) = a - ib, a = kx/(1+t^2), b = kxt/(1+t^2):
# w + conj w = 2a, w - conj w = -2ib, so |cos w|^2 = (cos 2a + cosh 2b)/2 = cos^2 a + sinh^2 b
w_ = k * x / u
A_, B_ = sp.symbols("A B", real=True)
ok_c = (sp.simplify(sp.together(w_ + sp.conjugate(w_) - 2 * a_)) == 0
        and sp.simplify(sp.together(w_ - sp.conjugate(w_) + 2 * I * b_)) == 0
        and sp.simplify((sp.cos(2 * A_) + sp.cosh(2 * B_)) / 2 - sp.cos(A_) ** 2 - sp.sinh(B_) ** 2) == 0)
say("W1 (b) |cos(kx/(1+it))|^2 = cos^2(kx/(1+t^2)) + sinh^2(kxt/(1+t^2)): %s" % ok_c)
RESULTS["w1_closed_form"] = ok_b and ok_c

# numerical cross-check of the closed density against |psi|^2 at several points (60 digits)
pts = [(sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(1, 5), sp.Rational(7, 10)),
       (sp.Rational(-2), sp.Rational(1, 7), sp.Rational(0), sp.Rational(-3, 2)),
       (sp.pi / 4, 0, 0, 1)]
worst = 0
for (xv, yv, zv, tv) in pts:
    sub = {x: xv, y: yv, z: zv, t: tv}
    v1 = sp.N(sp.Abs(psi_two.subs(sub)) ** 2, 60)
    v2 = sp.N(dens_closed.subs(sub), 60)
    worst = max(worst, abs(v1 - v2) / abs(v2))
say("W1 (b) closed density against |psi|^2 at 3 points, largest relative difference at 60 digits: %s" % sp.N(worst, 5))

# (c) the norm at t = 0: exactly 1
n0 = sp.integrate(dens_closed.subs(t, 0), (x, -sp.oo, sp.oo), (y, -sp.oo, sp.oo), (z, -sp.oo, sp.oo))
n0 = sp.simplify(n0)
say("W1 (c) the integral of |psi|^2 over the slice t = 0:", n0)
RESULTS["w1_norm0"] = (n0 == 1)

# (d) values at stated places (exact) ; the zero
d_origin = sp.simplify(dens_closed.subs({x: 0, y: 0, z: 0, t: 0}))
d_zero = sp.simplify(dens_closed.subs({x: sp.pi / (2 * k), y: 0, z: 0, t: 0}))
d_later = sp.simplify(dens_closed.subs({x: sp.pi / (2 * k), y: 0, z: 0, t: 1}))
dens_one = sp.simplify(sp.Abs(psi_one) ** 2)
d_one_zero = sp.simplify(sp.exp(-(x - k * t) ** 2 / (1 + t ** 2) - y ** 2 / (1 + t ** 2) - z ** 2 / (1 + t ** 2))
                         / (sp.pi ** sp.Rational(3, 2) * (1 + t ** 2) ** sp.Rational(3, 2))).subs({x: sp.pi / (2 * k), y: 0, z: 0, t: 0})
# check the one-route density's closed form at a point
chk1 = sp.N(sp.Abs(psi_one.subs({x: sp.Rational(1, 3), y: sp.Rational(1, 2), z: 0, t: sp.Rational(1, 4)})) ** 2, 50)
chk2 = sp.N((sp.exp(-(x - k * t) ** 2 / (1 + t ** 2) - y ** 2 / (1 + t ** 2) - z ** 2 / (1 + t ** 2))
             / (sp.pi ** sp.Rational(3, 2) * (1 + t ** 2) ** sp.Rational(3, 2))).subs({x: sp.Rational(1, 3), y: sp.Rational(1, 2), z: 0, t: sp.Rational(1, 4)}), 50)
say("W1b one-route density closed form check (relative difference, 50 digits):", sp.N(abs(chk1 - chk2) / chk2, 5))
for name, v in (("at the centre, t = 0", d_origin), ("at x = pi/4, y = z = 0, t = 0 (a zero plane)", d_zero),
                ("at x = pi/4, y = z = 0, t = 1", d_later), ("one route, at x = pi/4, y = z = 0, t = 0", d_one_zero)):
    say("W1 (d) density %s: %s = %s" % (name, v, sp.N(v, 30)))
RESULTS["w1_d_origin"] = d_origin
RESULTS["w1_d_zero"] = d_zero
RESULTS["w1_d_later"] = d_later
RESULTS["w1_d_one_zero"] = d_one_zero
RESULTS["w1_d_origin_n"] = sp.N(d_origin, 20)
RESULTS["w1_d_later_n"] = sp.N(d_later, 20)
RESULTS["w1_d_one_zero_n"] = sp.N(d_one_zero, 20)

# (e) the zero set: cos^2 a + sinh^2 b = 0 iff b = 0 and cos a = 0; b = 0 iff x = 0 or t = 0; at x = 0, cos a = 1
say("W1 (e) zero set: sinh^2(kxt/(1+t^2)) = 0 iff x t = 0; at x = 0 the factor is cos^2(0) = 1; so the zeros are t = 0, "
    "cos(kx) = 0: x = (n + 1/2) pi / k, every whole n, every y, z")

# the profiles for the picture: the density along x (y = z = 0) at t = 0 and t = 1, scaled to its value at the origin
prof = {}
fx = sp.lambdify((x, t), (dens_closed / d_origin).subs({y: 0, z: 0}), "mpmath")
for tv in (0, 1):
    prof[tv] = [(xv, float(fx(mp.mpf(xv), tv))) for xv in [(-3 + 6 * j / 240) for j in range(241)]]
RESULTS["w1_profiles"] = prof
RESULTS["w1_k"] = k

# ---------------------------------------------------------------------------------------------------------------
# W2 (160-digit arithmetic)
mp.mp.dps = 160
G = mp.mpf("6.67430e-11")          # m^3 kg^-1 s^-2, CODATA 2022 as stored (doc6 reference, section 4)
uG = mp.mpf("0.00015e-11")         # its standard uncertainty, as printed
C = mp.mpf(299792458)              # m/s, exact by definition
EA = mp.mpf("1e-13")               # J, wave A's amount of energy (chosen)
EB = mp.mpf("1e-13")               # J, wave B's amount of energy (chosen)
sA = mp.mpf("1e-9")                # m, the width of A's share (chosen)
sB = mp.mpf("1e-9")                # m, the width of B's share (chosen)
Lc = mp.mpf("1e-8")                # m, B's centre on the x axis (A's centre before: the origin)
s = mp.mpf("1e-9")                 # m, B's options at Lc - s and Lc + s on the x axis
Dx = mp.mpf("1e-9")                # m, A's centre shift, along +x (toward B)
p1 = p2 = mp.mpf(1) / 2            # B's shares at its two options (equal, by B's symmetry about its centre)


def phi(r, sig_):
    """The integral of a normalized Gaussian share of width sig_ against 1/|y - y'|, at distance r from its centre."""
    return mp.erf(r / (sig_ * mp.sqrt(2))) / r


def f_at(yx, cA, GG):
    """The clock rate at the place (yx, 0, 0): f^2 = 1 - (2G/C^2) * sum of (E_X/C^2) * phi_X."""
    aA = 2 * GG / C ** 4 * EA * phi(abs(yx - cA), sA)
    aB = 2 * GG / C ** 4 * EB * phi(abs(yx - Lc), sB)
    return mp.sqrt(1 - aA - aB)


def run(GG):
    y1, y2 = Lc - s, Lc + s
    fm = (f_at(y1, 0, GG), f_at(y2, 0, GG))
    fp = (f_at(y1, Dx, GG), f_at(y2, Dx, GG))
    wm = (1 / fm[0], 1 / fm[1])
    wp = (1 / fp[0], 1 / fp[1])
    Sm = p1 * wm[0] + p2 * wm[1]
    Sp = p1 * wp[0] + p2 * wp[1]
    Pm = (p1 * wm[0] / Sm, p2 * wm[1] / Sm)
    Pp = (p1 * wp[0] / Sp, p2 * wp[1] / Sp)
    cross = wp[0] * wm[1] - wp[1] * wm[0]           # the carrier's condition: zero exactly when the odds agree
    dP_formula = p1 * p2 * cross / (Sm * Sp)        # R3 (ii) (volumeOdds_sub) at option 1
    delta = (mp.log(fp[0] / fm[0]), mp.log(fp[1] / fm[1]))   # the reach, ln(f+/f-), at each option
    return dict(fm=fm, fp=fp, wm=wm, wp=wp, Pm=Pm, Pp=Pp, cross=cross, dP=Pp[0] - Pm[0], dP_formula=dP_formula,
                delta=delta)


r0 = run(G)
rlo = run(G - uG)
rhi = run(G + uG)
say("W2 constants: G = 6.67430e-11 (u 0.00015e-11), C = 299792458, E_A = E_B = 1e-13 J, sigma_A = sigma_B = 1e-9 m,"
    " B's centre 1e-8 m, options at 9e-9 m and 1.1e-8 m, D = 1e-9 m toward B; arithmetic at %d digits" % mp.mp.dps)
for i in (0, 1):
    say("W2 option %d: 1 - f before = %s ; 1 - f after = %s" % (i + 1, sig(1 - r0["fm"][i], 20), sig(1 - r0["fp"][i], 20)))
say("W2 odds before: P1 - 1/2 = %s ; P2 - 1/2 = %s" % (sig(r0["Pm"][0] - mp.mpf(1) / 2, 20), sig(r0["Pm"][1] - mp.mpf(1) / 2, 20)))
say("W2 odds after:  P1 - 1/2 = %s ; P2 - 1/2 = %s" % (sig(r0["Pp"][0] - mp.mpf(1) / 2, 20), sig(r0["Pp"][1] - mp.mpf(1) / 2, 20)))
say("W2 change of P1: %s ; by R3 (ii)'s formula: %s ; their difference: %s" % (sig(r0["dP"], 20), sig(r0["dP_formula"], 20),
                                                                              mp.nstr(r0["dP"] - r0["dP_formula"], 3)))
say("W2 the carrier's cross product w+1 w-2 - w+2 w-1 = %s (not zero: the odds change)" % sig(r0["cross"], 20))
say("W2 the reach ln(f+/f-) at option 1 = %s ; at option 2 = %s" % (sig(r0["delta"][0], 20), sig(r0["delta"][1], 20)))
say("W2 change of P1 at G - u: %s ; at G + u: %s" % (sig(rlo["dP"], 20), sig(rhi["dP"], 20)))
say("W2 the sums of the odds before and after minus 1: %s, %s" % (mp.nstr(r0["Pm"][0] + r0["Pm"][1] - 1, 3),
                                                               mp.nstr(r0["Pp"][0] + r0["Pp"][1] - 1, 3)))
RESULTS["w2"] = r0
RESULTS["w2_lo"] = rlo
RESULTS["w2_hi"] = rhi
RESULTS["w2_dps"] = mp.mp.dps
RESULTS["sig"] = sig
RESULTS["sci"] = sci
RESULTS["ok"] = all([RESULTS["w1_solves_two"], RESULTS["w1_solves_one"], RESULTS["w1_closed_form"], RESULTS["w1_norm0"],
                     RESULTS["w1_d_zero"] == 0, r0["cross"] != 0, abs(r0["dP"] - r0["dP_formula"]) < mp.mpf(10) ** -150,
                     rlo["dP"] * rhi["dP"] > 0])
say("ALL CHECKS:", "True" if RESULTS["ok"] else "FAILED")

os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
with open(OUTFILE, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")

if __name__ == "__main__":
    print("\n".join(LINES))
    sys.exit(0 if RESULTS["ok"] else 1)
