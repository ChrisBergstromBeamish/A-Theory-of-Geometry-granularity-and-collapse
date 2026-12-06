"""CHECK-ODDS: the checker's own recomputation of the algebra of ODDS_GENERAL.md, items 1 to 3.

Exact rational arithmetic (fractions) and sympy for the symbolic identities. Each block tries to
break a claimed equivalence with members of its class drawn at random (seeded), including members
at the edges of the hypotheses (zeros; entries that make a hypothesis fail, reported apart).

Run:  python -I -B -X utf8 check_odds_algebra.py
"""
import random
from fractions import Fraction as Fr

import sympy as sp

random.seed(20261204)


def rnd(lo=-5, hi=9, den=7, allow_zero=True):
    while True:
        x = Fr(random.randint(lo * den, hi * den), random.randint(1, den))
        if allow_zero or x != 0:
            return x


def odds(p, w, i):
    s = sum(pj * wj for pj, wj in zip(p, w))
    return (p[i] * w[i]) / s


report = []


def out(line):
    print(line)
    report.append(line)


# ---------------------------------------------------------------- C1-G: share_lt_share_iff
def c1_general(trials=20000):
    tested = mism = 0
    for _ in range(trials):
        m = random.randint(1, 6)
        a = [rnd() for _ in range(m)]
        a2 = [rnd() for _ in range(m)]
        i = random.randrange(m)
        A, A2 = sum(a), sum(a2)
        if not (a[i] > 0 and A > 0 and A2 > 0):
            continue
        tested += 1
        lhs = a[i] / A < a2[i] / A2
        rhs = A2 / A < a2[i] / a[i]
        if lhs != rhs:
            mism += 1
    out(f"C1-G share_lt_share_iff: {tested} members (entries of any sign, hypotheses a_i>0, sums>0): "
        f"{mism} mismatches")


# ---------------------------------------------------------------- C1 on the odds p w
def c1_odds(trials=20000):
    tested = mism = 0
    for _ in range(trials):
        m = random.randint(1, 6)
        p = [rnd() for _ in range(m)]
        w = [rnd() for _ in range(m)]
        w2 = [rnd() for _ in range(m)]
        i = random.randrange(m)
        S = sum(x * y for x, y in zip(p, w))
        S2 = sum(x * y for x, y in zip(p, w2))
        if not (p[i] > 0 and w[i] > 0 and S > 0 and S2 > 0):
            continue
        tested += 1
        lhs = odds(p, w, i) < odds(p, w2, i)
        rhs = S2 / S < w2[i] / w[i]
        if lhs != rhs:
            mism += 1
    out(f"C1 odds_lt_odds_iff: {tested} members: {mism} mismatches")


# ---------------------------------------------------------------- the SPEC's C1 as an equivalence
def c1_strict(trials=20000):
    tested = mism = rzero = 0
    for _ in range(trials):
        m = random.randint(1, 6)
        p = [rnd(0, 5) for _ in range(m)]
        w = [rnd(0, 5, allow_zero=False) if random.random() < 0.9 else Fr(0) for _ in range(m)]
        i = random.randrange(m)
        if random.random() < 0.15:          # make the other options carry no volume
            for j in range(m):
                if j != i:
                    p[j] = Fr(0)
        w2 = list(w)
        w2[i] = w[i] + rnd(0, 3, allow_zero=False) if w[i] > 0 else w[i]
        R = sum(p[j] * w[j] for j in range(m) if j != i)
        if not (p[i] > 0 and w[i] > 0 and w[i] < w2[i] and R >= 0):
            continue
        tested += 1
        rzero += (R == 0)
        lhs = odds(p, w, i) < odds(p, w2, i)
        rhs = R > 0
        if lhs != rhs:
            mism += 1
    out(f"C1 odds_strictMono_general (iff): {tested} members ({rzero} with R = 0): {mism} mismatches")


