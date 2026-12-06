"""DERIVE-THEOREM-A-N: exact tests of the general statements TA-1 to TA-6 on random members.

Run:  python -I -B -X utf8 check_theorem_a_n.py      (writes nothing; prints one line per check)

Exact arithmetic only (fractions.Fraction). Every trial draws its own number of parts, its own
number of distance coordinates, its own set K of the changing body's parts and its own outcomes:
no number of bodies, no clock and no place is fixed. These are tests of general statements on
random members, not worked examples: each statement is carried by the Lean scratch
(DeriveTheoremAN.lean) or by the transitive argument the derivation writes out; the tests try to
break it, in both directions of every equivalence.
"""
import random
from fractions import Fraction as Fr

random.seed(20261206)
results = []


def check(name, cond):
    ok = bool(cond)
    results.append(ok)
    print(f"{'True ' if ok else 'FALSE'} {name}")


def rnd(lo=-6, hi=6, den=(1, 2, 3)):
    return Fr(random.randint(lo, hi), random.choice(den))


def rvec(d):
    return tuple(rnd() for _ in range(d))


def zero(d):
    return tuple(Fr(0) for _ in range(d))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def vsc(c, a):
    return tuple(c * x for x in a)


def lists_add(A, B):
    return [vadd(a, b) for a, b in zip(A, B)]


def mismatch(F, G, v):
    """mismatchPower with the derivative of the potential entry given by its gradients G_a."""
    return sum(dot(F[a], v[a]) + dot(G[a], v[a]) for a in range(len(v)))


def on_K(F, G, y, K):
    return sum(dot(F[a], y[a]) + dot(G[a], y[a]) for a in K)


# ---------------------------------------------------------------- exact linear algebra
def rank(rows):
    M = [list(r) for r in rows]
    if not M:
        return 0
    ncol = len(M[0])
    r = 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r


def flat(y):
    return [x for vec in y for x in vec]


def solvable(rows, rhs):
    """Is the linear system rows . w = rhs solvable (exactly)?"""
    return rank(rows) == rank([list(r) + [b] for r, b in zip(rows, rhs)])


def random_member(n=None, d=None):
    n = n or random.randint(1, 6)
    d = d or random.randint(1, 3)
    K = sorted(random.sample(range(n), random.randint(1, n)))
    return n, d, K


def random_outcome(n, d, K):
    return [rvec(d) if a in K else zero(d) for a in range(n)]


# ================================================================ TA-1 (i): the identity
ok = True
for trial in range(2000):
    n, d, K = random_member()
    F = [rvec(d) for _ in range(n)]
    G = [rvec(d) for _ in range(n)]
    v = [rvec(d) for _ in range(n)]
    outs = [random_outcome(n, d, K) for _ in range(random.randint(1, 5))]
    X = -mismatch(F, G, v)                                  # A3.1 in H read as hE.1
    Xp = [-mismatch(F, G, lists_add(v, z)) for z in outs]   # A3.1 in H' with V0 (F' = F)
    for z, xp in zip(outs, Xp):
        ok &= on_K(F, G, z, K) == X - xp
check("TA-1 (i) the identity sum_K w_a . z_a = X - X'(o) (2000 random members, V0, A3.1 at N clock rates)", ok)

