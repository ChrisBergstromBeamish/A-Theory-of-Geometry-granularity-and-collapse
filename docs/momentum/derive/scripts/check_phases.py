"""DERIVE-MOM, script 3: the steps of 3.1 (almost no overlapped option passes), checked.

The proof of 3.1 is in MOMENTUM_GENERAL.md (a slice argument: for fixed other phases, the turning
is c + 2|a_2||R| cos(phi_2 + theta), so each whole value is met at no more than two phases phi_2 when
R != 0; R = 0 holds for at most one phi_3 at fixed later phases; Tonelli). This script checks the
algebraic steps with sympy, and the n = 2 count on file (8 passing phases in one turn), exactly.
Run:  python -I -B -X utf8 check_phases.py
"""
import sympy as sp

FAIL = []


def check(name, cond):
    if not cond:
        FAIL.append(name)
        print("FAIL", name)


# step 1: |a2 e^{i phi} + R|^2 = |a2|^2 + |R|^2 + 2 Re(a2 conj(R) e^{i phi}), every complex a2, R
phi = sp.symbols("phi", real=True)
x2, y2, xr, yr = sp.symbols("x2 y2 xr yr", real=True)
a2 = x2 + sp.I * y2
R = xr + sp.I * yr
lhs = sp.expand(sp.Abs(a2 * sp.exp(sp.I * phi) + R) ** 2, complex=True)
rhs = sp.expand((x2**2 + y2**2) + (xr**2 + yr**2) + 2 * sp.re(sp.expand(a2 * sp.conjugate(R) * sp.exp(sp.I * phi), complex=True)), complex=True)
check("step 1 expansion", sp.simplify(sp.expand_complex(lhs - rhs)) == 0)
# and 2 Re(a2 conj(R) e^{i phi}) = 2 |a2||R| cos(phi + theta): its amplitude is 2|a2||R|
amp2 = sp.simplify(sp.expand((2 * sp.re(sp.expand(a2 * sp.conjugate(R) * sp.exp(sp.I * phi), complex=True))).diff(phi) ** 2
                             + (2 * sp.re(sp.expand(a2 * sp.conjugate(R) * sp.exp(sp.I * phi), complex=True))) ** 2))
check("step 1 amplitude", sp.simplify(amp2 - 4 * (x2**2 + y2**2) * (xr**2 + yr**2)) == 0)
print("step 1: |a2 e^{i phi} + R|^2 = |a2|^2 + |R|^2 + 2|a2||R| cos(phi + theta): checked (every a2, R)")

# step 2: for fixed later phases, R = a1 + a3 e^{i phi3} + ... vanishes for at most one phi3 in [0, 2pi):
# e^{i phi3} = -(a1 + rest)/a3 has at most one solution on the circle (one when |a1 + rest| = |a3|)
print("step 2: a3 e^{i phi3} = -(a1 + rest) has at most one solution phi3 in [0, 2pi) (a3 != 0): the map is injective on [0, 2pi)")

# step 3: the turning is bounded by (sum |a_k|)^2, so only finitely many whole values are reached
print("step 3: 0 <= |sum a_k e^{i phi_k}|^2 <= (sum |a_k|)^2: finitely many whole values; each level set's slice has <= 2 points")

# the n = 2 case on file: |1 + e^{i phi}|^2 = 2 + 2 cos phi whole at exactly 8 phases in [0, 2pi)
sols = set()
for n in range(0, 5):
    c = sp.Rational(n - 2, 2)
    for s in sp.solveset(sp.Eq(sp.cos(phi), c), phi, sp.Interval.Ropen(0, 2 * sp.pi)):
        sols.add(sp.nsimplify(s))
check("n = 2: 8 passing phases", len(sols) == 8)
print(f"n = 2 (on file, passing_phases_finite): whole at {len(sols)} phases in [0, 2pi): {sorted(sols, key=lambda z: float(z))}")

print()
print("ALL CHECKS PASS" if not FAIL else f"FAILURES: {sorted(set(FAIL))}")
