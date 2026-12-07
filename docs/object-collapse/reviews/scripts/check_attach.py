"""CHECK-ATTACH: the independent check's own computations for DERIVE-ATTACH (AT-1 to AT-6).

Run as:  python -I -B -X utf8 check_attach.py <path of the fetched PDG neutron listing text>
         (the path argument is optional; without it section N reads the values given below,
          which were read at source from that file: see the report, point 3)

Written by the checker, not copied from the deriver's script. Every number is an exact integer or
an exact fraction (fractions.Fraction); nothing is rounded. Random members use a fixed seed.

Sections
  A  AT-1: (a) my own construction (round robin, not the deriver's "all pieces in whole 0");
           (b) exhaustive equivalence on small members: an attachment with the given pieces and
               created opposite pairs exists  <=>  the balance on every outcome of positive odds;
           (c) the hypothesis "at least one whole on every outcome of positive odds" is needed;
           (d) finitely many outcomes is needed for ONE family (toy illustration of the general
               Lean statement attach_readings_finite);
           (e) the created pieces need only add to zero: a created family with no opposite pair
               inside it also attaches (so "pairs" is the form AT-1 chooses, not a necessity)
  B  AT-2: carried_balance's hypotheses with the incidence free  <=>  its conclusion (my enumeration)
  C  AT-4: NORM-CHARGE (i) to (iv), and 9.2's statement on C2 (every whole a host)
  D  AT-3: the partition condition; the general class with ONE common component; the wording with
           "some component" per piece is false (a member); the observed channels
  N  the neutron's decay with the values read at source (PDG 2024 listings), with their bounds
"""

from fractions import Fraction as Fr
from itertools import product, combinations
import random
import sys

random.seed(7122026)
OUT = []


def check(name, ok, detail=""):
    OUT.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))


def vadd(a, b):
    if isinstance(a, tuple):
        return tuple(x + y for x, y in zip(a, b))
    return a + b


def vneg(a):
    if isinstance(a, tuple):
        return tuple(-x for x in a)
    return -a


def vzero(a):
    if isinstance(a, tuple):
        return tuple(0 for _ in a)
    return 0


def vsum(vals, z):
    s = z
    for v in vals:
        s = vadd(s, v)
    return s


# ------------------------------------------------------------------------------------------
# A. AT-1
print("== A. AT-1")


def my_construction(q0, outcomes, z):
    """Round robin: incoming piece k goes to whole k mod n_o on outcome o. For each outcome o of
    positive odds and each whole j, a created pair of value d = r_o(j) - (pieces put in j on o):
    its + member goes to whole j on o, its - member to whole (j+1) mod n_o on o; on every other
    outcome both members go to one whole (whole 0). Returns items (value, dest(o) -> j)."""
    items = []
    for k, v in enumerate(q0):
        items.append((v, (lambda o, k=k: k % len(outcomes[o][1]))))
    for o, (w, r) in enumerate(outcomes):
        if w <= 0:
            continue
        n = len(r)
        placed = [z for _ in range(n)]
        for k, v in enumerate(q0):
            placed[k % n] = vadd(placed[k % n], v)
        # pairs chained around the wholes: whole j gains d_j and loses d_{j-1}
        # so we need d_j - d_{j-1} = r_j - placed_j, i.e. d_j = sum_{i<=j} (r_i - placed_i)
        acc = z
        for j in range(n):
            acc = vadd(acc, vadd(r[j], vneg(placed[j])))
            d = acc
            items.append((d, (lambda oo, o=o, j=j: j if oo == o else 0)))
            items.append((vneg(d), (lambda oo, o=o, j=j, n=n: (j + 1) % n if oo == o else 0)))
    return items


def readings_from(items, o, n, z):
    out = [z for _ in range(n)]
    for v, d in items:
        j = d(o)
        out[j] = vadd(out[j], v)
    return out


def rand_val(kind):
    if kind == "int":
        return random.randint(-5, 5)
    if kind == "third":
        return Fr(random.randint(-9, 9), 3)
    return (Fr(random.randint(-9, 9), 3), random.randint(-3, 3), Fr(random.randint(-4, 4), 2))