# ================================================================ TA-1 (ii): the linearity condition, both ways
# For an outcome set with a linear relation, values X - X'(o) admit a law with V0 and A3.1 in H and
# every H' exactly when they meet the relation (equivalently: some linear map agrees with them).
agree = True
kinds = {True: 0, False: 0}
for trial in range(1500):
    n, d, K = random_member()
    G = [rvec(d) for _ in range(n)]
    v = [rvec(d) for _ in range(n)]
    base = [random_outcome(n, d, K) for _ in range(random.randint(1, 3))]
    cs = [rnd() for _ in base]
    comb = [zero(d) for _ in range(n)]
    for c, z in zip(cs, base):
        comb = lists_add(comb, [vsc(c, x) for x in z])
    outs = base + [comb]                                    # a linear relation among the outcomes
    X = rnd()
    Xp = [rnd() for _ in outs]
    if trial % 2 == 0:                                      # half: meet the relation on purpose
        Xp[-1] = X - sum(c * (X - xp) for c, xp in zip(cs, Xp[:-1]))
    meets = (X - Xp[-1]) == sum(c * (X - xp) for c, xp in zip(cs, Xp[:-1]))
    # unknowns: the mismatch list w (all parts); equations: sum_a w_a.v_a = -X (hE.1, with
    # F = w - G) and sum_a w_a.(v_a + z_a) = -X'(o) (hE.2 with V0)
    rows = [flat(v)] + [flat(lists_add(v, z)) for z in outs]
    rhs = [-X] + [-xp for xp in Xp]
    sol = solvable(rows, rhs)
    # TA-1 (ii) as the Lean states it, with v: some linear map l with l(v) = -X and
    # l(z_o) = X - X'(o) for every o (necessary); written as another system, checked equal
    crit_full = solvable([flat(v)] + [flat(z) for z in outs], [-X] + [X - xp for xp in Xp])
    # the outcome-only form: some linear map with l(z_o) = X - X'(o) (necessary; exact where v is
    # not in the span of the outcomes)
    crit = solvable([flat(z) for z in outs], [X - xp for xp in Xp])
    v_free = rank([flat(v)] + [flat(z) for z in outs]) == rank([flat(z) for z in outs]) + 1
    agree &= (sol == crit_full)
    agree &= (not sol) or (crit and meets)                  # necessity of TA-1 (ii)
    if v_free:
        agree &= (sol == crit)
    if not meets:
        agree &= not sol                                    # the built relation, violated: no law
    kinds[sol] += 1
check(f"TA-1 (ii) a V0 list of what acts meeting hE exists <=> the values -X at v and X - X'(o) at z_o meet every linear relation among v and the outcomes; the outcome-only relations are necessary, and exact where v is not in their span (solvable {kinds[True]}, not {kinds[False]})",
      agree and kinds[True] > 0 and kinds[False] > 0)

# two outcomes with the same velocity differences must leave the same X'
ok = True
for trial in range(500):
    n, d, K = random_member()
    F = [rvec(d) for _ in range(n)]
    G = [rvec(d) for _ in range(n)]
    v = [rvec(d) for _ in range(n)]
    z = random_outcome(n, d, K)
    X = -mismatch(F, G, v)
    x1 = -mismatch(F, G, lists_add(v, z))
    x2 = -mismatch(F, G, lists_add(v, z))
    ok &= x1 == x2
    # and values that differ cannot both be met by one V0 law
    rows = [flat(v), flat(lists_add(v, z)), flat(lists_add(v, z))]
    ok &= not solvable(rows, [-X, -x1, -x1 - 1])
check("TA-1 (ii) two outcomes with the same velocity differences leave the same X' under one V0 law", ok)

# ================================================================ TA-1 (iii): the exact class, both directions
ok = True
kinds = {True: 0, False: 0}
for trial in range(2000):
    n, d, K = random_member()
    G = [rvec(d) for _ in range(n)]
    v = [rvec(d) for _ in range(n)]
    outs = [random_outcome(n, d, K) for _ in range(random.randint(1, 4))]
    w = [rvec(d) for _ in range(n)]
    if trial % 2 == 0:
        for a in K:
            w[a] = zero(d)                                  # the mismatch on K is zero
    F = [vsub(w[a], G[a]) for a in range(n)]
    X = -mismatch(F, G, v)
    Xp = [-mismatch(F, G, lists_add(v, z)) for z in outs]
    perp = all(on_K(F, G, z, K) == 0 for z in outs)         # on the outcomes, hence on their span
    same = all(xp == X for xp in Xp)
    ok &= perp == same
    kinds[same] += 1
check(f"TA-1 (iii) the mismatch on K vanishes on the span of the outcomes <=> X'(o) = X at every outcome (X' = X: {kinds[True]}, not: {kinds[False]})",
      ok and kinds[True] > 0 and kinds[False] > 0)

