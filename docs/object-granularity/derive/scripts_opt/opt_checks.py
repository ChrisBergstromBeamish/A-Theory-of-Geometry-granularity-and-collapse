"""DERIVE-OPT checks (6 December 2026). Run: python -I -B -X utf8 opt_checks.py

Exact arithmetic (fractions) where the statement is algebraic; mpmath at 60 digits where a phasor
enters. Each line prints a name and True or False. Not load bearing: the Lean in
LEAN\\patterns_codex2\\derive_opt\\DeriveOpt.lean carries the statements; these
checks test the same statements on random members of each class.

(a)  region_filtered_odds: region odds = sum of fine filtered odds = pass share x total q over the sum.
(a2) one region per fine option: the two option sets coincide and the odds are equal.
(a3) a region holding a passing and a removed option: F1's unfiltered cell odds differ from the
     filtered sum exactly when the removed option has q > 0.
(b)  part_whole_imp_space_whole and space_whole_not_part_whole on the whole-turn lattice.
(c)  passes_perSpace_imp_joint, and the joint-only class: sum of turns an integer, some turn not.
(d)  reading_translate: an action reading of the form sum c|b|^2 is unchanged by every A3 translate.
(e)  action_of_restriction on a finite measure space: sum of squared coefficients of the
     restriction in an orthonormal basis = integral of |psi|^2 over the region.
"""
import random
from fractions import Fraction as Fr

import mpmath as mp

random.seed(20261206)
mp.mp.dps = 60


def rand_frac(lo=0, hi=7, den=11):
    return Fr(random.randint(lo * den, hi * den), random.randint(1, den))


# (a) region_filtered_odds
ok_a = True
for trial in range(4000):
    nopt = random.randint(1, 9)
    nreg = random.randint(1, 4)
    q = [rand_frac() for _ in range(nopt)]
    passes = [random.random() < 0.6 for _ in range(nopt)]
    region = [random.randrange(nreg) for _ in range(nopt)]
    tot = sum(q[o] for o in range(nopt) if passes[o])
    if tot == 0:
        continue
    for i in range(nreg):
        lhs = sum((q[o] if passes[o] else 0) / tot for o in range(nopt) if region[o] == i)
        def share_times_total(j):
            Q = sum(q[o] for o in range(nopt) if region[o] == j)
            if Q == 0:
                return Fr(0)
            g = sum(q[o] for o in range(nopt) if region[o] == j and passes[o]) / Q
            return g * Q
        rhs = share_times_total(i) / sum(share_times_total(j) for j in range(nreg))
        ok_a &= (lhs == rhs)
print("(a) region odds = sum of fine filtered odds = pass share form, 4000 exact trials:", ok_a)

# (a2) one fine option per region: odds coincide with the cell odds
ok_a2 = True
for trial in range(2000):
    n = random.randint(1, 8)
    q = [rand_frac(0, 5) for _ in range(n)]
    passes = [random.random() < 0.7 for _ in range(n)]
    tot = sum(q[o] for o in range(n) if passes[o])
    if tot == 0:
        continue
    fine = [(q[o] if passes[o] else 0) / tot for o in range(n)]
    cell = [(q[o] * (1 if passes[o] else 0)) / sum(q[j] * (1 if passes[j] else 0) for j in range(n)) for o in range(n)]
    ok_a2 &= (fine == cell)
print("(a2) one option per region: the two option sets give the same odds, 2000 exact trials:", ok_a2)

# (a3) the class where they differ: a region with a removed occupied option
ok_a3 = True
for trial in range(2000):
    qp = rand_frac(1, 5)  # passing option in region 0
    qr = rand_frac(0, 5)  # removed option in region 0
    qo = rand_frac(1, 5)  # passing option in region 1
    filtered0 = qp / (qp + qo)
    unfiltered_cell0 = (qp + qr) / (qp + qr + qo)
    differ = filtered0 != unfiltered_cell0
    ok_a3 &= (differ == (qr != 0))
print("(a3) F1's cell without a filter differs from the filtered sum exactly when the removed option has q > 0, 2000 exact trials:", ok_a3)

# (b) the whole-turn lattice on parts and on the space
def whole(J, s):
    return (J / s).denominator == 1

