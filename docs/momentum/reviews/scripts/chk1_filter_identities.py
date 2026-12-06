# CHECK-MOM, script 1: the filter identities of 3.2, 3.3, 3.4 (1) to (3), 3.6, recomputed
# independently (exact rationals, fractions.Fraction). Written by the checker; it does not import
# or read the deriver's scripts.
#
# Run: python -I -B -X utf8 chk1_filter_identities.py

import random
from fractions import Fraction as F
from itertools import product

random.seed(20261204)
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def rq(lo=-9, hi=9, den=7):
    return F(random.randint(lo * den, hi * den), random.randint(1, den))


def rpos(den=7):
    return F(random.randint(1, 9 * den), random.randint(1, den))


def vec(d):
    return tuple(rq() for _ in range(d))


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


def wsum(ws, d):
    n = d * (d - 1) // 2
    s = tuple(F(0) for _ in range(n))
    for w in ws:
        s = tuple(a + b for a, b in zip(s, w))
    return s


def is_zero(t):
    return all(a == 0 for a in t)


def mean(P, X, d):
    return vsum([sc(P[o], X[o]) for o in range(len(P))], d)


def filtered(P, g):
    Z = sum(P[o] * g[o] for o in range(len(P)))
    return [P[o] * g[o] / Z for o in range(len(P))]


def random_member(n_opt, N, d, amounts_vary):
    raw = [rpos() for _ in range(n_opt)]
    Z = sum(raw)
    P0 = [r / Z for r in raw]                      # any joint odds (not a product)
    x = [[vec(d) for _ in range(N)] for _ in range(n_opt)]   # x[o][a]
    if amounts_vary:
        E = [[rpos() for _ in range(N)] for _ in range(n_opt)]
    else:
        Ea = [rpos() for _ in range(N)]
        E = [list(Ea) for _ in range(n_opt)]
    return P0, x, E


def centre_of_energy(P, x, E, d):
    # D2: (sum_o P D)^-1 sum_o P N
    num = zero(d)
    den = F(0)
    for o in range(len(P)):
        D = sum(E[o])
        Nv = vsum([sc(E[o][a], x[o][a]) for a in range(len(E[o]))], d)
        num = add(num, sc(P[o], Nv))
        den += P[o] * D
    return sc(1 / den, num)


counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