# ================================================================ TA-1 (iv): full span
ok = True
for trial in range(800):
    n, d, K = random_member()
    G = [rvec(d) for _ in range(n)]
    v = [rvec(d) for _ in range(n)]
    F = [rvec(d) for _ in range(n)]
    # outcomes spanning every list on K: every single direction of every part of K, plus extras
    outs = []
    for a in K:
        for i in range(d):
            e = [zero(d) for _ in range(n)]
            e[a] = tuple(Fr(1) if j == i else Fr(0) for j in range(d))
            outs.append([vsc(rnd(1, 4), x) for x in e])
    outs += [random_outcome(n, d, K) for _ in range(2)]
    X = -mismatch(F, G, v)
    Xp = [-mismatch(F, G, lists_add(v, z)) for z in outs]
    # l: the unique linear map on lists on K with l(z_o) = X - X'(o); read it on single entries
    for a in K:
        u = rvec(d)
        su = [zero(d) for _ in range(n)]
        su[a] = u
        # express su in the outcomes (exact solve), then l(su) = sum coeffs (X - X'(o))
        rows_T = list(zip(*[flat(z) for z in outs]))        # columns are outcomes
        A = [list(r) for r in rows_T]
        b = flat(su)
        # Gaussian elimination for coefficients
        m_rows = [r + [bb] for r, bb in zip(A, b)]
        ncol = len(outs)
        piv_cols = []
        r_i = 0
        for c in range(ncol):
            p = next((i for i in range(r_i, len(m_rows)) if m_rows[i][c] != 0), None)
            if p is None:
                continue
            m_rows[r_i], m_rows[p] = m_rows[p], m_rows[r_i]
            for i in range(len(m_rows)):
                if i != r_i and m_rows[i][c] != 0:
                    f = m_rows[i][c] / m_rows[r_i][c]
                    m_rows[i] = [x - f * y for x, y in zip(m_rows[i], m_rows[r_i])]
            piv_cols.append((r_i, c))
            r_i += 1
        coef = [Fr(0)] * ncol
        for (ri, c) in piv_cols:
            coef[c] = m_rows[ri][-1] / m_rows[ri][c]
        l_su = sum(cf * (X - xp) for cf, xp in zip(coef, Xp))
        ok &= dot(F[a], u) + dot(G[a], u) == l_su
check("TA-1 (iv) with outcomes spanning every list on K: <F_a, u> + U'(single a u) = l(single a u) (800 random members)", ok)

# ================================================================ TA-2 and TA-3: M-2's form, the at-once reading
def Lam_apply(Lc, y):
    """A linear map of the velocity list, given by one covector per part."""
    return sum(dot(Lc[b], y[b]) for b in range(len(y)))


