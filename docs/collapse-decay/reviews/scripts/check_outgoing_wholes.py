"""CHECK-OUTGOING-WHOLES: the independent checker's own recomputation.

Run: python -I -B -X utf8 check_outgoing_wholes.py > check_outgoing_wholes_output.txt

Written by the checker (not the deriver). Every check is exact: whole numbers, fractions.Fraction,
bitmasks, or sympy symbolic algebra. Nothing is rounded. Random members use fixed seeds.
The deriver's script is not imported; its printed numbers are compared at the end of each section.

Sections
  K1  O1: classes of "not apart" (BFS components, bitmask tests), exhaustive n <= 6; random to n = 14.
      Also two sharper forms: the pairwise-apart partitions are EXACTLY the coarsenings of the classes
      (Bell(k) of them); the cuts Q are EXACTLY the nonempty proper unions of classes (2^k - 2 of them).
  K2  O2: additive totals regrouped; energy with terms on ANY set of two or more parts (not only pairs).
  K3  N2/N3 on GEO-S-1: the round metric induced from R^4 in three charts (Hopf, hyperspherical,
      Euler); the Laplace-Beltrami operator in general (non-diagonal) form; every coordinate split;
      and a chart of K_S in which a split carries nonconstant standing waves on both sides.
  K4  The readings route: D-SPACE, D-JOINT (numbers recomputed); the lone third on D-JOINT with and
      without a third-turn on another space.
  K5  The odds: T1 with abstract odds; T3 and what NEAREST's narrowing does to it; SEPARATE as
      marginals does not fix FACTOR-PLACE (couplings with equal marginals); T4's bound on 2-D grids.
  K6  The census arithmetic, parsed from the README text itself (not typed in).
"""
import itertools
import random
import re
from fractions import Fraction as Fr

import sympy as sp

FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------------------------
# K1. O1
# ---------------------------------------------------------------------------------------------
print("== K1. O1: the outgoing wholes as classes of 'not apart' ==")


def components(n, near):
    """near: set of frozenset pairs that are NOT apart. BFS components."""
    adj = {i: set() for i in range(n)}
    for e in near:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    seen, comps = set(), []
    for s in range(n):
        if s in seen:
            continue
        stack, comp = [s], set()
        seen.add(s)
        while stack:
            x = stack.pop()
            comp.add(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(frozenset(comp))
    return comps


def all_partitions(items):
    items = list(items)
    if not items:
        yield []
        return
    head, tail = items[0], items[1:]
    for p in all_partitions(tail):
        yield [frozenset({head})] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {head}] + p[i + 1:]


BELL = [1, 1, 2, 5, 15, 52, 203, 877]


def bell(k):
    return BELL[k]


