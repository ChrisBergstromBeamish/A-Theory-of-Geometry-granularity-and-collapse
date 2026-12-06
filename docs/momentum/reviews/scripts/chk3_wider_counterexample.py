# CHECK-MOM, script 3: a wider general counterexample than the cyclic class of 3.4 (4).
#
# Claim tested (the checker's, to be checked in turn): for every N >= 3, every d >= 2, EVERY set of
# positive amounts, EVERY arrangement of the bodies' centres that are not all at one place, and
# EVERY removed share rho in (0, 1), there are joint odds with exactly those centres, under which
# every removed option has two bodies at one place and every kept option has none (so 3.1 and
# APART-PASSES give the filter), the centre of energy is kept (X_R = X0) and the moment about every
# point is not zero (S != 0). The odds can be taken positive on every option of a finite set of
# places (C2). For N = 2 at overlaps S = 0 always (script 1), and where all centres are at one
# place S = 0 always: so, over all odds with given centres and amounts, the centre's condition
# forces the moment's exactly when N = 2 or the centres coincide.
#
# Construction (two options): removed option r with places m_a = X0 + delta_a, kept option with
# y_a = (xbar_a - rho m_a)/(1 - rho); odds rho and 1 - rho. Then the centres are xbar_a;
# X_R = X0 iff sum E_a delta_a = 0; S = sum E_a (xbar_a - X0) ^ delta_a. Overlap in r: delta_i = delta_j.
#
# Run: python -I -B -X utf8 chk3_wider_counterexample.py

import random
from fractions import Fraction as F
from itertools import product

random.seed(4122026)
FAIL = []
LOG = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def rq(den=5, lim=6):
    return F(random.randint(-lim * den, lim * den), random.randint(1, den))


def rpos(den=5):
    return F(random.randint(1, 8 * den), random.randint(1, den))


def add(u, w):
    return tuple(a + b for a, b in zip(u, w))


def sub(u, w):
    return tuple(a - b for a, b in zip(u, w))


def sc(c, u):
    return tuple(c * a for a in u)


def zero(d):
    return tuple(F(0) for _ in range(d))


def vsum(vs, d):
    s = zero(d)
    for v in vs:
        s = add(s, v)
    return s


def wedge(u, w):
    d = len(u)
    return tuple(u[i] * w[j] - u[j] * w[i] for i in range(d) for j in range(i + 1, d))


def is_zero(t):
    return all(a == 0 for a in t)


def construct(xbar, E, rho, d):
    N = len(xbar)
    SE = sum(E)
    X0 = sc(1 / SE, vsum([sc(E[a], xbar[a]) for a in range(N)], d))
    # a triple (i, j, l): xbar_i != xbar_j and w = mean_ij - xbar_l != 0
    triple = None
    for i in range(N):
        for j in range(N):
            if i == j or xbar[i] == xbar[j]:
                continue
            mij = sc(1 / (E[i] + E[j]), add(sc(E[i], xbar[i]), sc(E[j], xbar[j])))
            for l in range(N):
                if l in (i, j):
                    continue
                w = sub(mij, xbar[l])
                if not is_zero(w):
                    triple = (i, j, l, w)
                    break
            if triple:
                break
        if triple:
            break
    if triple is None:
        return None
    i, j, l, w = triple
    # u not parallel to w
    for c in range(d):
        u = tuple(F(1) if q == c else F(0) for q in range(d))
        if not is_zero(wedge(u, w)):
            break
    for attempt in range(200):
        t = F(random.randint(1, 40), random.randint(1, 9)) * random.choice([1, -1])
        eta = [tuple(rq() for _ in range(d)) for _ in range(N)]
        eta[j] = eta[i]
        others = [a for a in range(N) if a != l]
        eta[l] = sc(-1 / E[l], vsum([sc(E[a], eta[a]) for a in others], d))
        if l in (i, j):
            continue
        s = F(random.randint(0, 3), 7)
        delta = [sc(s, eta[a]) for a in range(N)]
        delta[i] = add(delta[i], sc(t, u))
        delta[j] = add(delta[j], sc(t, u))
        delta[l] = add(delta[l], sc(-t * (E[i] + E[j]) / E[l], u))
        m = [add(X0, delta[a]) for a in range(N)]
        y = [sc(1 / (1 - rho), sub(xbar[a], sc(rho, m[a]))) for a in range(N)]
        if len(set(y)) < N:
            continue
        S = None
        for a in range(N):
            c_ = sc(E[a], wedge(sub(xbar[a], X0), delta[a]))
            S = c_ if S is None else add(S, c_)
        if is_zero(S):
            continue
        return X0, m, y, (i, j, l)
    return None


