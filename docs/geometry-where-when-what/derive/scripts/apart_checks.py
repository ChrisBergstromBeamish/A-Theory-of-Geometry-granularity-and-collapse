"""DERIVE-APART: exact-arithmetic checks of the algebra of the derivation.

Not load bearing. Every statement checked here is proved in general in the derivation
(sections 3 and 4) or in the scratch Lean `DeriveApart.lean`. Densities are modelled as
finitely many point amounts in the plane with rational coordinates and rational amounts,
so that every quantity is an exact fraction (rule 11: no rounding anywhere).

Run:  python -I -B -X utf8 apart_checks.py
"""
from fractions import Fraction as Q
import random

import sympy as sp

random.seed(20261206)
FAIL = []
RUN = [0]


def check(name, cond):
    RUN[0] += 1
    if not cond:
        FAIL.append(name)


def rnd(lo=-6, hi=6, den=4):
    return Q(random.randint(lo * den, hi * den), den)


def rnd_pos(den=4):
    return Q(random.randint(1, 8 * den), den)


def centre(dens, u, psi):
    """Mean of psi over the point amounts with the factor u: (sum u*rho)^-1 * sum u*rho*psi."""
    tot = sum(u(p) * r for p, r in dens.items())
    sx = sum(u(p) * r * psi(p)[0] for p, r in dens.items())
    sy = sum(u(p) * r * psi(p)[1] for p, r in dens.items())
    return (sx / tot, sy / tot)


def proportional(d1, d2):
    """ONE-SUPPORT on the union of the points: d2 = c*d1 with c > 0 at every point."""
    pts = set(d1) | set(d2)
    c = None
    for p in pts:
        a, b = d1.get(p, Q(0)), d2.get(p, Q(0))
        if a == 0:
            if b != 0:
                return False
            continue
        ratio = b / a
        if c is None:
            c = ratio
        elif ratio != c:
            return False
    return c is not None and c > 0


def disjoint(d1, d2):
    return all(d1.get(p, Q(0)) * d2.get(p, Q(0)) == 0 for p in set(d1) | set(d2))


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def rand_density(n=None):
    n = n or random.randint(1, 6)
    d = {}
    while len(d) < n:
        d[(rnd(), rnd())] = rnd_pos()
    return d


def rand_factor():
    a, b, c = rnd_pos(), rnd(), rnd()
    # a factor positive at every point used: a + (b*x + c*y)^2
    return lambda p: a + (b * p[0] + c * p[1]) ** 2


def rand_map():
    a, b, c, d, e = rnd(), rnd(), rnd(), rnd(), rnd()
    return lambda p: (p[0] + a * p[0] ** 3 + b * p[1] ** 2, p[1] + c * p[0] * p[1] + d + e * p[1] ** 3)


# 1. c1 in the form used here: a positive multiple has the same centre for every factor u and
#    every map of places psi (centre_smul).
for _ in range(400):
    d = rand_density()
    c = rnd_pos()
    dc = {p: c * r for p, r in d.items()}
    u, psi = rand_factor(), rand_map()
    check("centre_smul", centre(d, u, psi) == centre(dc, u, psi))

# 2. The order of the candidates: (iii) => (ii) => (iv); (i) => (iv); on random pairs and on
#    constructed proportional pairs.
for _ in range(600):
    d1 = rand_density()
    if random.random() < 0.3:
        c = rnd_pos()
        d2 = {p: c * r for p, r in d1.items()}
    elif random.random() < 0.3:
        d2 = {(p[0] + rnd(), p[1] + rnd()): r for p, r in d1.items()}
    else:
        d2 = rand_density()
    u, psi = rand_factor(), rand_map()
    ell = rnd_pos()
    c1, c2 = centre(d1, u, psi), centre(d2, u, psi)
    far = dist2(c1, c2) >= ell ** 2
    distinct = c1 != c2
    own = not proportional(d1, d2)
    disj = disjoint(d1, d2)
    check("far=>distinct", (not far) or distinct)
    check("distinct=>own", (not distinct) or own)
    check("disjoint=>own", (not disj) or own)

# 3. The general counterexample classes (each a whole class; the random members check the algebra).
# 3a. (iv) without (ii): every density not symmetric about its centre m, with its reflection
#     about m: own histories, equal centres (factor 1, map of places the identity).
ident = lambda p: p
one = lambda p: Q(1)
for _ in range(300):
    d = rand_density(random.randint(2, 6))
    m = centre(d, one, ident)
    dr = {(2 * m[0] - p[0], 2 * m[1] - p[1]): r for p, r in d.items()}
    sym = proportional(d, dr)
    check("reflection centre", centre(dr, one, ident) == m)
    if not sym:
        check("reflection own", not proportional(d, dr))
        # an odd map of places about m separates the centres exactly when the third moment
        # along e is not zero (the general statement: the centres differ under psi exactly
        # when the integral of psi against the difference of the two normalised densities
        # is not zero)
        cubic = lambda p, m=m: (p[0] + (p[0] - m[0]) ** 3, p[1])
        third = sum(r * (p[0] - m[0]) ** 3 for p, r in d.items())
        tot = sum(d.values())
        sep = centre(d, one, cubic) != centre(dr, one, cubic)
        check("odd map separates iff third moment", sep == (third != 0))
        diff = centre(d, one, cubic)[0] - centre(dr, one, cubic)[0]
        check("odd map difference", diff == 2 * third / tot)