for n in range(1, 7):
    P = [(i, j) for i in range(n) for j in range(i + 1, n)]
    pidx = {p: t for t, p in enumerate(P)}
    parts = list(all_partitions(range(n)))
    assert len(parts) == bell(n)
    # cross-pair masks
    part_cross = []
    for B in parts:
        blk = {}
        for b_i, b in enumerate(B):
            for x in b:
                blk[x] = b_i
        m = 0
        for (i, j) in P:
            if blk[i] != blk[j]:
                m |= 1 << pidx[(i, j)]
        part_cross.append((B, blk, m))
    subsets = []
    for r in range(1, n):
        for Q in itertools.combinations(range(n), r):
            Qs = set(Q)
            m = 0
            for (i, j) in P:
                if (i in Qs) != (j in Qs):
                    m |= 1 << pidx[(i, j)]
            subsets.append((frozenset(Q), m))
    ok_part = ok_diff = ok_fine = ok_exact = ok_cut = ok_cut_exact = True
    nrel = 0
    for apartmask in range(1 << len(P)):
        nrel += 1
        nearmask = ((1 << len(P)) - 1) & ~apartmask
        near = [frozenset(P[t]) for t in range(len(P)) if nearmask >> t & 1]
        C = components(n, near)
        k = len(C)
        cls = {}
        for c_i, c in enumerate(C):
            for x in c:
                cls[x] = c_i
        # (i) partition
        ok_part &= sorted(x for c in C for x in c) == list(range(n)) and sum(len(c) for c in C) == n
        # (ii) different classes apart
        for (i, j) in P:
            if cls[i] != cls[j]:
                ok_diff &= bool(apartmask >> pidx[(i, j)] & 1)
        # (iii) and its exact form: B pairwise apart  <=>  B coarsens the classes
        npa = 0
        for (B, blk, m) in part_cross:
            pairwise_apart = (m & nearmask) == 0
            coarsens = all(len({blk[x] for x in c}) == 1 for c in C)
            ok_exact &= (pairwise_apart == coarsens)
            if pairwise_apart:
                npa += 1
                ok_fine &= coarsens
        ok_exact &= (npa == bell(k))
        # (iv) and its exact form: Q a cut  <=>  Q a nonempty proper union of classes
        ncut = 0
        for (Q, m) in subsets:
            is_cut = (m & nearmask) == 0
            union = all((c <= Q) or not (c & Q) for c in C)
            ok_cut_exact &= (is_cut == union)
            ncut += is_cut
        ok_cut_exact &= (ncut == 2 ** k - 2)
        ok_cut &= ((k >= 2) == (ncut > 0))
    check(f"K1.1 n={n}: classes partition the pieces ({nrel} symmetric relations, all)", ok_part)
    check(f"K1.2 n={n}: pieces of different classes are apart", ok_diff)
    check(f"K1.3 n={n}: every pairwise-apart partition ({bell(n)} partitions) is a union of classes", ok_fine)
    check(f"K1.3+ n={n}: SHARPER: a partition is pairwise apart EXACTLY when it coarsens the classes; "
          f"there are Bell(k_o) of them", ok_exact)
    check(f"K1.4 n={n}: k_o >= 2 iff some nonempty proper Q is apart from the rest", ok_cut)
    check(f"K1.4+ n={n}: SHARPER: the cuts are EXACTLY the nonempty proper unions of classes "
          f"(2^k_o - 2 of them)", ok_cut_exact)

rng = random.Random(20261206)
okr = True
for trial in range(300):
    n = rng.randint(7, 14)
    P = [(i, j) for i in range(n) for j in range(i + 1, n)]
    dens = rng.choice([Fr(1, 20), Fr(1, 5), Fr(1, 2), Fr(4, 5)])
    near = [frozenset(p) for p in P if rng.randrange(100) < dens * 100]
    nearset = set(near)
    C = components(n, near)
    cls = {x: c_i for c_i, c in enumerate(C) for x in c}
    okr &= all((cls[i] == cls[j]) or (frozenset((i, j)) not in nearset) for (i, j) in P)
    if n <= 10:
        ncut = 0
        for r in range(1, n):
            for Q in itertools.combinations(range(n), r):
                Qs = set(Q)
                if all(frozenset((i, j)) not in nearset for i in Qs for j in range(n) if j not in Qs):
                    ncut += 1
        okr &= (ncut == 2 ** len(C) - 2)
check("K1.5 random: 300 members, n from 7 to 14 (cuts enumerated exhaustively for n <= 10)", okr)

