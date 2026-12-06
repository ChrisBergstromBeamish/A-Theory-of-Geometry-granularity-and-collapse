"""TOY CALCULATION (not load bearing) for DERIVE-SQ in ODDS_GENERAL.md, section 5.8.

This is a toy calculation to help explain the general statements of 5.3 to 5.5. It is not load
bearing and is not required for any proof (PROOF_GATE 5a).

B24's free motion: each Fourier component keeps its size and turns at
omega(k) = sqrt(C^2 k^2 + omega0^2). Radial waves in three distance coordinates.
Units for this calculation only: C = 1, omega0 = 1 (k in omega0/C, t in 1/omega0, r in C/omega0).

It prints, for a smooth compactly supported radial plateau and for a Gaussian:
  - the total  4 pi int n r^2 dr  (kept: the norm),
  - the largest intensity  sup n  and where it is (falls in the end: the dispersion SQ-D uses),
  - the totals of n^alpha for alpha = 1/2, 3/2, 2 (change: only alpha = 1 is kept),
  - the ratio <r^4>/<r^2>^2, which is 5/3 for every Gaussian intensity in three distance
    coordinates: under B24's motion the Gaussian's value leaves 5/3.

Method (edit round of 4 December 2026, correction K13 of CHECK-ODDS): Gauss-Legendre panels in r
and in k, double precision. No division by r: sin(k r)/r is written k sinc(k r/pi), so r = 0 is an
ordinary point. Every quantity is computed at two resolutions:
  A: k cut at 120, panels of width 1/4 in k and in r, the r range to 25 beyond the front;
  B: k cut at 200, panels of width 1/8 in k and in r, the r range to 35 beyond the front.
Each value is printed from B with only the significant digits on which A and B agree (at most
10), and the number of digits is printed beside it: no digit is shown that the grids do not carry.
The largest intensity is found on a scan of step 1/200 and refined by golden-section search.

Run:  python -I -B -X utf8 b24_dispersion_check.py
"""
import math

import numpy as np

C = 1.0
OMEGA0 = 1.0
ORDER = 20


def smooth_step(u):
    """1 for u <= 0, 0 for u >= 1, smooth (C-infinity) in between."""
    u = np.asarray(u, dtype=float)
    out = np.zeros_like(u)
    out[u <= 0] = 1.0
    mid = (u > 0) & (u < 1)
    a = np.exp(-1.0 / u[mid])
    b = np.exp(-1.0 / (1.0 - u[mid]))
    out[mid] = b / (a + b)
    return out


def gl_nodes(lo, hi, width, order=ORDER):
    """Gauss-Legendre nodes and weights on [lo, hi], panels of at most the given width."""
    panels = max(1, int(math.ceil((hi - lo) / width)))
    x, w = np.polynomial.legendre.leggauss(order)
    edges = np.linspace(lo, hi, panels + 1)
    xs = [(b - a) / 2 * x + (b + a) / 2 for a, b in zip(edges[:-1], edges[1:])]
    ws = [(b - a) / 2 * w for a, b in zip(edges[:-1], edges[1:])]
    return np.concatenate(xs), np.concatenate(ws)


def sinc_kr(k, r):
    """sin(k r)/(k r), with the value 1 at k r = 0 (numpy's sinc is sin(pi x)/(pi x))."""
    return np.sinc(np.outer(r, k) / np.pi)