def verify(xbar, E, rho, d, m, y, X0):
    N = len(xbar)
    opts = [m, y]
    P0 = [rho, 1 - rho]
    # the removed option has two bodies at one place, the kept option none
    check(len(set(m)) < N, "removed option has no overlap")
    check(len(set(y)) == N, "kept option has an overlap")
    for a in range(N):
        check(add(sc(P0[0], m[a]), sc(P0[1], y[a])) == xbar[a], "centres differ from the given ones")
    P1 = [F(0), F(1)]                                    # filtered odds
    SE = sum(E)
    X1 = sc(1 / SE, vsum([sc(E[a], y[a]) for a in range(N)], d))
    XR = sc(1 / SE, vsum([sc(E[a], m[a]) for a in range(N)], d))
    check(X1 == X0 and XR == X0, "centre of energy not kept")
    Ms = []
    for _ in range(4):
        O = tuple(rq() for _ in range(d))
        M = None
        for a in range(N):
            c_ = sc(E[a], wedge(sub(xbar[a], O), sub(y[a], xbar[a])))
            M = c_ if M is None else add(M, c_)
        Ms.append(M)
    check(all(M == Ms[0] for M in Ms), "moment not the same about every point although X_R = X0")
    check(not is_zero(Ms[0]), "moment zero")
    k = rho / (1 - rho)
    S = None
    for a in range(N):
        c_ = sc(E[a], wedge(sub(xbar[a], X0), sub(m[a], X0)))
        S = c_ if S is None else add(S, c_)
    check(Ms[0] == sc(-k, S), "moment != -k S")
    return Ms[0]


kinds = {"general position": 0, "collinear centres": 0, "two centres coincide": 0,
         "all but one coincide": 0}
for trial in range(600):
    N = random.randint(3, 8)
    d = random.randint(2, 4)
    kind = random.choice(list(kinds))
    if kind == "general position":
        xbar = [tuple(rq() for _ in range(d)) for _ in range(N)]
    elif kind == "collinear centres":
        base, dirn = tuple(rq() for _ in range(d)), tuple(rq() for _ in range(d))
        if is_zero(dirn):
            continue
        xbar = [add(base, sc(rq(), dirn)) for _ in range(N)]
    elif kind == "two centres coincide":
        xbar = [tuple(rq() for _ in range(d)) for _ in range(N)]
        xbar[1] = xbar[0]
    else:
        c0 = tuple(rq() for _ in range(d))
        xbar = [c0] * (N - 1) + [add(c0, tuple(rq() for _ in range(d)))]
    if len(set(xbar)) == 1:
        continue
    E = [rpos() for _ in range(N)]                       # every amount, unequal in general
    rho = F(random.randint(1, 19), 20)
    out = construct(xbar, E, rho, d)
    check(out is not None, f"no construction found ({kind}, N={N}, d={d})")
    if out is None:
        continue
    X0, m, y, tr = out
    verify(xbar, E, rho, d, m, y, X0)
    kinds[kind] += 1
for kname, v in kinds.items():
    LOG.append(f"two-option member built and verified, {kname}: {v} arrangements (N 3 to 8, d 2 to 4, unequal amounts)")

# all centres at one place: S = 0 for every odds (nothing to build); checked on random odds
for trial in range(100):
    N, d = random.randint(3, 6), random.randint(2, 3)
    c0 = tuple(rq() for _ in range(d))
    n_opt = random.randint(3, 6)
    # random options with centres forced to c0: adjust the last option
    raw = [rpos() for _ in range(n_opt)]
    Z = sum(raw)
    P0 = [r / Z for r in raw]
    x = [[tuple(rq() for _ in range(d)) for _ in range(N)] for _ in range(n_opt)]
    for a in range(N):
        s = vsum([sc(P0[o], x[o][a]) for o in range(n_opt - 1)], d)
        x[n_opt - 1][a] = sc(1 / P0[n_opt - 1], sub(c0, s))
    E = [rpos() for _ in range(N)]
    R = set(random.sample(range(n_opt), random.randint(1, n_opt - 1)))
    rho = sum(P0[o] for o in R)
    m = [sc(1 / rho, vsum([sc(P0[o], x[o][a]) for o in R], d)) for a in range(N)]
    xbar = [vsum([sc(P0[o], x[o][a]) for o in range(n_opt)], d) for a in range(N)]
    check(all(xb == c0 for xb in xbar), "centres not at c0")
    X0 = c0
    S = None
    for a in range(N):
        c_ = sc(E[a], wedge(sub(xbar[a], X0), sub(m[a], X0)))
        S = c_ if S is None else add(S, c_)
    check(is_zero(S), "all centres at one place but S != 0")