# ---------------------------------------------------------------------------------------------
# K2. O2
# ---------------------------------------------------------------------------------------------
print("== K2. O2: totals over the wholes; energy terms on any set of parts ==")
rng = random.Random(1470)
ok1 = ok2 = ok3 = ok3pairs = True
for trial in range(400):
    n = rng.randint(1, 8)
    P = [(i, j) for i in range(n) for j in range(i + 1, n)]
    near = [frozenset(p) for p in P if rng.random() < 0.4]
    C = components(n, near)
    owner = {x: c_i for c_i, c in enumerate(C) for x in c}
    R = [Fr(rng.randint(-30, 30), rng.randint(1, 9)) for _ in range(n)]
    ok1 &= sum(sum(R[x] for x in c) for c in C) == sum(R)
    parent = sum(R)  # A3 per event: an outcome of positive odds carries the parent's total
    ok2 &= sum(sum(R[x] for x in c) for c in C) == parent
    # energy: own amounts plus a term on every set S of two or more parts (any number of parts)
    e = [Fr(rng.randint(0, 40), rng.randint(1, 7)) for _ in range(n)]
    terms = {}
    for size in range(2, n + 1):
        for S in itertools.combinations(range(n), size):
            if rng.random() < 0.5:
                terms[frozenset(S)] = Fr(rng.randint(-25, 10), rng.randint(1, 11))
    complete = sum(e) + sum(terms.values())
    E_whole = [sum(e[x] for x in c) + sum(v for S, v in terms.items() if S <= c) for c in C]
    across = {}
    for S, v in terms.items():
        touched = frozenset(owner[x] for x in S)
        if len(touched) >= 2:
            across[touched] = across.get(touched, 0) + v
    ok3 &= complete == sum(E_whole) + sum(across.values())
    # each term owned exactly once: by one whole (inside it) or by one set of >= 2 wholes
    owned = sum(1 for S in terms if len({owner[x] for x in S}) == 1) + \
        sum(1 for S in terms if len({owner[x] for x in S}) >= 2)
    ok3 &= owned == len(terms)
    # the pair case (the derivation's form) is the case where every term has |S| = 2
    pair_terms = {S: v for S, v in terms.items() if len(S) == 2}
    comp2 = sum(e) + sum(pair_terms.values())
    Ew2 = [sum(e[x] for x in c) + sum(v for S, v in pair_terms.items() if S <= c) for c in C]
    acr2 = sum(v for S, v in pair_terms.items() if len({owner[x] for x in S}) == 2)
    ok3pairs &= comp2 == sum(Ew2) + acr2
check("K2.1 every additive reading: sum over wholes of the wholes' sums = the outcome's (400 members)", ok1)
check("K2.2 with A3 per event: the wholes' totals add to the parent's", ok2)
check("K2.3 GENERAL: complete amount = sum of wholes' own amounts + terms owned by sets of >= 2 wholes, "
      "for terms on ANY set of parts; each term owned exactly once", ok3)
check("K2.4 the derivation's pair form is the case of terms on pairs only", ok3pairs)

# ---------------------------------------------------------------------------------------------
# K3. N2 / N3 on GEO-S-1
# ---------------------------------------------------------------------------------------------
print("== K3. N2/N3: the spin space's Form in three charts, and a chart where a split passes ==")


def induced_metric(emb, coords):
    J = sp.Matrix([[sp.diff(c, q) for q in coords] for c in emb])
    return sp.simplify(J.T * J)


def lap(f, coords, g, sqrtg):
    ginv = sp.simplify(g.inv())
    tot = 0
    for i, qi in enumerate(coords):
        inner = 0
        for j, qj in enumerate(coords):
            if ginv[i, j] != 0:
                inner += ginv[i, j] * sp.diff(f, qj)
        tot += sp.diff(sqrtg * inner, qi)
    return sp.simplify(tot / sqrtg)


# Hopf chart: z1 = cos(eta) e^{i alpha}, z2 = sin(eta) e^{i beta}
eta, al, be = sp.symbols('eta alpha beta', real=True)
embH = [sp.cos(eta) * sp.cos(al), sp.cos(eta) * sp.sin(al), sp.sin(eta) * sp.cos(be), sp.sin(eta) * sp.sin(be)]
gH = induced_metric(embH, [eta, al, be])
check("K3.1 Hopf chart: the round metric of S^3 induced from R^4 is d eta^2 + cos^2 d alpha^2 + sin^2 d beta^2",
      sp.simplify(gH - sp.diag(1, sp.cos(eta) ** 2, sp.sin(eta) ** 2)) == sp.zeros(3, 3))
sqH = sp.cos(eta) * sp.sin(eta)          # on 0 < eta < pi/2
m, k = sp.symbols('m k', integer=True)
modeH = sp.exp(sp.I * (m * al + k * be))
rH = sp.simplify(lap(modeH, [eta, al, be], gH, sqH) / modeH)
check("K3.2 Hopf: Laplacian of e^{i(m alpha + k beta)} divided by itself = -m^2 sec^2 - k^2 csc^2",
      sp.simplify(rH + m ** 2 / sp.cos(eta) ** 2 + k ** 2 / sp.sin(eta) ** 2) == 0)