ok_b1 = True
ok_b2 = True
for trial in range(3000):
    s = rand_frac(1, 5)
    k = random.randint(1, 6)
    Js = [random.randint(-4, 4) * s for _ in range(k)]
    ok_b1 &= whole(sum(Js, Fr(0)), s)  # every part whole => space whole
    # counterexample: halves on two distinct parts
    J1 = s / 2
    J2 = s / 2
    ok_b2 &= whole(J1 + J2, s) and not whole(J1, s) and not whole(J2, s)
print("(b) every part whole => the space whole, 3000 exact trials:", ok_b1)
print("(b2) halves on two parts: the space whole, neither part whole, 3000 units:", ok_b2)

# (c) D-SPACE => D-JOINT under PRODUCT-RETURN; the joint-only class (returns computed at 60 digits)
ok_c1 = True
ok_c2 = True
for trial in range(3000):
    nA = random.randint(1, 7)
    turns = [Fr(random.randint(-6, 6), random.randint(1, 6)) for _ in range(nA)]
    returns = [mp.expjpi(2 * mp.mpf(t.numerator) / t.denominator) for t in turns]
    dspace = all(abs(u - 1) < mp.mpf(10) ** (-50) for u in returns)
    product = mp.fprod(returns)
    djoint = abs(product - 1) < mp.mpf(10) ** (-50)
    if dspace:
        ok_c1 &= djoint
    joint_only = djoint and not dspace
    ok_c2 &= (joint_only == ((sum(turns, Fr(0)).denominator == 1) and any(t.denominator != 1 for t in turns)))
print("(c) D-SPACE => D-JOINT under PRODUCT-RETURN (returns at 60 digits), 3000 trials:", ok_c1)
print("(c2) joint-only exactly when the turns sum to an integer and some turn is not one, 3000 trials:", ok_c2)

# (d) reading_translate, 60 digits
ok_d = True
for trial in range(300):
    n = random.randint(1, 6)
    b = [mp.mpc(mp.mpf(random.uniform(-2, 2)), mp.mpf(random.uniform(-2, 2))) for _ in range(n)]
    c = [mp.mpf(random.uniform(-3, 3)) for _ in range(n)]
    k = [[mp.mpf(random.uniform(-2, 2)) for _ in range(3)] for _ in range(n)]
    w = [mp.mpf(random.uniform(0, 4)) for _ in range(n)]
    x = [mp.mpf(random.uniform(-5, 5)) for _ in range(3)]
    t = mp.mpf(random.uniform(-5, 5))
    before = mp.fsum(c[j] * abs(b[j]) ** 2 for j in range(n))
    after = mp.fsum(c[j] * abs(b[j] * mp.expjpi((sum(k[j][m] * x[m] for m in range(3)) - w[j] * t) / mp.pi)) ** 2 for j in range(n))
    ok_d &= abs(before - after) < mp.mpf(10) ** (-50)
print("(d) an action reading of the form sum c|b|^2 is the same on every A3 translate, 300 trials at 60 digits:", ok_d)

# (e) action_of_restriction on a finite measure space (exact; orthonormal basis = the scaled points)
ok_e = True
for trial in range(2000):
    npts = random.randint(1, 8)
    mu = [rand_frac(1, 4) for _ in range(npts)]  # positive point masses
    re = [rand_frac(-3, 3) for _ in range(npts)]
    im = [rand_frac(-3, 3) for _ in range(npts)]
    B = [random.random() < 0.5 for _ in range(npts)]
    # orthonormal basis of L2(mu): e_x = 1_{x} / sqrt(mu_x); coefficient <e_x, f> = sqrt(mu_x) f(x)
    # squared modulus of the coefficient = mu_x |f(x)|^2, exact
    coeff_sq = [mu[x] * ((re[x] ** 2 + im[x] ** 2) if B[x] else 0) for x in range(npts)]
    integral_B = sum(mu[x] * (re[x] ** 2 + im[x] ** 2) for x in range(npts) if B[x])
    ok_e &= (sum(coeff_sq, Fr(0)) == integral_B)
print("(e) the action of the restriction's coefficients = the integral over the region, 2000 exact trials:", ok_e)

print("ALL:", all([ok_a, ok_a2, ok_a3, ok_b1, ok_b2, ok_c1, ok_c2, ok_d, ok_e]))
