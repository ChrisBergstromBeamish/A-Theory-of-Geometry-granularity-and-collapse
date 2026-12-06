"""CHECK-ODDS: the checker's own recomputation for DERIVE-SQ (ODDS_GENERAL.md, section 5).

Symbolic (sympy): omega'' for B24's dispersion; the 3-coordinate radial inversion constant; the
ratio <r^4>/<r^2>^2 of a Gaussian intensity in d coordinates; the cubic of SQ-D step 4.
High precision (mpmath, 30 digits): the B24-evolved Gaussian's moments computed in k-space by
Plancherel (a method independent of the deriver's r-space quadrature), and its largest intensity.
Double precision with Gauss-Legendre panels (numpy): the plateau (TOY CALCULATION only).
The REG0 counterexample class (P4 of CheckOddsProbes.lean), illustrated on two intensities.

Units for the toy parts only: C = 1, omega0 = 1, as in the deriver's check, so outputs compare.
Run:  python -I -B -X utf8 check_sq_numerics.py
"""
import numpy as np
import mpmath as mp
import sympy as sp

mp.mp.dps = 30


def header(s):
    print("\n== " + s)


# ------------------------------------------------------------------ symbolic
def symbolic():
    header("symbolic")
    k, C, w0, r, s = sp.symbols("k C omega0 r s", positive=True)
    om = sp.sqrt(C ** 2 * k ** 2 + w0 ** 2)
    print("omega'' == C^2 omega0^2 / omega^3:", sp.simplify(sp.diff(om, k, 2) - C ** 2 * w0 ** 2 / om ** 3) == 0)
    # radial inversion: F(k) = e^{-k^2/2} (the transform of (2 pi)^{-3/2} e^{-r^2/2});
    # J(r) = int_R k F(k) e^{i k r} dk ; psi(r) = J / (4 pi^2 i r)
    kk = sp.symbols("kk", real=True)
    J = sp.integrate(kk * sp.exp(-kk ** 2 / 2) * sp.exp(sp.I * kk * r), (kk, -sp.oo, sp.oo))
    psi = sp.simplify(J / (4 * sp.pi ** 2 * sp.I * r))
    print("radial inversion gives (2 pi)^{-3/2} e^{-r^2/2}:",
          sp.simplify(psi - (2 * sp.pi) ** sp.Rational(-3, 2) * sp.exp(-r ** 2 / 2)) == 0)
    # Gaussian intensity in d coordinates: <r^4>/<r^2>^2 = (d+2)/d
    ok = True
    for d in range(1, 8):
        m = lambda q: sp.integrate(r ** (q + d - 1) * sp.exp(-r ** 2), (r, 0, sp.oo))
        ok = ok and sp.simplify(m(4) * m(0) / m(2) ** 2 - sp.Rational(d + 2, d)) == 0
    print("Gaussian <r^4>/<r^2>^2 = (d+2)/d for d = 1..7 (5/3 at d = 3):", ok)
    # SQ-D step 4: both totals are cubics in R with leading coefficient (4 pi / 3) * value at the top
    u, R, Gb, b = sp.symbols("u R G_b b", positive=True)
    q = sp.Function("q")   # stands for G(b sigma(u)^2) or b sigma(u)^2 on [0, 1]
    shell = 4 * sp.pi * sp.Integral(q(u) * sp.expand((R + u) ** 2), (u, 0, 1))
    total = sp.Rational(4, 3) * sp.pi * R ** 3 * Gb + shell
    poly = sp.Poly(sp.expand(sp.expand(total).doit()), R)
    print("degree in R:", poly.degree(), "; leading coefficient:", poly.LC())


# ------------------------------------------------------------------ Gaussian, k-space moments
def gaussian_moments(t):
    """psi_hat(k) = F(k) e^{-i omega t}, F = e^{-k^2/2}; moments by Plancherel (common factors cancel)."""
    t = mp.mpf(t)

    def parts(k):
        om = mp.sqrt(k * k + 1)
        om1 = k / om
        om2 = 1 / om ** 3
        F = mp.e ** (-k * k / 2)
        F1 = -k * F
        F2 = (k * k - 1) * F
        ph = mp.expj(-om * t)
        g = F * ph
        g1 = (F1 - 1j * om1 * t * F) * ph
        g2 = (F2 - 2j * om1 * t * F1 - 1j * om2 * t * F - om1 ** 2 * t ** 2 * F) * ph
        return g, g1, g2

    pts = [0, 1, 2, 3, 4, 5, 6, 8, 10, 14]
    n0 = mp.quad(lambda k: abs(parts(k)[0]) ** 2 * k * k, pts)
    n2 = mp.quad(lambda k: abs(parts(k)[1]) ** 2 * k * k, pts)
    n4 = mp.quad(lambda k: abs(parts(k)[2] + 2 * parts(k)[1] / k) ** 2 * k * k if k != 0 else mp.mpf(0), pts)
    return n0, n2, n4