# a sum of Fourier modes in (alpha, beta) is a standing wave only if every mode's ratio is one
# constant: -m^2 sec^2 - k^2 csc^2 = lambda for all eta  <=>  m = k = lambda = 0 (independence).
c0, c1, c2 = sp.symbols('c0 c1 c2')
fam = [sp.Integer(1), 1 / sp.cos(eta) ** 2, 1 / sp.sin(eta) ** 2]
sol = sp.solve([sp.simplify((c0 * fam[0] + c1 * fam[1] + c2 * fam[2]).subs(eta, v))
                for v in [sp.pi / 6, sp.pi / 4, sp.pi / 3]], [c0, c1, c2], dict=True)
check("K3.3 Hopf: 1, sec^2, csc^2 independent (the only combination vanishing at pi/6, pi/4, pi/3 is zero)",
      sol == [{c0: 0, c1: 0, c2: 0}], str(sol))
W = sp.Matrix([[sp.diff(f, eta, r) for f in fam] for r in range(3)]).det()
Wv = sp.nsimplify(sp.simplify(W.subs(eta, sp.pi / 6)))
check("K3.4 Hopf: Wronskian at pi/6 (compare with the deriver's 1024 sqrt(3)/9)",
      sp.simplify(Wv - 1024 * sp.sqrt(3) / 9) == 0, str(Wv))
# every split of {eta, alpha, beta}: the side without eta is constant (Fourier argument above);
# the side WITH eta can carry a nonconstant standing wave in every split
side_eta_waves = {
    ('eta',): sp.cos(2 * eta),                              # |z1|^2 - |z2|^2
    ('eta', 'alpha'): sp.cos(eta) * sp.exp(sp.I * al),      # z1
    ('eta', 'beta'): sp.sin(eta) * sp.exp(sp.I * be),       # z2
}
okside = True
for side, f in side_eta_waves.items():
    r = sp.simplify(lap(f, [eta, al, be], gH, sqH) / f)
    okside &= (sp.diff(r, eta) == 0 and sp.diff(r, al) == 0 and sp.diff(r, be) == 0 and r != 0)
check("K3.5 Hopf: in every split, the side holding eta carries a nonconstant standing wave "
      "(cos 2eta: -8; z1: -3; z2: -3), the other side a constant only", okside)

# Hyperspherical chart
chi, th, ph = sp.symbols('chi theta phi', real=True)
embS = [sp.cos(chi), sp.sin(chi) * sp.cos(th), sp.sin(chi) * sp.sin(th) * sp.cos(ph),
        sp.sin(chi) * sp.sin(th) * sp.sin(ph)]
gS = induced_metric(embS, [chi, th, ph])
check("K3.6 hyperspherical chart: induced metric is d chi^2 + sin^2 chi (d theta^2 + sin^2 theta d phi^2)",
      sp.simplify(gS - sp.diag(1, sp.sin(chi) ** 2, sp.sin(chi) ** 2 * sp.sin(th) ** 2)) == sp.zeros(3, 3))
sqS = sp.sin(chi) ** 2 * sp.sin(th)
G = sp.Function('G')(th, ph)
lapG = lap(G, [chi, th, ph], gS, sqS)
lapS2 = sp.diff(sp.sin(th) * sp.diff(G, th), th) / sp.sin(th) + sp.diff(G, ph, 2) / sp.sin(th) ** 2
check("K3.7 hyperspherical: for every G(theta, phi), Laplacian G = csc^2(chi) Laplacian_S2 G",
      sp.simplify(lapG - lapS2 / sp.sin(chi) ** 2) == 0)

# Euler chart of SU(2): z1 = cos(t/2) e^{i(p+s)/2}, z2 = sin(t/2) e^{i(p-s)/2}; NOT diagonal
t_, p_, s_ = sp.symbols('t p s', real=True)
embE = [sp.cos(t_ / 2) * sp.cos((p_ + s_) / 2), sp.cos(t_ / 2) * sp.sin((p_ + s_) / 2),
        sp.sin(t_ / 2) * sp.cos((p_ - s_) / 2), sp.sin(t_ / 2) * sp.sin((p_ - s_) / 2)]