# ---------------------------------------------------------------- 3.2 (i), (ii), (iii); 3.3
for trial in range(400):
    N = random.randint(2, 6)
    d = random.randint(1, 4)
    n_opt = random.randint(3, 9)
    P0, x, E = random_member(n_opt, N, d, amounts_vary=(trial % 2 == 0))
    # 3.2 (i): any pass share g in [0, 1], at least one positive
    g = [F(random.randint(0, 6), 6) for _ in range(n_opt)]
    if sum(P0[o] * g[o] for o in range(n_opt)) == 0:
        g[0] = F(1)
    P1 = filtered(P0, g)
    Eg = sum(P0[o] * g[o] for o in range(n_opt))
    for a in range(N):
        Xa = [x[o][a] for o in range(n_opt)]
        lhs = sub(mean(P1, Xa, d), mean(P0, Xa, d))
        gX = [sc(g[o], Xa[o]) for o in range(n_opt)]
        cov = sub(mean(P0, gX, d), sc(Eg, mean(P0, Xa, d)))
        check(lhs == sc(1 / Eg, cov), "3.2 (i) fails")
    bump("3.2 (i)")
    # 3.2 (ii): 0/1 filter, R a proper nonempty subset
    k_rem = random.randint(1, n_opt - 1)
    R = set(random.sample(range(n_opt), k_rem))
    g01 = [F(0) if o in R else F(1) for o in range(n_opt)]
    P1 = filtered(P0, g01)
    rho = sum(P0[o] for o in R)
    k = rho / (1 - rho)
    for a in range(N):
        Xa = [x[o][a] for o in range(n_opt)]
        xbar = mean(P0, Xa, d)
        m = sc(1 / rho, vsum([sc(P0[o], Xa[o]) for o in R], d))
        check(sub(mean(P1, Xa, d), xbar) == sc(-k, sub(m, xbar)), "3.2 (ii) fails")
    bump("3.2 (ii)")
    # 3.2 (iii): removed options pass with share f
    f = F(random.randint(0, 5), 6)
    gf = [f if o in R else F(1) for o in range(n_opt)]
    P1f = filtered(P0, gf)
    kf = (1 - f) * rho / (1 - (1 - f) * rho)
    for a in range(N):
        Xa = [x[o][a] for o in range(n_opt)]
        xbar = mean(P0, Xa, d)
        m = sc(1 / rho, vsum([sc(P0[o], Xa[o]) for o in R], d))
        check(sub(mean(P1f, Xa, d), xbar) == sc(-kf, sub(m, xbar)), "3.2 (iii) fails")
    bump("3.2 (iii)")
    # 3.3 (G): amounts may depend on the option
    X0 = centre_of_energy(P0, x, E, d)
    X1 = centre_of_energy(P1, x, E, d)
    Dv = [sum(E[o]) for o in range(n_opt)]
    Nv = [vsum([sc(E[o][a], x[o][a]) for a in range(N)], d) for o in range(n_opt)]
    AR = sum(P0[o] * Dv[o] for o in R)
    AT = sum(P0[o] * Dv[o] for o in range(n_opt))
    rt = AR / AT
    kt = rt / (1 - rt)
    XtR = sc(1 / AR, vsum([sc(P0[o], Nv[o]) for o in R], d))
    check(sub(X1, X0) == sc(-kt, sub(XtR, X0)), "3.3 (G) 0/1 form fails")
    check(0 < rt < 1, "3.3 (G) rho tilde not in (0,1)")
    # 3.3 (G), the covariance form on the energy-scaled odds, any g
    Pt = [P0[o] * Dv[o] / AT for o in range(n_opt)]
    Y = [sc(1 / Dv[o], Nv[o]) for o in range(n_opt)]
    X1g = centre_of_energy(filtered(P0, g), x, E, d)
    Etg = sum(Pt[o] * g[o] for o in range(n_opt))
    covt = sub(mean(Pt, [sc(g[o], Y[o]) for o in range(n_opt)], d), sc(Etg, mean(Pt, Y, d)))
    check(sub(X1g, X0) == sc(1 / Etg, covt), "3.3 (G) covariance form fails")
    check(mean(Pt, Y, d) == X0, "3.3 (G): X0 is not the mean of Y on the energy-scaled odds")
    bump("3.3 (G)")
    if trial % 2 == 1:
        # 3.3 (I): fixed amounts
        Ea = E[0]
        XR = sc(1 / sum(Ea), vsum([sc(Ea[a], sc(1 / rho, vsum([sc(P0[o], x[o][a]) for o in R], d)))
                                   for a in range(N)], d))
        check(sub(X1, X0) == sc(-k, sub(XR, X0)), "3.3 (I) fails")
        check(XR == XtR and rt == rho, "3.3 (I): fixed amounts do not give rho tilde = rho")
        bump("3.3 (I)")
        # 3.4 (1): the identity, both forms of S, several O
        xbar = [mean(P0, [x[o][a] for o in range(n_opt)], d) for a in range(N)]
        m = [sc(1 / rho, vsum([sc(P0[o], x[o][a]) for o in R], d)) for a in range(N)]
        Delta = [sc(-k, sub(m[a], xbar[a])) for a in range(N)]
        SE = sum(Ea)
        S = wsum([sc(Ea[a], wedge(sub(xbar[a], X0), sub(m[a], X0))) for a in range(N)], d)
        S2 = tuple(p - q for p, q in zip(wsum([sc(Ea[a], wedge(xbar[a], m[a])) for a in range(N)], d),
                                         sc(SE, wedge(X0, XR))))
        check(S == S2, "3.4 (1): the second form of S fails")
        for _ in range(3):
            O = vec(d)
            M = wsum([sc(Ea[a], wedge(sub(xbar[a], O), Delta[a])) for a in range(N)], d)
            rhs = sc(-k, tuple(p + q for p, q in zip(S, sc(SE, wedge(sub(X0, O), sub(XR, X0))))))
            check(M == rhs, "3.4 (1) identity fails")
            # levers after (moment_lever_after, any d)
            M_after = wsum([sc(Ea[a], wedge(sub(add(xbar[a], Delta[a]), O), Delta[a])) for a in range(N)], d)
            check(M_after == M, "levers after differ")
        bump("3.4 (1)")
        # 3.4 (2): direction (=>), when X_R != X0 an O with nonzero moment exists (d >= 2)
        if d >= 2 and XR != X0:
            w = sub(XR, X0)
            # pick e not parallel to w
            for i in range(d):
                e = tuple(F(1) if j == i else F(0) for j in range(d))
                if not is_zero(wedge(e, w)):
                    break
            # M(X0) = -k S; M(X0 - e) - M(X0) = -k SE e ^ w != 0, so one of the two is nonzero
            MO1 = wsum([sc(Ea[a], wedge(sub(xbar[a], X0), Delta[a])) for a in range(N)], d)
            O2 = sub(X0, e)
            MO2 = wsum([sc(Ea[a], wedge(sub(xbar[a], O2), Delta[a])) for a in range(N)], d)
            check(not (is_zero(MO1) and is_zero(MO2)), "3.4 (2): moment zero at two points with X_R != X0")
            bump("3.4 (2) =>")