def gaussian_psi(t, r):
    """psi_t(r) for psi_0 = e^{-r^2/2} / pi^{3/4} (normalized): F = (2 pi)^{3/2} pi^{-3/4} e^{-k^2/2}."""
    t, r = mp.mpf(t), mp.mpf(r)
    A = (2 * mp.pi) ** mp.mpf(1.5) * mp.pi ** mp.mpf(-0.75)
    pts = [0, 1, 2, 3, 4, 5, 6, 8, 10, 14]
    if r == 0:
        val = mp.quad(lambda k: A * mp.e ** (-k * k / 2) * mp.expj(-mp.sqrt(k * k + 1) * t) * k * k, pts)
        return val / (2 * mp.pi ** 2)
    val = mp.quad(lambda k: A * mp.e ** (-k * k / 2) * mp.expj(-mp.sqrt(k * k + 1) * t) * k * mp.sin(k * r), pts)
    return val / (2 * mp.pi ** 2 * r)


def gaussian_sup(t):
    if t == 0:
        return 1 / mp.pi ** mp.mpf(1.5)
    rmax = t + 6
    grid = [mp.mpf(i) * mp.mpf("0.1") for i in range(int(rmax * 10) + 1)]
    vals = [abs(gaussian_psi(t, x)) ** 2 for x in grid]
    i = max(range(len(vals)), key=lambda j: vals[j])
    lo = grid[max(i - 1, 0)]
    hi = grid[min(i + 1, len(grid) - 1)]
    f = lambda x: -abs(gaussian_psi(t, x)) ** 2
    # golden-section refinement on [lo, hi]
    gr = (mp.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - gr * (b - a), a + gr * (b - a)
    fc, fd = f(c), f(d)
    for _ in range(60):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = f(d)
    xm = (a + b) / 2
    best = max(-f(xm), vals[i], -f(lo) if lo == 0 else mp.mpf(0))
    return best, xm


def gaussian_block():
    header("Gaussian (width 1), B24 motion, C = 1, omega0 = 1: k-space moments (30 digits)")
    deriver = {2: "1.719631862", 5: "1.336702665", 10: "1.201595534", 20: "1.161198673"}
    for t in [0, 2, 5, 10, 20]:
        n0, n2, n4 = gaussian_moments(t)
        ratio = n4 * n0 / n2 ** 2
        print(f"t = {t}: <r^4>/<r^2>^2 = {mp.nstr(ratio, 15)}   deriver: {deriver.get(t, '5/3 at t = 0')}")
    header("Gaussian largest intensity (30-digit quadrature, golden-section refinement)")
    dsup = {0: "0.1795871045", 2: "0.05506372684", 5: "0.002687676572", 10: "0.0003588376711",
            20: "4.796793251e-05"}
    for t in [0, 2, 5, 10, 20]:
        if t == 0:
            print(f"t = 0: sup n = 1/pi^(3/2) = {mp.nstr(1 / mp.pi ** mp.mpf(1.5), 15)}   deriver: {dsup[0]}")
            continue
        best, xm = gaussian_sup(t)
        print(f"t = {t}: sup n = {mp.nstr(best, 12)} at r = {mp.nstr(xm, 8)}   deriver: {dsup[t]}")


# ------------------------------------------------------------------ plateau (toy)
def smooth_step(u):
    u = np.asarray(u, dtype=float)
    out = np.zeros_like(u)
    out[u <= 0] = 1.0
    mid = (u > 0) & (u < 1)
    a = np.exp(-1.0 / u[mid])
    b = np.exp(-1.0 / (1.0 - u[mid]))
    out[mid] = b / (a + b)
    return out


def gl_nodes(a, b, panels, order=24):
    x, w = np.polynomial.legendre.leggauss(order)
    edges = np.linspace(a, b, panels + 1)
    xs, ws = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        xs.append((hi - lo) / 2 * x + (hi + lo) / 2)
        ws.append((hi - lo) / 2 * w)
    return np.concatenate(xs), np.concatenate(ws)


def plateau_block():
    header("plateau (radius 2, transition 1), B24 motion: Gauss-Legendre panels, double precision (TOY)")
    rq, wr = gl_nodes(0.0, 3.0, 600)
    psi0 = smooth_step(rq - 2.0)
    norm0 = 4 * np.pi * np.sum(wr * psi0 ** 2 * rq ** 2)
    psi0 = psi0 / np.sqrt(norm0)
    # exact-ish norm0 by mpmath for comparison
    sig = lambda u: (mp.mpf(1) if u <= 0 else (mp.mpf(0) if u >= 1 else
                     mp.e ** (-1 / (1 - u)) / (mp.e ** (-1 / u) + mp.e ** (-1 / (1 - u)))))
    n0mp = 4 * mp.pi * (mp.mpf(8) / 3 + mp.quad(lambda u: sig(u) ** 2 * (2 + u) ** 2, [0, mp.mpf(0.5), 1]))
    print("initial norm of the unnormalized plateau: GL", f"{norm0:.15g}", "; mpmath", mp.nstr(n0mp, 15),
          "; deriver 58.86787848")
    for K in (24.0, 60.0, 120.0):
        kq, wk = gl_nodes(1e-12, K, int(K * 25))
        F = np.empty(kq.size)
        for i0 in range(0, kq.size, 500):
            kk = kq[i0:i0 + 500, None]
            F[i0:i0 + 500] = 4 * np.pi / kq[i0:i0 + 500] * np.sum(wr * psi0 * rq * np.sin(kk * rq), axis=1)
        normk = 4 * np.pi * np.sum(wk * F ** 2 * kq ** 2) / (2 * np.pi) ** 3
        print(f"k cut at {K:g}: norm in k-space {normk:.12g} (1 is the full norm)")
    K = 120.0
    kq, wk = gl_nodes(1e-12, K, int(K * 25))
    F = np.empty(kq.size)
    for i0 in range(0, kq.size, 500):
        kk = kq[i0:i0 + 500, None]
        F[i0:i0 + 500] = 4 * np.pi / kq[i0:i0 + 500] * np.sum(wr * psi0 * rq * np.sin(kk * rq), axis=1)
    om = np.sqrt(kq ** 2 + 1.0)
    dsup = {0: "0.01709649089", 2: "0.09243245823", 5: "0.007499999754", 10: "0.0005287643153",
            20: "5.660591494e-05"}
    for t in [0.0, 2.0, 5.0, 10.0, 20.0]:
        rg, wrg = gl_nodes(0.0, t + 8.0, int((t + 8.0) * 40))
        g = F * np.exp(-1j * om * t)
        psi = np.empty(rg.size, dtype=complex)
        for i0 in range(0, rg.size, 400):
            rr = rg[i0:i0 + 400, None]
            psi[i0:i0 + 400] = np.sum(wk * g * kq * np.sin(kq * rr), axis=1) / (2 * np.pi ** 2 * rg[i0:i0 + 400])
        n = np.abs(psi) ** 2
        tot = 4 * np.pi * np.sum(wrg * n * rg ** 2)
        print(f"t = {t:g}: total n {tot:.12g}; sup n on the nodes {n.max():.10g} at r = {rg[n.argmax()]:.4g}"
              f"   deriver sup: {dsup[int(t)]}")


# ------------------------------------------------------------------ the REG0 counterexample (P4)
def reg0_counterexample():
    header("REG0 counterexample class (P4): G(n) = n (2 + sin(2 pi ln n / (3 ln a))), a = 2, dilation by 2^k")
    a = mp.mpf(2)
    P = 3 * mp.log(a)
    G = lambda n: n * (2 + mp.sin(2 * mp.pi * mp.log(n) / P)) if n > 0 else mp.mpf(0)
    # intensity 1: normalized Gaussian n0 = pi^{-3/2} e^{-r^2}; intensity 2: 0.3 e^{-r^2} + ... renormalized
    n_a = lambda r: mp.pi ** mp.mpf(-1.5) * mp.e ** (-r * r)
    def total(nfun, k):
        s = a ** (-3 * k)
        lam = a ** k
        return 4 * mp.pi * mp.quad(lambda r: G(s * nfun(r / lam)) * r * r, [0, 2 * lam, 5 * lam, 12 * lam])
    for k in range(0, 4):
        print(f"k = {k}: total of G(n_k) = {mp.nstr(total(n_a, k), 20)}; total of n_k = "
              f"{mp.nstr(4 * mp.pi * mp.quad(lambda r: a ** (-3 * k) * n_a(r / a ** k) * r * r, [0, 2 * a ** k, 12 * a ** k]), 20)}")
    # the ratio G(n)/n has no limit at 0: values along n = 2^{-3j} * n1 and n = 2^{-3j - 1.5} * n1
    vals = [G(mp.mpf(2) ** (-3 * j) * mp.mpf("0.1")) / (mp.mpf(2) ** (-3 * j) * mp.mpf("0.1")) for j in range(1, 5)]
    vals2 = [G(mp.mpf(2) ** (-3 * j - 1.5) * mp.mpf("0.1")) / (mp.mpf(2) ** (-3 * j - 1.5) * mp.mpf("0.1")) for j in range(1, 5)]
    print("G(n)/n along two sequences to 0:", [mp.nstr(v, 12) for v in vals], [mp.nstr(v, 12) for v in vals2])
    print("G is not V n: G(0.1)/0.1 =", mp.nstr(G(mp.mpf("0.1")) / mp.mpf("0.1"), 15), "; G(0.2)/0.2 =",
          mp.nstr(G(mp.mpf("0.2")) / mp.mpf("0.2"), 15))


if __name__ == "__main__":
    symbolic()
    reg0_counterexample()
    gaussian_block()
    plateau_block()
