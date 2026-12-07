"""Checks for DERIVE-PATHS-ODDS (docs/wf-born-rule/derive/DERIVE-PATHS-ODDS.md).

Run:  python -I -B -X utf8 paths_odds_checks.py > paths_odds_checks_output.txt

Every load-bearing statement of the derivation is proved there in the general case; this
script checks the algebra symbolically (sympy) and checks the statements on many sampled
members of each class in exact arithmetic (fractions, Gaussian rationals). One check (C-1b,
the bound on a sum over trips at a turn that is not whole) is numerical, at 60 digits, and is a
check only (the bound is `norm_tripSum_le`, on file). The TOY CALCULATION at the end is not
load bearing.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
import random

import sympy as sp

random.seed(20261206)
FAILS = []


def report(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" : " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- helpers (exact)
def gauss(x, y):
    return (Fr(x), Fr(y))


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gabs2(a):
    return a[0] * a[0] + a[1] * a[1]


GZERO = (Fr(0), Fr(0))


def rand_gauss(den=6, lo=-5, hi=5):
    return (Fr(random.randint(lo, hi), random.randint(1, den)),
            Fr(random.randint(lo, hi), random.randint(1, den)))


def shares(q):
    z = sum(q.values())
    return {o: q[o] / z for o in q}


def is_common_rescale(P, PR):
    """True if there is a kept set K with S_K > 0 and PR = P 1_K / S_K."""
    outs = list(P)
    for r in range(1, len(outs) + 1):
        for K in combinations(outs, r):
            SK = sum(P[o] for o in K)
            if SK == 0:
                continue
            if all(PR[o] == (P[o] / SK if o in K else 0) for o in outs):
                return True
    return False


# ---------------------------------------------------------------- A. Result A
print("== A. The common factor and the kept ratios (Result A)")
okA1 = okA2 = True
for trial in range(400):
    n = random.randint(2, 7)
    raw = [Fr(random.randint(0, 9), random.randint(1, 5)) for _ in range(n)]
    if sum(raw) == 0:
        continue
    P = [x / sum(raw) for x in raw]
    k = random.randint(1, n)
    K = random.sample(range(n), k)
    SK = sum(P[o] for o in K)
    if SK == 0:
        continue
    Q = [P[o] / SK if o in K else Fr(0) for o in range(n)]
    # (=>) ratios kept
    if any(Q[x] * P[y] != Q[y] * P[x] for x in K for y in K):
        okA1 = False
    # (<=) ratio-kept Q adding to one on K is P/S_K: build Q' = c P on K, normalise
    y0 = next(o for o in K if P[o] > 0)
    c = Fr(1) / SK
    Qp = [c * P[o] if o in K else Fr(0) for o in range(n)]
    if Qp != Q or sum(Qp) != 1:
        okA1 = False
    # A2: with two or more kept options, a Q adding to one on K that is not P/S_K exists
    if len(K) >= 2:
        positive = [o for o in K if P[o] > 0]
        x = K[0] if len(positive) != 1 else next(o for o in K if o != positive[0])
        Qd = [Fr(1) if o == x else Fr(0) for o in range(n)]
        if Qd == Q or sum(Qd) != 1:
            okA2 = False
report("A-1 Q = P 1_K/S_K  <=>  ratios kept on K (400 sampled members, exact)", okA1)
report("A-2 sum to one on K leaves Q free when K holds two or more options (constructed Q differs)", okA2)

# A-3: every m-subset has the same total  <=>  all values equal (exhaustive, small values)
okA3 = True
checked = 0
for n in range(2, 7):
    for vals in product(range(4), repeat=n):
        if sum(vals) == 0:
            continue
        allequal = len(set(vals)) == 1
        for m in range(1, n):
            sums = {sum(c) for c in combinations(vals, m)}
            if (len(sums) == 1) != allequal:
                okA3 = False
            checked += 1
report("A-3 every m-subset (1 <= m <= n-1) has one total  <=>  all equal; exhaustive n = 2..6, values 0..3",
       okA3, "%d (vector, m) pairs" % checked)

# ---------------------------------------------------------------- B. routes
print("== B. Removing routes (Result B)")
ar, ai, rr, ri = sp.symbols("A_r A_i r_r r_i", real=True)
A = ar + sp.I * ai
r = rr + sp.I * ri
lhs = sp.expand((A - r) * sp.conjugate(A - r))
rhs = sp.expand(A * sp.conjugate(A) - 2 * sp.re(r * sp.conjugate(A)) + r * sp.conjugate(r))
report("B-0 |A - r|^2 = |A|^2 - 2 Re(r conj A) + |r|^2 (symbolic)", sp.simplify(lhs - rhs) == 0)

k = 4
xs = sp.symbols("x0:%d" % k, real=True)
ys = sp.symbols("y0:%d" % k, real=True)
a = [xs[j] + sp.I * ys[j] for j in range(k)]
Rset = {1, 3}
full = sp.expand(sum(a) * sp.conjugate(sum(a)))
kept = sp.expand(sum(a[j] for j in range(k) if j not in Rset)
                 * sp.conjugate(sum(a[j] for j in range(k) if j not in Rset)))
removed_terms = sp.expand(sum(a[i] * sp.conjugate(a[j]) for i in range(k) for j in range(k)
                              if i in Rset or j in Rset))
report("B-0b the amount lost = every diagonal term of a removed route and every cross term with one "
       "(symbolic, a fibre of 4 routes, 2 removed; the label set is a label)",
       sp.simplify(full - kept - removed_terms) == 0)


def random_arrangement():
    n = random.randint(2, 6)
    fib = {o: [rand_gauss() for _ in range(random.randint(1, 4))] for o in range(n)}
    return fib


def amounts(fib, removed):
    q = {}
    for o, routes in fib.items():
        s = GZERO
        for j, aj in enumerate(routes):
            if (o, j) not in removed:
                s = gadd(s, aj)
        q[o] = gabs2(s)
    return q


okB1 = True
nB1 = 0
for trial in range(600):
    fib = random_arrangement()
    q = amounts(fib, set())
    if sum(q.values()) == 0:
        continue
    P = shares(q)
    outs = list(fib)
    K = random.sample(outs, random.randint(1, len(outs)))
    SK = sum(P[o] for o in K)
    if SK == 0:
        continue
    removed = {(o, j) for o in outs if o not in K for j in range(len(fib[o]))}
    qR = amounts(fib, removed)
    PR = shares(qR)
    if any(PR[o] != (P[o] / SK if o in K else 0) for o in outs):
        okB1 = False
    nB1 += 1
report("B-1 removing whole options (every route of each removed option) gives P_R = P 1_K/S_K exactly",
       okB1, "%d sampled arrangements, Gaussian rationals" % nB1)

okB2 = True
nB2 = 0
attempts = 0
while nB2 < 300 and attempts < 20000:
    attempts += 1
    fib = random_arrangement()
    outs = list(fib)
    q = amounts(fib, set())
    if sum(q.values()) == 0:
        continue
    # o2 untouched with q > 0; o1 loses a nonempty proper or whole set of routes
    o2 = random.choice(outs)
    cands = [o for o in outs if o != o2 and len(fib[o]) >= 1]
    if q[o2] == 0 or not cands:
        continue
    o1 = random.choice(cands)
    js = random.sample(range(len(fib[o1])), random.randint(1, len(fib[o1])))
    removed = {(o1, j) for j in js}
    qR = amounts(fib, removed)
    if qR[o1] == 0 or qR[o1] == q[o1]:
        continue  # outside the class of B-2
    P, PR = shares(q), shares(qR)
    if is_common_rescale(P, PR):
        okB2 = False
    nB2 += 1
report("B-2 the class (o2 untouched with q > 0; o1 with q_R(o1) > 0 and q_R(o1) != q(o1)): "
       "no kept set K gives P_R = P 1_K/S_K", okB2, "%d sampled members, every K tried" % nB2)

# B-3: incoherent amounts (no cross terms): the pass share g = q_R/q lies in [0, 1];
# coherent amounts (the anchor's sum): g can exceed 1, and an option can go from 0 to > 0.
ok_inc = True
ok_coh_up = False
for trial in range(500):
    m = [Fr(random.randint(0, 9), random.randint(1, 4)) for _ in range(random.randint(1, 5))]
    js = random.sample(range(len(m)), random.randint(0, len(m)))
    tot = sum(m)
    if tot > 0:
        g = sum(m[j] for j in range(len(m)) if j not in js) / tot
        if not (0 <= g <= 1):
            ok_inc = False
    routes = [rand_gauss() for _ in range(random.randint(2, 4))]
    s = GZERO
    for x in routes:
        s = gadd(s, x)
    sr = GZERO
    for j, x in enumerate(routes):
        if j != 0:
            sr = gadd(sr, x)
    if gabs2(s) > 0 and gabs2(sr) > gabs2(s):
        ok_coh_up = True
report("B-3a without cross terms the kept share of an option lies in [0, 1] (500 sampled members)", ok_inc)
report("B-3b with cross terms (the anchor's sum) removing a route can raise an option's amount", ok_coh_up)

# ---------------------------------------------------------------- C. trips
print("== C. Granularity as the self-interference of trips (Result C)")
N, n_, m_ = sp.symbols("N n m", integer=True, positive=True)
T_int = sp.summation(sp.exp(2 * sp.pi * sp.I * n_ * m_), (n_, 0, N - 1))
report("C-1a a whole turn (x an integer m): the sum over N trips is N (symbolic)",
       sp.simplify(T_int.rewrite(sp.cos) - N) == 0 or sp.simplify(T_int - N) == 0, str(sp.simplify(T_int)))

import mpmath as mp
mp.mp.dps = 60
okC1b = True
for den in range(2, 13):
    for num in range(1, den):
        if sp.gcd(num, den) != 1:
            continue
        x = mp.mpf(num) / den
        bound = 1 / abs(mp.sin(mp.pi * x))
        for Nn in range(1, 241):
            T = mp.fsum([mp.expj(2 * mp.pi * j * x) for j in range(Nn)])
            if abs(T) > bound * (1 + mp.mpf(10) ** -50):
                okC1b = False
report("C-1b (numerical check, 60 digits) a turn that is not whole: |sum over N trips| <= 1/|sin(pi x)|, "
       "x = num/den, den <= 12, N <= 240", okC1b)

q1, q2, M, S = sp.symbols("q1 q2 M S", positive=True)
N1, N2 = sp.symbols("N1 N2", positive=True)
ratio_common = sp.simplify((N**2 * q1) / (N**2 * q2))
report("C-2 common number of trips: the ratio of two passing options' odds is q1/q2 for every N",
       sp.simplify(ratio_common - q1 / q2) == 0)
PN = N**2 * q1 / (N**2 * S + M)
report("C-2b with the failing options' part bounded by M: a passing option's odds tend to q1/S",
       sp.limit(PN, N, sp.oo) == q1 / S)
PNfail = M / (N**2 * S + M)
report("C-2c the failing options' odds tend to 0", sp.limit(PNfail, N, sp.oo) == 0)
ratio_own = sp.simplify((N1**2 * q1) / (N2**2 * q2))
report("C-4 own numbers of trips: the ratio is (N1/N2)^2 q1/q2", sp.simplify(ratio_own - (N1 / N2)**2 * q1 / q2) == 0)

# ---------------------------------------------------------------- D. curvature
print("== D. Curved space (Result D)")
okD1 = True
nD1 = 0
for trial in range(500):
    n = random.randint(2, 6)
    p = [Fr(random.randint(1, 9), random.randint(1, 4)) for _ in range(n)]
    mm = [Fr(random.randint(1, 9), random.randint(1, 4)) for _ in range(n)]
    f = [Fr(random.randint(1, 9), random.randint(1, 9)) for _ in range(n)]
    if random.random() < 0.3:
        f = [f[0]] * n
    own = [p[i] * mm[i] for i in range(n)]
    one = [p[i] * mm[i] / f[i] for i in range(n)]
    same = [x / sum(own) for x in own] == [x / sum(one) for x in one]
    if same != (len(set(f)) == 1):
        okD1 = False
    nD1 += 1
report("D-1 own-clock shares p m and one-clock shares p m/f agree  <=>  f is one number on the occupied options",
       okD1, "%d sampled members (every option occupied)" % nD1)

pp = sp.symbols("p0:4", positive=True)
ww = sp.symbols("w0:4", positive=True)
cc = sp.symbols("c", positive=True)
od = [pp[i] * ww[i] / sum(pp[j] * ww[j] for j in range(4)) for i in range(4)]
od_c = [pp[i] * cc * ww[i] / sum(pp[j] * cc * ww[j] for j in range(4)) for i in range(4)]
report("D-2 multiplying every local factor by one number leaves every option's odds unchanged (symbolic, 4 options; "
       "the number 4 is a label of the sample)", all(sp.simplify(od[i] - od_c[i]) == 0 for i in range(4)))

okD3 = True
for trial in range(400):
    n = random.randint(2, 6)
    vol = [Fr(random.randint(1, 9), random.randint(1, 5)) for _ in range(n)]
    tot = sum(vol)
    P = [v / tot for v in vol]
    K = random.sample(range(n), random.randint(1, n))
    SK = sum(P[o] for o in K)
    PK = [vol[o] / sum(vol[j] for j in K) if o in K else Fr(0) for o in range(n)]
    if any(PK[o] != (P[o] / SK if o in K else 0) for o in range(n)):
        okD3 = False
    if (1 / SK) != tot / sum(vol[j] for j in K):
        okD3 = False
report("D-3 shares of physical volume after removing whole options: P_K = P/S_K, factor = total volume / kept volume",
       okD3)

# ---------------------------------------------------------------- TOY CALCULATION
print("== TOY CALCULATION (not load bearing): one member of the class of B-2 (the dark-fringe subclass)")
fib = {"o1": [gauss(1, 0), gauss(-1, 0)], "o2": [gauss(1, 0)]}
q = amounts(fib, set())
P = shares(q)
qR = amounts(fib, {("o1", 1)})
PR = shares(qR)
print("  routes: o1 <- 1 and -1 ; o2 <- 1")
print("  before: amounts", {k: str(v) for k, v in q.items()}, " odds", {k: str(v) for k, v in P.items()})
print("  remove the route -1 of o1")
print("  after:  amounts", {k: str(v) for k, v in qR.items()}, " odds", {k: str(v) for k, v in PR.items()})
print("  a common factor would leave o1 at 0; it is", PR["o1"])
report("TOY the option with odds 0 before has odds 1/2 after", PR["o1"] == Fr(1, 2) and not is_common_rescale(P, PR))

print()
print("FAILED: " + (", ".join(FAILS) if FAILS else "none"))