# ---------------------------------------------------------------- flat instance and region instance
def flat_and_region(trials=20000):
    tested = mism = 0
    for _ in range(trials):
        m = random.randint(1, 6)
        p = [rnd() for _ in range(m)]
        w = [rnd() for _ in range(m)]
        i = random.randrange(m)
        P = sum(p)
        S = sum(x * y for x, y in zip(p, w))
        if not (p[i] > 0 and P > 0 and S > 0):
            continue
        tested += 1
        lhs = p[i] / P < odds(p, w, i)
        rhs = S / P < w[i]
        # flat_instance form: odds p 1 i < odds p w i  <->  S/P < w_i
        lhs2 = odds(p, [Fr(1)] * m, i) < odds(p, w, i)
        if lhs != rhs or lhs2 != rhs:
            mism += 1
    out(f"odds_gt_flat_iff = flat_instance: {tested} members: {mism} mismatches")
    # region coarse-graining identity: sum_{S} odds = two-option odds with p_S, w_S
    tested = mism = 0
    for _ in range(trials):
        m = random.randint(2, 7)
        p = [rnd(0, 6, allow_zero=False) for _ in range(m)]
        w = [rnd(0, 6, allow_zero=False) for _ in range(m)]
        Sset = [j for j in range(m) if random.random() < 0.5]
        if not Sset or len(Sset) == m:
            continue
        Sc = [j for j in range(m) if j not in Sset]
        tested += 1
        pS, pC = sum(p[j] for j in Sset), sum(p[j] for j in Sc)
        wS = sum(p[j] * w[j] for j in Sset) / pS
        wC = sum(p[j] * w[j] for j in Sc) / pC
        lhs = sum(odds(p, w, j) for j in Sset)
        rhs = odds([pS, pC], [wS, wC], 0)
        if lhs != rhs:
            mism += 1
    out(f"region as two options (sum of odds over S = two-option odds): {tested} members: "
        f"{mism} mismatches")


# ---------------------------------------------------------------- scale invariance (P3)
def scale(trials=5000):
    mism = 0
    for _ in range(trials):
        m = random.randint(1, 6)
        p = [rnd(0, 6, allow_zero=False) for _ in range(m)]
        w = [rnd(0, 6, allow_zero=False) for _ in range(m)]
        c = rnd(-4, 4, allow_zero=False)
        i = random.randrange(m)
        if odds(p, [c * x for x in w], i) != odds(p, w, i):
            mism += 1
    out(f"P3 odds p (c w) = odds p w: {trials} members: {mism} mismatches")


# ---------------------------------------------------------------- VOL-SPLIT and iso_instance
def vol_split(trials=300):
    mism = 0
    neg = 0
    for _ in range(trials):
        d = random.randint(1, 5)
        while True:
            h = sp.Matrix(d, d, lambda r, c: sp.Rational(random.randint(-6, 6), random.randint(1, 4)))
            if h.det() > 0:
                break
        g = sp.Matrix(d, d, lambda r, c: sp.Rational(random.randint(-6, 6), random.randint(1, 4)))
        dg, dh, dq = g.det(), h.det(), (h.inv() * g).det()
        if dg != dh * dq:
            mism += 1
        if dg < 0:
            neg += 1
            if not (dq < 0):          # both square roots are then 0 in Lean's Real.sqrt
                mism += 1
        else:
            if sp.sqrt(dg) - sp.sqrt(dq) * sp.sqrt(dh) != 0 and sp.simplify(
                    sp.sqrt(dg) - sp.sqrt(dq) * sp.sqrt(dh)) != 0:
                mism += 1
    out(f"VOL-SPLIT det g = det h * det(h^-1 g), sqrt form: {trials} members, d = 1 to 5, "
        f"any g ({neg} with det g < 0), h with det h > 0: {mism} mismatches")
    lam = sp.symbols("lam", positive=True)
    ok = True
    for d in range(1, 7):
        h = sp.Matrix(d, d, lambda r, c: sp.Rational(random.randint(-6, 6), random.randint(1, 4)))
        while h.det() <= 0:
            h = sp.Matrix(d, d, lambda r, c: sp.Rational(random.randint(-6, 6), random.randint(1, 4)))
        val = sp.sqrt(sp.simplify((h.inv() * (lam ** 2 * h)).det()))
        ok = ok and sp.simplify(val - lam ** d) == 0
    out(f"iso_instance sqrt det(h^-1 (lam^2 h)) = lam^d for d = 1 to 6: {ok}")


