"""DERIVE-OUTGOING-WHOLES: exact checks of Steps 1 to 4.

Run: python -I -B -X utf8 outgoing_wholes_checks.py > outgoing_wholes_checks_output.txt

Every check is exact (fractions.Fraction, whole numbers, or sympy symbolic algebra).
No number is rounded. Random members are drawn with fixed seeds so the run repeats.
A check prints PASS or FAIL; the last line gives the number of FAILs.

Sections:
  A  Step 1, O1: the outgoing wholes as the classes of "not apart" (exhaustive for n <= 5,
     random up to n = 12).
  B  Step 1, O2: additive totals and the amount of energy with its terms between parts.
  C  Step 2, N2/N3: standing waves that do not vary along the base of a warped Form
     (GEO-S-1 in two charts) and the product class (symbolic).
  D  Step 2, the readings route: D-SPACE and D-JOINT on a split; the lone third.
  E  Step 3, the odds: T1 (zero split when no admitted separating option), T3 (size),
     the converse with positive amounts, T4 (independent placements).
  F  Step 4, the census arithmetic as printed in the particle-patterns README (S3).
"""
import itertools
import random
from fractions import Fraction as Fr

import sympy as sp

FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def pairs(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def classes_of(n, apart):
    """Classes of the equivalence closure of 'not apart' (union-find)."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (i, j) in pairs(n):
        if not apart[(i, j)]:
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[ri] = rj
    groups = {}
    for x in range(n):
        groups.setdefault(find(x), []).append(x)
    return [frozenset(g) for g in groups.values()]


def is_apart(apart, i, j):
    if i == j:
        return False
    return apart[(min(i, j), max(i, j))]


def set_partitions(items):
    items = list(items)
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        for k in range(len(part)):
            yield part[:k] + [part[k] | {first}] + part[k + 1:]
        yield part + [frozenset({first})]


def blocks_pairwise_apart(blocks, apart):
    for a, b in itertools.combinations(blocks, 2):
        for i in a:
            for j in b:
                if not is_apart(apart, i, j):
                    return False
    return True


# ---------------------------------------------------------------------------
# A. Step 1, Theorem O1
# ---------------------------------------------------------------------------
print("== A. Step 1, O1: outgoing wholes as classes of 'not apart' ==")
for n in range(1, 6):
    P = pairs(n)
    parts = [list(map(frozenset, p)) for p in set_partitions(range(n))]
    a1 = a2 = a3 = a3b = a4 = True
    nrel = 0
    for bits in itertools.product([False, True], repeat=len(P)):
        nrel += 1
        apart = dict(zip(P, bits))
        C = classes_of(n, apart)
        # A1 partition
        allp = sorted(x for c in C for x in c)
        a1 &= (allp == list(range(n)))
        # A2 different classes are apart
        for c, d in itertools.combinations(C, 2):
            for i in c:
                for j in d:
                    a2 &= is_apart(apart, i, j)
        # A3 every pairwise-apart partition coarsens the classes; the classes are one
        a3b &= blocks_pairwise_apart(C, apart)
        for B in parts:
            if blocks_pairwise_apart(B, apart):
                for c in C:
                    a3 &= any(c <= b for b in B)
        # A4 decay iff >= 2 classes iff an apart cut exists
        cut = False
        for r in range(1, n):
            for Q in itertools.combinations(range(n), r):
                Qs = set(Q)
                if all(is_apart(apart, i, j) for i in Qs for j in range(n) if j not in Qs):
                    cut = True
        a4 &= ((len(C) >= 2) == cut)
    check(f"A1 n={n}: the classes partition the pieces ({nrel} apart relations)", a1)
    check(f"A2 n={n}: pieces in different classes are apart", a2)
    check(f"A3 n={n}: the classes are pairwise apart, and every pairwise-apart partition "
          f"({len(parts)} partitions) is a union of classes", a3 and a3b)
    check(f"A4 n={n}: two or more classes iff some nonempty proper set is apart from the rest", a4)

rng = random.Random(661)
ok1 = ok2 = ok4 = True
for trial in range(400):
    n = rng.randint(2, 12)
    P = pairs(n)
    prob = rng.choice([Fr(1, 10), Fr(1, 2), Fr(9, 10)])
    apart = {p: (rng.random() < float(prob)) for p in P}
    C = classes_of(n, apart)
    ok1 &= sorted(x for c in C for x in c) == list(range(n))
    for c, d in itertools.combinations(C, 2):
        ok2 &= all(is_apart(apart, i, j) for i in c for j in d)
    if len(C) >= 2:
        Qs = set(C[0])
        ok4 &= all(is_apart(apart, i, j) for i in Qs for j in range(n) if j not in Qs)
check("A1-A2-A4 random: 400 members, n from 2 to 12", ok1 and ok2 and ok4)

# ---------------------------------------------------------------------------
# B. Step 1, Theorem O2
# ---------------------------------------------------------------------------
print("== B. Step 1, O2: totals over the wholes ==")
rng = random.Random(1470)
okB1 = okB2 = okB3 = True
for trial in range(500):
    n = rng.randint(1, 9)
    P = pairs(n)
    apart = {p: rng.random() < 0.5 for p in P}
    C = classes_of(n, apart)
    # additive readings: three of them (any additive totals: charge, signed baryon number,
    # one component of momentum, in one observer's units)
    R = [[Fr(rng.randint(-9, 9), rng.randint(1, 6)) for _ in range(3)] for _ in range(n)]
    total = [sum(R[p][k] for p in range(n)) for k in range(3)]
    per_class = [[sum(R[p][k] for p in c) for k in range(3)] for c in C]
    okB1 &= all(sum(pc[k] for pc in per_class) == total[k] for k in range(3))
    # A3 per event: the parent's totals equal the outcome's totals on every outcome of
    # positive odds; so the wholes' totals add to the parent's
    parent = list(total)
    okB2 &= all(sum(pc[k] for pc in per_class) == parent[k] for k in range(3))
    # energy: own amounts e_p >= 0 and terms between parts b_pq (any sign)
    e = [Fr(rng.randint(0, 20), rng.randint(1, 5)) for _ in range(n)]
    b = {pq: Fr(rng.randint(-15, 5), rng.randint(1, 7)) for pq in P}
    complete = sum(e) + sum(b.values())
    owner = {}
    for idx, c in enumerate(C):
        for x in c:
            owner[x] = idx
    E_whole = [sum(e[x] for x in c) + sum(b[(i, j)] for (i, j) in P if i in c and j in c) for c in C]
    between = sum(b[(i, j)] for (i, j) in P if owner[i] != owner[j])
    okB3 &= (complete == sum(E_whole) + between)
    # each term is owned once: within one whole, or between one pair of wholes
    within = sum(1 for (i, j) in P if owner[i] == owner[j])
    across = sum(1 for (i, j) in P if owner[i] != owner[j])
    okB3 &= (within + across == len(P))
check("B1 the wholes' additive totals add to the outcome's (500 members)", okB1)
check("B2 with A3 per event, the wholes' additive totals add to the parent's", okB2)
check("B3 complete amount = sum of the wholes' own amounts + the terms between wholes; "
      "each term owned once", okB3)

# ---------------------------------------------------------------------------
# C. Step 2, Theorems N2 and N3 (symbolic)
# ---------------------------------------------------------------------------
print("== C. Step 2, N2/N3: warped Forms and the product class ==")


def laplacian(f, coords, gdiag, sG=None):
    """Laplacian of f for a diagonal metric gdiag in coordinates coords. sG is the square root
    of the determinant on the chart's open set (given where sympy cannot take the root itself:
    sin(theta) > 0 on 0 < theta < pi)."""
    G = sp.prod(gdiag)
    if sG is None:
        sG = sp.sqrt(G)
    return sp.simplify(sum(sp.diff(sG / gi * sp.diff(f, x), x) for x, gi in zip(coords, gdiag)) / sG)


eta, al, be = sp.symbols('eta alpha beta', real=True)
m, nn = sp.symbols('m n', integer=True)
gH = [sp.Integer(1), sp.cos(eta) ** 2, sp.sin(eta) ** 2]
# C1: a wave that does not vary along eta (the base): Laplacian = sec^2 f_aa + csc^2 f_bb
F = sp.Function('F')(al, be)
lapF = laplacian(F, [eta, al, be], gH)
target = F.diff(al, 2) / sp.cos(eta) ** 2 + F.diff(be, 2) / sp.sin(eta) ** 2
check("C1a GEO-S-1 (Hopf chart): for every F(alpha, beta), Laplacian F = sec^2(eta) F_aa "
      "+ csc^2(eta) F_bb", sp.simplify(lapF - target) == 0)
# independence of 1, sec^2, csc^2 on (0, pi/2): the Wronskian at eta = pi/6 is not zero
fs = [sp.Integer(1), 1 / sp.cos(eta) ** 2, 1 / sp.sin(eta) ** 2]
W = sp.Matrix([[sp.diff(f, eta, k) for f in fs] for k in range(3)]).det()
Wv = sp.nsimplify(sp.simplify(W.subs(eta, sp.pi / 6)))
check("C1b 1, sec^2(eta), csc^2(eta) are linearly independent (Wronskian at pi/6, exact)",
      Wv != 0, f"W(pi/6) = {Wv}")
# the consequence for the modes: e^{i(m alpha + n beta)} is a standing wave only at m = n = 0
f = sp.exp(sp.I * (m * al + nn * be))
ratio = sp.simplify(laplacian(f, [eta, al, be], gH) / f)
check("C1c Laplacian e^{i(m a + n b)} / e^{i(m a + n b)} = -m^2 sec^2 - n^2 csc^2",
      sp.simplify(ratio - (-m ** 2 / sp.cos(eta) ** 2 - nn ** 2 / sp.sin(eta) ** 2)) == 0)
okc = True
for mm in range(-3, 4):
    for n2 in range(-3, 4):
        r = ratio.subs({m: mm, nn: n2})
        const = sp.simplify(sp.diff(r, eta)) == 0
        okc &= (const == (mm == 0 and n2 == 0))
check("C1d on GEO-S-1 a piece that varies only along alpha, beta is a standing wave exactly "
      "when it is constant (m, n from -3 to 3)", okc)
# every split of {eta, alpha, beta} into two nonempty sets has a side without eta
splits = []
dims = ['eta', 'alpha', 'beta']
for r in range(1, 3):
    for Dp in itertools.combinations(dims, r):
        Dpp = tuple(d for d in dims if d not in Dp)
        splits.append((Dp, Dpp))
check("C1e each of the 6 ordered splits of the Hopf chart's three coordinates leaves one side "
      "without eta", all(('eta' not in a) or ('eta' not in b) for a, b in splits), str(len(splits)))

# C2: the hyperspherical chart, g = diag(1, sin^2 chi, sin^2 chi sin^2 theta)
chi, th, ph = sp.symbols('chi theta phi', real=True)
gS = [sp.Integer(1), sp.sin(chi) ** 2, sp.sin(chi) ** 2 * sp.sin(th) ** 2]
G2 = sp.Function('G')(th, ph)
sGS = sp.sin(chi) ** 2 * sp.sin(th)   # the root of det g on 0 < chi < pi, 0 < theta < pi
lapG = laplacian(G2, [chi, th, ph], gS, sGS)
lapS2 = (sp.diff(sp.sin(th) * sp.diff(G2, th), th) / sp.sin(th) + sp.diff(G2, ph, 2) / sp.sin(th) ** 2)
check("C2a GEO-S-1 (hyperspherical chart): for every G(theta, phi), Laplacian G = "
      "csc^2(chi) Laplacian_{S2} G", sp.simplify(lapG - lapS2 / sp.sin(chi) ** 2) == 0)
fs2 = [sp.Integer(1), 1 / sp.sin(chi) ** 2]
W2 = sp.Matrix([[sp.diff(f, chi, k) for f in fs2] for k in range(2)]).det()
check("C2b 1, csc^2(chi) are linearly independent (Wronskian at pi/4, exact)",
      sp.simplify(W2.subs(chi, sp.pi / 4)) != 0, f"W(pi/4) = {sp.simplify(W2.subs(chi, sp.pi / 4))}")
H = sp.Function('H')(ph)
lapH = laplacian(H, [chi, th, ph], gS, sGS)
check("C2c a piece varying only along phi: Laplacian H = H'' / (sin^2 chi sin^2 theta)",
      sp.simplify(lapH - sp.diff(H, ph, 2) / (sp.sin(chi) ** 2 * sp.sin(th) ** 2)) == 0)

# C3: the product class (flat two-torus): a piece varying along x only is a standing wave
x, y = sp.symbols('x y', real=True)
k = sp.symbols('k', integer=True)
fx = sp.exp(sp.I * k * x)
r3 = sp.simplify(laplacian(fx, [x, y], [sp.Integer(1), sp.Integer(1)]) / fx)
check("C3 product class: on the flat two-torus e^{ikx} is a standing wave for every k "
      "(eigenvalue -k^2): dimension pieces pass there", sp.simplify(r3 + k ** 2) == 0)

# ---------------------------------------------------------------------------
# D. Step 2, the readings route
# ---------------------------------------------------------------------------
print("== D. Step 2, the readings route ==")


def whole(q):
    return q.denominator == 1


okD1 = True
nD1 = 0
for D in range(2, 5):
    for J in itertools.product(range(0, 3), repeat=D):
        for B in set_partitions(range(D)):
            nD1 += 1
            # D-SPACE with ALL-TURNS: every basic reading whole; each group's readings whole
            okD1 &= all(whole(Fr(J[i])) for b in B for i in b)
check(f"D1 D-SPACE: a split of whole basic readings leaves every piece's readings whole "
      f"({nD1} splits)", okD1)
okD2 = True
nfail = 0
ntot = 0
for D in range(2, 5):
    for Jn in itertools.product(range(-3, 4), repeat=D):
        J = [Fr(v, 3) for v in Jn]
        if not whole(sum(J)):
            continue
        dspace = all(whole(v) for v in J)
        djoint = whole(sum(J))
        # domain_tests_general: D-SPACE => D-JOINT; D-JOINT and not D-SPACE iff sum whole and
        # some part not whole
        okD2 &= (not dspace) or djoint
        okD2 &= ((djoint and not dspace) == (whole(sum(J)) and any(not whole(v) for v in J)))
        for B in set_partitions(range(D)):
            if len(B) < 2:
                continue
            ntot += 1
            passes = all(whole(sum(J[i] for i in b)) for b in B)
            if not passes:
                nfail += 1
            # a split fails under D-JOINT only if some reading is not whole
            okD2 &= passes or (not dspace)
check(f"D2 D-JOINT per group: of {ntot} splits of parents whole on the joint turn "
      f"(readings in thirds), {nfail} fail; every failing split has a part that is not whole", okD2)
third = sp.expand_complex(sp.exp(2 * sp.pi * sp.I / 3))
check("D3a a lone third: one trip multiplies by e^{2 pi i/3} = -1/2 + i sqrt(3)/2, not 1",
      sp.simplify(third - (-sp.Rational(1, 2) + sp.I * sp.sqrt(3) / 2)) == 0
      and sp.re(third) == -sp.Rational(1, 2) and sp.im(third) != 0, str(third))
check("D3b 1/3 + k/2 is never whole: 6(1/3 + k/2) = 2 + 3k is never a multiple of 6 "
      "(3k mod 6 is 0 or 3, never 4); checked for k from -1000 to 1000 as well",
      all(not whole(Fr(1, 3) + Fr(kk, 2)) for kk in range(-1000, 1001)) and
      all((3 * kk) % 6 in (0, 3) for kk in range(6)))

# ---------------------------------------------------------------------------
# E. Step 3, the odds
# ---------------------------------------------------------------------------
print("== E. Step 3, the odds ==")
rng = random.Random(53)
okE1 = okE2 = okE3 = True
for trial in range(2000):
    K = rng.randint(1, 10)
    sep = [rng.random() < 0.5 for _ in range(K)]
    adm = [rng.random() < 0.6 for _ in range(K)]       # passes Granularity and carries the totals
    # any odds that add to one and vanish off the admitted options (registry 2.2, A3 per event)
    w = [Fr(rng.randint(0, 9)) if adm[o] else Fr(0) for o in range(K)]
    if sum(w) == 0:
        continue
    P = [wi / sum(w) for wi in w]
    pT = sum(P[o] for o in range(K) if sep[o])
    pW = sum(P[o] for o in range(K) if not sep[o])
    if not any(sep[o] and adm[o] for o in range(K)):
        okE1 &= (pT == 0 and pW == 1)
    # T3 with ODDS-SHARE and a positive together amount
    rhoT = sum(w[o] for o in range(K) if sep[o])
    rho1 = sum(w[o] for o in range(K) if not sep[o])
    if rho1 > 0:
        okE2 &= (pT == rhoT / (rhoT + rho1)) and (pT < 1) and (pT <= rhoT / rho1)
    # the converse on positive amounts at every admitted option (C2 with OPT-PLACE)
    wpos = [Fr(rng.randint(1, 9)) if adm[o] else Fr(0) for o in range(K)]
    Ppos = [wi / sum(wpos) for wi in wpos]
    pTpos = sum(Ppos[o] for o in range(K) if sep[o])
    okE3 &= ((pTpos > 0) == any(sep[o] and adm[o] for o in range(K)))
check("E1 T1: no admitted separating option => split odds 0 and together odds 1 (2000 members)", okE1)
check("E2 T3: p = rho_T/(rho_T + rho_1) < 1 and p <= rho_T/rho_1 when rho_1 > 0", okE2)
check("E3 converse: with a positive amount at every admitted option, p > 0 iff an admitted "
      "separating option exists", okE3)

# T4: independent placements (FACTOR-PLACE) on a line of cells, not apart = within reach r
okE4 = True
nE4 = 0
for cells in range(2, 6):
    for npcs in range(2, 4):
        for r in range(0, 2):
            for trial in range(40):
                pis = []
                for _ in range(npcs):
                    raw = [Fr(rng.randint(0, 6)) for _ in range(cells)]
                    if sum(raw) == 0:
                        raw[0] = Fr(1)
                    pis.append([v / sum(raw) for v in raw])
                together = Fr(0)
                for xs in itertools.product(range(cells), repeat=npcs):
                    apart = {(i, j): abs(xs[i] - xs[j]) > r for (i, j) in pairs(npcs)}
                    if len(classes_of(npcs, apart)) == 1:
                        pr = Fr(1)
                        for p_, xv in enumerate(xs):
                            pr *= pis[p_][xv]
                        together += pr
                reach = (npcs - 1) * r
                bound = Fr(1)
                for p_ in range(1, npcs):
                    best = max(sum(pis[p_][z] for z in range(cells) if abs(z - c0) <= reach)
                               for c0 in range(cells))
                    bound *= best
                nE4 += 1
                okE4 &= (together <= bound)
check(f"E4 T4: under independent placements the together share <= product over the other "
      f"pieces of the largest share within reach (n-1)r ({nE4} members, exhaustive placements)", okE4)

# ---------------------------------------------------------------------------
# F. Step 4: the census arithmetic as printed (particle-patterns README, S3, lines 308-335)
# ---------------------------------------------------------------------------
print("== F. Step 4, the census as printed ==")
modes = 5306
charge = (2195, 9, 3102)
baryon = (2813, 2, 2491)
check("F1 charge: 2195 + 9 + 3102 = 5306 listing modes", sum(charge) == modes)
check("F2 baryon: 2813 + 2 + 2491 = 5306", sum(baryon) == modes)
by_parent = [(2, 0, 6), (2193, 9, 3096)]
check("F3 by parent label: (2 + 0 + 6) + (2193 + 9 + 3096) = 5306",
      sum(sum(t) for t in by_parent) == modes)
prov = [(2, 0, 3), (0, 0, 0), (2192, 9, 2832), (1, 0, 267)]
check("F4 by provenance: the four rows add to 5306; ADMITTED 2 + 0 + 2192 + 1 = 2195; "
      "ALARM 0 + 0 + 9 + 0 = 9", sum(sum(t) for t in prov) == modes and
      sum(t[0] for t in prov) == 2195 and sum(t[1] for t in prov) == 9)
check("F5 of the 2195 charge admissions, 2192 use a daughter-inferred charge; 0 modes have "
      "every participant's charge OBSERVED", prov[2][0] == 2192 and prov[1] == (0, 0, 0))

print()
print("FAILED:", len(FAILS), FAILS if FAILS else "none")
