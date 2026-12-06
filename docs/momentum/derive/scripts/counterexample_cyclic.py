"""DERIVE-MOM, script 2: the general counterexample (section 3.4 (4)) and its toy calculation.

The class (every N >= 3): N bodies; N distinct places p_0, ..., p_{N-1} (indices mod N), in any number
of distance coordinates d >= 2; body a's odds put it at p_a with share alpha and at p_{a+1} with share
1 - alpha, the joint odds the product (a member of the general class, which needs no product); every
option with two bodies at one place removed (Granularity's filter at an overlap, 3.1), every other
option kept; amounts E_a > 0, one number for each body, with sum_a E_a (p_{a+1} - p_a) = 0 (equal amounts
are a member). Claim: X1 = X0 (the first condition, X_R = X0, holds), and for every point O
    M(O) = -(beta - alpha) * sum_a E_a p_a ^ p_{a+1},   beta = alpha^N / (alpha^N + (1 - alpha)^N),
which is not zero when alpha != 1/2 and sum_a E_a p_a ^ p_{a+1} != 0 (for equal amounts: the closed
polygon p_0 ... p_{N-1} has a nonzero signed area). So the second condition fails.

Checked here: (1) by enumeration of all 2^N options with sympy, every symbol free (alpha, the places'
coordinates): equal amounts for N = 2 to 7 in d = 2 and N = 2 to 5 in d = 3; every amount a free symbol
(no balance imposed; the identities that the balance then reduces) for N = 3 to 6 in d = 2 and N = 3, 4
in d = 3; (2) the toy:
N = 3, p = (0,0,0), (1,0,0), (0,1,0), alpha = 1/3, equal amounts, in exact fractions, in R^3.
Run:  python -I -B -X utf8 counterexample_cyclic.py
"""
from fractions import Fraction as F
import itertools

import sympy as sp

FAIL = []


def check(name, cond):
    if not cond:
        FAIL.append(name)
        print("FAIL", name)


def iszero(expr):
    """Exact zero test for a rational function (numerator expanded after cancelling)."""
    return sp.expand(sp.numer(sp.together(sp.expand(expr)))) == 0


def mzero(Mx):
    return all(iszero(e) for e in Mx)


def wedge(u, v):
    d = u.shape[0]
    return u * v.T - v * u.T