class Wave:
    """A radial wave psi0 (support in [0, r0]) and its motion at one resolution."""

    def __init__(self, profile, r0, kcut, width, margin):
        self.margin = margin
        self.r0 = r0
        rq, wr = gl_nodes(0.0, r0, r0 / 600.0, 24)
        psi0 = profile(rq)
        self.norm0 = 4 * np.pi * np.sum(wr * psi0 ** 2 * rq ** 2)
        psi0 = psi0 / math.sqrt(self.norm0)
        self.kq, self.wk = gl_nodes(0.0, kcut, width)
        self.width = width
        # F(k) = int psi0(x) e^{-i k.x} d^3x = 4 pi int psi0(r) r^2 sinc(k r) dr
        F = np.empty(self.kq.size)
        for i0 in range(0, self.kq.size, 400):
            kk = self.kq[i0:i0 + 400]
            F[i0:i0 + 400] = 4 * np.pi * (sinc_kr(rq, kk) @ (wr * psi0 * rq ** 2))
        self.F = F
        # the norm in k-space: (2 pi)^-3 int |F|^2 d^3k
        self.knorm = np.sum(self.wk * F ** 2 * self.kq ** 2) * 4 * np.pi / (2 * np.pi) ** 3

    def psi(self, r, t):
        """psi_t(r) = (1/(2 pi^2)) int F(k) e^{-i omega t} k^2 sinc(k r) dk."""
        g = self.wk * self.F * self.kq ** 2 * np.exp(-1j * np.sqrt(C ** 2 * self.kq ** 2 + OMEGA0 ** 2) * t)
        r = np.atleast_1d(np.asarray(r, dtype=float))
        out = np.empty(r.size, dtype=complex)
        for i0 in range(0, r.size, 200):
            out[i0:i0 + 200] = sinc_kr(self.kq, r[i0:i0 + 200]) @ g / (2 * np.pi ** 2)
        return out

    def n(self, r, t):
        return np.abs(self.psi(r, t)) ** 2

    def quantities(self, t):
        rmax = self.r0 + C * t + self.margin
        rq, wr = gl_nodes(0.0, rmax, self.width)
        n = self.n(rq, t)
        shell = 4 * np.pi * wr * rq ** 2
        tot = np.sum(shell * n)
        m2 = np.sum(shell * n * rq ** 2) / tot
        m4 = np.sum(shell * n * rq ** 4) / tot
        # largest intensity: scan, then golden-section search around the best scan point
        rs = np.arange(0.0, self.r0 + C * t + 5.0, 1.0 / 200.0)
        ns = self.n(rs, t)
        i = int(ns.argmax())
        lo, hi = max(rs[i] - 1.0 / 200.0, 0.0), rs[i] + 1.0 / 200.0
        f = lambda x: self.n([x], t)[0]
        g = (math.sqrt(5.0) - 1.0) / 2.0
        a, b = lo, hi
        c, d = b - g * (b - a), a + g * (b - a)
        fc, fd = f(c), f(d)
        for _ in range(80):
            if fc > fd:
                b, d, fd = d, c, fc
                c = b - g * (b - a)
                fc = f(c)
            else:
                a, c, fc = c, d, fd
                d = a + g * (b - a)
                fd = f(d)
        xbest = max([(f(lo), lo), (fc, c), (fd, d)], key=lambda z: z[0])
        return {
            "total n": tot,
            "sup n": xbest[0],
            "at r": xbest[1],
            "total n^(1/2)": np.sum(shell * np.sqrt(n)),
            "total n^(3/2)": np.sum(shell * n ** 1.5),
            "total n^2": np.sum(shell * n ** 2),
            "<r^4>/<r^2>^2": m4 / m2 ** 2,
        }


def agreed_place(va, vb, cap=6):
    """A place r: vb with only the decimals on which va and vb agree (at most cap)."""
    diff = abs(va - vb)
    nd = cap if diff == 0 else max(-1, min(cap, int(math.floor(-math.log10(diff)))))
    if nd < 0:
        return f"(not stable: A {va:.3g}, B {vb:.3g})"
    return f"{vb:.{nd}f} ({nd} decimals)"


def agreed(va, vb, cap=10):
    """vb with only the significant digits on which va and vb agree (at most cap)."""
    if va == vb:
        nd = cap
    elif vb == 0:
        return f"(no digit stable: A {va:.3g}, B 0)"
    else:
        rel = abs(va - vb) / abs(vb)
        nd = int(math.floor(-math.log10(rel))) if rel > 0 else cap
        nd = max(0, min(cap, nd))
    if nd == 0:
        return f"(no digit stable: A {va:.3g}, B {vb:.3g})"
    return f"{vb:.{nd}g} ({nd} digits)"


def run(name, profile, r0):
    A = Wave(profile, r0, 120.0, 0.25, 25.0)
    B = Wave(profile, r0, 200.0, 0.125, 35.0)
    print(f"\n{name}")
    print(f"  norm of the profile before scaling: {agreed(A.norm0, B.norm0, 15)}")
    print(f"  norm in k-space after scaling (the part the k cut keeps): A {A.knorm:.15g}, B {B.knorm:.15g}")
    print(f"  largest intensity at t = 0, exact (the profile's largest value is 1, so it is 1/norm): "
          f"{agreed(1.0 / A.norm0, 1.0 / B.norm0)}")
    for t in (0.0, 2.0, 5.0, 10.0, 20.0):
        qa, qb = A.quantities(t), B.quantities(t)
        cells = []
        for key in ("total n", "sup n", "at r", "total n^(1/2)", "total n^(3/2)", "total n^2",
                    "<r^4>/<r^2>^2"):
            if key == "at r":
                cells.append(f"at r {agreed_place(qa[key], qb[key])}")
            else:
                cells.append(f"{key} {agreed(qa[key], qb[key])}")
        print(f"  t = {t:g}: " + "; ".join(cells))


def main():
    run("plateau (radius 2, transition 1)", lambda r: smooth_step(r - 2.0), 3.0)
    run("Gaussian (width 1)", lambda r: np.exp(-r ** 2 / 2.0), 12.0)
    print("\n5/3 =", f"{5/3:.10g}", "(the value of <r^4>/<r^2>^2 for every Gaussian intensity, 10 digits)")
    print("1/pi^(3/2) =", f"{math.pi ** -1.5:.15g}", "(the Gaussian's largest intensity at t = 0, exact)")


if __name__ == "__main__":
    main()
