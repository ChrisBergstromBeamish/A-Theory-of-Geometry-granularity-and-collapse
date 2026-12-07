"""DERIVE-ATTACH: exact checks of the general statements AT-1 to AT-5.

Run as:  python -I -B -X utf8 attach_checks.py
Every number is an exact integer or an exact fraction (fractions.Fraction); nothing is rounded.
The random members are drawn with a fixed seed, so the output is the same on every run.

Sections
  A  AT-1  attachment with created opposite pairs  <=>  the balance on every outcome of positive odds
  B  AT-2  carried_balance's hypotheses, with the incidence free  <=>  its conclusion
  C  AT-4  NORM-CHARGE: one host and odds adding to one give it; with EXCL or NOLOSS it gives one host;
           alone it gives neither; with one host it does not give the balance (the value part does)
  D  AT-3  attachment of fixed pieces with nothing created  <=>  a partition with the outgoing block sums;
           the members of the observed channels (constraints; the catalogue values are IMPORT)
  E  AT-1 over several readings at once (a vector of readings: J_Q, signed baryon number, S)
"""

from fractions import Fraction as F
from itertools import product
import random

random.seed(20261207)

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))


# ---------------------------------------------------------------------------
# Readings live in an additive group: int, Fraction, or a tuple of them (componentwise).

def add(a, b):
    if isinstance(a, tuple):
        return tuple(x + y for x, y in zip(a, b))
    return a + b


def neg(a):
    if isinstance(a, tuple):
        return tuple(-x for x in a)
    return -a


def zero_like(a):
    if isinstance(a, tuple):
        return tuple(0 for _ in a)
    return 0


def total(values, z):
    s = z
    for v in values:
        s = add(s, v)
    return s


# ---------------------------------------------------------------------------
# AT-1. The construction of the attachment with created pairs (section 4.1 of the derivation).
#   pieces: incoming pieces' values q0[p]
#   outcomes: list of (w, readings r[j]) with n_o = len(r) >= 1
#   positive outcomes: w > 0
# Pairs: one pair for every (o, j): '+' member value r[o][j], '-' member value -r[o][j].
# dest at outcome o:
#   every incoming piece        -> whole 0
#   '+' member of pair (o', j') -> whole j' if o' == o, else whole 0
#   '-' member of every pair    -> whole 0

def build_attachment(q0, outcomes):
    items = []  # (value, dest function o -> j)
    for v in q0:
        items.append((v, lambda o: 0))
    for o2, (_, r) in enumerate(outcomes):
        for j2, v in enumerate(r):
            items.append((v, (lambda o, o2=o2, j2=j2: j2 if o == o2 else 0)))
            items.append((neg(v), lambda o: 0))
    return items


def attached_readings(items, o, n, z):
    out = [z for _ in range(n)]
    for v, d in items:
        j = d(o)
        out[j] = add(out[j], v)
    return out


def random_value(kind):
    if kind == "int":
        return random.randint(-4, 4)
    if kind == "frac":
        return F(random.randint(-6, 6), 3)
    return (F(random.randint(-6, 6), 3), random.randint(-2, 2), random.randint(-2, 2))


def random_instance(kind):
    npieces = random.randint(0, 5)
    q0 = [random_value(kind) for _ in range(npieces)]
    z = zero_like(random_value(kind))
    Q = total(q0, z)
    nout = random.randint(1, 4)
    outcomes = []
    for _ in range(nout):
        n = random.randint(1, 4)
        positive = random.random() < 0.75
        r = [random_value(kind) for _ in range(n)]
        if positive:
            # enforce the balance: last whole takes the rest
            r[-1] = add(Q, neg(total(r[:-1], z)))
            w = F(random.randint(1, 5))
        else:
            w = F(0)
        outcomes.append((w, r))
    # odds: normalise the positive weights to add to one (registry 2.1); keep zero weights
    s = sum((w for w, _ in outcomes), F(0))
    if s == 0:
        outcomes[0] = (F(1), outcomes[0][1])
        r = outcomes[0][1]
        r[-1] = add(Q, neg(total(r[:-1], z)))
        s = F(1)
    outcomes = [(w / s, r) for w, r in outcomes]
    return q0, outcomes, z, Q


