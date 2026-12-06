# DERIVE-ROUTE-A, exact checks (not load bearing; the Lean carries the statements).
# Run: python -I -B -X utf8 route_a_checks.py
# Exact rational arithmetic (fractions, sympy) wherever possible; mpmath at 60 digits for the
# stationary branch (a root of a transcendental equation) and the tilted mean (exponentials).
# Every random member is drawn from a fixed seed, so the run repeats exactly.

from fractions import Fraction as Fr
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
random.seed(20261206)
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (" : " + detail if detail else ""))


def rnd(lo=-9, hi=9, den=7):
    return Fr(random.randint(lo * den, hi * den), random.randint(1, den))


# ---------------------------------------------------------------------------
# P1. RA-1: the parity decomposition of the offset along n, and E-4 (i) in its terms.
# L1 = O(+,+), L2 = O(-,-), P1 = O(+,-), P2 = O(-,+)  (receiver sign, source sign)
def comps(L1, L2, P1, P2):
    return ((L1 + L2 + P1 + P2) / 4, (L1 - L2 + P1 - P2) / 4,
            (L1 - L2 - P1 + P2) / 4, (L1 + L2 - P1 - P2) / 4)


bad_decomp = bad_iff = bad_nec = bad_suf = bad_eq = 0
n_e4 = 0
for _ in range(20000):
    L1, L2, P1, P2 = rnd(), rnd(), rnd(), rnd()
    Oee, Ooe, Oeo, Ooo = comps(L1, L2, P1, P2)
    if not (L1 == Oee + Ooe + Oeo + Ooo and L2 == Oee - Ooe - Oeo + Ooo and
            P1 == Oee + Ooe - Oeo - Ooo and P2 == Oee - Ooe + Oeo - Ooo):
        bad_decomp += 1
    e4 = (L1 < 0 and L2 < 0 and P1 > 0 and P2 > 0)
    n_e4 += e4
    m = max(Oee + Ooe + Oeo, Oee - Ooe - Oeo, -Oee - Ooe + Oeo, -Oee + Ooe - Oeo)
    if e4 != (-Ooo > m):
        bad_iff += 1
    if e4 and not (abs(Oee) < -Ooo and abs(Ooe) < -Ooo and abs(Oeo) < -Ooo):
        bad_nec += 1
    if abs(Oee) + abs(Ooe) + abs(Oeo) < -Ooo and not e4:
        bad_suf += 1
    eqs = (L1 == L2 and L2 == -P1 and P1 == P2)
    if eqs != (Oee == 0 and Ooe == 0 and Oeo == 0):
        bad_eq += 1
# members on the boundary of the equal-sizes clause
for _ in range(2000):
    M = rnd()
    Oee, Ooe, Oeo, Ooo = comps(-M, -M, M, M)
    if not (Oee == 0 and Ooe == 0 and Oeo == 0 and Ooo == -M):
        bad_eq += 1
check("P1a parity decomposition exact (20000 members)", bad_decomp == 0)
check("P1b E-4 (i) iff -O_oo > max of the four combinations", bad_iff == 0, f"{n_e4} members meet E-4 (i)")
check("P1c necessary: -O_oo exceeds |O_ee|, |O_oe|, |O_eo|", bad_nec == 0)
check("P1d sufficient: |O_ee|+|O_oe|+|O_eo| < -O_oo", bad_suf == 0)
check("P1e equal sizes with the observed signs iff O_ee = O_oe = O_eo = 0", bad_eq == 0)

# LF-C1 as an instance: like = -R + PhiL (both like rows), opposite = PhiO (both opposite rows)
bad = 0
for _ in range(20000):
    R, PhiL, PhiO = rnd(), rnd(), rnd()
    L, P = -R + PhiL, PhiO
    Oee, Ooe, Oeo, Ooo = comps(L, L, P, P)
    e4 = L < 0 and P > 0
    if e4 != (PhiO > 0 and PhiL < R):
        bad += 1
    if not (Ooe == 0 and Oeo == 0 and Oee == (-R + PhiL + PhiO) / 2 and Ooo == (-R + PhiL - PhiO) / 2):
        bad += 1
    if (abs(L) == abs(P) and e4) != (e4 and PhiL + PhiO == R):
        bad += 1
    # LF-C1 itself: PhiL = PhiO = A
    A = PhiO
    L2_, P2_ = -R + A, A
    if (L2_ < 0 and P2_ > 0) != (0 < A < R):
        bad += 1