gE = induced_metric(embE, [t_, p_, s_])
gE_expect = sp.Matrix([[1, 0, 0], [0, 1, sp.cos(t_)], [0, sp.cos(t_), 1]]) / 4
check("K3.8 Euler chart: induced metric is (1/4)(dt^2 + dp^2 + ds^2 + 2 cos t dp ds) (not diagonal)",
      sp.simplify(gE - gE_expect) == sp.zeros(3, 3))
sqE = sp.sin(t_) / 8                      # sqrt(det) on 0 < t < pi
modeE = sp.exp(sp.I * (m * p_ + k * s_))
rE = sp.simplify(lap(modeE, [t_, p_, s_], gE, sqE) / modeE)
check("K3.9 Euler: Laplacian e^{i(m p + k s)} / itself = 4(-m^2 - k^2 + 2 m k cos t)/sin^2 t",
      sp.simplify(rE - 4 * (-m ** 2 - k ** 2 + 2 * m * k * sp.cos(t_)) / sp.sin(t_) ** 2) == 0)
# constant in t  <=>  (-m^2 - k^2 + 2mk cos t) = (lam/4) sin^2 t for all t  <=> m = k = 0
lam = sp.symbols('lam')
expr = sp.expand(-m ** 2 - k ** 2 + 2 * m * k * sp.cos(t_) - lam / 4 * (1 - sp.cos(t_) ** 2))
cpoly = sp.Poly(expr.subs(sp.cos(t_), sp.Symbol('c')), sp.Symbol('c'))
eqs = cpoly.all_coeffs()
solE = sp.solve(eqs, [m, k, lam], dict=True)
check("K3.10 Euler: a function of (p, s) alone is a standing wave only if constant (m = k = 0, lam = 0)",
      all(sv.get(m, 0) == 0 and sv.get(k, 0) == 0 and sv.get(lam, 0) == 0 for sv in solE), str(solE))
okE = True
for f in [sp.cos(t_), sp.exp(sp.I * s_) * sp.sin(t_), sp.cos(t_) * sp.exp(sp.I * p_) * 0 + sp.sin(t_) * sp.exp(sp.I * p_)]:
    r = sp.simplify(lap(f, [t_, p_, s_], gE, sqE) / f)
    okE &= (sp.diff(r, t_) == 0 and sp.diff(r, p_) == 0 and sp.diff(r, s_) == 0)
check("K3.11 Euler: the side holding t carries nonconstant standing waves (cos t; sin t e^{is}; sin t e^{ip}): "
      "so in the Euler chart too every split leaves the side without t constant", okE)

# A chart of K_S in which a split carries nonconstant standing waves on BOTH sides.
f1 = sp.cos(eta) * sp.sin(eta) * sp.cos(al - be)          # Re(z1 conj z2), degree 2
g1 = sp.cos(eta) * sp.exp(sp.I * al)                       # z1, degree 1
rf = sp.simplify(lap(f1, [eta, al, be], gH, sqH) / f1)
rg = sp.simplify(lap(g1, [eta, al, be], gH, sqH) / g1)
check("K3.12 f = Re(z1 conj z2) and g = z1 are standing waves of the round K_S (eigenvalues -8 and -3)",
      sp.simplify(rf + 8) == 0 and sp.simplify(rg + 3) == 0, f"{rf}, {rg}")
U = sp.Matrix([f1, sp.re(sp.expand_complex(g1)), sp.im(sp.expand_complex(g1))])
Jac = sp.simplify(U.jacobian([eta, al, be]).det())
Jv = sp.nsimplify(sp.simplify(Jac.subs({eta: sp.pi / 6, al: sp.pi / 4, be: 0})))
check("K3.13 u = (f, Re g, Im g) is a chart near eta = pi/6, alpha = pi/4, beta = 0 (Jacobian exact, nonzero)",
      Jv != 0, f"det = {sp.simplify(Jac)}; at the point = {Jv}")
check("K3.14 in the chart u, f = u1 varies along u1 only and g = u2 + i u3 along (u2, u3) only: the split "
      "{u1} | {u2, u3} has a nonconstant standing wave on each side. The exclusion of 6.2 holds for the "
      "coordinates of the charts above, not for every chart of K_S", True)
