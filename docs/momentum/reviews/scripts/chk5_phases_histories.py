# CHECK-MOM, script 5: 3.1 (the passing phases) and 3.5 (whole-history options), recomputed.
#
# Run: python -I -B -X utf8 chk5_phases_histories.py

import random
import math
from fractions import Fraction as F
import sympy as sp

random.seed(5122026)
FAIL = []
LOG = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------- 3.1
# (1) |a2 e^{i phi} + R|^2 = |a2|^2 + |R|^2 + 2 |a2| |R| cos(phi + th2 - thR), every a2, R
r2, rR, th2, thR, phi = sp.symbols("r2 rR th2 thR phi", real=True)
a2 = r2 * sp.exp(sp.I * th2)
R = rR * sp.exp(sp.I * thR)
z = a2 * sp.exp(sp.I * phi) + R
lhs = sp.expand(z * sp.conjugate(z))
rhs = r2**2 + rR**2 + 2 * r2 * rR * sp.cos(phi + th2 - thR)
check(sp.simplify(sp.expand_complex(lhs - rhs)) == 0, "3.1: the slice identity fails")
LOG.append("3.1 slice identity |a2 e^(i phi) + R|^2 = |a2|^2 + |R|^2 + 2|a2||R| cos(phi + theta): holds for every a2, R")

# (2) n = 2, unit amplitudes: F = 2 + 2 cos phi; whole values at exactly 8 phases in [0, 2 pi)
ph = sp.Symbol("ph", real=True)
Fv = sp.simplify(sp.expand_complex((1 + sp.exp(sp.I * ph)) * (1 + sp.exp(-sp.I * ph))))
check(sp.simplify(Fv - (2 + 2 * sp.cos(ph))) == 0, "3.1: F for two unit waves")
sols = set()
for j in range(0, 5):
    for s in sp.solveset(sp.Eq(2 + 2 * sp.cos(ph), j), ph, sp.Interval.Ropen(0, 2 * sp.pi)):
        sols.add(sp.nsimplify(s))
expected = {0, sp.pi / 3, sp.pi / 2, 2 * sp.pi / 3, sp.pi, 4 * sp.pi / 3, 3 * sp.pi / 2, 5 * sp.pi / 3}
check(sols == expected, f"3.1: passing phases {sols}")
LOG.append(f"3.1 instance, two unit waves: whole at exactly {len(sols)} phases: {sorted(sols, key=lambda v: float(v))}")

# (3) n = 3, 4 with random amplitudes: the share of phases within eps of a whole value shrinks with
# eps (supportive only; the proof is the Tonelli argument).
for n in (3, 4):
    amps = [complex(random.uniform(0.3, 1.5), random.uniform(-1, 1)) for _ in range(n)]
    samples = 200000
    rng = random.Random(n)
    shares = []
    for eps in (1e-2, 1e-3, 1e-4):
        hit = 0
        for _ in range(samples):
            zz = amps[0]
            for k in range(1, n):
                t = rng.uniform(0, 2 * math.pi)
                zz += amps[k] * complex(math.cos(t), math.sin(t))
            Fz = abs(zz) ** 2
            if abs(Fz - round(Fz)) < eps:
                hit += 1
        shares.append(hit / samples)
    LOG.append(f"3.1 n={n}: share of random phases within eps of a whole value, eps = 1e-2, 1e-3, 1e-4: {shares}")
    check(shares[2] < shares[0] / 20, f"3.1 n={n}: the share does not shrink with eps")

# ---------------------------------------------------------------- 3.5 whole-history options
t, C = sp.symbols("t C", positive=True)


def rq():
    return sp.Rational(random.randint(-30, 30), random.randint(1, 7))


def rpos():
    return sp.Rational(random.randint(1, 40), random.randint(1, 7))


def wedge(u, w):
    d = len(u)
    return [sp.expand(u[i] * w[j] - u[j] * w[i]) for i in range(d) for j in range(i + 1, d)]


def zeros(v):
    return all(sp.simplify(c) == 0 for c in v)