# ---------------------------------------------------------------- 1 + k for coinciding removed means
for trial in range(100):
    N = random.randint(2, 6)
    d = random.randint(1, 3)
    n_opt = random.randint(3, 8)
    P0, x, E = random_member(n_opt, N, d, amounts_vary=False)
    R = set(random.sample(range(n_opt), random.randint(1, n_opt - 1)))
    for o in R:                          # every body at one place q_o in each removed option
        q = vec(d)
        x[o] = [q for _ in range(N)]
    g01 = [F(0) if o in R else F(1) for o in range(n_opt)]
    P1 = filtered(P0, g01)
    rho = sum(P0[o] for o in R)
    k = rho / (1 - rho)
    xbar = [mean(P0, [x[o][a] for o in range(n_opt)], d) for a in range(N)]
    x1 = [mean(P1, [x[o][a] for o in range(n_opt)], d) for a in range(N)]
    m = [sc(1 / rho, vsum([sc(P0[o], x[o][a]) for o in R], d)) for a in range(N)]
    check(all(m[a] == m[0] for a in range(N)), "removed means do not coincide")
    for a in range(N):
        for b in range(N):
            check(sub(x1[a], x1[b]) == sc(1 + k, sub(xbar[a], xbar[b])), "1 + k separation fails")
    if d >= 2:
        Ea = E[0]
        X0 = sc(1 / sum(Ea), vsum([sc(Ea[a], xbar[a]) for a in range(N)], d))
        S = wsum([sc(Ea[a], wedge(sub(xbar[a], X0), sub(m[a], X0))) for a in range(N)], d)
        check(is_zero(S), "S nonzero although all removed means coincide (N bodies)")
    bump("3.2 (ii) 1+k and 3.4 (3) coinciding means, N bodies")

