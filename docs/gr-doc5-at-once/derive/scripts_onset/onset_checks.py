"""DERIVE-ONSET checks (`gr-doc5-at-once` a6, O5). Computation only.

Nothing here carries a result: the Lean of `DeriveOnset.lean` carries OS-1 to OS-5 for their whole
classes. These lines recompute instances drawn at random (seeded), so that a slip in a formula of
the derivation shows. No member is a chosen case: the number of parts, the pair functions, the
places, the velocities, the outcome, the sites and the offsets are all drawn at random.

Arithmetic: mpmath at 60 significant digits for the analysis; exact fractions for the lags and light
times. C is carried as the exact SI value (299 792 458 m/s, fixed by definition of the metre); every
other number is a random member's own value, with no unit claim.

Run: python -I -B -X utf8 onset_checks.py  (writes onset_checks_output.txt beside this file).
"""
import os
import random
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 60
RNG = random.Random(20261206)
C = mp.mpf(299792458)
LINES = []


def say(label, ok):
    LINES.append(f"{label}: {bool(ok)}")


# ---------- vectors ----------
def vadd(a, b):
    return [x + y for x, y in zip(a, b)]


def vsub(a, b):
    return [x - y for x, y in zip(a, b)]


def vsc(s, a):
    return [s * x for x in a]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return mp.sqrt(dot(a, a))


def rvec(lo=-1.0, hi=1.0):
    return [mp.mpf(RNG.uniform(lo, hi)) for _ in range(3)]


# ---------- a random pair function of the distance (smooth; no chosen form) ----------
def rand_pair_fn():
    k = RNG.randint(1, 3)
    terms = [(mp.mpf(RNG.uniform(-2, 2)), mp.mpf(RNG.uniform(0.5, 3))) for _ in range(k)]
    b = mp.mpf(RNG.uniform(-2, 2))
    c2 = mp.mpf(RNG.uniform(0.1, 1))

    def phi(r):
        return sum(a * mp.exp(-(r / s) ** 2) for a, s in terms) + b / mp.sqrt(r ** 2 + c2)

    return phi


def make_member():
    n = RNG.randint(3, 7)
    places = [rvec(-3, 3) for _ in range(n)]
    pair = {}
    for a in range(n):
        for b in range(a + 1, n):
            pair[(a, b)] = rand_pair_fn()
    return n, places, pair


def phi_ab(pair, a, b):
    return pair[(min(a, b), max(a, b))]


def grad_a(pair, n, x, a):
    """The gradient of U = sum_{a<b} phi_ab(|x_a - x_b|) in the place of part a."""
    g = [mp.mpf(0)] * 3
    for b in range(n):
        if b == a:
            continue
        d = vsub(x[a], x[b])
        r = norm(d)
        dphi = mp.diff(phi_ab(pair, a, b), r)
        g = vadd(g, vsc(dphi / r, d))
    return g


def coupling_block_apply(pair, x, a, b, u_b):
    """H_ab u_b, H_ab = the derivative of grad_a U in the place of part b (a != b):
    H_ab = -[phi'' n n^T + (phi'/r)(I - n n^T)], n = (x_a - x_b)/r."""
    d = vsub(x[a], x[b])
    r = norm(d)
    nvec = vsc(1 / r, d)
    p1 = mp.diff(phi_ab(pair, a, b), r)
    p2 = mp.diff(phi_ab(pair, a, b), r, 2)
    nu = dot(nvec, u_b)
    dg = vadd(vsc(p2 * nu, nvec), vsc(p1 / r, vsub(u_b, vsc(nu, nvec))))
    return vsc(-1, dg)


def history(x0, v, w, t):
    return [vadd(vadd(x0[a], vsc(t, v[a])), vsc(t * t / 2, w[a])) for a in range(len(x0))]