n_ok = 0
for trial in range(40):
    N = random.randint(2, 4)
    d = random.choice([2, 3])
    n_opt = random.randint(3, 6)
    raw = [rpos() for _ in range(n_opt)]
    Z = sum(raw)
    P0 = [r / Z for r in raw]
    R = set(random.sample(range(n_opt), random.randint(1, n_opt - 1)))
    rho = sum(P0[o] for o in R)
    k = rho / (1 - rho)
    Zk = sum(P0[o] for o in range(n_opt) if o not in R)
    P1 = [0 if o in R else P0[o] / Zk for o in range(n_opt)]
    deg = random.randint(1, 3)
    x = [[[sum(rq() * t**q for q in range(deg + 1)) for _ in range(d)] for _ in range(N)] for _ in range(n_opt)]
    Efix = [rpos() for _ in range(N)]
    Evar = [[rpos() + rpos() * t**2 for _ in range(N)] for _ in range(n_opt)]   # amounts by history and moment
    O = [sp.Symbol(f"O{i}") for i in range(d)]

    def E_(P, f):
        return [sp.expand(sum(P[o] * f(o)[i] for o in range(n_opt))) for i in range(len(f(0)))]

    def ER(f):
        return [sp.expand(sum(P0[o] * f(o)[i] for o in R) / rho) for i in range(len(f(0)))]

    # (a) every moment, one k
    for a in range(N):
        fx = lambda o, a=a: x[o][a]
        lhs = [p - q for p, q in zip(E_(P1, fx), E_(P0, fx))]
        rhs = [-k * (p - q) for p, q in zip(ER(fx), E_(P0, fx))]
        check(zeros([p - q for p, q in zip(lhs, rhs)]), "3.5 (a)")
    # (b) the momentum and the moment of each history, amounts by history and moment
    Pi = lambda o: [sum(Evar[o][a] * sp.diff(x[o][a][i], t) for a in range(N)) / C**2 for i in range(d)]
    LO = lambda o: [sum(c) for c in zip(*[[Evar[o][a] * cc / C**2 for cc in wedge([x[o][a][i] - O[i] for i in range(d)], [sp.diff(x[o][a][i], t) for i in range(d)])] for a in range(N)])]
    L0 = lambda o: [sum(c) for c in zip(*[[Evar[o][a] * cc / C**2 for cc in wedge(x[o][a], [sp.diff(x[o][a][i], t) for i in range(d)])] for a in range(N)])]
    for f in (Pi, LO):
        lhs = [p - q for p, q in zip(E_(P1, f), E_(P0, f))]
        rhs = [-k * (p - q) for p, q in zip(ER(f), E_(P0, f))]
        check(zeros([p - q for p, q in zip(lhs, rhs)]), "3.5 (b)")
    for o in range(n_opt):
        dec = [p - q + r_ for p, q, r_ in zip(LO(o), L0(o), wedge(O, Pi(o)))]
        check(zeros(dec), "3.5 (b): L(O) = L(0) - O ^ Pi fails")
    dL = [p - q for p, q in zip(E_(P1, LO), E_(P0, LO))]
    form = [-k * ((p - q) - r_) for p, q, r_ in zip(ER(L0), E_(P0, L0), wedge(O, [u - v for u, v in zip(ER(Pi), E_(P0, Pi))]))]
    check(zeros([p - q for p, q in zip(dL, form)]), "3.5 (b): the moment's form")
    # (c) fixed amounts: Delta P = -k (sum E / C^2) d/dt (X_R - X0)
    SE = sum(Efix)
    Pfix = lambda o: [sum(Efix[a] * sp.diff(x[o][a][i], t) for a in range(N)) / C**2 for i in range(d)]
    Yf = lambda o: [sum(Efix[a] * x[o][a][i] for a in range(N)) / SE for i in range(d)]
    dP = [p - q for p, q in zip(E_(P1, Pfix), E_(P0, Pfix))]
    gap = [p - q for p, q in zip(ER(Yf), E_(P0, Yf))]
    form = [-k * SE / C**2 * sp.diff(g_, t) for g_ in gap]
    check(zeros([p - q for p, q in zip(dP, form)]), "3.5 (c)")
    n_ok += 1
LOG.append(f"3.5 (a), (b) (momentum and moment, amounts by history and moment, C and O symbolic), (c): {n_ok} members, polynomial histories of degree 1 to 3")

# uniform motions; the momentum kept while the centre of energy jumps
yv = [[sp.Rational(0), sp.Rational(0)], [sp.Rational(4), sp.Rational(1)], [sp.Rational(-2), sp.Rational(3)]]
uv = [[sp.Rational(1), sp.Rational(2)], [sp.Rational(1), sp.Rational(2)], [sp.Rational(1), sp.Rational(2)]]
# one body, three histories with the same velocity and different starts; remove history 1
P0 = [sp.Rational(1, 4), sp.Rational(1, 4), sp.Rational(1, 2)]
R = {1}
rho = sp.Rational(1, 4)
k = rho / (1 - rho)
P1 = [sp.Rational(1, 3), 0, sp.Rational(2, 3)]
X = lambda P: [sum(P[o] * (yv[o][i] + uv[o][i] * t) for o in range(3)) for i in range(2)]
V = lambda P: [sp.diff(c, t) for c in X(P)]
jump = [sp.simplify(p - q) for p, q in zip(X(P1), X(P0))]
dV = [sp.simplify(p - q) for p, q in zip(V(P1), V(P0))]
check(zeros(dV) and not zeros(jump), "3.5 (c): momentum kept while the centre jumps")
LOG.append(f"3.5 (c) member: removed history with the mean velocity: momentum unchanged, centre jumps by {jump} at every t")

print("CHECK-MOM script 5: 3.1 and 3.5")
for line in LOG:
    print("  " + line)
if FAIL:
    print("FAILURES:", len(FAIL))
    for f_ in FAIL[:30]:
        print("  ", f_)
else:
    print("ALL CHECKS PASS")