ok_a = True
ok_b = True
ok_c = True
ok_split = True
lit_nonzero = 0
s1_nonzero = 0
trials = 1500
for trial in range(trials):
    n, d, K = random_member()
    G = [rvec(d) for _ in range(n)]
    v = [rvec(d) for _ in range(n)]
    F = [rvec(d) for _ in range(n)]
    Lam = [[rvec(d) for _ in range(n)] for _ in range(n)]   # Lam[c][b]: d f(T, x_c) / d x_b
    m = [rnd(1, 9) for _ in range(n)]
    z = random_outcome(n, d, K)
    mp = [m[a] + (rnd() if a in K else 0) for a in range(n)]
    vz = lists_add(v, z)
    Psi = lambda mm: [tuple(sum(mm[c] * Lam[c][b][i] for c in range(n)) for i in range(d)) for b in range(n)]
    Pm = Psi(m)
    Pmp = Psi(mp)
    GPm = lists_add(G, Pm)
    # (a) absorption, any F, any w, any amounts
    w = [rvec(d) for _ in range(n)]
    ok_a &= mismatch(F, G, w) + sum(m[c] * Lam_apply(Lam[c], w) for c in range(n)) == mismatch(F, GPm, w)
    # the two pieces of X' - X (TA-2), with c_a = Lam_a(v), c'_a = Lam_a(v + z)
    X = sum(m[c] * Lam_apply(Lam[c], v) for c in range(n))
    Xp = sum(mp[c] * Lam_apply(Lam[c], vz) for c in range(n))
    clock_piece = sum(m[c] * (Lam_apply(Lam[c], vz) - Lam_apply(Lam[c], v)) for c in range(n))
    kin_piece = sum((mp[c] - m[c]) * Lam_apply(Lam[c], vz) for c in K)
    ok_split &= (Xp - X == clock_piece + kin_piece) and clock_piece == sum(dot(Pm[b], z[b]) for b in K)
    # (c) the identity behind TA-3 (c): R(H') - R(H) = sum_K (F + grad U + psi_m).z + S1, with V0
    RH = mismatch(F, G, v) + X
    RHp = mismatch(F, G, vz) + Xp
    S1 = kin_piece
    ok_c &= RHp - RH == on_K(F, GPm, z, K) + S1
    ok_c &= S1 == sum(dot(vsub(Pmp[b], Pm[b]), vz[b]) for b in range(n))
    # (b) the N-clock at-once law F = -grad U - psi(present amounts) keeps the rate zero in H and in H'
    FN = [vsub(zero(d), GPm[a]) for a in range(n)]
    FNp = [vsub(zero(d), vadd(G[a], Pmp[a])) for a in range(n)]
    ok_b &= mismatch(FN, G, v) + X == 0
    ok_b &= mismatch(FNp, G, vz) + Xp == 0
    # the same law taken from H into H' (V0) leaves the rate S1 in H'
    ok_b &= mismatch(FN, G, vz) + Xp == S1
    s1_nonzero += (S1 != 0)
    # the literal at-once law F = -grad U leaves the rate Psi_m(v) in H
    FL = [vsub(zero(d), G[a]) for a in range(n)]
    lit = mismatch(FL, G, v) + X
    ok_b &= lit == sum(dot(Pm[b], v[b]) for b in range(n))
    lit_nonzero += (lit != 0)
check("TA-2 X' - X = clock piece + kinematic piece; under the at-once reading the clock piece is Psi_m(z)", ok_split)
check("TA-3 (a) mismatchPower(F, U', w) + sum_c m_c Lam_c(w) = mismatchPower(F, U' + Psi_m, w) (any F, w, amounts)", ok_a)
check(f"TA-3 (b) the law F = -grad U - psi(present amounts) keeps the rate zero in H and in every H'; taken from H into H' under V0 it leaves S1 ({s1_nonzero} of {trials} nonzero); F = -grad U leaves Psi_m(v) ({lit_nonzero} of {trials} nonzero)",
      ok_b and s1_nonzero > 0 and lit_nonzero > 0)
check("TA-3 (c) R(H') - R(H) = sum_K (F + grad U + psi_m).z + S1 with S1 = sum_b (psi_m' - psi_m)_b.(v_b + z_b)", ok_c)

# ================================================================ TA-4: the kinematic piece and the jump
ok = True
kinds = {True: 0, False: 0}
for trial in range(2000):
    n, d, K = random_member()
    if len(K) < 2:
        K = sorted(set(K) | {(K[0] + 1) % max(n, 2)}) if n >= 2 else K
    f = {c: rnd(1, 9, (1, 2, 3, 5)) for c in K}              # positive clock rates
    dm = {c: rnd() for c in K}
    last = K[-1]
    dm[last] = -sum(f[c] * dm[c] for c in K if c != last) / f[last]   # the jump keeps the amount
    theta = {c: rnd() for c in K}
    if trial % 2 == 0:                                        # same log rate on the support of dm
        r0 = rnd()
        theta = {c: (r0 if dm[c] != 0 else rnd()) for c in K}
    r = rnd()
    S = sum(f[c] * dm[c] * theta[c] for c in K)
    ok &= sum(f[c] * dm[c] for c in K) == 0
    ok &= S == sum(f[c] * dm[c] * (theta[c] - r) for c in K)
    support = [c for c in K if dm[c] != 0]
    uniform = len(set(theta[c] for c in support)) <= 1
    if uniform:
        ok &= S == 0
    kinds[S == 0] += 1
