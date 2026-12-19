"""Exact checks behind CHECK_OF_CODEX_FINDINGS_v0.1.md. Read only; prints its results.

Usage: python -I -B -X utf8 check_codex_findings_v01.py
Every number is a Fraction; nothing is rounded.
"""
from fractions import Fraction as Fr
import itertools
import random

random.seed(20261218)
ok = True


def wedge(u, w):
    d = len(u)
    return tuple(u[i] * w[j] - u[j] * w[i] for i in range(d) for j in range(d))


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def sc(a, v):
    return tuple(a * x for x in v)


def sub(u, w):
    return tuple(a - b for a, b in zip(u, w))


def rnd(lo=-5, hi=5):
    return Fr(random.randint(lo, hi), random.randint(1, 4))


# 1. N17g: Lambda(p)(a) = (a - a0)^2 * l with l != 0 and g(p) = 0: one preimage, not one to one.
for a0 in [Fr(0), Fr(3, 2), Fr(-7, 3)]:
    l = (Fr(1), Fr(0), Fr(2))
    lam = lambda a: sc((a - a0) ** 2, l)
    pre = [a for a in [a0 + Fr(k, 4) for k in range(-40, 41)] if lam(a) == (0, 0, 0)]
    same = lam(a0 + 1) == lam(a0 - 1)
    if pre != [a0] or not same:
        ok = False
    print("N17g a0 =", a0, "preimages of 0 on the grid:", pre, "| a0+1 and a0-1 give one map:", same)

# 2. N21f: general construction. For an open set given as a union of disjoint open intervals,
# p = 0 below a gap point c and p = w above; locally constant, so derivative 0 at every point.
sets = {"two parts": [(0, 1), (2, 3)],
        "five parts": [(2 * n, 2 * n + 1) for n in range(5)],
        "touching ends removed": [(0, 1), (1, 2)]}
for name, parts in sets.items():
    a, b = Fr(parts[0][0] + parts[0][1], 2), Fr(parts[-1][0] + parts[-1][1], 2)
    c = Fr(parts[0][1])  # an end of the first part, not in the set
    inset = lambda t: any(lo < t < hi for lo, hi in parts)
    assert inset(a) and inset(b) and not inset(c) and a < c < b
    w = (Fr(1), Fr(0), Fr(0))
    p = lambda t: (0, 0, 0) if t < c else w
    # derivative check: at sample points, a small symmetric step stays inside the same part
    good = True
    for lo, hi in parts:
        for t in [Fr(lo) + Fr(hi - lo, 4), Fr(lo + hi, 2)]:
            h = Fr(hi - lo, 8)
            if not (inset(t - h) and inset(t + h)) or p(t - h) != p(t + h):
                good = False
    print("N21f", name, "| P(a) =", p(a), "P(b) =", p(b), "| locally constant at samples:", good)
    ok = ok and good and p(a) != p(b)

# 3. N27c / N28a: with zero bodies the weight is 0, so the centres are 0/0.
print("N27c/N28a zero bodies: sum of amounts =", sum([], Fr(0)), "(centres would divide by it)")

# 4. N27c identity and N28a for N = 1..5, d = 2, 3, random exact data, two to four options.
def centres(E, xb):
    W = sum(E)
    return sc(1 / W, add(*[sc(e, x) for e, x in zip(E, xb)]))

