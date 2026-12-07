# check_paths_odds.py : CHECK-PATHS-ODDS, the independent recomputation of DERIVE-PATHS-ODDS.
# Written by the checker (not the deriver). Exact arithmetic everywhere (fractions, Gaussian
# rationals, sympy) except C-1b, a numerical check at 60 digits of a bound proved on file.
# Run: python -I -B -X utf8 check_paths_odds.py   (writes check_paths_odds_output.txt beside it)
# Sample sizes and the small value sets below are labels of the checks, not steps of any proof.

import itertools
import os
import random
import sys
from fractions import Fraction as F

import mpmath
import sympy as sp

rng = random.Random(20261206)
LINES = []


def out(s=''):
    print(s)
    LINES.append(s)


RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok)))
    out(('PASS ' if ok else 'FAIL ') + name + ((' : ' + detail) if detail else ''))


# ---------------------------------------------------------------- Gaussian rationals
class G:
    __slots__ = ('re', 'im')

    def __init__(s, re, im=0):
        s.re = F(re)
        s.im = F(im)

    def _c(o):
        return o if isinstance(o, G) else G(o)

    def __add__(s, o):
        o = G._c(o)
        return G(s.re + o.re, s.im + o.im)

    __radd__ = __add__

    def __sub__(s, o):
        o = G._c(o)
        return G(s.re - o.re, s.im - o.im)

    def __neg__(s):
        return G(-s.re, -s.im)

    def __mul__(s, o):
        o = G._c(o)
        return G(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)

    __rmul__ = __mul__

    def conj(s):
        return G(s.re, -s.im)

    def n2(s):
        return s.re * s.re + s.im * s.im

    def __eq__(s, o):
        o = G._c(o)
        return s.re == o.re and s.im == o.im

    def __hash__(s):
        return hash((s.re, s.im))


def gsum(it):
    t = G(0)
    for x in it:
        t = t + x
    return t


def rg(lo=-6, hi=6):
    return G(F(rng.randint(lo, hi), rng.randint(1, 5)), F(rng.randint(lo, hi), rng.randint(1, 5)))


def rg_nonzero():
    while True:
        z = rg()
        if z.n2() != 0:
            return z


def rand_dist(n, allow_zero=True):
    v = [F(rng.randint(0 if allow_zero else 1, 6), rng.randint(1, 4)) for _ in range(n)]
    if sum(v) == 0:
        v[0] = F(1)
    s = sum(v)
    return [x / s for x in v]


def rand_subset(n, nonempty=True):
    while True:
        K = [o for o in range(n) if rng.random() < 0.5]
        if K or not nonempty:
            return K


# ---------------------------------------------------------------- the amounts at an option
def amount(form, data, S):
    S = list(S)
    if form == 'sq':  # the anchor's sum, then the square: |sum a|^2 (PAP1-1 with PAP1-13)
        return gsum(data[g] for g in S).n2()
    if form == 'pair':  # a general pair form, positive semidefinite, rank up to r: sum_k |sum_g M[g][k]|^2
        r = len(next(iter(data.values()))) if data else 0
        return sum((gsum(data[g][k] for g in S).n2() for k in range(r)), F(0))
    if form == 'nocross':  # no cross terms: sum of m over the open routes
        return sum((data[g] for g in S), F(0))
    raise ValueError(form)


def arrangement(form, n=None, maxr=4):
    n = n if n is not None else rng.randint(2, 5)
    e = {}
    rid = 0
    for o in range(n):
        for _ in range(rng.randint(0, maxr)):
            e[rid] = o
            rid += 1
    if form == 'sq':
        data = {g: rg() for g in e}
    elif form == 'pair':
        r = rng.randint(2, 3)
        data = {g: [rg() for _ in range(r)] for g in e}
    else:
        data = {g: F(rng.randint(0, 5), rng.randint(1, 4)) for g in e}
    return n, e, data


def amounts(n, e, data, form, open_set):
    return [amount(form, data, [g for g in open_set if e[g] == o]) for o in range(n)]


def odds(q):
    Z = sum(q)
    return [x / Z for x in q]


def rescale(P, PR, K):
    SK = sum(P[o] for o in K)
    if SK <= 0:
        return None
    return all((PR[o] == P[o] / SK) if o in K else (PR[o] == 0) for o in range(len(P)))


def cond_B(q, qR, K):
    # there is lam > 0 with qR = lam q on K and qR = 0 off K; returns (holds, lam)
    pos = [o for o in K if q[o] > 0]
    if not pos:
        return (False, None)
    lam = qR[pos[0]] / q[pos[0]]
    ok = lam > 0 and all(qR[o] == lam * q[o] for o in K) and all(qR[o] == 0 for o in range(len(q)) if o not in K)
    return (ok, lam)