check(f"TA-4 with the jump keeping the amount, S1 = sum f dm (theta - r) for every r, zero where theta is uniform on the parts that exchange amounts (zero {kinds[True]}, nonzero {kinds[False]})",
      ok and kinds[True] > 0 and kinds[False] > 0)

# the condition of TA-1 (ii) on S1 alone, under the at-once reading: met by some outcome sets, not by others
kinds = {True: 0, False: 0}
for trial in range(600):
    n, d, K = random_member(d=1)
    if len(K) < 2 and n >= 2:
        K = sorted(set(K) | {(K[0] + 1) % n})
    Lam = [[rvec(1) for _ in range(n)] for _ in range(n)]
    v = [rvec(1) for _ in range(n)]
    f = [rnd(1, 9) for _ in range(n)]
    nout = len(K) + 1                                         # more outcomes than lists on K: a relation
    outs, dms = [], []
    for _ in range(nout):
        z = random_outcome(n, 1, K)
        dm = {c: rnd() for c in K}
        dm[K[-1]] = -sum(f[c] * dm[c] for c in K[:-1]) / f[K[-1]]
        outs.append(z)
        dms.append(dm)
    S1 = [sum(dms[o][c] * Lam_apply(Lam[c], lists_add(v, outs[o])) for c in K) for o in range(nout)]
    if trial % 3 == 0:                                        # members whose clocks do not change at K's places
        Lam = [[zero(1) for _ in range(n)] if c in K else Lam[c] for c in range(n)]
        S1 = [Fr(0)] * nout
    meets = solvable([flat(z) for z in outs], [-s for s in S1])
    kinds[meets] += 1
check(f"TA-1 (ii) on S1 under the at-once reading: met by some outcome sets ({kinds[True]}) and not by others ({kinds[False]})",
      kinds[True] > 0 and kinds[False] > 0)

# ================================================================ TA-5: D read for the clocks confines X' - X to K's places
ok = True
for trial in range(1000):
    n, d, K = random_member()
    m = [rnd(1, 9) for _ in range(n)]
    mp = [m[a] + (rnd() if a in K else 0) for a in range(n)]
    c = [rnd() for _ in range(n)]
    cp = [rnd() if a in K else c[a] for a in range(n)]       # D read for the clocks: unchanged off K
    X = sum(m[a] * c[a] for a in range(n))
    Xp = sum(mp[a] * cp[a] for a in range(n))
    ok &= X - Xp == -sum(mp[a] * cp[a] - m[a] * c[a] for a in K)
check("TA-5 under D read for the clocks, X - X'(o) = -sum_{a in K} (m'_a c'_a - m_a c_a)", ok)

# ================================================================ TA-6: the step of the double difference for the clocks
# In alpha and beta: <F^h_a, u> + U'^h(single a u) = l^h(single a u) (TA-1 (iv)). With equal l and
# equal F on a probe's parts, U'^beta(single a u) = U'^alpha(single a u); with F differing by delta,
# the potential's derivative differs by -delta . u.
ok = True
for trial in range(1000):
    d = random.randint(1, 3)
    u = rvec(d)
    l_val = rnd()
    Fa = rvec(d)
    delta = rvec(d) if trial % 2 else zero(d)
    Fb = vadd(Fa, delta)
    Ua = l_val - dot(Fa, u)
    Ub = l_val - dot(Fb, u)
    ok &= (Ub - Ua == -dot(delta, u)) and ((Ub == Ua) == (dot(delta, u) == 0))
check("TA-6 with equal l in alpha and beta, the derivatives of U on a probe's entries differ exactly by -(F^beta - F^alpha).u", ok)

print(f"SUMMARY: {sum(results)} of {len(results)} True")