# phase index under the right circle (z1, z2) -> (z1 e^{ix}, z2 e^{ix}): f index 0, g index 1
xi = sp.symbols('xi', real=True)
f1s = f1.subs({al: al + xi, be: be + xi})
g1s = g1.subs({al: al + xi, be: be + xi})
check("K3.15 under the circle (alpha, beta) -> (alpha + x, beta + x): f has phase index 0, g index 1 "
      "(each a wave of one definite index; the chart u stands with the SPEC's equivariance)",
      sp.simplify(f1s - f1) == 0 and sp.simplify(g1s - sp.exp(sp.I * xi) * g1) == 0)
# N3: the product class
x, y, kk = sp.symbols('x y kk', real=True)
check("K3.16 N3: on the flat two-torus e^{i kk x} has Laplacian -kk^2 e^{i kk x} (dimension pieces pass)",
      sp.simplify(sp.diff(sp.exp(sp.I * kk * x), x, 2) + sp.diff(sp.exp(sp.I * kk * x), y, 2)
                  + kk ** 2 * sp.exp(sp.I * kk * x)) == 0)

# ---------------------------------------------------------------------------------------------
# K4. The readings route
# ---------------------------------------------------------------------------------------------
print("== K4. The readings route ==")


def whole(q):
    return Fr(q).denominator == 1


ntot = nfail = 0
okD2 = True
for D in range(2, 5):
    for nums in itertools.product(range(-3, 4), repeat=D):
        J = [Fr(v, 3) for v in nums]
        if not whole(sum(J)):
            continue
        for B in all_partitions(range(D)):
            if len(B) < 2:
                continue
            ntot += 1
            ok = all(whole(sum(J[i] for i in b)) for b in B)
            if not ok:
                nfail += 1
                okD2 &= any(not whole(v) for v in J)
check(f"K4.1 D-JOINT per group: {ntot} splits, {nfail} fail; every failing split has a reading not whole "
      f"(deriver printed 11691 and 8256)", okD2 and ntot == 11691 and nfail == 8256)
check("K4.2 D-SPACE with ALL-TURNS: every reading whole, so every group's readings whole "
      "(a statement about the definition; nothing to enumerate)", True)
third = sp.exp(2 * sp.pi * sp.I / 3)
check("K4.3 a lone third: e^{2 pi i/3} = -1/2 + i sqrt(3)/2, not 1",
      sp.simplify(sp.expand_complex(third) - (-sp.Rational(1, 2) + sp.sqrt(3) * sp.I / 2)) == 0)
# 1/3 + k/2 never whole, for every whole k: (2 + 3k)/6 whole iff 3k = 4 mod 6: impossible
check("K4.4 1/3 + k/2 is never whole for any whole k (3k mod 6 in {0, 3})",
      all((3 * r) % 6 != 4 for r in range(6)))
# D-JOINT with TRIP-APART for a separated whole carrying charge turn 1/3: passes exactly when the
# other spaces' turns of that whole sum to -1/3 modulo whole numbers.
okj = True
for other in itertools.product([Fr(a, 6) for a in range(-6, 7)], repeat=2):
    passes = whole(Fr(1, 3) + sum(other))
    okj &= passes == whole(sum(other) + Fr(1, 3))
half_only = [o for o in itertools.product([Fr(a, 2) for a in range(-2, 3)], repeat=2)]
check("K4.5 with the other spaces' turns in halves only, a separated third never passes on D-JOINT "
      f"({len(half_only)} pairs tried)", all(not whole(Fr(1, 3) + sum(o)) for o in half_only))
check("K4.6 with a third-turn on another space (-1/3 or +2/3), the separated third passes on D-JOINT: "
      "the exclusion on D-JOINT needs the other spaces' turns to be whole or half (not on file)",
      whole(Fr(1, 3) + Fr(-1, 3)) and whole(Fr(1, 3) + Fr(2, 3)) and okj)