def run_class(N, d, equal_amounts):
    al = sp.symbols("alpha", positive=True)
    p = [sp.Matrix(sp.symbols(f"p{a}_1:{d+1}", real=True)) for a in range(N)]
    if equal_amounts:
        E = [sp.Integer(1)] * N
    else:
        # every amount a free symbol: the identities below hold with no balance; the balance
        # sum_a E_a (p_{a+1} - p_a) = 0 then gives X1 = X0 and M(O) = -(beta - alpha) sum_a E_a p_a ^ p_{a+1}
        E = list(sp.symbols(f"E0:{N}", positive=True))
    opts = list(itertools.product([0, 1], repeat=N))  # slot 0: at p_a; slot 1: at p_{a+1}

    def place(o, a):
        return p[(a + o[a]) % N]

    def prob(o):
        r = sp.Integer(1)
        for a in range(N):
            r *= al if o[a] == 0 else (1 - al)
        return r

    def coincide(o):
        idx = [(a + o[a]) % N for a in range(N)]
        return len(set(idx)) < N

    kept = [o for o in opts if not coincide(o)]
    removed = [o for o in opts if coincide(o)]
    check(f"N={N}: exactly two kept options", sorted(kept) == [tuple([0] * N), tuple([1] * N)])
    rho = sp.expand(sum(prob(o) for o in removed))
    check(f"N={N}: rho", iszero(rho - (1 - al**N - (1 - al)**N)))
    Eg = 1 - rho
    sE = sum(E)
    xbar = [sum((prob(o) * place(o, a) for o in opts), sp.zeros(d, 1)) for a in range(N)]
    x1 = [sum((prob(o) * place(o, a) for o in kept), sp.zeros(d, 1)) / Eg for a in range(N)]
    ma = [sum((prob(o) * place(o, a) for o in removed), sp.zeros(d, 1)) / rho for a in range(N)]
    X0 = sum((E[a] * xbar[a] for a in range(N)), sp.zeros(d, 1)) / sE
    X1 = sum((E[a] * x1[a] for a in range(N)), sp.zeros(d, 1)) / sE
    XR = sum((E[a] * ma[a] for a in range(N)), sp.zeros(d, 1)) / sE
    beta = al**N / (al**N + (1 - al)**N)
    O = sp.Matrix(sp.symbols(f"O1:{d+1}", real=True))
    bal = sum((E[a] * (p[(a + 1) % N] - p[a]) for a in range(N)), sp.zeros(d, 1))  # zero in the class
    for a in range(N):
        check(f"N={N}: shift of body {a}", mzero(x1[a] - xbar[a] - (beta - al) * (p[a] - p[(a + 1) % N])))
    # (i) the centre of energy: sE (X1 - X0) = -(beta - alpha) * bal; zero exactly under the balance
    check(f"N={N}: sE (X1 - X0) = -(beta - alpha) bal", mzero(sE * (X1 - X0) + (beta - al) * bal))
    M = sp.zeros(d, d)
    for a in range(N):
        M += E[a] * wedge(xbar[a] - O, x1[a] - xbar[a])
    A = sp.zeros(d, d)
    for a in range(N):
        A += E[a] * wedge(p[a], p[(a + 1) % N])
    # (ii) the moment: M(O) = -(beta - alpha) [ A + bal ^ O ]; with the balance, -(beta - alpha) A about every O
    check(f"N={N}: M(O) = -(beta - alpha)(sum E_a p_a ^ p_a+1 + bal ^ O)", mzero(M + (beta - al) * (A + wedge(bal, O))))
    # (iii) the general identity of 3.4 (1) on this member: M = -k [S + sE (X0 - O) ^ (X_R - X0)]
    # (on the equal-amount members; with free amounts it is a rational function of the amounts, and
    # script 1 checks the identity for every amount on its own members)
    k = rho / (1 - rho)
    S = sp.zeros(d, d)
    for a in range(N):
        S += E[a] * wedge(xbar[a] - X0, ma[a] - X0)
    if equal_amounts:
        check(f"N={N}: 3.4 (1) identity", mzero(M + k * (S + sE * wedge(X0 - O, XR - X0))))
        check(f"N={N}: X1 = X0 (equal amounts)", mzero(X1 - X0))
        check(f"N={N}: X_R = X0 (equal amounts)", mzero(XR - X0))
        check(f"N={N}: M = -k S (equal amounts)", mzero(M + k * S))
    # beta = alpha exactly at alpha = 1/2 on (0, 1)
    # beta - alpha = alpha (1 - alpha) (alpha^(N-1) - (1 - alpha)^(N-1)) / (alpha^N + (1 - alpha)^N): on (0, 1)
    # it is zero exactly when alpha^(N-1) = (1 - alpha)^(N-1), i.e. alpha = 1 - alpha (x -> x^(N-1) increasing)
    check(f"N={N}: beta - alpha factorisation",
          iszero(beta - al - al * (1 - al) * (al**(N - 1) - (1 - al)**(N - 1)) / (al**N + (1 - al)**N)))
    return True


for N in range(2, 8):
    for d in ((2, 3) if N <= 5 else (2,)):
        run_class(N, d, equal_amounts=True)
    print(f"N = {N}: the class checked with every symbol free (d = {'2, 3' if N <= 5 else '2'}; equal amounts)", flush=True)
for N in range(3, 7):
    for d in ((2, 3) if N <= 4 else (2,)):
        run_class(N, d, equal_amounts=False)
    print(f"N = {N}: every amount a free symbol (d = {'2, 3' if N <= 4 else '2'}): sE (X1 - X0) = -(beta - alpha) bal and "
          "M(O) = -(beta - alpha)(sum E_a p_a ^ p_a+1 + bal ^ O), bal = sum E_a (p_a+1 - p_a): checked", flush=True)