okA1 = True
nA1 = 0
for kind in ("int", "third", "vec"):
    for _ in range(5000):
        z = vzero(rand_val(kind))
        q0 = [rand_val(kind) for _ in range(random.randint(0, 6))]
        Q = vsum(q0, z)
        outs = []
        for _o in range(random.randint(1, 5)):
            n = random.randint(1, 5)
            r = [rand_val(kind) for _ in range(n)]
            if random.random() < 0.7:
                r[random.randrange(n)] = z
                r[0] = vadd(r[0], vadd(Q, vneg(vsum(r, z))))  # balance
                outs.append((Fr(random.randint(1, 4)), r))
            else:
                outs.append((Fr(0), r))
        items = my_construction(q0, outs, z)
        if vsum([v for v, _ in items], z) != Q:
            okA1 = False
        for o, (w, r) in enumerate(outs):
            if w > 0 and readings_from(items, o, len(r), z) != r:
                okA1 = False
        nA1 += 1
check("A1 (a)=>(b) by the checker's own construction: on every outcome of positive odds every "
      "whole reads the sum of what is put in it; the family adds to the incoming total", okA1,
      f"{nA1} random members over Z, thirds and 3-vectors; the balanced outcomes only are positive")


def attach_exists_with_pairs(q0, pos_outs, maxpairs, vrange):
    """Exhaustive: is there ONE family (q0 plus up to maxpairs opposite pairs, values in vrange)
    and, for every positive outcome, an assignment of every item to one whole with the readings?"""
    for k in range(maxpairs + 1):
        for vals in product(vrange, repeat=k):
            fam = list(q0) + [v for v in vals] + [-v for v in vals]
            ok_all = True
            for r in pos_outs:
                n = len(r)
                found = False
                for dest in product(range(n), repeat=len(fam)):
                    rr = [0] * n
                    for v, d in zip(fam, dest):
                        rr[d] += v
                    if rr == list(r):
                        found = True
                        break
                if not found:
                    ok_all = False
                    break
            if ok_all:
                return True
    return False


okA2 = True
nA2 = 0
small = range(-1, 2)
for npieces in range(0, 3):
    for q0 in product(small, repeat=npieces):
        Q = sum(q0)
        # two positive outcomes with 1 or 2 wholes each, readings in -1..1
        shapes = [(a, b) for a in (1, 2) for b in (1, 2)]
        for (na, nb) in shapes:
            for ra in product(small, repeat=na):
                for rb in product(small, repeat=nb):
                    bal = (sum(ra) == Q) and (sum(rb) == Q)
                    ex = attach_exists_with_pairs(q0, [ra, rb], 2, range(-2, 3))
                    if bal != ex:
                        okA2 = False
                    nA2 += 1
check("A2 exhaustive: an attachment of the given pieces with created opposite pairs exists on both "
      "outcomes at once exactly when both outcomes are balanced", okA2,
      f"{nA2} members: up to 2 pieces in -1..1, two positive outcomes of 1 or 2 wholes, readings -1..1; "
      "pairs: up to 2, values -2..2")

# (c) an outcome of positive odds with no whole: the balance (empty sum = Q) can hold with Q = 0,
# yet no item can be placed. So hn (0 < n o on outcomes of positive odds) is needed by AT-1.
q0 = [1, -1]
okA3 = (sum(q0) == 0) and (sum([]) == 0)   # balance holds vacuously on the empty outcome
okA3 = okA3 and len(q0) > 0                # but two items have no whole to go to
check("A3 the hypothesis 'at least one whole on every outcome of positive odds' is needed: "
      "pieces (+1, -1), an outcome of positive odds with no whole: balanced, no attachment", okA3)

