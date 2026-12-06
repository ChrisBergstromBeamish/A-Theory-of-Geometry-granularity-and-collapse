"""CHECK-ODDS: the plateau's largest intensity under B24's motion, refined (TOY CALCULATION only).

Same plateau and units as the deriver's check (C = 1, omega0 = 1; radius 2, transition 1). The
transform uses Gauss-Legendre panels with the k cut at 120 (norm in k-space 1 to 12 digits) and at
200 (to see the digits that are stable); the largest intensity is located on a fine scan and refined
on a local grid of 4001 points. Double precision.
Run:  python -I -B -X utf8 check_plateau_refine.py
"""
import numpy as np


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
    xs = [(hi - lo) / 2 * x + (hi + lo) / 2 for lo, hi in zip(edges[:-1], edges[1:])]
    ws = [(hi - lo) / 2 * w for lo, hi in zip(edges[:-1], edges[1:])]
    return np.concatenate(xs), np.concatenate(ws)


rq, wr = gl_nodes(0.0, 3.0, 600)
psi0 = smooth_step(rq - 2.0)
norm0 = 4 * np.pi * np.sum(wr * psi0 ** 2 * rq ** 2)
psi0 = psi0 / np.sqrt(norm0)
print(f"t = 0 exact largest intensity 1/norm0 = {1 / norm0:.12g} (norm0 = {norm0:.15g})")


def spectrum(K):
    kq, wk = gl_nodes(1e-12, K, int(K * 25))
    F = np.empty(kq.size)
    for i0 in range(0, kq.size, 500):
        kk = kq[i0:i0 + 500, None]
        F[i0:i0 + 500] = 4 * np.pi / kq[i0:i0 + 500] * np.sum(wr * psi0 * rq * np.sin(kk * rq), axis=1)
    return kq, wk, F


def psi_at(r, kq, wk, F, t):
    g = F * np.exp(-1j * np.sqrt(kq ** 2 + 1.0) * t)
    out = np.empty(r.size, dtype=complex)
    for i0 in range(0, r.size, 300):
        rr = r[i0:i0 + 300, None]
        small = rr[:, 0] < 1e-9
        val = np.sum(wk * g * kq * np.sin(kq * rr), axis=1) / (2 * np.pi ** 2 * np.where(small, 1.0, rr[:, 0]))
        if small.any():
            val0 = np.sum(wk * g * kq ** 2) / (2 * np.pi ** 2)
            val = np.where(small, val0, val)
        out[i0:i0 + 300] = val
    return out


for K in (120.0, 200.0):
    kq, wk, F = spectrum(K)
    line = [f"k cut {K:g}:"]
    for t in (2.0, 5.0, 10.0, 20.0):
        r = np.linspace(0.0, t + 8.0, int((t + 8.0) * 200) + 1)
        n = np.abs(psi_at(r, kq, wk, F, t)) ** 2
        i = n.argmax()
        lo, hi = max(r[i] - 0.02, 0.0), r[i] + 0.02
        rf = np.linspace(lo, hi, 4001)
        nf = np.abs(psi_at(rf, kq, wk, F, t)) ** 2
        j = nf.argmax()
        line.append(f"t = {t:g}: sup n {nf[j]:.10g} at r = {rf[j]:.6g}")
    print("  ".join(line))