print("== A. AT-1: attachment with created opposite pairs <=> balance on every outcome of positive odds")
nA = 0
okA = True
for kind in ("int", "frac", "vec"):
    for _ in range(4000):
        q0, outcomes, z, Q = random_instance(kind)
        items = build_attachment(q0, outcomes)
        # the family's total is the incoming total: the pairs add zero
        fam_total = total([v for v, _ in items], z)
        if fam_total != Q:
            okA = False
        for o, (w, r) in enumerate(outcomes):
            if w > 0:
                got = attached_readings(items, o, len(r), z)
                if got != r:
                    okA = False
        nA += 1
check("A1 the construction reproduces every whole's reading on every outcome of positive odds, "
      "and the pieces with the pairs add to the incoming total", okA, f"{nA} random members (int, fraction, vector)")

# A2: the converse direction. Any attachment (any family of signed pieces whose total is the incoming
# total, each piece in exactly one whole) gives the balance.
okA2 = True
for kind in ("int", "frac", "vec"):
    for _ in range(4000):
        z = zero_like(random_value(kind))
        m = random.randint(0, 6)
        vals = [random_value(kind) for _ in range(m)]
        Q = total(vals, z)
        n = random.randint(1, 4)
        dest = [random.randrange(n) for _ in range(m)]
        r = [z for _ in range(n)]
        for v, d in zip(vals, dest):
            r[d] = add(r[d], v)
        if total(r, z) != Q:
            okA2 = False
check("A2 every attachment (each piece in exactly one whole, value kept) gives the balance", okA2, "12000 random members")

# A3: the balance is needed where the outcome has positive odds: an outcome whose readings do not add to
# the incoming total has no attachment, whatever the family of pieces (A2's contrapositive), checked by
# exhaustive search over small integer families for one unbalanced outcome.
def exists_attachment_int(Q, r, maxpieces=3, rng=range(-2, 3)):
    n = len(r)
    for m in range(0, maxpieces + 1):
        for vals in product(rng, repeat=m):
            if sum(vals) != Q:
                continue
            for dest in product(range(n), repeat=m):
                rr = [0] * n
                for v, d in zip(vals, dest):
                    rr[d] += v
                if rr == list(r):
                    return True
    return False

okA3 = (not exists_attachment_int(0, (1, 0))) and (not exists_attachment_int(1, (1, 1))) and exists_attachment_int(0, (1, -1))
check("A3 an unbalanced outcome has no attachment (exhaustive over families of up to 3 pieces in -2..2); "
      "a balanced one has", okA3, "Q=0 -> (1,0): none; Q=1 -> (1,1): none; Q=0 -> (1,-1): found")

# ---------------------------------------------------------------------------
print("== B. AT-2: carried_balance's hypotheses with the incidence free <=> its conclusion")
# carried_balance (quark-down Wholes.lean): w >= 0, sum w = 1, perPiece: sum_o w_o inc_{o,i} = 1,
# oneSide (EXCL on positive outcomes or NOLOSS on positive outcomes), attached: read_o = sum_i inc_{o,i} value_i + 0.
# (inc is the Lean hypothesis's incidence, how many times piece i is in branch o.)
# Conclusion: read_o = sum_i value_i on every positive outcome.

def hyps_hold(w, inc, value, read, side):
    O = len(w)
    I = len(value)
    if any(x < 0 for x in w) or sum(w, F(0)) != 1:
        return False
    for i in range(I):
        if sum((w[o] * inc[o][i] for o in range(O)), F(0)) != 1:
            return False
    for o in range(O):
        if w[o] > 0:
            for i in range(I):
                if side == "excl" and inc[o][i] > 1:
                    return False
                if side == "noloss" and inc[o][i] < 1:
                    return False
            if read[o] != sum((inc[o][i] * value[i] for i in range(I)), F(0)):
                return False
    return True


okB1 = True
okB2 = True
nB = 0
for _ in range(1000):
    O = random.randint(1, 3)
    I = random.randint(1, 2)
    ws = [F(random.randint(0, 3)) for _ in range(O)]
    if sum(ws) == 0:
        ws[0] = F(1)
    s = sum(ws, F(0))
    w = [x / s for x in ws]
    value = [F(random.randint(-6, 6), 3) for _ in range(I)]
    V = sum(value, F(0))
    balanced = random.random() < 0.5
    read = [V if (balanced or random.random() < 0.5) else V + F(random.randint(1, 3), 3) for _ in range(O)]
    concl = all(read[o] == V for o in range(O) if w[o] > 0)
    # (b) => (a): the incidence 1 everywhere meets every hypothesis exactly when the conclusion holds
    ones = [[1] * I for _ in range(O)]
    if concl:
        if not (hyps_hold(w, ones, value, read, "excl") and hyps_hold(w, ones, value, read, "noloss")):
            okB1 = False
    # (a) => (b): every incidence with entries in 0..2 that meets the hypotheses gives the conclusion
    for side in ("excl", "noloss"):
        for flat in product(range(3), repeat=O * I):
            inc = [list(flat[o * I:(o + 1) * I]) for o in range(O)]
            if hyps_hold(w, inc, value, read, side) and not concl:
                okB2 = False
    nB += 1
