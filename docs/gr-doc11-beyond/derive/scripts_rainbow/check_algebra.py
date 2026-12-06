"""DERIVE-RAINBOW-EDGE: exact checks of the algebra of the derivation (sympy, symbolic).

Usage: python -I -B -X utf8 check_algebra.py  (writes check_algebra_output.txt beside itself)

Every line is an identity or an equivalence checked symbolically for every positive value of the
symbols named. No number of the theory is used; no arrangement is named. Not load bearing: the
load-bearing proofs are the Lean statements in
LEAN/patterns_codex2/derive_rainbow_edge/RainbowEdge.lean.
"""
import os
import random
from fractions import Fraction

import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_algebra_output.txt")
lines = []


def report(name, ok, note=""):
    lines.append(f"{name}: {'True' if ok else 'FALSE'}{('  ' + note) if note else ''}")


G, C, Min, R, phi, f, fp, gam, gamp, W, abar, M = sp.symbols(
    "G C Min R phi f fp gamma gammap W abar M", positive=True)

lengthOf = lambda m: 2 * G * m / C**2
Q = 2 * G * Min / (C**2 * R)          # A's ratio at the place

# A1. The threshold: lengthOf(Min/phi) = Q*R/phi, so R <= lengthOf(Min/phi) <=> phi <= Q
report("A1 lengthOf(Min/phi) - Q*R/phi == 0",
       sp.simplify(lengthOf(Min / phi) - Q * R / phi) == 0)
# R/lengthOf(Min/phi) = phi/Q: the ratio that decides on/inside/outside
report("A1b R/lengthOf(Min/phi) == phi/Q", sp.simplify(R / lengthOf(Min / phi) - phi / Q) == 0)

# A2. The escape form on the own surface: 2 G m_O/(C^2 R) with m_O = Min/phi equals Q/phi;
#     it is 1 exactly when phi = Q (own_length_surface_equality, first conjunct)
report("A2 2*G*(Min/phi)/(C^2*R) == Q/phi", sp.simplify(2 * G * (Min / phi) / (C**2 * R) - Q / phi) == 0)

# A3. With law (T) at the place, abar*R^2 = G*Min/f: Q = (2*abar*R/C^2) * f, so for the
#     observer on the platform there (phi = f) the condition is 2*abar*R/C^2 >= 1, and for an
#     observer in motion (phi = f/gamma) it is 2*abar*R/C^2 >= 1/gamma (Document 10, 3.1 (iii), (iv))
Q_T = Q.subs(Min, abar * R**2 * f / G)
report("A3 Q with law (T) == (2 abar R/C^2) * f", sp.simplify(Q_T - 2 * abar * R / C**2 * f) == 0)
report("A3b Q/(f/gamma) == gamma * 2 abar R / C^2",
       sp.simplify(Q_T / (f / gam) - gam * 2 * abar * R / C**2) == 0)

# A4. msg_969 form: phi' / phi = exp(W - ln(gamma'/gamma)) when f' = f exp(W)
phi_ = f / gam
phip = (f * sp.exp(W)) / gamp
report("A4 phi'/phi == exp(W - ln(gamma'/gamma))",
       sp.simplify(phip / phi_ - sp.exp(W - sp.log(gamp / gam))) == 0)

# A5. Observer in motion: f/gamma <= f for gamma >= 1, and f/gamma < 1 when f < 1
#     (checked on exact rationals, many random draws; the Lean carries it for every value)
random.seed(20261206)
ok5 = True
for _ in range(20000):
    fv = Fraction(random.randint(1, 10**6), 10**6 + 1)          # 0 < f < 1
    gv = 1 + Fraction(random.randint(0, 10**6), random.randint(1, 10**4))  # gamma >= 1
    if not (fv / gv <= fv and fv / gv < 1):
        ok5 = False
report("A5 0<f<1, gamma>=1 => f/gamma <= f and f/gamma < 1 (20000 exact draws)", ok5)

# A6. The nesting: phi' <= phi and phi <= Q imply phi' <= Q (exact draws)
ok6 = True
for _ in range(20000):
    Qv = Fraction(random.randint(1, 10**6), random.randint(1, 10**6))
    pv = Fraction(random.randint(1, 10**6), random.randint(1, 10**6))
    ppv = Fraction(random.randint(1, 10**6), random.randint(1, 10**6))
    if ppv <= pv and pv <= Qv and not (ppv <= Qv):
        ok6 = False
report("A6 nesting on exact draws", ok6)

# A7. The decomposition along the path: d/ds (Q(x(s)) - phi(s)) = d/ds Q(x(s)) - d/ds phi(s);
#     with phi = f(x(s))/gamma(s): d ln phi/ds = d ln f(x(s))/ds - d ln gamma/ds, and with the
#     clock step d ln f/ds = g(x')/(C^2 f), the rate of I along a chain.
s = sp.symbols("s", real=True)
Qs, fs, gs = sp.Function("Qs"), sp.Function("fs"), sp.Function("gs")
phis = fs(s) / gs(s)
lhs = sp.diff(sp.log(phis), s)
rhs = sp.diff(sp.log(fs(s)), s) - sp.diff(sp.log(gs(s)), s)
report("A7 d ln(f/gamma)/ds == d ln f/ds - d ln gamma/ds", sp.simplify(lhs - rhs) == 0)

# A8. The construction of the receding chain on exact samples: phi(s) = min over t <= s of
#     min(f(t), Q(t)/2) is non-increasing, positive, <= f, < Q (on random positive sequences)
ok8 = True
for _ in range(2000):
    n = random.randint(1, 60)
    fseq = [Fraction(random.randint(1, 10**4), random.randint(1, 10**4)) for _ in range(n)]
    qseq = [Fraction(random.randint(1, 10**4), random.randint(1, 10**4)) for _ in range(n)]
    run = None
    prev = None
    for k in range(n):
        h = min(fseq[k], qseq[k] / 2)
        run = h if run is None else min(run, h)
        if not (run > 0 and run <= fseq[k] and run < qseq[k]):
            ok8 = False
        if prev is not None and run > prev:
            ok8 = False
        prev = run
report("A8 receding chain construction on exact sequences", ok8)

# A9. On A's own surface (Q = 1), every observer clock rate phi < 1 has the place strictly
#     inside its own surface: R < lengthOf(Min/phi)  <=>  phi < Q
Rsurf = sp.solve(sp.Eq(Q, 1), R)[0]   # R = 2 G Min / C^2
report("A9 A's own surface R = 2 G Min / C^2", sp.simplify(Rsurf - 2 * G * Min / C**2) == 0)
report("A9b lengthOf(Min/phi) - R on A's surface == R*(1/phi - 1)",
       sp.simplify(lengthOf(Min / phi) - Rsurf - Rsurf * (1 / phi - 1)) == 0)

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
print("ALL TRUE" if all(l.split(": ")[1].startswith("True") for l in lines) else "SOME FALSE")