# for N = 2: sum_a p_a ^ p_a+1 = p0 ^ p1 + p1 ^ p0 = 0, so M = 0: one condition keeps both (two bodies)
p0 = sp.Matrix(sp.symbols("q1:4")); p1 = sp.Matrix(sp.symbols("r1:4"))
check("N=2: polygon term zero", mzero(wedge(p0, p1) + wedge(p1, p0)))
print("N = 2: the polygon term p0 ^ p1 + p1 ^ p0 is zero: the moment is zero, as the two-body statement says")

# ---------------------------------------------------------------- the toy: N = 3, exact fractions, in R^3
print()
print("TOY CALCULATION (not load bearing): N = 3, p = (0,0,0), (1,0,0), (0,1,0), alpha = 1/3, equal amounts 1")
alpha = F(1, 3)
P = [(F(0), F(0), F(0)), (F(1), F(0), F(0)), (F(0), F(1), F(0))]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def smul(c, u):
    return tuple(c * a for a in u)


opts = list(itertools.product([0, 1], repeat=3))
prob = {o: (alpha if o[0] == 0 else 1 - alpha) * (alpha if o[1] == 0 else 1 - alpha) * (alpha if o[2] == 0 else 1 - alpha) for o in opts}
place = {o: [P[(a + o[a]) % 3] for a in range(3)] for o in opts}
removed = [o for o in opts if len({(a + o[a]) % 3 for a in range(3)}) < 3]
kept = [o for o in opts if o not in removed]
rho = sum(prob[o] for o in removed)
k = rho / (1 - rho)
print(f"  options 8; kept {kept}; removed share rho = {rho}; k = rho/(1 - rho) = {k}")
xbar, x1, m = [], [], []
for a in range(3):
    xb = (F(0),) * 3
    for o in opts:
        xb = add(xb, smul(prob[o], place[o][a]))
    xk = (F(0),) * 3
    for o in kept:
        xk = add(xk, smul(prob[o] / (1 - rho), place[o][a]))
    mr = (F(0),) * 3
    for o in removed:
        mr = add(mr, smul(prob[o] / rho, place[o][a]))
    xbar.append(xb); x1.append(xk); m.append(mr)
    print(f"  body {a}: centre before {tuple(str(c) for c in xb)}, after {tuple(str(c) for c in xk)}, removed mean m = {tuple(str(c) for c in mr)}")
X0 = smul(F(1, 3), add(add(xbar[0], xbar[1]), xbar[2]))
X1 = smul(F(1, 3), add(add(x1[0], x1[1]), x1[2]))
XR = smul(F(1, 3), add(add(m[0], m[1]), m[2]))
print(f"  X0 = {tuple(str(c) for c in X0)}, X_R = {tuple(str(c) for c in XR)}, X1 = {tuple(str(c) for c in X1)}")
check("toy: X1 = X0", X1 == X0)
check("toy: X_R = X0", XR == X0)
S = (F(0),) * 3
for a in range(3):
    S = add(S, cross(sub(xbar[a], X0), sub(m[a], X0)))
print(f"  S = sum_a (xbar_a - X0) x (m_a - X0) = {tuple(str(c) for c in S)}")
for O in [(F(0),) * 3, X0, (F(5), F(-2), F(7)), (F(-1, 2), F(3), F(-4, 9))]:
    Mo = (F(0),) * 3
    for a in range(3):
        Mo = add(Mo, cross(sub(xbar[a], O), sub(x1[a], xbar[a])))
    print(f"  M(O) at O = {tuple(str(c) for c in O)}: {tuple(str(c) for c in Mo)}")
    check("toy: M(O) = -k S", Mo == smul(-k, S))
    check("toy: M(O) = (0,0,2/9)", Mo == (F(0), F(0), F(2, 9)))

print()
print("ALL CHECKS PASS" if not FAIL else f"FAILURES: {sorted(set(FAIL))}")