check("P1f LF-C1 is RA-1 with PhiL, PhiO (0<PhiO, PhiL<R; equal sizes iff PhiL+PhiO=R; A=PhiL=PhiO gives 0<A<R)", bad == 0)


# ---------------------------------------------------------------------------
# P2. RA-2: route (a), the receiver's reversal f = g + e -> g - e at every option.
def S(p, u, v):
    P = sum(p)
    ub = sum(pi * ui for pi, ui in zip(p, u)) / P
    return sum(pi * (ui - ub) * vi for pi, ui, vi in zip(p, u, v))


def offset_along(p, w, u):
    Z = sum(pi * wi for pi, wi in zip(p, w))
    P = sum(p)
    return sum(pi * wi * ui for pi, wi, ui in zip(p, w, u)) / Z - sum(pi * ui for pi, ui in zip(p, u)) / P


bad_id = bad_iff = 0
n_rev = 0
for _ in range(6000):
    k = random.randint(2, 7)
    p = [Fr(random.randint(0, 9), random.randint(1, 5)) for _ in range(k)]
    if sum(p) == 0:
        p[0] = Fr(1)
    u = [rnd() for _ in range(k)]
    g = [Fr(random.randint(10, 60), random.randint(1, 5)) for _ in range(k)]
    e = [Fr(random.randint(-9, 9), random.randint(1, 5)) for _ in range(k)]
    if any(gi - abs(ei) <= 0 for gi, ei in zip(g, e)):
        continue
    wp = [1 / (gi + ei) for gi, ei in zip(g, e)]
    wm = [1 / (gi - ei) for gi, ei in zip(g, e)]
    D = [gi * gi - ei * ei for gi, ei in zip(g, e)]
    Sg = S(p, u, [gi / Di for gi, Di in zip(g, D)])
    Se = S(p, u, [ei / Di for ei, Di in zip(e, D)])
    op, om = offset_along(p, wp, u), offset_along(p, wm, u)
    Zp = sum(pi * wi for pi, wi in zip(p, wp))
    if op != S(p, u, wp) / Zp or S(p, u, wp) != Sg - Se or S(p, u, wm) != Sg + Se:
        bad_id += 1
    rev = op * om < 0
    n_rev += rev
    if rev != (abs(Sg) < abs(Se)):
        bad_iff += 1
check("P2a offset along n = S(w)/Sum(p w); S(1/(g+-e)) = S(g/D) -+ S(e/D)", bad_id == 0)
check("P2b reversal with the receiver's charge iff |S(e/D)| > |S(g/D)|", bad_iff == 0, f"{n_rev} members reverse")

# the class is not empty: g one value, e strictly monotone along n, spread along n
p = [Fr(1), Fr(2), Fr(1)]
u = [Fr(0), Fr(1), Fr(2)]
g = [Fr(5)] * 3
e = [Fr(-1), Fr(0), Fr(1)]
op = offset_along(p, [1 / (a + b) for a, b in zip(g, e)], u)
om = offset_along(p, [1 / (a - b) for a, b in zip(g, e)], u)
check("P2c member: g one value, e increasing along n: the two offsets have opposite signs", op < 0 < om,
      f"offsets {op}, {om}")
# and a member where gravity's part wins: no reversal
g = [Fr(9), Fr(6), Fr(4)]
e = [Fr(-1, 10), Fr(0), Fr(1, 10)]
op = offset_along(p, [1 / (a + b) for a, b in zip(g, e)], u)
om = offset_along(p, [1 / (a - b) for a, b in zip(g, e)], u)
check("P2d member: the even part's covariance larger: both offsets one sign (no reversal)", op > 0 and om > 0,
      f"offsets {op}, {om}")


# ---------------------------------------------------------------------------
# P3. Product-only entries give a factor and an offset that depend on the signs only through the product.
bad = 0
for _ in range(2000):
    k = random.randint(2, 6)
    p = [Fr(random.randint(1, 9)) for _ in range(k)]
    u = [rnd() for _ in range(k)]
    G = [Fr(random.randint(10, 60)) for _ in range(k)]
    Y = [Fr(random.randint(-9, 9), random.randint(1, 5)) for _ in range(k)]
    def O(sa, sb):
        return offset_along(p, [1 / (Gi + sa * sb * Yi) for Gi, Yi in zip(G, Y)], u)
    Oee, Ooe, Oeo, Ooo = comps(O(1, 1), O(-1, -1), O(1, -1), O(-1, 1))
    if Ooe != 0 or Oeo != 0:
        bad += 1