# (d) ONE family needs finitely many reading lists on the outcomes of positive odds (toy
# illustration; the general statement is the checker's Lean `attach_readings_finite`).
# Outcomes t = 0..N with two wholes reading (t, -t), incoming total 0: whole 0's reading must be a
# block sum of the family; a family of m items has at most 2^m block sums.
def max_outcomes_attached(m, vr):
    best = -1
    for vals in product(vr, repeat=m):
        if sum(vals) != 0:
            continue
        sums = set()
        for k in range(m + 1):
            for sub in combinations(range(m), k):
                sums.add(sum(vals[i] for i in sub))
        t = 0
        while t in sums:
            t += 1
        best = max(best, t - 1)
    return best


okA4 = True
detail = []
for m in range(1, 5):
    b = max_outcomes_attached(m, range(-8, 9))
    detail.append((m, b))
    if b > 2 ** m - 1:
        okA4 = False
check("A4 (toy, not load bearing) with outcomes t = 0, 1, 2, ... reading (t, -t), a family of m "
      "items attaches on at most the first 2^m outcomes: no finite family attaches on all", okA4,
      "m, last outcome reached (values -8..8): " + str(detail))

# (e) created pieces adding to zero, with no opposite pair among them, also attach:
# n -> p e- nubar on the thirds, created family (+1, +1, -2).
u, d = Fr(2, 3), Fr(-1, 3)


def assignments(pieces, readings):
    n = len(readings)
    sols = []
    zz = vzero(readings[0])
    for dest in product(range(n), repeat=len(pieces)):
        rr = [zz for _ in range(n)]
        for v, dd in zip(pieces, dest):
            rr[dd] = vadd(rr[dd], v)
        if rr == list(readings):
            sols.append(dest)
    return sols


cre = [Fr(1), Fr(1), Fr(-2)]
has_pair = any(a == -b for a, b in combinations(cre, 2))
sols_e = assignments([u, d, d] + cre, [Fr(1), Fr(-1), Fr(0)])
check("A5 a created family adding to zero with no opposite pair in it ((+1, +1, -2)) also attaches "
      "the thirds to (p, e-, nubar): AT-3 needs created pieces of total zero; opposite pairs are "
      "one form that suffices", (not has_pair) and sum(cre) == 0 and len(sols_e) > 0,
      f"{len(sols_e)} assignments")

# ------------------------------------------------------------------------------------------
# B. AT-2
print("== B. AT-2")


def carried_hyps(w, inc, val, read, side):
    O, I = len(w), len(val)
    if any(x < 0 for x in w) or sum(w) != 1:
        return False
    if any(sum(w[o] * inc[o][i] for o in range(O)) != 1 for i in range(I)):
        return False
    for o in range(O):
        if w[o] > 0:
            if side == "excl" and any(inc[o][i] > 1 for i in range(I)):
                return False
            if side == "noloss" and any(inc[o][i] < 1 for i in range(I)):
                return False
            if read[o] != sum(inc[o][i] * val[i] for i in range(I)):
                return False
    return True


odds_grid = []
for O in (1, 2, 3):
    for ws in product(range(0, 4), repeat=O):
        if sum(ws) == 0:
            continue
        odds_grid.append([Fr(x, sum(ws)) for x in ws])
okB1 = okB2 = True
nB = 0
for w in odds_grid:
    O = len(w)
    for I in (1, 2):
        if O * I > 4:
            continue
        for val in product([Fr(2, 3), Fr(-1, 3), Fr(1)], repeat=I):
            V = sum(val)
            for read in product([V, V + Fr(1, 3)], repeat=O):
                concl = all(read[o] == V for o in range(O) if w[o] > 0)
                exists = False
                for side in ("excl", "noloss"):
                    for flat in product(range(4), repeat=O * I):
                        inc = [list(flat[o * I:(o + 1) * I]) for o in range(O)]
                        if carried_hyps(w, inc, val, read, side):
                            exists = True
                            if not concl:
                                okB2 = False
                if exists != concl:
                    okB1 = False
                nB += 1
check("B1 some incidence (0..3) meets NORM-CHARGE, EXCL or NOLOSS and `attached` on every outcome of "
      "positive odds exactly when the conclusion holds", okB1,
      f"{nB} members (up to 3 outcomes, up to 2 pieces, outcomes x pieces <= 4), exhaustive incidences")