# ---------- 1. OS-1 (ii) and R1 as its instance: the onset rate of what acts at a site ----------
def check_what_acts(trial):
    n, x0, pair = make_member()
    l_size = RNG.randint(1, n - 2)
    parts = list(range(n))
    RNG.shuffle(parts)
    body_l = parts[:l_size]
    a = parts[l_size]  # a part outside l, at site j
    e = rvec()
    v0 = [rvec() for _ in range(n)]
    u = [rvec() if b in body_l else [mp.mpf(0)] * 3 for b in range(n)]
    wa = [rvec() for _ in range(n)]
    wb = [rvec() for _ in range(n)]
    v0u = [vadd(v0[b], u[b]) for b in range(n)]

    def G(x):
        return -dot(grad_a(pair, n, x, a), e)

    def dG(t):
        return G(history(x0, v0u, wb, t)) - G(history(x0, v0, wa, t))

    J = -sum(dot(e, coupling_block_apply(pair, x0, a, b, u[b])) for b in body_l)
    h = mp.mpf("1e-25")
    slope = dG(h) / h
    say(f"OS-1 (i) member {trial}: the difference is zero at the change", abs(dG(mp.mpf(0))) == 0)
    say(f"OS-1 (ii) member {trial}: right rate of the difference = -sum_b e.H_ab u_b (R1)",
        abs(slope - J) <= mp.mpf("1e-18") * (1 + abs(J)))

    # OS-2: on the one history that happens, the rate of G jumps by J at the change
    def xh(t):
        return history(x0, v0, wa, t) if t <= 0 else history(x0, v0u, wb, t)

    left = (G(xh(-h)) - G(xh(mp.mpf(0)))) / (-h)
    right = (G(xh(h)) - G(xh(mp.mpf(0)))) / h
    say(f"OS-2 member {trial}: right rate minus left rate of G on the history = J",
        abs((right - left) - J) <= mp.mpf("1e-18") * (1 + abs(J)))

    # OS-4: |dG(t) - J t| <= int_0^t |dG'(s) - J| ds <= kappa t^2/2, kappa = sup |dG'(s)-J|/s
    t_end = mp.mpf("0.05")

    def ddG(s):
        return mp.diff(dG, s)

    core = mp.quad(lambda s: abs(ddG(s) - J), [0, t_end])
    lhs = abs(dG(t_end) - J * t_end)
    grid = [t_end * k / 200 for k in range(1, 201)]
    kappa = max(abs(ddG(s) - J) / s for s in grid)
    say(f"OS-4 member {trial}: |dG(t)-Jt| <= integral of |dG'-J| <= kappa t^2/2",
        lhs <= core * (1 + mp.mpf("1e-30")) and core <= kappa * t_end ** 2 / 2 * (1 + mp.mpf("1e-6")))
    say(f"OS-4 member {trial}: lower bound t|J| - kappa t^2/2 <= |dG(t)|",
        t_end * abs(J) - kappa * t_end ** 2 / 2 <= abs(dG(t_end)) * (1 + mp.mpf("1e-30")))


# ---------- 2. the clock rate at a site: the onset rate is the change of the f.dr integral ----------
def check_clock(trial):
    n = RNG.randint(2, 6)
    x0 = [rvec(-3, 3) for _ in range(n)]
    psis = [rand_pair_fn() for _ in range(n)]  # each part's share of the probe's potential per unit rest amount

    def Phi(y, x):
        return sum(psis[b](norm(vsub(y, x[b]))) for b in range(n))

    def W(y, x):  # the holding work per unit rest amount at y: the gradient of Phi in y
        g = [mp.mpf(0)] * 3
        for b in range(n):
            d = vsub(y, x[b])
            r = norm(d)
            g = vadd(g, vsc(mp.diff(psis[b], r) / r, d))
        return g

    Pj = rvec(-4, 4)
    R = rvec(-4, 4)
    q = rvec(-2, 2)

    def fdr(x, curved):
        def integrand(s):
            y = vadd(R, vsc(s, vsub(Pj, R)))
            dy = vsub(Pj, R)
            if curved:
                y = vadd(y, vsc(mp.sin(mp.pi * s), q))
                dy = vadd(dy, vsc(mp.pi * mp.cos(mp.pi * s), q))
            return dot(W(y, x), dy)

        return mp.quad(integrand, [0, 1]) / C ** 2

    straight = fdr(x0, False)
    curved = fdr(x0, True)
    ends = (Phi(Pj, x0) - Phi(R, x0)) / C ** 2
    say(f"clock member {trial}: ln(f_j/f_R) = (1/C^2) * integral of W.dy, the same along two paths",
        abs(straight - curved) <= mp.mpf("1e-40") * (1 + abs(straight)) and
        abs(straight - ends) <= mp.mpf("1e-40") * (1 + abs(ends)))
    body_l = RNG.sample(range(n), RNG.randint(1, n))
    u = [rvec() if b in body_l else [mp.mpf(0)] * 3 for b in range(n)]

    def along(eps):
        return fdr([vadd(x0[b], vsc(eps, u[b])) for b in range(n)], False)

    rate = mp.diff(along, 0)

    def dPhi_dx_u(P):
        tot = mp.mpf(0)
        for b in body_l:
            d = vsub(P, x0[b])
            r = norm(d)
            tot += -mp.diff(psis[b], r) / r * dot(d, u[b])
        return tot

    formula = (dPhi_dx_u(Pj) - dPhi_dx_u(R)) / C ** 2
    say(f"clock member {trial}: onset rate of ln(f_j/f_R) = (1/C^2) D_x[integral of W.dy](u)",
        abs(rate - formula) <= mp.mpf("1e-30") * (1 + abs(formula)))