# ---------------------------------------------------------------- 3.4 (3) two bodies
for trial in range(300):
    d = random.randint(2, 4)
    n_pl = random.randint(2, 5)
    places = [vec(d) for _ in range(n_pl)]
    opts = list(product(range(n_pl), repeat=2))
    raw = [rpos() for _ in opts]          # any joint odds on pairs of places (not a product)
    Z = sum(raw)
    P0 = [r / Z for r in raw]
    x = [[places[i], places[j]] for (i, j) in opts]
    R = {o for o, (i, j) in enumerate(opts) if i == j}     # removed: the two at one place
    rho = sum(P0[o] for o in R)
    if not (0 < rho < 1):
        continue
    EA, EB = rpos(), rpos()
    xbar = [mean(P0, [x[o][a] for o in range(len(opts))], d) for a in range(2)]
    m = [sc(1 / rho, vsum([sc(P0[o], x[o][a]) for o in R], d)) for a in range(2)]
    check(m[0] == m[1], "two bodies at overlaps: m_A != m_B")
    X0 = sc(1 / (EA + EB), add(sc(EA, xbar[0]), sc(EB, xbar[1])))
    S = wsum([sc(EA, wedge(sub(xbar[0], X0), sub(m[0], X0))), sc(EB, wedge(sub(xbar[1], X0), sub(m[1], X0)))], d)
    check(is_zero(S), "two bodies at overlaps: S != 0")
    bump("3.4 (3) two bodies at overlaps, any joint odds: S = 0")
    # any removed set: S = E_A (xbar_A - X0) ^ (m_A - m_B)
    R2 = set(random.sample(range(len(opts)), random.randint(1, len(opts) - 1)))
    rho2 = sum(P0[o] for o in R2)
    m2 = [sc(1 / rho2, vsum([sc(P0[o], x[o][a]) for o in R2], d)) for a in range(2)]
    S2 = wsum([sc(EA, wedge(sub(xbar[0], X0), sub(m2[0], X0))), sc(EB, wedge(sub(xbar[1], X0), sub(m2[1], X0)))], d)
    check(S2 == sc(EA, wedge(sub(xbar[0], X0), sub(m2[0], m2[1]))), "two bodies, any R: form of S fails")
    bump("3.4 (3) two bodies, any removed set: the form of S")

# The wording "holds exactly where every removed option has both bodies at one place": a member
# whose removed options all have the two APART and still m_A = m_B (so S = 0 and one condition
# keeps both): removed options (q1, q2) and (q2, q1) with equal odds.
for trial in range(50):
    d = random.randint(2, 3)
    q1, q2, y1, y2 = vec(d), vec(d), vec(d), vec(d)
    if q1 == q2 or y1 == y2:
        continue
    r = F(random.randint(1, 9), 20)                  # each removed option has share r, rho = 2r
    opts = [(q1, q2), (q2, q1), (y1, y2)]
    P0 = [r, r, 1 - 2 * r]
    R = {0, 1}
    rho = 2 * r
    xbar = [mean(P0, [o[a] for o in opts], d) for a in range(2)]
    m = [sc(1 / rho, vsum([sc(P0[o], opts[o][a]) for o in R], d)) for a in range(2)]
    check(m[0] == m[1], "apart removed options with m_A = m_B: construction fails")
    EA, EB = rpos(), rpos()
    X0 = sc(1 / (EA + EB), add(sc(EA, xbar[0]), sc(EB, xbar[1])))
    S = wsum([sc(EA, wedge(sub(xbar[0], X0), sub(m[0], X0))), sc(EB, wedge(sub(xbar[1], X0), sub(m[1], X0)))], d)
    check(is_zero(S), "apart removed options with m_A = m_B: S != 0")
    bump("3.4 (3) wording: removed options apart, yet m_A = m_B and S = 0")

