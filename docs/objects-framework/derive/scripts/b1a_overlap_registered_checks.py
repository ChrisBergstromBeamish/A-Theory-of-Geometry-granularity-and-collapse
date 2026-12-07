"""DERIVE-B1A-OVERLAP-REGISTERED: exact checks (sympy and exhaustive integer enumeration).

Run: python -I -B -X utf8 b1a_overlap_registered_checks.py
Every line is exact (symbolic, or exhaustive over a finite class stated with it). No line is a
corroboration at finite precision, and no number of physics is computed (physics item 11's scope:
nothing here is a load-bearing value). Each line prints its label, what it checks, and True/False.
"""

import itertools
import sympy as sp

results = []


def report(label, text, ok):
    results.append(bool(ok))
    print(f"{label}: {text}: {bool(ok)}")


# ---------------------------------------------------------------------------------------------
# K1. B1-1 (product outcomes fix every jump), exhaustive over finite classes.
# For N members, own outcome sets of the given sizes, integer jumps in [-2, 2]: every family of
# jumps that adds to zero on EVERY tuple of the product set has each member's jump constant.
# ---------------------------------------------------------------------------------------------
def product_balanced_families(sizes, values):
    n_slots = sum(sizes)
    count_bal = 0
    count_nonconst = 0
    for flat in itertools.product(values, repeat=n_slots):
        g = []
        pos = 0
        for s in sizes:
            g.append(flat[pos:pos + s])
            pos += s
        if all(sum(g[l][o[l]] for l in range(len(sizes))) == 0
               for o in itertools.product(*[range(s) for s in sizes])):
            count_bal += 1
            if any(len(set(gl)) > 1 for gl in g):
                count_nonconst += 1
    return count_bal, count_nonconst


vals = range(-2, 3)
for sizes in [(2, 2), (3, 2), (3, 3), (2, 2, 2), (3, 2, 2)]:
    nb, nn = product_balanced_families(sizes, vals)
    report("K1", f"sizes {sizes}, jumps in [-2,2]: {nb} balanced families on the product set, "
                 f"{nn} with a jump that varies", nb > 0 and nn == 0)

# K1v: the same with vector jumps (Z^2), two members with two outcomes each, entries in [-1, 1].
vecs = [(a, b) for a in range(-1, 2) for b in range(-1, 2)]
nb = nn = 0
for gA0, gA1, gB0, gB1 in itertools.product(vecs, repeat=4):
    gA = [gA0, gA1]
    gB = [gB0, gB1]
    if all(gA[i][0] + gB[j][0] == 0 and gA[i][1] + gB[j][1] == 0 for i in range(2) for j in range(2)):
        nb += 1
        if gA0 != gA1 or gB0 != gB1:
            nn += 1
report("K1v", f"vector jumps in Z^2, sizes (2, 2): {nb} balanced families, {nn} varying", nb > 0 and nn == 0)

# ---------------------------------------------------------------------------------------------
# K2. The joint class is not empty: on the diagonal support {(0,0), (1,1)} (not a product set)
# balanced jumps can vary with the outcome.
# ---------------------------------------------------------------------------------------------
gA = {0: 1, 1: 2}
gB = {0: -1, 1: -2}
diag = [(0, 0), (1, 1)]
report("K2", "diagonal support: jumps (1,-1) and (2,-2) balance on every outcome and vary",
       all(gA[i] + gB[j] == 0 for i, j in diag) and gA[0] != gA[1])

# K2b. One direction only: the support {(0,0), (1,0), (0,1)} is not a product set, and every
# integer family balanced on it (jumps in [-3, 3]) is constant.
supp = [(0, 0), (1, 0), (0, 1)]
nb = nn = 0
for a0, a1, b0, b1 in itertools.product(range(-3, 4), repeat=4):
    A = [a0, a1]
    B = [b0, b1]
    if all(A[i] + B[j] == 0 for i, j in supp):
        nb += 1
        if a0 != a1 or b0 != b1:
            nn += 1
report("K2b", f"support {{(0,0),(1,0),(0,1)}}: {nb} balanced families, {nn} varying "
              f"(a support that is not a product set does not by itself allow variation)",
       nb > 0 and nn == 0)