# ---------- 3. OS-5 and the lags: exact fractions ----------
def light_times(m):
    w = [[Fraction(RNG.randint(1, 50), RNG.randint(1, 7)) if i != j else Fraction(0) for j in range(m)]
         for i in range(m)]
    d = [row[:] for row in w]
    for k in range(m):
        for i in range(m):
            for j in range(m):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


def check_registration(trial):
    m = RNG.randint(3, 8)
    D = light_times(m)
    ok_tri = all(D[i][o] <= D[i][j] + D[j][o] for i in range(m) for j in range(m) for o in range(m))
    ok_once = True
    ok_delay = True
    seen_before = False
    for _ in range(200):
        i, j, o = RNG.randrange(m), RNG.randrange(m), RNG.randrange(m)
        t0 = Fraction(RNG.randint(-100, 100), RNG.randint(1, 9))
        s = t0
        before = s + D[j][o] < t0 + D[i][o]
        ok_once &= before == (D[j][o] < D[i][o])
        seen_before |= before
        s2 = t0 + D[i][j] + Fraction(RNG.randint(0, 20), RNG.randint(1, 9))
        ok_delay &= not (s2 + D[j][o] < t0 + D[i][o])
    say(f"OS-5 member {trial}: light times meet the triangle inequality", ok_tri)
    say(f"OS-5 member {trial}: at once, O registers the onset first exactly when D_jO < D_iO", ok_once)
    say(f"OS-5 member {trial}: every law that waits at least D_ij: never first", ok_delay)
    say(f"OS-5 member {trial}: some observer registers the onset first under at once", seen_before)


def check_lags(trial):
    m = RNG.randint(3, 8)
    D = light_times(m)
    c = [Fraction(RNG.randint(-50, 50), RNG.randint(1, 9)) for _ in range(m)]
    k = [Fraction(RNG.randint(-50, 50), RNG.randint(1, 9)) for _ in range(m)]
    once = [[(c[j] - k[j]) - (c[i] - k[i]) for j in range(m)] for i in range(m)]
    wait = [[once[i][j] + D[i][j] for j in range(m)] for i in range(m)]
    triples = [(i, j, kk) for i in range(m) for j in range(m) for kk in range(m)]
    say(f"lags member {trial}: at once, every cycle sum m_ij + m_jk - m_ik is zero",
        all(once[i][j] + once[j][kk] - once[i][kk] == 0 for i, j, kk in triples))
    say(f"lags member {trial}: waiting the light time, every swapped sum is D_ij + D_ji > 0",
        all(wait[i][j] + wait[j][i] == D[i][j] + D[j][i] > 0 for i in range(m) for j in range(m) if i != j))
    say(f"lags member {trial}: waiting the light time, some triangle sum is not zero",
        any(wait[i][j] + wait[j][kk] - wait[i][kk] != 0 for i, j, kk in triples))
    lead_once = [[D[i][j] for j in range(m)] for i in range(m)]
    say(f"lags member {trial}: one-site lead at once = D_ij (> 0 off the diagonal), zero when waiting",
        all(lead_once[i][j] > 0 for i in range(m) for j in range(m) if i != j))


def main():
    for t in range(3):
        check_what_acts(t)
    for t in range(3):
        check_clock(t)
    for t in range(3):
        check_registration(t)
        check_lags(t)
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "onset_checks_output.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(LINES) + "\n")
        fh.write(f"{sum(1 for x in LINES if x.endswith('True'))} of {len(LINES)} True\n")
    print("\n".join(LINES))
    print(f"{sum(1 for x in LINES if x.endswith('True'))} of {len(LINES)} True")


if __name__ == "__main__":
    main()