check("P3 entries that depend on the two signs only through the product: O_oe = O_eo = 0 exactly", bad == 0)

# ---------------------------------------------------------------------------
# P4. K_Q's interference energy on one mode (LF-4): its parity in the two signs, for circular states.
u1, u2, B1, B2, a, b, ph = sp.symbols('u1 u2 B1 B2 a b phi', real=True)


def Jn(x1, x2, y1, y2):
    return x1 * y2 - x2 * y1


def En(x1, x2, y1, y2):
    return y1 ** 2 + y2 ** 2 + x1 ** 2 + x2 ** 2


def shift(x1, x2, y1, y2, t):
    return (x1 * sp.cos(t) + y1 * sp.sin(t), x2 * sp.cos(t) + y2 * sp.sin(t),
            y1 * sp.cos(t) - x1 * sp.sin(t), y2 * sp.cos(t) - x2 * sp.sin(t))


def mirror(x1, x2, y1, y2):
    return (x1, -x2, y1, -y2)


m0 = (u1, u2, -u2, u1)  # a circular state, B = (-u2, u1)


def state(sign, s):
    return s if sign > 0 else mirror(*s)


def joint(sa, sb):
    A_ = state(sa, m0)
    B_ = state(sb, shift(*m0, ph))
    return tuple(a * x + b * y for x, y in zip(A_, B_))


Ecross = {}
for sa in (1, -1):
    for sb in (1, -1):
        Ecross[(sa, sb)] = sp.simplify(sp.expand(En(*joint(sa, sb)) - (a ** 2 + b ** 2) * En(*m0)))
Eee = sp.simplify((Ecross[(1, 1)] + Ecross[(-1, -1)] + Ecross[(1, -1)] + Ecross[(-1, 1)]) / 4)
Eoe = sp.simplify((Ecross[(1, 1)] - Ecross[(-1, -1)] + Ecross[(1, -1)] - Ecross[(-1, 1)]) / 4)
Eeo = sp.simplify((Ecross[(1, 1)] - Ecross[(-1, -1)] - Ecross[(1, -1)] + Ecross[(-1, 1)]) / 4)
Eoo = sp.simplify((Ecross[(1, 1)] + Ecross[(-1, -1)] - Ecross[(1, -1)] - Ecross[(-1, 1)]) / 4)
target = sp.simplify(a * b * sp.cos(ph) * En(*m0))
check("P4a K_Q cross energy, circular states: like 2ab cos(phi) En, opposite 0",
      sp.simplify(Ecross[(1, 1)] - 2 * target) == 0 and sp.simplify(Ecross[(1, -1)]) == 0
      and sp.simplify(Ecross[(-1, 1)]) == 0 and sp.simplify(Ecross[(-1, -1)] - 2 * target) == 0)
check("P4b its parity parts: O_ee = O_oo = ab cos(phi) En, O_oe = O_eo = 0 (sign set by the phase)",
      sp.simplify(Eee - target) == 0 and sp.simplify(Eoo - target) == 0 and Eoe == 0 and Eeo == 0)
# the joint charge has no part even in both signs (it is the charge): check its parity too
Jc = {k: sp.simplify(sp.expand(Jn(*joint(*k)))) for k in Ecross}
Joo = sp.simplify((Jc[(1, 1)] + Jc[(-1, -1)] - Jc[(1, -1)] - Jc[(-1, 1)]) / 4)
Jee = sp.simplify((Jc[(1, 1)] + Jc[(-1, -1)] + Jc[(1, -1)] + Jc[(-1, 1)]) / 4)
check("P4c the joint charge has no part even in both signs and none odd in both", Joo == 0 and Jee == 0)