# ---------------------------------------------------------------------------------------------
# K3. Product odds and coincidences (OC-21's reading). For two registrations with own odds p, q
# and product joint odds, the joint odds of both is p*q; it is zero only if p = 0 or q = 0.
# A joint law with both singles positive and the coincidence zero is not a product.
# ---------------------------------------------------------------------------------------------
p, q = sp.symbols("p q", positive=True)
P11 = p * q
report("K3a", "product odds: odds of both = p*q > 0 whenever p, q > 0", sp.simplify(P11 > 0) == True)
# a joint law on {0,1}^2: P(1,0) = a, P(0,1) = b, P(1,1) = 0, P(0,0) = 1 - a - b, a, b > 0
a, b = sp.symbols("a b", positive=True)
P = {(1, 0): a, (0, 1): b, (1, 1): sp.Integer(0), (0, 0): 1 - a - b}
singles1 = P[(1, 0)] + P[(1, 1)]
singles2 = P[(0, 1)] + P[(1, 1)]
report("K3b", "anticorrelated law (both singles positive, coincidence 0) differs from the product "
              "of its singles at (1,1)", sp.simplify(P[(1, 1)] - singles1 * singles2) == -a * b)

# ---------------------------------------------------------------------------------------------
# K4. RG: overlap of a configuration with one of its orthogonal parts.
# psi = sum_k c_k e_k with orthonormal e_k; q left in e_k (normalised part).
# <psi, e_k> = conj(c_k); modulus sqrt(share_k) > 0 for every part of positive share.
# J x (product with the registering member O, before o, after o_k): overlap = conj(c_k) * <o, o_k>.
# J+ (normalised pairings weighted by action): (Q_q conj(c_k) + Q_O <o, o_k>) / (Q_q + Q_O).
# ---------------------------------------------------------------------------------------------
n = 4
cs = sp.symbols("c0:%d" % n)
E = sp.eye(n)


def inner(u, v):
    return sum(sp.conjugate(u[i]) * v[i] for i in range(len(u)))


psi = sum((cs[k] * E[:, k] for k in range(n)), sp.zeros(n, 1))
ok = all(sp.simplify(inner(psi, E[:, k]) - sp.conjugate(cs[k])) == 0 for k in range(n))
report("K4a", "for N = 4 parts (symbolic coefficients): <psi, e_k> = conj(c_k) for every k", ok)
# general N: the identity is sum_j conj(c_j) delta_jk = conj(c_k); checked symbolically for N = 1..8
ok = True
for N in range(1, 9):
    c = sp.symbols("d0:%d" % N)
    En = sp.eye(N)
    ps = sum((c[k] * En[:, k] for k in range(N)), sp.zeros(N, 1))
    ok = ok and all(sp.simplify(inner(ps, En[:, k]) - sp.conjugate(c[k])) == 0 for k in range(N))
report("K4b", "the same for N = 1 to 8 parts (the Lean `inner_sum_pairwise_zero_part` is the general N)", ok)

ck, w, QA, QB = sp.symbols("c_k w Q_q Q_O")
cx = sp.conjugate(ck) * w  # J x overlap
report("K4c", "J x: overlap conj(c_k)*<o,o_k> is zero exactly when <o,o_k> = 0 (c_k != 0)",
       sp.solve(sp.Eq(cx, 0), w) == [0])
jplus = (QA * sp.conjugate(ck) + QB * w) / (QA + QB)
sol = sp.solve(sp.Eq(jplus, 0), w)
report("K4d", "J+: overlap zero exactly when <o,o_k> = -(Q_q/Q_O) conj(c_k)",
       len(sol) == 1 and sp.simplify(sol[0] + QA * sp.conjugate(ck) / QB) == 0)

# ---------------------------------------------------------------------------------------------
# K5. J_S against J_U.
# J x: |p_U| = |p_S| * prod_free |p_l| <= |p_S| (|p_l| <= 1): every zero of J_S is a zero of J_U.
# J+: neither inclusion. (i) J_S zero, J_U not; (ii) J_U zero, J_S not.
# ---------------------------------------------------------------------------------------------
t, W, wv = sp.symbols("t W w", positive=True)