check("B2 no incidence meets the hypotheses where the conclusion fails (carried_balance's direction)", okB2)

# ------------------------------------------------------------------------------------------
# C. AT-4 and 9.2
print("== C. AT-4 and 9.2")
okC1 = okC2 = okC3 = okC5 = True
for w in odds_grid:
    O = len(w)
    for flat in product(range(4), repeat=O):
        normc = sum(w[o] * flat[o] for o in range(O)) == 1
        one = all(flat[o] == 1 for o in range(O) if w[o] > 0)
        excl = all(flat[o] <= 1 for o in range(O) if w[o] > 0)
        nol = all(flat[o] >= 1 for o in range(O) if w[o] > 0)
        if one and not normc:
            okC1 = False
        if normc and excl and not one:
            okC2 = False
        if normc and nol and not one:
            okC3 = False
    # 9.2: every whole a host of every piece; n_o >= 1 wholes on positive outcomes
    for ns in product(range(1, 4), repeat=O):
        s = sum(w[o] * ns[o] for o in range(O))
        two = any(w[o] > 0 and ns[o] >= 2 for o in range(O))
        if two != (s > 1):
            okC5 = False
check("C1 one host on every outcome of positive odds, with odds adding to one, gives NORM-CHARGE", okC1,
      f"{len(odds_grid)} odds vectors, hosts 0..3 on zero-odds outcomes")
check("C2 NORM-CHARGE with EXCL on the outcomes of positive odds gives one host there", okC2)
check("C3 NORM-CHARGE with NOLOSS on the outcomes of positive odds gives one host there", okC3)
w, h = [Fr(1, 2), Fr(1, 2)], [0, 2]
check("C4 NORM-CHARGE alone gives no number of hosts: odds (1/2, 1/2), hosts (0, 2)",
      w[0] * h[0] + w[1] * h[1] == 1)
check("C5 (9.2, on C2) every whole a host: NORM-CHARGE fails exactly when some outcome of positive odds "
      "has two or more wholes", okC5)

# ------------------------------------------------------------------------------------------
# D. AT-3
print("== D. AT-3")
okD1 = True
nD1 = 0
for _ in range(4000):
    dim = random.randint(1, 3)
    c = random.randrange(dim)
    m = random.randint(0, 4)
    pieces = []
    for _p in range(m):
        v = [random.randint(-2, 2) for _ in range(dim)]
        v[c] = 0
        pieces.append(tuple(v))
    n = random.randint(1, 3)
    readings = [tuple(random.randint(-2, 2) for _ in range(dim)) for _ in range(n)]
    if all(r[c] == 0 for r in readings):
        continue
    if assignments(pieces, readings):
        okD1 = False
    nD1 += 1
check("D1 one common component c: every incoming piece reads 0 in c and some whole does not -> "
      "no assignment", okD1, f"{nD1} random members")
ex = assignments([(0, 1), (1, 0)], [(1, 1), (0, 0)])
check("D2 the wording 'every incoming piece reads 0 in SOME component' (a component per piece) is "
      "false: pieces (0,1), (1,0) into wholes (1,1), (0,0) attach", len(ex) > 0, f"assignments {ex}")
check("D3 e+ e- -> two photons, R1 (+1, -1): assignments only with both pieces in one photon",
      sorted(assignments([Fr(1), Fr(-1)], [Fr(0), Fr(0)])) == [(0, 0), (1, 1)])
check("D4 K+ -> pi+ pi+ pi-, R1 (+1): none", assignments([Fr(1)], [Fr(1), Fr(1), Fr(-1)]) == [])
check("D5 Lambda -> p pi- on (Q, B), R1 (0, 1): none",
      assignments([(Fr(0), Fr(1))], [(Fr(1), Fr(1)), (Fr(-1), Fr(0))]) == [])