# ---------------------------------------------------------------- 3.3 (1): the observer's units
# A member on which X~_R = X0 in A's units, and the same arrangement in the units of an observer O
# on a platform whose clock rate f_o(O) differs between options: the condition fails there.
found_obs = 0
for trial in range(200):
    N = random.randint(2, 4)
    d = random.randint(1, 3)
    n_opt = random.randint(3, 6)
    P0, x, E = random_member(n_opt, N, d, amounts_vary=True)
    R = set(random.sample(range(n_opt), random.randint(1, n_opt - 1)))
    K = [o for o in range(n_opt) if o not in R]
    Dv = [sum(E[o]) for o in range(n_opt)]
    Nv = [vsum([sc(E[o][a], x[o][a]) for a in range(N)], d) for o in range(n_opt)]
    AR = sum(P0[o] * Dv[o] for o in R)
    AK = sum(P0[o] * Dv[o] for o in K)
    BR = vsum([sc(P0[o], Nv[o]) for o in R], d)
    BK = vsum([sc(P0[o], Nv[o]) for o in K], d)
    # move body 0 in the kept option K[0] so that B_K / A_K = B_R / A_R (then X~_R = X0)
    o_s = K[0]
    delta = sc(1 / (P0[o_s] * E[o_s][0]), sub(sc(AK / AR, BR), BK))
    x[o_s][0] = add(x[o_s][0], delta)
    g01 = [F(0) if o in R else F(1) for o in range(n_opt)]
    X0 = centre_of_energy(P0, x, E, d)
    Nv = [vsum([sc(E[o][a], x[o][a]) for a in range(N)], d) for o in range(n_opt)]
    XtR = sc(1 / AR, vsum([sc(P0[o], Nv[o]) for o in R], d))
    check(XtR == X0, "observer construction: X~_R != X0 in A's units")
    check(centre_of_energy(filtered(P0, g01), x, E, d) == X0, "observer construction: centre moves in A's units")
    # O's units: every amount of option o divided by f_o(O), a positive number per option
    fO = [rpos() for _ in range(n_opt)]
    EO = [[E[o][a] / fO[o] for a in range(N)] for o in range(n_opt)]
    X0O = centre_of_energy(P0, x, EO, d)
    X1O = centre_of_energy(filtered(P0, g01), x, EO, d)
    if X1O != X0O:
        found_obs += 1
    # with f_o(O) the same in every option the condition is the same
    EOc = [[E[o][a] / fO[0] for a in range(N)] for o in range(n_opt)]
    check(centre_of_energy(filtered(P0, g01), x, EOc, d) == centre_of_energy(P0, x, EOc, d),
          "common factor: condition not the same")
check(found_obs > 150, "observer dependence not found")
counts["3.3 (1): kept in A's units, moved in O's units (option-dependent f_o(O))"] = found_obs

# ---------------------------------------------------------------- 3.6 the product across M3,1 and K_S
for trial in range(150):
    nu, ns = random.randint(2, 5), random.randint(2, 4)
    d = random.randint(1, 3)
    PM = [rpos() for _ in range(nu)]
    ZM = sum(PM)
    PM = [p / ZM for p in PM]
    PS = [rpos() for _ in range(ns)]
    ZS = sum(PS)
    PS = [p / ZS for p in PS]
    gM = [F(random.randint(0, 4), 4) for _ in range(nu)]
    gM[0] = F(1)
    gS = [F(1)] * ns                    # no filter on K_S: an overlap in M3,1 only
    place = [vec(d) for _ in range(nu)]
    spin = [vec(3) for _ in range(ns)]
    opts = list(product(range(nu), range(ns)))
    P0 = [PM[u] * PS[s] for (u, s) in opts]
    g = [gM[u] * gS[s] for (u, s) in opts]
    P1 = filtered(P0, g)
    S0 = mean(P0, [spin[s] for (u, s) in opts], 3)
    S1 = mean(P1, [spin[s] for (u, s) in opts], 3)
    check(S0 == S1, "3.6: an overlap in M3,1 moved the expected spin under SPACE-PRODUCT")
    bump("3.6 product: expected spin not moved by M3,1's filter")

print("CHECK-MOM script 1: filter identities")
for kname, v in counts.items():
    print(f"  {kname}: {v} members")
if FAIL:
    print("FAILURES:", len(FAIL))
    for f_ in FAIL[:20]:
        print("  ", f_)
else:
    print("ALL CHECKS PASS")