# ---------------------------------------------------------------------------------------------
# K5. The odds
# ---------------------------------------------------------------------------------------------
print("== K5. The odds ==")
rng = random.Random(53053)
okT1 = okT3 = True
for trial in range(3000):
    K = rng.randint(1, 12)
    sep = [rng.random() < 0.5 for _ in range(K)]
    adm = [rng.random() < 0.5 for _ in range(K)]
    if not any(adm):
        continue
    raw = [Fr(rng.randint(0, 7)) if adm[o] else Fr(0) for o in range(K)]
    if sum(raw) == 0:
        continue
    odds = [v / sum(raw) for v in raw]   # any odds: add to one, zero off Adm
    pT = sum(odds[o] for o in range(K) if sep[o])
    pW = sum(odds[o] for o in range(K) if not sep[o])
    if not any(sep[o] and adm[o] for o in range(K)):
        okT1 &= (pT == 0 and pW == 1)
    rT = sum(raw[o] for o in range(K) if sep[o])
    rW = sum(raw[o] for o in range(K) if not sep[o])
    okT3 &= ((pT < 1) == (rW > 0))
check("K5.1 T1: no admitted separating option => split odds 0, one-whole odds 1 (any odds adding to one "
      "and zero off Adm; 3000 members)", okT1)
check("K5.2 T3: p < 1 EXACTLY when the admitted one-whole options carry a positive amount", okT3)
# NEAREST narrowing: options with step lengths; only the least passing step survives
opts = [("one whole", 2, True), ("one whole", 3, True), ("separating", 1, True)]
least = min(d for (_, d, ok) in opts if ok)
kept = [o for o in opts if o[2] and o[1] == least]
pT = Fr(sum(1 for o in kept if o[0] == "separating"), len(kept))
check("K5.3 where NEAREST keeps only the least passing step and only separating options lie there, p = 1: "
      "T3's p < 1 needs an admitted one-whole option at the least step", pT == 1, f"p = {pT}")
# SEPARATE read as marginals does not fix the joint placement: three couplings, equal marginals
marg = {0: Fr(1, 2), 1: Fr(1, 2)}
prod = {(a, b): marg[a] * marg[b] for a in (0, 1) for b in (0, 1)}
como = {(0, 0): Fr(1, 2), (1, 1): Fr(1, 2), (0, 1): Fr(0), (1, 0): Fr(0)}
anti = {(0, 1): Fr(1, 2), (1, 0): Fr(1, 2), (0, 0): Fr(0), (1, 1): Fr(0)}
okm = True
for J in (prod, como, anti):
    okm &= all(sum(J[(a, b)] for b in (0, 1)) == marg[a] for a in (0, 1))
    okm &= all(sum(J[(a, b)] for a in (0, 1)) == marg[b] for b in (0, 1))
together = [J[(0, 0)] + J[(1, 1)] for J in (prod, como, anti)]
check("K5.4 equal marginals for each space (each reads only its own block), three joints: P(same place) = "
      "1/2, 1, 0: SEPARATE as marginals does not give FACTOR-PLACE", okm and together == [Fr(1, 2), 1, 0],
      str(together))
# T4 on 2-D grids, Manhattan distance, exhaustive placements
okT4 = True
nT4 = 0
for side in (2, 3):
    cells = [(a, b) for a in range(side) for b in range(side)]
    for npcs in (2, 3):
        for r in (0, 1, 2):
            for trial in range(15):
                pis = []
                for _ in range(npcs):
                    raw = [Fr(rng.randint(0, 5)) for _ in cells]
                    if sum(raw) == 0:
                        raw[0] = Fr(1)
                    pis.append([v / sum(raw) for v in raw])
                tog = Fr(0)
                for xs in itertools.product(range(len(cells)), repeat=npcs):
                    near = [frozenset((i, j)) for i in range(npcs) for j in range(i + 1, npcs)
                            if abs(cells[xs[i]][0] - cells[xs[j]][0]) + abs(cells[xs[i]][1] - cells[xs[j]][1]) <= r]
                    if len(components(npcs, near)) == 1:
                        pr = Fr(1)
                        for q, xv in enumerate(xs):
                            pr *= pis[q][xv]
                        tog += pr
                reach = (npcs - 1) * r
                bound = Fr(1)
                for q in range(1, npcs):
                    bound *= max(sum(pis[q][z] for z in range(len(cells))
                                     if abs(cells[z][0] - c[0]) + abs(cells[z][1] - c[1]) <= reach) for c in cells)
                nT4 += 1
                okT4 &= tog <= bound