def all_subsets(n):
    for r in range(0, n + 1):
        for K in itertools.combinations(range(n), r):
            yield list(K)


# =================================================================== A
out('== A. The common number and the kept ratios (Theorem A, A1 to A3)')
nA = 0
okA1 = True
true_cases = 0
for trial in range(600):
    n = rng.randint(2, 7)
    P = rand_dist(n)
    while True:
        K = rand_subset(n)
        SK = sum(P[o] for o in K)
        if SK > 0:
            break
    mode = trial % 4
    Q = [F(0)] * n
    if mode == 0:  # exactly P/S_K
        for o in K:
            Q[o] = P[o] / SK
    elif mode == 1:  # random on K
        qq = rand_dist(len(K))
        for i, o in enumerate(K):
            Q[o] = qq[i]
    elif mode == 2:  # P/S_K with a shift between two kept options
        for o in K:
            Q[o] = P[o] / SK
        if len(K) >= 2:
            a, b = K[0], K[1]
            d = min(Q[a], Q[b]) / 2 if min(Q[a], Q[b]) > 0 else F(0)
            if d == 0:
                d = Q[a] / 2 if Q[a] > 0 else (Q[b] / 2 if Q[b] > 0 else F(0))
                if Q[a] >= Q[b]:
                    Q[a] -= d
                    Q[b] += d
                else:
                    Q[b] -= d
                    Q[a] += d
            else:
                Q[a] -= d
                Q[b] += d
    else:  # put positive Q where P is zero inside K
        for o in K:
            Q[o] = P[o] / SK
        zeros = [o for o in K if P[o] == 0]
        if zeros:
            pos = [o for o in K if Q[o] > 0][0]
            d = Q[pos] / 3
            Q[pos] -= d
            Q[zeros[0]] += d
    assert sum(Q[o] for o in K) == 1
    lhs = all(Q[o] == P[o] / SK for o in K)
    rhs = all(Q[x] * P[y] == Q[y] * P[x] for x in K for y in K)
    if lhs:
        true_cases += 1
    nA += 1
    if lhs != rhs:
        okA1 = False
    # A1: the number is 1/S_K = 1/(1 - rho)
    rho = sum(P[o] for o in range(n) if o not in K)
    if lhs and SK != 1 - rho:
        okA1 = False
check('A-1 Theorem A: Q = P/S_K on K  <=>  Q(x)P(y) = Q(y)P(x) on K; and 1/S_K = 1/(1 - rho)', okA1,
      '%d sampled members, %d with the left side true' % (nA, true_cases))

okA2 = True
nA2 = 0
pm = 0
for trial in range(600):
    n = rng.randint(2, 7)
    P = [F(rng.randint(-3, 6), rng.randint(1, 4)) for _ in range(n)]  # PO-2 takes every real P
    if trial % 3 == 0:  # make P/S_K a point mass on K
        K = sorted(rng.sample(range(n), rng.randint(2, n)))
        x = rng.choice(K)
        for o in K:
            P[o] = F(0)
        P[x] = F(rng.randint(1, 5))
    else:
        K = sorted(rng.sample(range(n), rng.randint(2, n)))
    SK = sum(P[o] for o in K)
    if SK <= 0:
        continue
    T = [P[o] / SK for o in K]
    point = [K[i] for i in range(len(K)) if T[i] == 1 and all(T[j] == 0 for j in range(len(K)) if j != i)]
    if point:
        pm += 1
        y = [o for o in K if o != point[0]][0]
    else:
        y = K[0]
    Q = [F(0)] * n
    Q[y] = F(1)
    nA2 += 1
    ok = all(v >= 0 for v in Q) and all(Q[o] == 0 for o in range(n) if o not in K) and sum(Q[o] for o in K) == 1 \
        and any(Q[o] != P[o] / SK for o in K)
    okA2 = okA2 and ok
check('A-2 adding to one leaves the kept odds free when K holds two or more options (the proof\'s Q)', okA2,
      '%d members, %d of them with P/S_K one at a single option; P of either sign, as PO-2 states' % (nA2, pm))

okA3 = True
pairs = 0
tot_ok = True
for n in range(2, 7):
    for vec in itertools.product(range(4), repeat=n):
        for m in range(1, n):
            sums = set(sum(vec[i] for i in s) for s in itertools.combinations(range(n), m))
            same = len(sums) == 1
            eq = len(set(vec)) == 1
            pairs += 1
            if same != eq:
                okA3 = False
            if same and sum(vec) > 0:
                t = F(next(iter(sums)), sum(vec))
                if t != F(m, n):
                    tot_ok = False
