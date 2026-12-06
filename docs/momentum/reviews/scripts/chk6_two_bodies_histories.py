# CHECK-MOM, script 6: two bodies on whole-history options (C1), and the reading of D2.
#
# (A) The derivation, 3.4 (3): "(No card: no claim of the document uses a filter that removes options
# with the bodies apart.)" On whole-history options (3.5) a history is removed for an overlap at ANY
# moment (C1), so at the other moments of a removed history the two bodies are apart. Test, two
# bodies, every d >= 2, any amounts, any rho, any expected uniform motions of the two centres:
# history odds with one removed history (the two at one place at t = 0 only) and one kept history
# (never at one place), under which the centre of energy is kept at EVERY moment (so the expected
# momentum is kept), the moment of the shifts is zero at t = 0 and not zero at t = 1, and the
# expected moment of momentum L changes.
# (B) D2 when the amounts depend on the option: the centre of the expected energy (the derivation's)
# against the expected centre of each option, E[Y]. A member where one is kept and the other moves.
#
# Run: python -I -B -X utf8 chk6_two_bodies_histories.py

import random
from fractions import Fraction as F

random.seed(6122026)
FAIL = []
LOG = []


def check(c, m):
    if not c:
        FAIL.append(m)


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


def wedge(u, w):
    d = len(u)
    return tuple(u[i] * w[j] - u[j] * w[i] for i in range(d) for j in range(i + 1, d))


def is_zero(t):
    return all(a == 0 for a in t)


def parallel_or_zero(u, w):
    return is_zero(wedge(u, w))


n_ok = 0
for trial in range(400):
    d = random.randint(2, 4)
    EA, EB = rpos(), rpos()
    SE = EA + EB
    rho = F(random.randint(1, 19), 20)
    # any expected uniform motions of the two centres
    cA0, cB0, uA, uB = (tuple(rq() for _ in range(d)) for _ in range(4))
    X00 = sc(1 / SE, add(sc(EA, cA0), sc(EB, cB0)))
    V0 = sc(1 / SE, add(sc(EA, uA), sc(EB, uB)))
    built = False
    for attempt in range(100):
        wr = tuple(rq() for _ in range(d))                  # relative velocity in the removed history
        if is_zero(wr):
            continue
        # removed history r: both at X0(0) at t = 0, velocities with the centre's velocity V0
        r_y = [X00, X00]
        r_u = [add(V0, sc(EB / SE, wr)), sub(V0, sc(EA / SE, wr))]
        # kept history kappa: the centres' histories are the given ones
        k_y = [sc(1 / (1 - rho), sub(c, sc(rho, y))) for c, y in zip([cA0, cB0], r_y)]
        k_u = [sc(1 / (1 - rho), sub(u, sc(rho, v))) for u, v in zip([uA, uB], r_u)]
        relp, relv = sub(k_y[0], k_y[1]), sub(k_u[0], k_u[1])
        # the kept history never has the two at one place: relp + t relv != 0 for every t
        if is_zero(relp) or parallel_or_zero(relp, relv):
            continue
        built = True
        break
    check(built, "no member built")
    if not built:
        continue
    P0 = [rho, 1 - rho]
    hist = [(r_y, r_u), (k_y, k_u)]

    def place(o, a, t):
        y, u = hist[o]
        return add(y[a], sc(t, u[a]))
    # the removed history: at one place at t = 0, apart at every other t
    check(place(0, 0, F(0)) == place(0, 1, F(0)), "removed history not at one place at t = 0")
    check(place(0, 0, F(1)) != place(0, 1, F(1)), "removed history at one place at t = 1")
    for t in (F(0), F(1), F(-3, 2), F(7, 3)):
        xbar = [add(sc(P0[0], place(0, a, t)), sc(P0[1], place(1, a, t))) for a in range(2)]
        check(xbar[0] == add(cA0, sc(t, uA)) and xbar[1] == add(cB0, sc(t, uB)), "centres differ")
        m = [place(0, a, t) for a in range(2)]                    # removed mean (one removed history)
        x1 = [place(1, a, t) for a in range(2)]                   # after the filter (one kept history)
        X0 = sc(1 / SE, add(sc(EA, xbar[0]), sc(EB, xbar[1])))
        XR = sc(1 / SE, add(sc(EA, m[0]), sc(EB, m[1])))
        X1 = sc(1 / SE, add(sc(EA, x1[0]), sc(EB, x1[1])))
        check(XR == X0 and X1 == X0, "centre of energy not kept at some moment")
        S = add(sc(EA, wedge(sub(xbar[0], X0), sub(m[0], X0))), sc(EB, wedge(sub(xbar[1], X0), sub(m[1], X0))))
        k = rho / (1 - rho)
        O = tuple(rq() for _ in range(d))
        M = add(sc(EA, wedge(sub(xbar[0], O), sub(x1[0], xbar[0]))), sc(EB, wedge(sub(xbar[1], O), sub(x1[1], xbar[1]))))
        check(M == sc(-k, S), "moment != -k S")
        if t == 0:
            check(is_zero(S), "S != 0 at the overlap's moment")
        if t == 1:
            if is_zero(S):
                # S(1) = EA (xbar_A(1) - X0(1)) ^ wr; zero only if those are parallel
                check(parallel_or_zero(sub(xbar[0], X0), wr), "S(1) = 0 unexpectedly")
                S1_zero = True
            else:
                S1_zero = False
    # the expected momentum is kept (velocities: Pi_R = Pi_0), the expected moment of momentum L
    PiR = add(sc(EA, r_u[0]), sc(EB, r_u[1]))
    PiK = add(sc(EA, k_u[0]), sc(EB, k_u[1]))
    check(PiR == PiK, "momentum of the removed history differs from the kept one")
    LR = add(sc(EA, wedge(r_y[0], r_u[0])), sc(EB, wedge(r_y[1], r_u[1])))     # about 0, t-independent for uniform motion
    LK = add(sc(EA, wedge(k_y[0], k_u[0])), sc(EB, wedge(k_y[1], k_u[1])))
    if not S1_zero and LR != LK:
        n_ok += 1
