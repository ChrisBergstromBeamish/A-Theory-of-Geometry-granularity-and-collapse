"""CHECK-DRAFT-BUILD-OVERVIEW, script 4.
Recompute the five reversal readings of `reversal_readings` in exact arithmetic (Python Fractions,
complex numbers as pairs of Fractions), on the decoders copied from Quarks.Core.Types.Electric
(eps, nsq, reflect, modeJ, modeE) and ParticlePatterns.AntiParityDecide (epsC, nsqC, modeJC, modeEC,
planeEmbed, planeContinue, nsqH, modeEH). Each identity is polynomial in the inputs, so agreement at
many random rational points is a check (not a proof); the proof is the Lean scratch CheckBPO.lean.
Expected (SPEC, the anti-up reading by reading): (1) (-q,+E), (2) (-q,-E), (3) (iq,E), (4) (-q,+E),
(5) (-q,E).
Run: python -I -B -X utf8 s4_reversal_readings_exact.py
"""
from fractions import Fraction as F
import random

class C:
    __slots__ = ("re", "im")
    def __init__(self, re, im=F(0)):
        self.re, self.im = F(re), F(im)
    def __add__(s, o): o = o if isinstance(o, C) else C(o); return C(s.re + o.re, s.im + o.im)
    __radd__ = __add__
    def __neg__(s): return C(-s.re, -s.im)
    def __sub__(s, o): return s + (-(o if isinstance(o, C) else C(o)))
    def __rsub__(s, o): return C(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)
    __rmul__ = __mul__
    def __truediv__(s, o):  # only by a real Fraction here
        return C(s.re / F(o), s.im / F(o))
    def __pow__(s, n):
        r = C(1)
        for _ in range(n): r = r * s
        return r
    def __eq__(s, o): o = o if isinstance(o, C) else C(o); return s.re == o.re and s.im == o.im
    def normsq(s): return s.re * s.re + s.im * s.im

I = C(0, 1)
eps = lambda x, y: x[0] * y[1] - x[1] * y[0]
nsq = lambda x: x[0] ** 2 + x[1] ** 2
reflect = lambda x: (x[0], -x[1])
modeJ = lambda mu, X, V: mu * eps(X, V)
modeE = lambda mu, w, X, V: mu / 2 * (nsq(V) + w ** 2 * nsq(X))
epsC = lambda X, V: X[0] * V[1] - X[1] * V[0]
nsqC = lambda X: X[0] ** 2 + X[1] ** 2
modeJC = lambda mu, X, V: C(mu) * epsC(X, V)
modeEC = lambda mu, w, X, V: (C(mu) / 2) * (nsqC(V) + (w if isinstance(w, C) else C(w)) ** 2 * nsqC(X))
embed = lambda x: (C(x[0]), C(x[1]))
cont = lambda X: (I * X[0], I * X[1])
nsqH = lambda X: X[0].normsq() + X[1].normsq()
modeEH = lambda mu, w, X, V: mu / 2 * (nsqH(V) + w ** 2 * nsqH(X))

random.seed(20261204)
rnd = lambda: F(random.randint(-97, 97), random.randint(1, 31))
ok = [0] * 5
N = 300
for _ in range(N):
    mu, w, k = rnd(), rnd(), rnd()
    X, V, y = (rnd(), rnd()), (rnd(), rnd()), rnd()
    q, e = k * modeJ(mu, X, V), modeE(mu, w, X, V)
    xI, vI = cont(embed(X)), cont(embed(V))
    r1 = (k * modeJ(mu, reflect(X), reflect(V)) == -q) and (modeE(mu, w, reflect(X), reflect(V)) == e)
    r2 = (C(k) * modeJC(mu, xI, vI) == C(-q)) and (modeEC(mu, w, xI, vI) == C(-e))
    r3 = (C(k) * modeJC(mu, xI, embed(V)) == I * C(q)) and (modeEC(mu, C(0) - I * C(w), xI, embed(V)) == C(e))
    r4 = (C(k) * modeJC(mu, xI, vI) == C(-q)) and (modeEH(mu, w, xI, vI) == e)
    p = ((reflect(X), reflect(V)), -y)
    r5 = (k * modeJ(mu, p[0][0], p[0][1]), modeE(mu, w, p[0][0], p[0][1])) == (-q, e)
    for i, r in enumerate((r1, r2, r3, r4, r5)):
        ok[i] += bool(r)
print("points:", N)
for i, (name, exp) in enumerate([("active", "(-q,+E)"), ("bilinear, real clock", "(-q,-E)"),
                                 ("joint clock", "(iq,E)"), ("Hermitian energy", "(-q,+E)"),
                                 ("embedded spectator", "(-q,E)")]):
    print(f"  reading {i+1} {name:22s} expected {exp:8s}: holds at {ok[i]}/{N}")