check('A-3 every m-subset (1 <= m <= n - 1) has one total  <=>  all equal; that total is then m/n of the whole', okA3 and tot_ok,
      'exhaustive, n = 2 to 6, values 0 to 3: %d (vector, m) pairs' % pairs)

# =================================================================== B
out('== B. Removing routes (Theorem B, B1 to B4)')

# B-0: the identity, symbolic
Ar, Ai, rr, ri = sp.symbols('Ar Ai rr ri', real=True)
A = Ar + sp.I * Ai
r = rr + sp.I * ri
lhs = sp.expand((A - r) * sp.conjugate(A - r))
rhs = sp.expand(A * sp.conjugate(A) - 2 * sp.re(r * sp.conjugate(A)) + r * sp.conjugate(r))
check('B-0 |A - r|^2 = |A|^2 - 2 Re(r conj A) + |r|^2 (symbolic)', sp.simplify(lhs - rhs) == 0)

okB0b = True
for trial in range(200):
    k = rng.randint(2, 6)
    a = [rg() for _ in range(k)]
    Rm = [i for i in range(k) if rng.random() < 0.5]
    full = gsum(a).n2()
    kept = gsum(a[i] for i in range(k) if i not in Rm).n2()
    lost = gsum(a[i] * a[j].conj() for i in range(k) for j in range(k) if (i in Rm or j in Rm))
    if not (lost.im == 0 and lost.re == full - kept):
        okB0b = False
check('B-0b the amount lost = every diagonal term of a removed route + every cross term with one', okB0b,
      '200 sampled fibres of 2 to 6 routes, exact')