# ---------------------------------------------------------------------------
# P5. RA-3: EQP4's interaction on the stationary branch through 0 is even in B1 = g q q_s C (and < 0).
# V(z) = k z^2/2 + B1*lam*sin(eta z); stationary: k z + B1*lam*eta*cos(eta z) = 0, the branch through 0.
def zstar(k, B1, lam, eta):
    # The one stationary point in I = (-pi/(2 eta), pi/(2 eta)) (RA-3 (iii)): F has no root on the half
    # where z has the sign of B1*lam, and is strictly increasing on the other half; bracket and solve there.
    s = mp.sign(B1 * lam)
    if s == 0:
        return mp.mpf(0)
    F = lambda z: k * z + B1 * lam * eta * mp.cos(eta * z)
    lo, hi = sorted([mp.mpf(0), -s * mp.pi / (2 * eta)])
    for _ in range(400):  # bisection: every step keeps the bracket, no jump to another root
        mid = (lo + hi) / 2
        if mp.sign(F(mid)) == mp.sign(F(lo)):
            lo = mid
        else:
            hi = mid
    z = (lo + hi) / 2
    # uniqueness in I, checked on a grid of the other half: F has the sign of B1*lam there
    grid = [s * mp.pi / (2 * eta) * j / 50 for j in range(0, 50)]
    assert all(mp.sign(F(t)) == s for t in grid)
    return z


bad = 0
worst = mp.mpf(0)
for _ in range(60):
    k = mp.mpf(random.randint(1, 9)) / random.randint(1, 5)
    eta = mp.mpf(random.randint(1, 9)) / random.randint(1, 5)
    lam = mp.mpf(random.randint(1, 9)) / random.randint(1, 5)
    B1 = mp.mpf(random.randint(-20, 20)) / random.randint(1, 5)
    if B1 == 0:
        continue
    zp, zm = zstar(k, B1, lam, eta), zstar(k, -B1, lam, eta)
    Up, Um = B1 * lam * mp.sin(eta * zp), (-B1) * lam * mp.sin(eta * zm)
    worst = max(worst, abs(zp + zm), abs(Up - Um))
    if not (abs(zp + zm) < mp.mpf(10) ** -50 and abs(Up - Um) < mp.mpf(10) ** -50 and Up < 0
            and abs(eta * zp) < mp.pi / 2):
        bad += 1
check("P5 EQP4 stationary branch: z*(-B1) = -z*(B1), U*(-B1) = U*(B1) < 0, |eta z*| < pi/2",
      bad == 0, f"largest residual {mp.nstr(worst, 3)} (60 digits carried; 3 shown)")

# ---------------------------------------------------------------------------
# P6. RA-4: the tilted mean t -> E_p[u e^{t u}] / E_p[e^{t u}] is nondecreasing, its derivative is the
# tilted variance, and it is linear on no interval when u takes two or more values on the occupied options.
bad = 0
for _ in range(40):
    k = random.randint(2, 7)
    p = [mp.mpf(random.randint(1, 9)) for _ in range(k)]
    u = [mp.mpf(random.randint(-9, 9)) / random.randint(1, 4) for _ in range(k)]
    if len(set(u)) < 2:
        continue
    def tm(t):
        Z = mp.fsum(pi * mp.e ** (t * ui) for pi, ui in zip(p, u))
        return mp.fsum(pi * ui * mp.e ** (t * ui) for pi, ui in zip(p, u)) / Z
    def tv(t):
        Z = mp.fsum(pi * mp.e ** (t * ui) for pi, ui in zip(p, u))
        m1 = tm(t)
        return mp.fsum(pi * (ui - m1) ** 2 * mp.e ** (t * ui) for pi, ui in zip(p, u)) / Z
    ts = [mp.mpf(j) / 4 for j in range(-20, 21)]
    vals = [tm(t) for t in ts]
    if any(vals[i + 1] <= vals[i] for i in range(len(vals) - 1)):
        bad += 1
    for t in ts[::5]:
        if abs(mp.diff(tm, t) - tv(t)) > mp.mpf(10) ** -40:
            bad += 1
    # second derivative (the tilted third central moment) is not zero on every point of a grid
    if all(abs(mp.diff(tm, t, 2)) < mp.mpf(10) ** -30 for t in ts):
        bad += 1
    # bounded by the extreme values of u on the occupied options
    if not all(min(u) <= v <= max(u) for v in vals):
        bad += 1
check("P6 tilted mean: strictly increasing, derivative = tilted variance, bounded, not linear", bad == 0)

print()
print("ALL CHECKS PASS" if all(ok for _, ok, _ in results) else "SOME CHECKS FAIL",
      f"({sum(ok for _, ok, _ in results)} of {len(results)})")