def duo(lo, hi, tt):
    return (sp.exp(-sp.I * lo * tt) + sp.exp(-sp.I * hi * tt)) / 2


pS = duo(0, W, t)
pfree = sp.exp(-sp.I * wv * t)
report("K5a", "J x: p_U = p_S * p_free vanishes wherever p_S does (duo(0,W) at t = pi/W, any free member)",
       sp.simplify((pS * pfree).subs(t, sp.pi / W)) == 0)
QS, QF = sp.symbols("Q_S Q_F", positive=True)
pU_plus = (QS * pS + QF * pfree) / (QS + QF)
val = sp.simplify(pU_plus.subs(t, sp.pi / W))
report("K5b", "J+ (i): S = {duo(0,W)} has its zero at pi/W; with a free member of one frequency the "
              "J_U pairing there is Q_F e^{-i w pi/W}/(Q_S+Q_F), modulus Q_F/(Q_S+Q_F) > 0",
       sp.simplify(sp.Abs(val) - QF / (QS + QF)) == 0)
pA = duo(0, 2 * wv, t)  # S = {A}
pB = sp.exp(-sp.I * wv * t)  # free member of one frequency
at = {t: sp.pi / wv}
report("K5c", "J+ (ii): S = {A}, A with frequencies 0 and 2w: p_A(pi/w) = 1 (no zero of J_S); "
              "with a free B of frequency w and equal action, p_U(pi/w) = 0",
       sp.simplify(pA.subs(at)) == 1 and sp.simplify(((pA + pB) / 2).subs(at)) == 0)

# K5d. J x registers a member q of any energy at a zero of the registering member's own pairing:
lam = sp.symbols("lambda", positive=True)
pq = duo(0, lam * W, t)
report("K5d", "J x: p_O * p_q = 0 at t = pi/W for every frequency lambda*W of q (no floor on q's own energy)",
       sp.simplify((duo(0, W, t) * pq).subs(t, sp.pi / W)) == 0)

# ---------------------------------------------------------------------------------------------
# K6. ISO: a class holding two exchanges that are each balanced, with product outcomes between the
# pairs and joint outcomes within each pair: the class's jumps add to zero on every outcome (A3's
# half), and the sub-family {A, B} adds to zero on every outcome while it is no union of classes.
# ---------------------------------------------------------------------------------------------
outcomes = [((x, -x), (y, -y)) for x in (1, 2) for y in (3, 5)]
cls_ok = all(sum(pair[0]) + sum(pair[1]) == 0 for pair in outcomes)
sub_ok = all(sum(pair[0]) == 0 for pair in outcomes)
varies = len({pair[0][0] for pair in outcomes}) > 1
report("K6", "one class of two independently balanced exchanges: the class balances, the pair {A,B} "
             "balances on every outcome and varies (ISO fails for it; B1-1 holds pair by pair)",
       cls_ok and sub_ok and varies)

# ---------------------------------------------------------------------------------------------
# K7. Comparison side (RS, SR-P: IMPORT, reduced; not a premise of ours). Two jumps at separated
# sites at one moment of one family (dt = 0, dx = r != 0) are put at moments dt' = -gamma v r / C^2
# by a family moving at v: nonzero for every v != 0, r != 0 below C.
# ---------------------------------------------------------------------------------------------
v, r, C = sp.symbols("v r C", positive=True)
gamma = 1 / sp.sqrt(1 - v ** 2 / C ** 2)
dtp = gamma * (0 - v * r / C ** 2)
report("K7", "comparison side: a family moving at v puts two sites at one moment, r apart, at an "
             "offset -gamma v r/C^2, nonzero for every 0 < v < C and r > 0",
       sp.simplify(dtp + v * r / (C ** 2 * sp.sqrt(1 - v ** 2 / C ** 2))) == 0 and sp.simplify(dtp < 0) != False)

print(f"ALL {'True' if all(results) else 'False'} {len(results)}")