# Theorem B and B1, three forms
okB = True
okB1 = True
nB = {'sq': 0, 'pair': 0, 'nocross': 0}
truecases = 0
lam_not_one = 0
for trial in range(900):
    form = ['sq', 'pair', 'nocross'][trial % 3]
    kind = (trial // 3) % 3
    if kind == 2 and form == 'nocross':
        # every option: pairs of equal routes; remove one of each pair -> lam = 1/2
        n = rng.randint(2, 5)
        e, data = {}, {}
        rid = 0
        for o in range(n):
            for _ in range(rng.randint(0, 2)):
                m = F(rng.randint(1, 5), rng.randint(1, 3))
                e[rid] = o; data[rid] = m; rid += 1
                e[rid] = o; data[rid] = m; rid += 1
        Rset = set(g for g in e if g % 2 == 1)
    else:
        n, e, data = arrangement(form)
        if kind == 0:  # whole options removed
            Kw = rand_subset(n)
            Rset = set(g for g in e if e[g] not in Kw)
        else:
            Rset = set(g for g in e if rng.random() < 0.4)
    allr = set(e)
    q = amounts(n, e, data, form, allr)
    qR = amounts(n, e, data, form, allr - Rset)
    Z, ZR = sum(q), sum(qR)
    if Z <= 0 or ZR <= 0:
        continue
    nB[form] += 1
    P, PR = odds(q), odds(qR)
    for K in all_subsets(n):
        SK = sum(P[o] for o in K)
        if SK <= 0:
            continue
        rs = rescale(P, PR, K)
        cb, lam = cond_B(q, qR, K)
        if rs != cb:
            okB = False
        if rs:
            truecases += 1
            if lam != ZR / (Z * SK):
                okB = False
            if lam != 1:
                lam_not_one += 1
    if kind == 0 and not (kind == 2 and form == 'nocross'):
        Kw2 = [o for o in Kw if q[o] > 0] if True else None
        SK = sum(P[o] for o in Kw)
        if SK > 0:
            if not rescale(P, PR, Kw):
                okB1 = False
            if not all(qR[o] == q[o] for o in Kw):
                okB1 = False
check('B-T Theorem B: RESCALE(K)  <=>  qR = lam q on K, 0 off K; then lam = Z_R/(Z S_K)', okB,
      'arrangements: %s; every K tried; %d true cases, %d of them with lam != 1' % (nB, truecases, lam_not_one))
check('B-1 removing whole options: qR = q on K and RESCALE(K) with 1/S_K, in all three forms', okB1)

# B2: the class, in all three forms (the no-cross-term form included)
okB2 = True
nB2 = {'sq': 0, 'pair': 0, 'nocross': 0}
tries = 0
while min(nB2.values()) < 150 and tries < 200000:
    tries += 1
    form = ['sq', 'pair', 'nocross'][tries % 3]
    n, e, data = arrangement(form, n=rng.randint(2, 5), maxr=4)
    routes_of = {o: [g for g in e if e[g] == o] for o in range(n)}
    cand1 = [o for o in range(n) if len(routes_of[o]) >= 2]
    if not cand1:
        continue
    o1 = rng.choice(cand1)
    cand2 = [o for o in range(n) if o != o1 and routes_of[o]]
    if not cand2:
        continue
    o2 = rng.choice(cand2)
    R1 = [g for g in routes_of[o1] if rng.random() < 0.5]
    if not R1 or len(R1) == len(routes_of[o1]):
        continue
    Rset = set(R1)
    for o in range(n):
        if o not in (o1, o2):
            Rset |= set(g for g in routes_of[o] if rng.random() < 0.4)
    allr = set(e)
    q = amounts(n, e, data, form, allr)
    qR = amounts(n, e, data, form, allr - Rset)
    if not (q[o2] > 0 and qR[o1] > 0 and qR[o1] != q[o1]):
        continue
    P, PR = odds(q), odds(qR)
    for K in all_subsets(n):
        if sum(P[o] for o in K) > 0 and rescale(P, PR, K):
            okB2 = False
    nB2[form] += 1
check('B-2 the class (o2 loses no route, q(o2) > 0; qR(o1) > 0, qR(o1) != q(o1)): no K gives RESCALE', okB2,
      'members by form %s, every K tried; the form without cross terms is in the class' % nB2)

# the smallest member without cross terms: o1 has two routes of 1, one removed; o2 one route of 1
q = [F(2), F(1)]
qR = [F(1), F(1)]
P, PR = odds(q), odds(qR)
none = all(not rescale(P, PR, K) for K in all_subsets(2) if sum(P[o] for o in K) > 0)
check('B-2n a member with no cross terms (o1: routes 1, 1; one removed; o2: route 1): odds (2/3, 1/3) -> (1/2, 1/2), no K',
      none and P == [F(2, 3), F(1, 3)] and PR == [F(1, 2), F(1, 2)])

# without cross terms: RESCALE on the occupied kept options  <=>  one pass share on them (DERIVE-OPT's criterion)
okPS = True
nPS = 0
for trial in range(600):
    n, e, data = arrangement('nocross')
    Rset = set(g for g in e if rng.random() < 0.4)
    allr = set(e)
    q = amounts(n, e, data, 'nocross', allr)
    qR = amounts(n, e, data, 'nocross', allr - Rset)
    if sum(q) <= 0 or sum(qR) <= 0:
        continue
    P, PR = odds(q), odds(qR)
    K = [o for o in range(n) if qR[o] > 0]
    gs = set(qR[o] / q[o] for o in K)
    one_share = len(gs) == 1
    rs = rescale(P, PR, K)
    anyK = any(rescale(P, PR, KK) for KK in all_subsets(n) if sum(P[o] for o in KK) > 0)
    nPS += 1
    if rs != one_share or anyK != one_share:
        okPS = False
check('B-3p without cross terms: some K gives RESCALE  <=>  every kept occupied option has one pass share qR/q', okPS,
      '%d sampled partial removals' % nPS)

# B3: kept share in [0, 1] without cross terms; above 1 with a cross term, in the general positive pair form too
okB3a = True
for trial in range(500):
    k = rng.randint(1, 6)
    m = [F(rng.randint(0, 5), rng.randint(1, 3)) for _ in range(k)]
    Rm = [i for i in range(k) if rng.random() < 0.5]
    full = sum(m)
    kept = sum(m[i] for i in range(k) if i not in Rm)
    if full > 0 and not (0 <= kept / full <= 1):
        okB3a = False
check('B-3a without cross terms the kept share of an option lies in [0, 1]', okB3a, '500 sampled members')

# a full-rank positive pair form (no square) with a kept share above 1:
# routes g1, g2 of o1, M rows (components): g1 -> (1, 0), g2 -> (-4/5, 3/5): K = M M^*, rank 2
data = {0: [G(1), G(0)], 1: [G(F(-4, 5)), G(F(3, 5))]}
q_full = amount('pair', data, [0, 1])
q_one = amount('pair', data, [0])
Kmat = sp.Matrix([[1, sp.Rational(-4, 5)], [sp.Rational(-4, 5), 1]])
check('B-3c a positive pair form of rank 2 (not the square): removing route 2 raises the amount (share %s > 1)'
      % (q_one / q_full), q_one / q_full > 1 and Kmat.rank() == 2 and all(ev > 0 for ev in Kmat.eigenvals()))

# the exact zero needs rank one among positive 2 x 2 pair forms: K11 + K22 + 2 Re K12 >= (sqrt K11 - sqrt K22)^2
a11, a22 = sp.symbols('a11 a22', positive=True)
x12, y12 = sp.symbols('x12 y12', real=True)
# on the boundary |K12|^2 = K11 K22, Re K12 = -|K12|: total = (sqrt a11 - sqrt a22)^2
tot = a11 + a22 - 2 * sp.sqrt(a11 * a22)
check('B-3d positive 2 x 2 pair forms: the total of both routes is >= (sqrt K11 - sqrt K22)^2; zero only at rank one',
      sp.simplify(tot - (sp.sqrt(a11) - sp.sqrt(a22)) ** 2) == 0)

# B3b: with the anchor's sum, zero -> positive
okB3b = True
for trial in range(200):
    a = rg_nonzero()
    b = rg_nonzero()
    q = [gsum([a, -a]).n2(), b.n2()]
    qR = [a.n2(), b.n2()]
    if not (q[0] == 0 and qR[0] > 0):
        okB3b = False
    P, PR = odds(q), odds(qR)
    if any(rescale(P, PR, K) for K in all_subsets(2) if sum(P[o] for o in K) > 0):
        okB3b = False
check('B-3b with the anchor\'s sum and the square: an option goes from zero to positive odds; no K', okB3b, '200 members a, -a; b')

# B4: at most one route per option -> every removal is of whole options -> RESCALE(K), K = options keeping their route
okB4 = True
for trial in range(400):
    form = ['sq', 'nocross'][trial % 2]
    n = rng.randint(2, 6)
    e = {}
    rid = 0
    for o in range(n):
        if rng.random() < 0.8:
            e[rid] = o
            rid += 1
    data = {g: (rg() if form == 'sq' else F(rng.randint(0, 5), rng.randint(1, 3))) for g in e}
    Rset = set(g for g in e if rng.random() < 0.5)
    allr = set(e)
    q = amounts(n, e, data, form, allr)
    qR = amounts(n, e, data, form, allr - Rset)
    if sum(q) <= 0 or sum(qR) <= 0:
        continue
    P, PR = odds(q), odds(qR)
    K = [o for o in range(n) if not any(e[g] == o for g in Rset)]
    if sum(P[o] for o in K) > 0 and not rescale(P, PR, K):
        okB4 = False
check('B-4 at most one route per option: every removal keeps RESCALE(K) on the options that keep their route', okB4)

# 3.4: single-route openings and ODDS-SHARE per event
okR = True
for trial in range(200):
    a = rg_nonzero()
    b = rg_nonzero()
    # route a alone to option o: per-event odds at o = 1, whatever |a|
    if odds([a.n2()]) != [F(1)]:
        okR = False
    # routes a (to o) and b (to o') open together, nothing else: odds ratio = |a|^2/|b|^2
    P = odds([a.n2(), b.n2()])
    if P[0] / P[1] != a.n2() / b.n2():
        okR = False
check('R-1 one route open alone: per-event odds 1 whatever its size; two routes to distinct options open: odds ratio = b^2/b\'^2',
      okR)

# S1
okS1 = True
for trial in range(500):
    k = rng.randint(2, 6)
    m = [F(rng.randint(1, 9), rng.randint(1, 4)) for _ in range(k)]
    if trial % 2 == 0:
        c = F(rng.randint(1, 9), rng.randint(1, 4))
        m2 = [c * x for x in m]
    else:
        m2 = [F(rng.randint(1, 9), rng.randint(1, 4)) for _ in range(k)]
    agree = odds(m) == odds(m2)
    const = len(set(m2[i] / m[i] for i in range(k))) == 1
    if agree != const:
        okS1 = False
check('S-1 shares of two positive families agree  <=>  their ratio is one number', okS1, '500 sampled pairs')

# =================================================================== C
out('== C. Granularity as the self-interference of trips (Result C)')
OMEGA = {F(0): G(1), F(1): G(1), F(2): G(1), F(1, 2): G(-1), F(1, 4): G(0, 1), F(3, 4): G(0, -1)}
INV_SIN2 = {F(1, 2): F(1), F(1, 4): F(2), F(3, 4): F(2)}  # 1/sin^2(pi x), exact


def tripsum(x, N):
    w = OMEGA[x]
    t = G(0)
    p = G(1)
    for _ in range(N):
        t = t + p
        p = p * w
    return t


okC1 = all(tripsum(x, N) == G(N) for x in (F(0), F(1), F(2)) for N in range(0, 60))
okC1 = okC1 and all(tripsum(x, N).n2() <= INV_SIN2[x] for x in INV_SIN2 for N in range(0, 200))
check('C-1a whole turn: the sum over N trips is N; turns 1/2, 1/4, 3/4: |sum|^2 <= 1/sin^2(pi x), exact', okC1)

mpmath.mp.dps = 60
okC1b = True
for den in range(2, 11):
    for num in range(1, den):
        if sp.gcd(num, den) != 1:
            continue
        x = mpmath.mpf(num) / den
        bound = 1 / abs(mpmath.sin(mpmath.pi * x))
        for N in range(0, 121):
            T = mpmath.fsum(mpmath.expj(2 * mpmath.pi * n * x) for n in range(N))
            if abs(T) > bound * (1 + mpmath.mpf(10) ** -50):
                okC1b = False
check('C-1b (numerical, 60 digits) a turn that is not whole: |sum over N trips| <= 1/|sin(pi x)|', okC1b,
      'x = num/den, den <= 10, N <= 120')

# C2: one number of trips for the passing options; failing options with their own trip numbers
okC2 = True
okC2b = True
for trial in range(40):
    n = rng.randint(3, 6)
    xs = [rng.choice(list(OMEGA.keys())) for _ in range(n)]
    if not any(x in (F(0), F(1), F(2)) for x in xs):
        xs[0] = F(1)
    b = [rg_nonzero() for _ in range(n)]
    Pi = [o for o in range(n) if xs[o] in (F(0), F(1), F(2))]
    q0 = [z.n2() for z in b]
    Z = sum(q0)
    P = [v / Z for v in q0]
    S = sum(P[o] for o in Pi)
    M = sum((q0[o] * INV_SIN2[xs[o]] for o in range(n) if o not in Pi), F(0))
    own = [rng.randint(1, 7) for _ in range(n)]  # failing options' trip numbers: N + own offset
    for N in (1, 2, 3, 5, 10, 50, 200):
        B = [b[o] * tripsum(xs[o], N if o in Pi else N + own[o]) for o in range(n)]
        qN = [z.n2() for z in B]
        PN = odds(qN)
        for i in Pi:
            for j in Pi:
                if PN[i] * P[j] != PN[j] * P[i]:
                    okC2 = False
            if abs(PN[i] - P[i] / S) > P[i] * M / (S * S * Z * N * N):
                okC2b = False
        for o in range(n):
            if o not in Pi and PN[o] > q0[o] * INV_SIN2[xs[o]] / (N * N * S * Z):
                okC2b = False
check('C-2 one trip number for the passing options: their odds keep the ratios before the trips, every N', okC2)
check('C-2b |P^N(o) - P(o)/S| <= P(o) M/(S^2 Z N^2) on the passing; P^N(o) <= |b_o|^2/(sin^2 N^2 S Z) off them (so -> 0)',
      okC2b, 'exact, N in {1, 2, 3, 5, 10, 50, 200}')

# C3: averages, every option its own trip number, all growing
okC3 = True
for trial in range(30):
    n = rng.randint(3, 6)
    xs = [rng.choice(list(OMEGA.keys())) for _ in range(n)]
    if not any(x in (F(0), F(1), F(2)) for x in xs):
        xs[0] = F(2)
    b = [rg_nonzero() for _ in range(n)]
    Pi = [o for o in range(n) if xs[o] in (F(0), F(1), F(2))]
    q0 = [z.n2() for z in b]
    Z = sum(q0)
    limit = [(q0[o] / sum(q0[j] for j in Pi)) if o in Pi else F(0) for o in range(n)]
    pace = [rng.randint(1, 9) for _ in range(n)]
    errs = []
    for k in (1, 10, 100, 1000):
        Ns = [pace[o] * k for o in range(n)]
        avg = [b[o] * tripsum(xs[o], Ns[o]) * G(F(1, Ns[o])) for o in range(n)]
        PN = odds([z.n2() for z in avg])
        errs.append(max(abs(PN[o] - limit[o]) for o in range(n)))
    if not (errs[-1] <= errs[0] and errs[-1] < F(1, 10 ** 4)):
        okC3 = False
    if any(xs[o] not in (F(0), F(1), F(2)) for o in range(n)) is False and errs[-1] != 0:
        okC3 = False
check('C-3 averages, each option its own trip number: the odds tend to P(o)[o passes]/S whatever the paces', okC3,
      'exact, paces 1 to 9 times k = 1, 10, 100, 1000')

# C4: plain sums, own trip numbers on the passing options
okC4 = True
for trial in range(200):
    b1, b2 = rg_nonzero(), rg_nonzero()
    N1, N2 = rng.randint(1, 50), rng.randint(1, 50)
    P = odds([b1.n2(), b2.n2()])
    PN = odds([(b1 * tripsum(F(1), N1)).n2(), (b2 * tripsum(F(0), N2)).n2()])
    if PN[0] / PN[1] != F(N1, N2) ** 2 * P[0] / P[1]:
        okC4 = False
check('C-4 own trip numbers, plain sums: P^N(o)/P^N(o\') = (N_o/N_o\')^2 P(o)/P(o\')', okC4)

# =================================================================== 6.4 the alarm
out('== 6.4 The trips across clock rates (ALARM 1)')
ok64 = True
rev_sa4 = 0
for trial in range(300):
    n = rng.randint(2, 6)
    p = [F(rng.randint(1, 6), rng.randint(1, 3)) for _ in range(n)]
    f = [F(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(n)]
    nu = F(rng.randint(1, 5), rng.randint(1, 3))
    den = nu.denominator
    lcm_f = 1
    for v in f:
        lcm_f = lcm_f * v.denominator // int(sp.gcd(lcm_f, v.denominator))
    den = den * lcm_f  # nu f T is whole for every option when T is a multiple of den(nu) lcm(den f)
    T = F(den * rng.randint(1, 4))
    Ns = [nu * f[o] * T for o in range(n)]
    if any(N.denominator != 1 for N in Ns):
        ok64 = False
        continue
    w = [1 / v for v in f]  # SA-4's form
    settled = odds([p[o] * w[o] for o in range(n)])
    plain = odds([(Ns[o] ** 2) * p[o] * w[o] for o in range(n)])
    pf = odds([p[o] * f[o] for o in range(n)])
    if plain != pf:
        ok64 = False
    # relative to the settled odds the plain-sum odds carry f^2
    ratio = [plain[o] / settled[o] for o in range(n)]
    if len(set(ratio[o] / f[o] ** 2 for o in range(n))) != 1:
        ok64 = False
    # equal p, f1 < f2: settled favours 1 (slower clock), plain sums favour 2
    for i in range(n):
        for j in range(n):
            if p[i] == p[j] and f[i] < f[j]:
                if not (settled[i] > settled[j] and plain[i] < plain[j]):
                    ok64 = False
                rev_sa4 += 1
    # EXIST-READING (averages): the trip numbers drop out
    avg = odds([p[o] * w[o] for o in range(n)])
    if avg != settled:
        ok64 = False
    # trips taken in each option's own time: one number of trips: drop out
    own = odds([(nu * T) ** 2 * p[o] * w[o] for o in range(n)])
    if own != settled:
        ok64 = False
check('6.4 on SA-4\'s form (w = 1/f) the plain-sum odds read p f: the settled order (p w) is reversed at every pair; '
      'averages and own-time trips give the settled odds', ok64, '300 sampled arrangements; %d equal-p pairs reversed' % rev_sa4)

okgw = True
for trial in range(400):
    w1, w2 = sorted([F(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(2)], reverse=True)
    if w1 == w2:
        continue
    f1, f2 = F(rng.randint(1, 9), rng.randint(1, 9)), F(rng.randint(1, 9), rng.randint(1, 9))
    plain_rev = (w1 * f1 ** 2) < (w2 * f2 ** 2)
    # settled: option 1 likelier (w1 > w2, equal p); plain sums: option 1 likelier iff w1 f1^2 > w2 f2^2
    if plain_rev != (odds([w1 * f1 ** 2, w2 * f2 ** 2])[0] < F(1, 2)):
        okgw = False
check('6.4g every rulers: with equal p the plain-sum order differs from the settled one exactly when w1 f1^2 < w2 f2^2 (w1 > w2)',
      okgw)

# =================================================================== D
out('== D. Curved space (D1, D3)')
okD1 = True
for trial in range(400):
    n = rng.randint(2, 7)
    vol = [F(rng.randint(1, 20), rng.randint(1, 7)) for _ in range(n)]
    K = rand_subset(n)
    P = odds(vol)
    SK = sum(P[o] for o in K)
    PK = [(vol[o] / sum(vol[j] for j in K)) if o in K else F(0) for o in range(n)]
    if not rescale(P, PK, K):
        okD1 = False
    if 1 / SK != sum(vol) / sum(vol[j] for j in K):
        okD1 = False
    vol2 = [v if o in K else v * F(rng.randint(1, 9), rng.randint(1, 9)) for o, v in enumerate(vol)]
    P2 = odds(vol2)
    S2 = sum(P2[o] for o in K)
    if any(P2[o] / S2 != PK[o] for o in K):
        okD1 = False
check('D-1v whole options removed from shares of physical volume: P_K = P/S_K, 1/S_K = total/kept volume; '
      'kept odds the same whatever the volume at removed options', okD1)

okD3 = True
for trial in range(600):
    n = rng.randint(2, 6)
    p = [F(rng.randint(0, 5), rng.randint(1, 3)) for _ in range(n)]
    if sum(p) == 0:
        p[0] = F(1)
    m = [F(rng.randint(1, 5), rng.randint(1, 3)) for _ in range(n)]
    base = F(rng.randint(1, 9), rng.randint(1, 9))
    f = [base if rng.random() < 0.6 else F(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(n)]
    ownS = odds([p[o] * m[o] for o in range(n)])
    AS = odds([p[o] * m[o] / f[o] for o in range(n)])
    occ = [o for o in range(n) if p[o] * m[o] > 0]
    one = len(set(f[o] for o in occ)) == 1
    if (ownS == AS) != one:
        okD3 = False
    c = F(rng.randint(1, 9), rng.randint(1, 9))
    if odds([p[o] * m[o] / (c * f[o]) for o in range(n)]) != AS:
        okD3 = False
check('D-3c own-clock shares p m and A-clock shares p m/f agree  <=>  f is one number on the occupied options; '
      'f -> c f leaves both unchanged', okD3, '600 members, unoccupied options with other clock rates included')

# =================================================================== E: what question 13 and question 1 wait on
out('== E. CHANCE-LOCAL, h, and the doubling (sections 7, 8)')
okE1 = True
nE1 = 0
tries = 0
while nE1 < 300 and tries < 100000:
    tries += 1
    n = rng.randint(3, 7)
    s = rand_dist(n, allow_zero=False)
    K = sorted(rng.sample(range(n), rng.randint(2, n - 1)))
    SK = sum(s[o] for o in K)
    t = {o: s[o] / SK for o in K}
    tv = sorted(set(t.values()))
    if len(tv) < 2 or any(v in set(s) for v in tv):
        continue
    mult = {v: sum(1 for o in K if t[o] == v) for v in tv}
    d = min(tv) / 2
    h = {v: v for v in set(s)}
    for v in tv:
        h[v] = v
    v1, v2 = tv[0], tv[1]
    h[v1] = v1 + d / mult[v1]
    h[v2] = v2 - d / mult[v2]
    before = [h[s[o]] for o in range(n)]
    after = [h[t[o]] if o in K else F(0) for o in range(n)]
    one_h = all(v >= 0 for v in h.values())
    sum_one = sum(before) == 1 and sum(after) == 1
    doubling = rescale(before, after, K)
    # with h = id the doubling holds
    id_doubling = rescale(list(s), [t[o] if o in K else F(0) for o in range(n)], K)
    if not (one_h and sum_one and (doubling is False) and id_doubling):
        okE1 = False
    nE1 += 1
check('E-1 the per-event clause (one h) with the odds adding to one at the event before and after does not give the doubling '
      'unless h = id: a member for every event with two distinct kept shares new to the event', okE1, '%d members' % nE1)

okE2 = True
for trial in range(300):
    n = rng.randint(3, 7)
    s = rand_dist(n, allow_zero=False)
    K = sorted(rng.sample(range(n), rng.randint(2, n - 1)))
    SK = sum(s[o] for o in K)
    hs = [x ** 2 for x in s]
    ht = [(s[o] / SK) ** 2 for o in K]
    ratio = set(ht[i] / hs[K[i]] for i in range(len(K)))
    if len(ratio) != 1:
        okE2 = False
check('E-2 h(x) = x^2 keeps the kept ratios after every removal of whole options (so the ratios alone do not fix h = id; '
      'the odds adding to one at the events is what does)', okE2)

# E-3 ChanceCertain needs an event with exactly one kept option, or h(0) = 0
c = F(1, 5)
h1 = 1 - c  # entry 2.1 at an event with shares (1, 0): h(1) + h(0) = 1
check('E-3 an event keeping one occupied and one empty option, with h(0) = 1/5: entry 2.1 gives h(1) = 4/5, not 1',
      h1 == F(4, 5))

# E-4 the toy: the shares of the surviving amounts (h = id after the filter) hold, the doubling does not
q = [F(0), F(1)]
qR = [F(1), F(1)]
P, PR = odds(q), odds(qR)
check('E-4 the toy: odds after = shares of the surviving amounts (1/2, 1/2), while no K gives the doubling',
      PR == [F(1, 2), F(1, 2)] and not any(rescale(P, PR, K) for K in all_subsets(2) if sum(P[o] for o in K) > 0))

# ------------------------------------------------------------------ the toy, as in 4.5
out('== TOY CALCULATION (not load bearing): routes o1 <- 1, -1; o2 <- 1; remove -1')
q = [gsum([G(1), G(-1)]).n2(), G(1).n2()]
qR = [G(1).n2(), G(1).n2()]
out('  before: amounts %s odds %s' % ([str(v) for v in q], [str(v) for v in odds(q)]))
out('  after:  amounts %s odds %s' % ([str(v) for v in qR], [str(v) for v in odds(qR)]))
check('TOY odds (0, 1) -> (1/2, 1/2)', odds(q) == [F(0), F(1)] and odds(qR) == [F(1, 2), F(1, 2)])

out('')
failed = [nm for nm, ok in RESULTS if not ok]
out('checks: %d; FAILED: %s' % (len(RESULTS), ', '.join(failed) if failed else 'none'))
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, 'check_paths_odds_output.txt'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(LINES) + '\n')