LOG.append("all centres at one place: S = 0 on 100 random members (the excluded case)")


# ---------------------------------------------------------------- full support (C2)
# Places: the two options' places and their reflections about X0 (a set symmetric about X0).
# U: each body uniform over those places, independently (positive on every placement).
# P_eps = (1 - eps) P_two + eps U on every placement. Expected: X_R = X0 and
# S(eps) = (1 - eps)^2 rho / ((1 - eps) rho + eps rho_U) * S_two != 0.
def full_support_member(xbar, E, rho, d, m, y, X0, eps):
    N = len(xbar)
    pts = sorted(set(m) | set(y) | {sub(sc(2, X0), p) for p in set(m) | set(y)})
    idx = {p: n for n, p in enumerate(pts)}
    nP = len(pts)
    opts = list(product(range(nP), repeat=N))
    r_opt = tuple(idx[m[a]] for a in range(N))
    k_opt = tuple(idx[y[a]] for a in range(N))
    U = F(1, nP**N)
    P = {}
    for o in opts:
        v = eps * U
        if o == r_opt:
            v += (1 - eps) * rho
        if o == k_opt:
            v += (1 - eps) * (1 - rho)
        P[o] = v
    check(all(v > 0 for v in P.values()), "full support: an option has zero odds")
    removed = [o for o in opts if len(set(o)) < N]
    kept = [o for o in opts if len(set(o)) == N]
    rh = sum(P[o] for o in removed)
    xb = [vsum([sc(P[o], pts[o[a]]) for o in opts], d) for a in range(N)]
    mm = [sc(1 / rh, vsum([sc(P[o], pts[o[a]]) for o in removed], d)) for a in range(N)]
    SE = sum(E)
    X0e = sc(1 / SE, vsum([sc(E[a], xb[a]) for a in range(N)], d))
    XRe = sc(1 / SE, vsum([sc(E[a], mm[a]) for a in range(N)], d))
    check(X0e == X0, "full support: X0 moved by the mixing")
    check(XRe == X0e, "full support: X_R != X0")
    Z1 = sum(P[o] for o in kept)
    x1 = [sc(1 / Z1, vsum([sc(P[o], pts[o[a]]) for o in kept], d)) for a in range(N)]
    X1 = sc(1 / SE, vsum([sc(E[a], x1[a]) for a in range(N)], d))
    check(X1 == X0e, "full support: centre moves")
    S = None
    for a in range(N):
        c_ = sc(E[a], wedge(sub(xb[a], X0e), sub(mm[a], X0e)))
        S = c_ if S is None else add(S, c_)
    S_two = None
    for a in range(N):
        c_ = sc(E[a], wedge(sub(xbar[a], X0), sub(m[a], X0)))
        S_two = c_ if S_two is None else add(S_two, c_)
    rho_U = F(len(removed), nP**N)
    fac = (1 - eps)**2 * rho / ((1 - eps) * rho + eps * rho_U)
    check(S == sc(fac, S_two), "full support: S(eps) formula")
    check(not is_zero(S), "full support: S = 0")
    O = tuple(F(3, 2) * (q + 1) for q in range(d))
    M = None
    for a in range(N):
        c_ = sc(E[a], wedge(sub(xb[a], O), sub(x1[a], xb[a])))
        M = c_ if M is None else add(M, c_)
    check(M == sc(-rh / (1 - rh), S), "full support: moment != -k S")
    return nP, len(opts)


n_fs = 0
for trial in range(40):
    N = 3 if trial % 4 else 4
    d = 2
    xbar = [tuple(rq(lim=3) for _ in range(d)) for _ in range(N)]
    if trial % 5 == 0:
        xbar = [(F(q), F(2 * q)) for q in range(N)]        # collinear
    if len(set(xbar)) == 1:
        continue
    E = [rpos() for _ in range(N)]
    rho = F(random.randint(1, 9), 10)
    out = construct(xbar, E, rho, d)
    if out is None:
        check(False, "full support: no construction")
        continue
    X0, m, y, tr = out
    nP, nO = full_support_member(xbar, E, rho, d, m, y, X0, F(random.randint(1, 9), 10))
    n_fs += 1
LOG.append(f"full-support members (positive odds on every placement on a finite set of places, N = 3, 4, "
           f"unequal amounts, collinear centres included): {n_fs}, each with X1 = X_R = X0 and moment -k S != 0")

print("CHECK-MOM script 3: a wider general counterexample")
for line in LOG:
    print("  " + line)
if FAIL:
    print("FAILURES:", len(FAIL))
    for f_ in FAIL[:30]:
        print("  ", f_)
else:
    print("ALL CHECKS PASS")