LOG.append(f"(A) two bodies, history options: {n_ok} of 400 members with the centre of energy kept at every moment, "
           f"the momentum kept, the moment of the shifts zero at t = 0 and not zero at t = 1, and L_R != L_0 "
           f"(d 2 to 4, unequal amounts, any rho, any expected uniform motions)")
check(n_ok > 350, "too few members")

# (B) D2 against E[Y], amounts by option
n_diff = 0
for trial in range(200):
    N, d, n_opt = random.randint(2, 4), random.randint(1, 3), random.randint(3, 6)
    raw = [rpos() for _ in range(n_opt)]
    Z = sum(raw)
    P0 = [r / Z for r in raw]
    x = [[tuple(rq() for _ in range(d)) for _ in range(N)] for _ in range(n_opt)]
    E = [[rpos() for _ in range(N)] for _ in range(n_opt)]
    R = set(random.sample(range(n_opt), random.randint(1, n_opt - 1)))
    K = [o for o in range(n_opt) if o not in R]
    D = [sum(E[o]) for o in range(n_opt)]
    Nv = [tuple(sum(E[o][a] * x[o][a][i] for a in range(N)) for i in range(d)) for o in range(n_opt)]
    # make D2's condition hold: move body 0 of kept option K[0]
    AR = sum(P0[o] * D[o] for o in R)
    AK = sum(P0[o] * D[o] for o in K)
    BR = tuple(sum(P0[o] * Nv[o][i] for o in R) for i in range(d))
    BK = tuple(sum(P0[o] * Nv[o][i] for o in K) for i in range(d))
    o_s = K[0]
    delta = sc(1 / (P0[o_s] * E[o_s][0]), sub(sc(AK / AR, BR), BK))
    x[o_s][0] = add(x[o_s][0], delta)
    Nv = [tuple(sum(E[o][a] * x[o][a][i] for a in range(N)) for i in range(d)) for o in range(n_opt)]
    Y = [sc(1 / D[o], Nv[o]) for o in range(n_opt)]
    Zk = sum(P0[o] for o in K)
    P1 = [F(0) if o in R else P0[o] / Zk for o in range(n_opt)]

    def coe(P):
        return sc(1 / sum(P[o] * D[o] for o in range(n_opt)), tuple(sum(P[o] * Nv[o][i] for o in range(n_opt)) for i in range(d)))

    def EY(P):
        return tuple(sum(P[o] * Y[o][i] for o in range(n_opt)) for i in range(d))
    check(coe(P1) == coe(P0), "D2 condition not met")
    if EY(P1) != EY(P0):
        n_diff += 1
LOG.append(f"(B) amounts by option: {n_diff} of 200 members keep the centre of the expected energy (D2) while the "
           f"expected option centre E[Y] moves")
check(n_diff > 150, "D2 reading: no difference found")

print("CHECK-MOM script 6: two bodies on history options; the reading of D2")
for line in LOG:
    print("  " + line)
if FAIL:
    print("FAILURES:", len(FAIL))
    for f_ in FAIL[:30]:
        print("  ", f_)
else:
    print("ALL CHECKS PASS")