check("B1 where the conclusion holds, the incidence 1 meets NORM-CHARGE, EXCL, NOLOSS and ATTACH", okB1, f"{nB} random members")
check("B2 every incidence (entries 0..2) meeting the hypotheses gives the conclusion (carried_balance)", okB2, f"{nB} random members, exhaustive incidences")

# ---------------------------------------------------------------------------
print("== C. AT-4: NORM-CHARGE")
okC1 = True
okC2 = True
okC3 = True
for _ in range(3000):
    O = random.randint(1, 4)
    ws = [F(random.randint(0, 3)) for _ in range(O)]
    if sum(ws) == 0:
        ws[0] = F(1)
    s = sum(ws, F(0))
    w = [x / s for x in ws]
    # (i) one host on every positive outcome (anything on zero-odds outcomes) => NORM-CHARGE
    c = [1 if w[o] > 0 else random.randint(0, 3) for o in range(O)]
    if sum((w[o] * c[o] for o in range(O)), F(0)) != 1:
        okC1 = False
    # (ii), (iii): NORM-CHARGE with EXCL (c <= 1 on positive) or NOLOSS (c >= 1 on positive) => c = 1 on positive
    for flat in product(range(3), repeat=O):
        norm = sum((w[o] * flat[o] for o in range(O)), F(0)) == 1
        excl = all(flat[o] <= 1 for o in range(O) if w[o] > 0)
        nol = all(flat[o] >= 1 for o in range(O) if w[o] > 0)
        one = all(flat[o] == 1 for o in range(O) if w[o] > 0)
        if norm and excl and not one:
            okC2 = False
        if norm and nol and not one:
            okC3 = False
check("C1 one host on every outcome of positive odds, with odds adding to one, gives NORM-CHARGE", okC1, "3000 random members")
check("C2 NORM-CHARGE with EXCL gives exactly one host on every outcome of positive odds", okC2, "exhaustive, 0..2 hosts")
check("C3 NORM-CHARGE with NOLOSS gives exactly one host on every outcome of positive odds", okC3, "exhaustive, 0..2 hosts")
# (iv) NORM-CHARGE alone gives no number of hosts: w = (1/2, 1/2), hosts (0, 2)
w = [F(1, 2), F(1, 2)]
hosts = [0, 2]
okC4 = sum((w[o] * hosts[o] for o in range(2)), F(0)) == 1 and hosts != [1, 1]
check("C4 NORM-CHARGE alone: w = (1/2, 1/2) with hosts (0, 2) meets it and has no host on one branch", okC4)
# (v) one host with NORM-CHARGE does not give the balance when the value is not kept:
# DECAY-C2's Reversal (Lean `sign_flip`): one outcome, odds 1, one host per piece; the electric reading goes 2 -> -2.
parent_read, out_read = 2, -2
okC5 = (1 * 1 == 1) and parent_read != out_read
check("C5 one host and NORM-CHARGE without the value kept (the Reversal, 2 -> -2) leave the balance false", okC5,
      "so the value part (ATTACH-SIGN) carries the balance, and A3 item 5 excludes the Reversal")

# ---------------------------------------------------------------------------
print("== D. AT-3: fixed pieces, nothing created <=> a partition with the outgoing block sums")


def w0_assignments(pieces, readings):
    """All maps piece -> whole whose block sums are the readings."""
    n = len(readings)
    sols = []
    z = zero_like(readings[0])
    for dest in product(range(n), repeat=len(pieces)):
        rr = [z for _ in range(n)]
        for v, d in zip(pieces, dest):
            rr[d] = add(rr[d], v)
        if rr == list(readings):
            sols.append(dest)
    return sols


# D1 the general class: every incoming piece reads zero in a component, some outgoing whole does not: no assignment
okD1 = True
for _ in range(3000):
    m = random.randint(0, 5)
    pieces = [(0, random.randint(-2, 2)) for _ in range(m)]  # component 0 is zero on every piece
    n = random.randint(2, 4)
    readings = [(random.randint(-2, 2), random.randint(-2, 2)) for _ in range(n)]
    # balance component 0 to zero, so the totals balance in that component and the failure is not the balance's
    readings[-1] = (-sum(r[0] for r in readings[:-1]), readings[-1][1])
    if any(r[0] != 0 for r in readings) and w0_assignments(pieces, readings):
        okD1 = False