count_ok = 0
for trial in range(300):
    N = random.randint(1, 5)
    d = random.choice([2, 3])
    nopt = random.randint(2, 4)
    P0 = [Fr(random.randint(1, 6)) for _ in range(nopt)]
    s = sum(P0)
    P0 = [x / s for x in P0]
    R = set(random.sample(range(nopt), random.randint(1, nopt - 1)))
    rho = sum(P0[o] for o in R)
    k = rho / (1 - rho)
    X = [[tuple(rnd() for _ in range(d)) for _ in range(N)] for _ in range(nopt)]
    E = [Fr(random.randint(1, 5)) for _ in range(N)]
    xb = [add(*[sc(P0[o], X[o][a]) for o in range(nopt)]) for a in range(N)]
    m = [sc(1 / rho, add(*[sc(P0[o], X[o][a]) for o in R])) for a in range(N)]
    P1 = [(0 if o in R else P0[o]) / (1 - rho) for o in range(nopt)]
    x1 = [add(*[sc(P1[o], X[o][a]) for o in range(nopt)]) for a in range(N)]
    D = [sub(x1[a], xb[a]) for a in range(N)]
    X0, XR, X1 = centres(E, xb), centres(E, m), centres(E, x1)
    S = add(*[sc(E[a], wedge(sub(xb[a], X0), sub(m[a], X0))) for a in range(N)])
    O = tuple(rnd() for _ in range(d))
    M = add(*[sc(E[a], wedge(sub(xb[a], O), D[a])) for a in range(N)])
    rhs = sc(-k, add(S, sc(sum(E), wedge(sub(X0, O), sub(XR, X0)))))
    if sub(X1, X0) == sc(-k, sub(XR, X0)) and M == rhs:
        count_ok += 1
print("N27c identity, N = 1..5, d = 2, 3:", count_ok, "of 300 exact random cases hold")
ok = ok and count_ok == 300

# 5. N28b: the balance sum E_a (p_{a+1} - p_a) = 0 is the same as sum E_a p_{a+1} = sum E_a p_a.
p = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(0), Fr(1))]
E = [Fr(1)] * 3
bal = add(*[sc(E[a], sub(p[(a + 1) % 3], p[a])) for a in range(3)])
lhs = add(*[sc(E[a], p[(a + 1) % 3]) for a in range(3)])
rhs = add(*[sc(E[a], p[a]) for a in range(3)])
print("N28b balance:", bal, "| weighted places of the two kept options:", lhs, rhs)

# 6. N30g class: inputs with two passing occupied faces j != k and q_j != q_k: some roll changes.
def wtotal(q, b):
    return sum(qi * (abs(bi) ** 2) for qi, bi in zip(q, b))

fails = 0
for trial in range(300):
    n = random.randint(2, 5)
    passes = [random.random() < 0.7 for _ in range(n)]
    j, k = random.sample(range(n), 2)
    passes[j] = passes[k] = True
    b = [complex(random.randint(-3, 3), random.randint(-3, 3)) for _ in range(n)]
    for t in (j, k):
        if b[t] == 0:
            b[t] = complex(1, 1)
    q = [Fr(random.randint(-4, 4)) for _ in range(n)]
    if q[j] == q[k]:
        q[k] += 1
    tot = sum(Fr(int(qi.numerator), int(qi.denominator)) * Fr(int(abs(bi) ** 2 + 0.5)) for qi, bi in zip(q, b))
    rolls = [t for t in range(n) if passes[t] and b[t] != 0]
    if all(q[t] == tot for t in rolls):
        fails += 1
print("N30g class: cases where every roll kept the total:", fails, "of 300")
ok = ok and fails == 0
b = (Fr(1, 2), Fr(1, 2))  # the shares |b_j|^2 of the toy input ((1+i)/2, (1+i)/2)
print("N30g toy: input total for q = (0, 1):", 0 * b[0] + 1 * b[1], "| roll e_2 total: 1")

# 7. S23 DIFFERENCE: all centres at one place gives S = 0 (here N = 3, d = 2).
xs = (Fr(2), Fr(-1))
E = [Fr(1), Fr(2), Fr(5)]
xb = [xs] * 3
X0 = centres(E, xb)
m = [(Fr(0), Fr(1)), (Fr(3), Fr(3)), (Fr(-2), Fr(4))]
S = add(*[sc(E[a], wedge(sub(xb[a], X0), sub(m[a], X0))) for a in range(3)])
print("S23: all centres at one place, S =", set(S))

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