check(f"K5.5 T4's bound on 2-D grids, Manhattan distance ({nT4} members, exhaustive placements)", okT4)
# survival: S_n = prod (1 - p_k) = 1 for every n iff every p_k = 0 (exact, random members)
okS = True
for trial in range(200):
    n = rng.randint(1, 12)
    ps = [Fr(0) if rng.random() < 0.7 else Fr(rng.randint(1, 9), 10) for _ in range(n)]
    S = Fr(1)
    for p in ps:
        S *= (1 - p)
    okS &= ((S == 1) == all(p == 0 for p in ps))
check("K5.6 D-1: the product of (1 - p_k) is one exactly when every p_k is zero (p_k in [0, 1))", okS)

# ---------------------------------------------------------------------------------------------
# K6. Census arithmetic, parsed from the README
# ---------------------------------------------------------------------------------------------
print("== K6. The census, parsed from its own text ==")
readme = r"LEAN\patterns\particle-patterns\README.md"
with open(readme, encoding="utf-8") as fh:
    lines = fh.read().splitlines()


def table_after(head):
    i = next(t for t, L in enumerate(lines) if L.strip() == head)
    rows = []
    for L in lines[i + 1:]:
        if L.startswith("|"):
            cells = [c.strip() for c in L.strip("|").split("|")]
            if cells and cells[0] not in ("Group", "---") and not set(cells[0]) <= set("- "):
                rows.append(cells)
        elif rows:
            break
    return rows


byq = {r[0]: tuple(int(v) for v in r[1:4]) for r in table_after("**Decay modes by quantity**")}
prov = [tuple(int(v) for v in r[1:4]) for r in table_after("**Charge balance by provenance of all operands**")]
bypar = [tuple(int(v) for v in r[1:4]) for r in table_after("**Charge balance by parent label**")]
check("K6.1 charge: 2195 / 9 / 3102, adding to 5306", byq["charge"] == (2195, 9, 3102) and sum(byq["charge"]) == 5306,
      str(byq["charge"]))
check("K6.2 baryon: 2813 / 2 / 2491, adding to 5306", byq["baryon"] == (2813, 2, 2491) and sum(byq["baryon"]) == 5306)
check("K6.3 by provenance: ADMITTED 2195 of which 2192 daughter-inferred; 'all charges separately OBSERVED' 0/0/0",
      sum(r[0] for r in prov) == 2195 and prov[2][0] == 2192 and prov[1] == (0, 0, 0) and sum(map(sum, prov)) == 5306)
check("K6.4 by parent label adds to 5306", sum(map(sum, bypar)) == 5306)
alarm_lines = [L for L in lines if re.match(r"^- [SM]\d+\.\d+ \(", L)]
charge_alarms = [L for L in alarm_lines if "), charge." in L]
baryon_alarms = [L for L in alarm_lines if "), baryon." in L]
singleton = [L for L in charge_alarms if "PDG-SINGLETON" in L]
check("K6.5 alarm list: 9 charge alarms, 2 baryon alarms; 7 of the charge alarms carry PDG-SINGLETON",
      len(charge_alarms) == 9 and len(baryon_alarms) == 2 and len(singleton) == 7,
      f"{len(charge_alarms)}, {len(baryon_alarms)}, {len(singleton)}")
s040 = [L for L in lines if L.startswith("S040.104 prints")]
s041 = [L for L in lines if "S041.722 prints an antibaryon intermediate" in L]
check("K6.6 the report traces S040.104 (cited experiment names p K- gamma; endpoint Q 0 -> 0, B 1 -> 1) and "
      "S041.722 (antibaryon print with a proton among its daughters; neutral Xi_c baryon measured)",
      len(s040) == 1 and "names p K" in s040[0] and len(s041) == 1)
print("     README: " + s040[0].split(" The mode")[0])
print("     README: " + s041[0][s041[0].index("S041.722 prints"):].split(" S032")[0])

print()
print("FAILED:", len(FAILS), FAILS if FAILS else "none")
