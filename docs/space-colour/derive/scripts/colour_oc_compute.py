"""DERIVE-COLOUR-OC-COMPUTE: exact checks for R488 (HOLD-DERIVE-P, 6 December 2026).

Exact arithmetic: every return is a root of unity exp(2 pi i x) with x rational, held as x mod 1
(fractions.Fraction); a product of returns is the sum of the x's mod 1. No floating point.
Run: python -I -B -X utf8 colour_oc_compute.py
Checks:
  G. the general statements on PRODUCT-RETURN and D-JOINT, on 2000 random finite families:
     G-1 a whole passes with a colour multiplier from a set M iff the inverse of the other returns'
         product lies in M; G-2 a Form with one multiplier c passes every whole iff the others'
         product is c^-1 on every whole; G-3 two wholes with different others' products exclude every
         one-valued Form.
  I. the instance: observed wholes of OC-10 and OC-11 with their 2J and whole charges; the electric
     return 1 (whole charge, TURN-Q and Q-READ); the spin return on its 2 pi turn under the three
     readings of one trip: T1 (sign outside the trip's factor) exp(2 pi i m) = (-1)^(2J); T2 (TRIP-SIGN,
     sign inside) (-1)^(2J) exp(2 pi i m) = 1; T3 (TRIP-CLOSED, the 4 pi run) exp(4 pi i m) = 1; the
     four other spaces' returns 1 on every whole (hypothesis OTHERS-ONE). For each reading: the colour
     return each whole needs; which one-valued Forms pass every observed whole; which two-valued and
     all-phase Forms pass.
  R. the roster's measured-spin rows (Patterns.Finite.Roster.roster_spin_counts, PROVED: 24 at J = 0,
     36 at 1/2, 3 at 1, 10 at 3/2): the needed colour returns under T1.
"""
from fractions import Fraction as Fr
import random

ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

def red(x):
    return x - (x.numerator // x.denominator)   # x mod 1 in [0, 1)

def prod(xs):
    return red(sum(xs, Fr(0)))

# G. general statements over random finite families: spaces 0..K-1, colour = 0
random.seed(20261206)
for trial in range(2000):
    K = random.randint(2, 9)                    # any number of spaces
    W = random.randint(1, 6)                    # any number of wholes
    den = random.choice([1, 2, 3, 4, 6, 12])
    u = [[Fr(random.randint(0, den - 1), den) for _ in range(K)] for _ in range(W)]
    rest = [prod(u[w][1:]) for w in range(W)]
    need = [red(-r) for r in rest]             # the colour return that closes the whole
    # a Form's multiplier set M (finite, as exponents mod 1)
    M = {Fr(random.randint(0, den - 1), den) for _ in range(random.randint(1, 4))}
    for w in range(W):
        passes = any(prod([m] + u[w][1:]) == 0 for m in M)
        check(passes == (need[w] in M), "G-1")
    for c in sorted(M):
        allpass = all(prod([c] + u[w][1:]) == 0 for w in range(W))
        check(allpass == all(need[w] == c for w in range(W)), "G-2")
    if len(set(rest)) > 1:
        check(not any(all(prod([c] + u[w][1:]) == 0 for w in range(W)) for c in [Fr(k, 12) for k in range(12)]), "G-3")
print("G. G-1, G-2, G-3 hold on 2000 random families (2 to 9 spaces, 1 to 6 wholes):", ok)

# I. the instance
wholes = [
    # name, 2J, charge (units of the proton's), source
    ("proton", 1, 1, "OC-10"), ("neutron", 1, 0, "OC-10"),
    ("pi+", 0, 1, "OC-10"), ("pi0", 0, 0, "OC-10"), ("pi-", 0, -1, "OC-10"),
    ("deuteron", 2, 1, "OC-11"), ("helium-3", 1, 2, "OC-11"), ("helium-4", 0, 2, "OC-11"),
]
def spin_return(twoJ, reading):
    m = Fr(twoJ, 2)                             # any projection m has 2m = 2J mod 2
    if reading == "T1":
        return red(m)                           # exp(2 pi i m) = (-1)^(2J)
    if reading == "T2":
        return red(Fr(twoJ, 2) + m)             # sigma exp(2 pi i m), sigma = (-1)^(2J)
    if reading == "T3":
        return red(2 * m)                       # exp(4 pi i m)
def electric_return(Q):
    return red(Fr(Q))                           # exp(2 pi i Q) = 1 for whole Q
for reading in ("T1", "T2", "T3"):
    need = {}
    for (name, twoJ, Q, src) in wholes:
        rest = prod([electric_return(Q), spin_return(twoJ, reading), Fr(0), Fr(0), Fr(0), Fr(0)])
        need[name] = red(-rest)
    needed_set = set(need.values())
    one_valued_pass = [c for c in [Fr(k, 12) for k in range(12)] if all(v == c for v in need.values())]
    oc10 = {need[n] for (n, _, _, s) in wholes if s == "OC-10"}
    oc11 = {need[n] for (n, _, _, s) in wholes if s == "OC-11"}
    print(f"I. spin on {reading}: needed colour returns (as exponents mod 1): "
          + ", ".join(f"{n} {need[n]}" for n in need)
          + f"; OC-10 alone needs {sorted(oc10)}, OC-11 alone needs {sorted(oc11)}; "
          + f"one-valued Forms passing all: {one_valued_pass}")
    if reading == "T1":
        check(oc10 == {Fr(0), Fr(1, 2)} and oc11 == {Fr(0), Fr(1, 2)}, "I: T1 needs both +1 and -1 in OC-10 and in OC-11")
        check(one_valued_pass == [], "I: T1 excludes every one-valued Form")
        check(all(need[n] == red(Fr(twoJ, 2)) for (n, twoJ, _, _) in wholes), "I: T1 needs (-1)^(2J)")
    else:
        check(needed_set == {Fr(0)}, f"I: {reading} needs +1 on every whole")
        check(one_valued_pass == [Fr(0)], f"I: {reading}: exactly the one-valued Form with multiplier 1 passes")

# the regularity (-1)^(2J) = (-1)^B on these hadrons (B: 1 for the nucleons, 0 for the pions; the
# nuclei B = 2, 3, 4): the T1 need is (-1)^B
B = {"proton": 1, "neutron": 1, "pi+": 0, "pi0": 0, "pi-": 0, "deuteron": 2, "helium-3": 3, "helium-4": 4}
check(all(red(Fr(twoJ, 2)) == red(Fr(B[n], 2)) for (n, twoJ, _, _) in wholes), "I: (-1)^(2J) = (-1)^B on these wholes")
print("I. on these wholes (-1)^(2J) = (-1)^B; so under T1 the needed colour return is (-1)^B")

# R. the roster's measured-spin rows (roster_spin_counts)
rows = {Fr(0): 24, Fr(1, 2): 36, Fr(1): 3, Fr(3, 2): 10}
plus = sum(k for J, k in rows.items() if red(J) == 0)
minus = sum(k for J, k in rows.items() if red(J) != 0)
check((plus, minus) == (27, 46), "R: 27 rows need +1, 46 need -1")
print(f"R. roster rows with a definite J (73): under T1, {plus} need colour return +1, {minus} need -1")

print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