lam_in = (Fr(0), Fr(1), Fr(-1))
lam_out = vsum([(Fr(1), Fr(1), Fr(0)), (Fr(-1), Fr(0), Fr(0))], (Fr(0), Fr(0), Fr(0)))
check("D6 Lambda -> p pi- on (Q, B, S): Q and B balance, S does not (catalogue values, IMPORT)",
      lam_in[0] == lam_out[0] and lam_in[1] == lam_out[1] and lam_in[2] != lam_out[2],
      f"in {lam_in}, out {lam_out}")
sol_pair = assignments([u, d, d, Fr(1), Fr(-1)], [Fr(1), Fr(-1), Fr(0)])
check("D7 the thirds with one created pair (+1, -1) attach to (p, e-, nubar)", len(sol_pair) > 0,
      f"{len(sol_pair)} assignments: {sol_pair}")

# ------------------------------------------------------------------------------------------
# N. The neutron's decay with the values read at source
print("== N. n -> p e- nubar at source")
src = sys.argv[1] if len(sys.argv) > 1 else None
if src:
    txt = open(src, encoding="utf-8", errors="replace").read()
    check("N0 the fetched listing holds the lines used (n CHARGE; BAUMANN 88; n DECAY MODES; 100 %)",
          ("n CHARGE" in txt) and ("BAUMANN 88" in txt) and ("n DECAY MODES" in txt) and ("100" in txt))
E21 = Fr(1, 10 ** 21)
# PDG 2024, n CHARGE: OUR AVERAGE (-0.2 +- 0.8) x 10^-21 e; BAUMANN 88 (-0.4 +- 1.1) x 10^-21 e.
# PDG 2024, |q_p + q_e|/e < 1 x 10^-21 (BRESSI 11). q_e = -e: the electron's charge, e exact (SI).
qn_lo, qn_hi = Fr(-15, 10) * E21, Fr(7, 10) * E21     # BAUMANN 88's value -0.4 +- 1.1 (68 % CL)
qp_lo, qp_hi = 1 - E21, 1 + E21                          # from |q_p + q_e| < 10^-21 e with q_e = -1
qe = Fr(-1)
# R1: one piece of value q_n. The piece goes to one whole; the other two read 0. So R1 attaches only
# if two of (q_p, q_e, q_nubar) are 0. q_e = -1 and q_p >= 1 - 10^-21 > 0: never, for every q_n in its
# interval and every value of q_nubar.
okN1 = (qe != 0) and (qp_lo > 0)
check("N1 R1 (the neutron's charge content as one piece): no assignment for every q_n in "
      "[-1.5, 0.7] x 10^-21 e, every q_p in (1 - 10^-21, 1 + 10^-21), every q_nubar", okN1)
# thirds: block sums of (+2/3, -1/3, -1/3)
sums = sorted({sum(s) for k in range(4) for s in combinations([u, d, d], k)})
gap = min(abs(s - 1) for s in sums)
okN2 = gap - E21 > 0
check("N2 the thirds: block sums " + str([str(s) for s in sums]) + "; none within 10^-21 of q_p",
      okN2, f"least distance to +1 is {gap}")
# radiative channel p e- nubar gamma (9.2 +- 0.7) x 10^-3: four wholes, the same argument
okN3 = okN1 and okN2
check("N3 the radiative channel n -> p e- nubar gamma (9.2 +- 0.7) x 10^-3: the same failure "
      "(a fourth whole of charge 0 adds no block sum)", okN3)
# the balance B0 on charge for the observed values: q_n - (q_p + q_e + q_nubar) lies within the bounds
check("N4 B0 for charge is not contradicted at source: q_p + q_e is within 10^-21 e of 0 and q_n "
      "within [-1.5, 0.7] x 10^-21 e (BRESSI 11's limit assumes it; BAUMANN 88 does not)",
      qn_lo < 0 < qn_hi and qp_lo + qe < 0 < qp_hi + qe)

npass = sum(1 for _, ok in OUT if ok)
print(f"== {npass} PASS, {len(OUT) - npass} FAIL of {len(OUT)}")
