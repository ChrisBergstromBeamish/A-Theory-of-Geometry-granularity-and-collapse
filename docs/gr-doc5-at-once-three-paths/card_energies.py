"""The author's two-particle card (the Requirements page), its energies in joules, exactly.

The roadmap only: the derivation of Document 5 uses none of these numbers. The card picks a force that falls
off as the square of the distance, with the potential energy of A and B at the distance Y equal to -100 joules,
and moves each particle by 1% of Y along the line through them. Step 1: A moves away from B (the distance goes
from Y to 1.01 Y). Step 2: B moves towards A (the distance goes back to Y).

Run X (the force waits, "by light"): during step 2, B feels A where A was before step 1, so the distance B feels
goes from Y down to 0.99 Y. Run Y (the same step 2, made once every delay has passed), and every run at once:
the distance B feels goes from 1.01 Y down to Y.

The hand's energy on a move from rest to rest is the work of the force along the move (P3). The energy held
apart from the hand at the end, with A and B at rest, Y apart, every delay passed, is what it was at the start
(P2, the card's case). So the change of the energy inside the closed surface over a run is the hand's
taken out minus put in.

Run:  python -I -B -X utf8 card_energies.py
Exact arithmetic (fractions); the decimals are printed from mpmath at 40 digits, shown to 30.
"""
from fractions import Fraction as Fr

import mpmath as mp

mp.mp.dps = 40

U_AT_Y = Fr(-100)        # joules, the potential energy at the distance Y (the card)
EPS = Fr(1, 100)         # each move is 1% of Y


def U(r):
    """The card's potential energy at the distance r (in units of Y), joules."""
    return U_AT_Y / r


def dec(q):
    return mp.nstr(mp.mpf(q.numerator) / q.denominator, 30)


put_in = U(1 + EPS) - U(1)                  # step 1, the same on every run
out_x = U(1) - U(1 - EPS)                   # step 2, run X: felt distance Y -> 0.99 Y
out_y = U(1 + EPS) - U(1)                   # step 2, run Y and at once: felt distance 1.01 Y -> Y
d_rest = U(1) - U(1)                        # A and B end Y apart, at rest: the same as at the start (P2)

rows = [
    ("step 1, energy the hand puts in", put_in, put_in),
    ("step 2, energy the hand takes out", out_x, out_y),
    ("taken out - put in (the hand)", out_x - put_in, out_y - put_in),
    ("energy held apart from the hand, end - start", d_rest, d_rest),
    ("energy inside the closed surface, end - start", out_x - put_in + d_rest, out_y - put_in + d_rest),
]

print("The author's card: energies in joules (exact; decimals to 30 significant digits)")
print("%-48s %-34s %-34s" % ("", "run X (the force waits)", "run Y, and at once"))
for name, x, y in rows:
    print("%-48s %-34s %-34s" % (name, str(x), str(y)))
    print("%-48s %-34s %-34s" % ("", dec(x), dec(y)))

# the check, step by step, for the at-once column: the energy inside at each stop of the card
print()
print("At once, the energy inside at each stop, relative to the start (hand + pair):")
stops = [
    ("start: Y apart, at rest", Fr(0), U(1) - U(1)),
    ("after step 1: 1.01 Y apart", -put_in, U(1 + EPS) - U(1)),
    ("after step 2: Y apart", -put_in + out_y, U(1) - U(1)),
    ("after step 3 (the wait)", -put_in + out_y, U(1) - U(1)),
]
for name, hand, pair in stops:
    print("  %-30s hand %-10s pair %-10s total %s" % (name, str(hand), str(pair), str(hand + pair)))

assert out_x - put_in == Fr(200, 9999)
assert out_y - put_in == 0
assert put_in == Fr(100, 101) and out_x == Fr(100, 99)
print()
print("asserts passed: run X gains 200/9999 J from nothing; run Y and at once balance exactly.")