# 3a'. (iv) without (ii), for every factor and every map of places: every density on more than
#      n + 1 points (n = 2 here) and a factor rho' = rho * (1 + eps * g), g orthogonal (with the
#      amounts u*rho) to 1 and to both components of psi, g not zero: same amount, same centre,
#      own histories. g is found exactly as a vector of the null space of a 3 x 4 system.
for _ in range(200):
    d = rand_density(random.randint(4, 6))
    pts = list(d)
    u, psi = rand_factor(), rand_map()
    rows = [[u(p) * d[p] for p in pts],
            [u(p) * d[p] * psi(p)[0] for p in pts],
            [u(p) * d[p] * psi(p)[1] for p in pts]]
    M = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in r] for r in rows])
    ns = M.nullspace()
    check("null space exists", len(ns) >= 1)
    if not ns:
        continue
    g = [Q(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in ns[0]]
    gmax = max(abs(v) for v in g)
    if gmax == 0:
        continue
    eps = Q(1, 2) / gmax
    d2 = {p: d[p] * (1 + eps * gi) for p, gi in zip(pts, g)}
    check("perturbed positive", all(v > 0 for v in d2.values()))
    check("perturbed same centre", centre(d, u, psi) == centre(d2, u, psi))
    check("perturbed own", not proportional(d, d2))

# 3b. (i) without (ii): every pair of densities symmetric about one point m with disjoint
#     supports (an inner set and an outer set): disjoint, equal centres.
for _ in range(200):
    m = (rnd(), rnd())
    inner, outer = {}, {}
    for _k in range(random.randint(1, 3)):
        v = (rnd(-2, 2), rnd(-2, 2))
        if v == (0, 0):
            continue
        r = rnd_pos()
        inner[(m[0] + v[0], m[1] + v[1])] = r
        inner[(m[0] - v[0], m[1] - v[1])] = r
        outer[(m[0] + 7 * v[0], m[1] + 7 * v[1])] = r
        outer[(m[0] - 7 * v[0], m[1] - 7 * v[1])] = r
    if not inner:
        continue
    check("ball-shell disjoint", disjoint(inner, outer))
    check("ball-shell equal centres", centre(inner, one, ident) == centre(outer, one, ident) == m)

# 3c. (ii) without (iii), and (ii) without (i): every density translated by a vector shorter
#     than ell that is not zero: distinct centres, distance below ell; supports overlap when the
#     translation maps a point of the support into the support (here a lattice density and a
#     lattice step).
for _ in range(200):
    step = (Q(1, 2), Q(0))
    d = {(Q(k, 2), Q(0)): rnd_pos() for k in range(0, 6)}
    dt = {(p[0] + step[0], p[1] + step[1]): r for p, r in d.items()}
    ell = Q(1)
    c1, c2 = centre(d, one, ident), centre(dt, one, ident)
    check("translate distinct", c1 != c2)
    check("translate below ell", dist2(c1, c2) < ell ** 2)
    check("translate overlaps", not disjoint(d, dt))

# 4. The same for every observer: ONE-SUPPORT and disjoint supports keep their truth after a
#    conversion by a factor nonzero at every event, common to every whole there, and after a
#    bijection of the events (oneSupport_factor, oneSupport_equiv, disjoint_factor,
#    disjoint_equiv).
for _ in range(400):
    d1 = rand_density()
    d2 = {p: rnd_pos() * r for p, r in d1.items()} if random.random() < 0.3 else (
        {p: Q(3, 2) * r for p, r in d1.items()} if random.random() < 0.5 else rand_density())
    k = rand_factor()
    k1 = {p: k(p) * r for p, r in d1.items()}
    k2 = {p: k(p) * r for p, r in d2.items()}
    check("factor keeps one support", proportional(d1, d2) == proportional(k1, k2))
    check("factor keeps disjoint", disjoint(d1, d2) == disjoint(k1, k2))
    shift = (rnd(), rnd())
    sw = random.random() < 0.5
    phi = (lambda p: (p[1] + shift[0], p[0] + shift[1])) if sw else (lambda p: (p[0] + shift[0], -p[1] + shift[1]))
    b1 = {phi(p): r for p, r in d1.items()}
    b2 = {phi(p): r for p, r in d2.items()}
    check("bijection keeps one support", proportional(d1, d2) == proportional(b1, b2))
    check("bijection keeps disjoint", disjoint(d1, d2) == disjoint(b1, b2))

# 5. The split share under a comparison that filters the odds (FILTER-SEP):
#    p_k = P(T_k) / (P(C_1) + P(T_k)), and T_k inside T_k' gives p_k <= p_k'.
a, x, xp = sp.symbols("a x xp", positive=True)
expr = sp.simplify(xp / (a + xp) - x / (a + x))
num, den = sp.fraction(sp.together(expr))
check("filter share monotone (numerator)", sp.expand(num - a * (xp - x)) == 0)
check("filter share monotone (denominator)", sp.expand(den - (a + x) * (a + xp)) == 0)
for _ in range(300):
    pc1 = rnd_pos()
    pt = sorted([rnd_pos(), rnd_pos()])
    check("filter share order", pt[0] / (pc1 + pt[0]) <= pt[1] / (pc1 + pt[1]))
# with no separating candidate the share is zero
check("filter share zero", Q(0) / (rnd_pos() + 0) == 0)

print("checks run:", RUN[0])
print("checks failed:", len(FAIL))
for f in sorted(set(FAIL)):
    print("  FAIL", f, FAIL.count(f))
print("all True" if not FAIL else "NOT all True")