# ---------------------------------------------------------------- C3: the join for every filter
def c3(trials=20000):
    tested = mism = both_true = 0
    for _ in range(trials):
        k = random.randint(1, 6)
        passes = [random.random() < 0.7 for _ in range(k)]
        if not any(passes):
            continue
        V = rnd(0, 4, allow_zero=False)
        p = [rnd(-1, 5) for _ in range(k)]
        w = [rnd(0, 5, allow_zero=False) for _ in range(k)]
        vol = [V * p[j] * w[j] for j in range(k)]
        mode = random.random()
        c = rnd(0, 4, allow_zero=False)
        act = []
        for j in range(k):
            if passes[j] and mode < 0.5:
                act.append(c * vol[j])
            else:
                act.append(rnd(0, 6))
        if mode < 0.5 and random.random() < 0.3:      # perturb one passing action
            js = [j for j in range(k) if passes[j]]
            j = random.choice(js)
            act[j] = act[j] + rnd(0, 2, allow_zero=False)
        if any(a < 0 for a in act):
            continue                                   # an action is a sum of squares
        S = sum(act[j] for j in range(k) if passes[j])
        pt = [p[j] if passes[j] else Fr(0) for j in range(k)]
        T = sum(pt[j] * w[j] for j in range(k))
        if not (S > 0 and T > 0):
            continue
        tested += 1
        coll = [act[j] / S if passes[j] else Fr(0) for j in range(k)]   # odds_eq_share (h = id)
        lhs = all(coll[j] == odds(pt, w, j) for j in range(k))
        cands = [act[j] / vol[j] for j in range(k) if passes[j] and vol[j] != 0]
        rhs = False
        if cands:
            c0 = cands[0]
            rhs = c0 > 0 and all(act[j] == c0 * vol[j] for j in range(k) if passes[j])
        else:   # every passing vol is 0: then T = 0, excluded above
            rhs = False
        both_true += lhs and rhs
        if lhs != rhs:
            mism += 1
    out(f"C3 odds_join_iff_filtered: {tested} members ({both_true} with both sides true): "
        f"{mism} mismatches")


# ---------------------------------------------------------------- C5: SUM-ONE vs merge and certain
def c5():
    x = sp.symbols("x")
    cands = {
        "id": x,
        "x^2": x ** 2,
        "2x - x^2": 2 * x - x ** 2,
        "x + sin(2 pi x)/(2 pi)": x + sp.sin(2 * sp.pi * x) / (2 * sp.pi),
        "x/2 + 1/2": x / 2 + sp.Rational(1, 2),
    }
    for name, f in cands.items():
        hf = sp.Lambda(x, f)
        sumone = True
        for _ in range(300):
            k = random.randint(1, 5)
            cuts = sorted(Fr(random.randint(0, 12), 12) for _ in range(k - 1))
            s = [b - a for a, b in zip([Fr(0)] + cuts, cuts + [Fr(1)])]
            tot = sp.nsimplify(sum(hf(sp.Rational(si.numerator, si.denominator)) for si in s))
            if sp.simplify(tot - 1) != 0:
                sumone = False
                break
        merge = True
        for _ in range(300):
            a = Fr(random.randint(0, 12), 24)
            b = Fr(random.randint(0, 12), 24)
            A, B = sp.Rational(a.numerator, a.denominator), sp.Rational(b.numerator, b.denominator)
            if sp.simplify(hf(A + B) - hf(A) - hf(B)) != 0:
                merge = False
                break
        certain = sp.simplify(hf(1) - 1) == 0
        out(f"C5 h = {name}: SUM-ONE {sumone}; ChanceMerge {merge}; ChanceCertain {certain}; "
            f"SUM-ONE == (Merge and Certain): {sumone == (merge and certain)}")


# ---------------------------------------------------------------- C6: (a) and (b)
def c6(trials=5000):
    mism = 0
    for _ in range(trials):
        k = random.randint(1, 6)
        V = rnd(0, 4, allow_zero=False)
        p = [rnd(0, 5) for _ in range(k)]
        w = [rnd(0, 5, allow_zero=False) for _ in range(k)]
        vol = [V * p[j] * w[j] for j in range(k)]
        act = [p[j] * w[j] for j in range(k)]                    # ACTION-AT-PLACE
        if any(act[j] != (1 / V) * vol[j] for j in range(k)):    # (a): REGION-ACTION, c = 1/V
            mism += 1
        c = rnd(0, 4, allow_zero=False)
        act2 = [c * vol[j] for j in range(k)]                    # REGION-ACTION with c
        if any(act2[j] != (c * V) * (p[j] * w[j]) for j in range(k)):   # (b)
            mism += 1
        if sum(act) > 0 and sum(act2) > 0:                       # the odds do not see c V
            if any(act[j] / sum(act) != act2[j] / sum(act2) for j in range(k)):
                mism += 1
    out(f"C6 (a), (b) and equal odds: {trials} members: {mism} mismatches")


# ---------------------------------------------------------------- 4.3: an action read at a place
def action_reading():
    f, E, dtau, om = sp.symbols("f E dtau omega", positive=True)
    E_A, dt, om_A = f * E, dtau / f, f * om
    ok1 = sp.simplify(E_A * dt - E * dtau) == 0
    ok2 = sp.simplify(E_A / om_A - E / om) == 0
    out(f"4.3 action in A's units: E*dt invariant {ok1}; E/omega invariant {ok2}")


if __name__ == "__main__":
    c1_general()
    c1_odds()
    c1_strict()
    flat_and_region()
    scale()
    vol_split()
    c3()
    c5()
    c6()
    action_reading()