check("D1 if every incoming piece reads 0 in a component and some outgoing whole does not, no assignment exists "
      "(even with that component balanced)", okD1, "3000 random members")

# The channels below are constraints read through the catalogue (IMPORT): charges in units of e as exact fractions.
u, d = F(2, 3), F(-1, 3)
# n -> p e- nubar ; readings (Q): p +1, e -1, nubar 0
read_beta = [F(1), F(-1), F(0)]
sols_R1 = w0_assignments([F(0)], read_beta)                 # R1: the neutron's K_Q content as one piece
sols_thirds = w0_assignments([u, d, d], read_beta)          # the thirds u, d, d
sols_pair = w0_assignments([u, d, d, F(1), F(-1)], read_beta)  # the thirds with one created pair (+1, -1)
check("D2 n -> p e- nubar, R1 pieces (one piece of reading 0): no assignment", len(sols_R1) == 0, f"{len(sols_R1)} assignments")
check("D3 n -> p e- nubar, the thirds (+2/3, -1/3, -1/3): no assignment", len(sols_thirds) == 0, f"{len(sols_thirds)} assignments")
check("D4 n -> p e- nubar, the thirds with one created pair (+1, -1): assignments exist", len(sols_pair) > 0, f"{len(sols_pair)} assignments")
# e+ e- -> gamma gamma ; R1 pieces (+1, -1); readings (0, 0)
sols_ann = w0_assignments([F(1), F(-1)], [F(0), F(0)])
check("D5 e+ e- -> two photons, R1 pieces (+1, -1): only the assignments that put both pieces in one photon",
      sorted(sols_ann) == [(0, 0), (1, 1)], f"assignments {sorted(sols_ann)}")
# Lambda -> p pi- : (Q, B, S); Lambda (0, 1, -1); p (1, 1, 0); pi- (-1, 0, 0)
lam = (F(0), F(1), F(-1))
read_lam = [(F(1), F(1), F(0)), (F(-1), F(0), F(0))]
bal_lam = total(read_lam, (F(0), F(0), F(0)))
check("D6 Lambda -> p pi-: the balance holds for Q and B and fails for S, so every form of ATTACH fails for S",
      bal_lam[0] == lam[0] and bal_lam[1] == lam[1] and bal_lam[2] != lam[2], f"incoming {lam}, outgoing total {bal_lam}")
check("D7 Lambda -> p pi-: for (Q, B) alone, R1 pieces (one piece (0, 1)) have no assignment",
      len(w0_assignments([(F(0), F(1))], [(F(1), F(1)), (F(-1), F(0))])) == 0)
# K+ -> pi+ pi+ pi- (Q): R1 piece (+1); readings (+1, +1, -1)
check("D8 K+ -> pi+ pi+ pi-, R1 piece (+1): no assignment", len(w0_assignments([F(1)], [F(1), F(1), F(-1)])) == 0)

# ---------------------------------------------------------------------------
print("== E. AT-1 over a vector of readings at once (Q, B, S) with one family of pieces and pairs")
# Lambda's two observed channels (constraints, IMPORT): p pi- and n pi0; with odds (positive, adding to one).
# The S component does not balance on either, so AT-1 applies to (Q, B) only; checked on (Q, B).
q0 = [(F(0), F(1))]  # R1 piece of the Lambda on (Q, B)
okE = True
for k in range(1, 20):
    # the odds are any positive pair adding to one (k/20, 1 - k/20); the construction does not read them
    outs = [(F(k, 20), [(F(1), F(1)), (F(-1), F(0))]), (F(20 - k, 20), [(F(0), F(1)), (F(0), F(0))])]
    items = build_attachment(q0, outs)
    if not all(attached_readings(items, o, len(r), (F(0), F(0))) == r for o, (w, r) in enumerate(outs)):
        okE = False
check("E1 one family of pieces with created pairs attaches on both channels of the Lambda for (Q, B)", okE,
      "odds k/20 and 1 - k/20 for k = 1..19; the construction does not read them")

# ---------------------------------------------------------------------------
npass = sum(1 for _, ok in RESULTS if ok)
nfail = sum(1 for _, ok in RESULTS if not ok)
print(f"== {npass} PASS, {nfail} FAIL of {len(RESULTS)}")
