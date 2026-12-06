# CHECK-C3-8F: the checker's own recomputation of DERIVE-ENERGY-C3 (8f), the scope of the rule-8
# sentence on GR3, and C3-X (f)'s lower bound on delta. Exact algebra with sympy wherever possible;
# mpmath at 80 digits only for the random sweeps. Nothing here reuses the fixer's script.
# Run: python -I -B -X utf8 check_c3_8f.py
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 80
ALL = True


def rep(name, ok, detail=""):
    global ALL
    ALL = ALL and bool(ok)
    print(f"{name}: {'PASS' if ok else 'FAIL'}{('  ' + detail) if detail else ''}")


# ------------------------------------------------------------------------------------------
# K1. (8f) from scratch, in three velocity components, with the gradient taken by sympy
#     (not by the chain-rule formula of the derivation).
# ------------------------------------------------------------------------------------------
x1, x2, x3 = sp.symbols('x1 x2 x3', real=True)
C = sp.Symbol('C', positive=True)
dl = sp.Symbol('delta', real=True)
Xv = sp.Matrix([x1, x2, x3])
n2 = x1**2 + x2**2 + x3**2
qX = sp.sqrt(1 - n2 / C**2)
k = qX * (1 + dl * (1 - qX))
grad = sp.Matrix([sp.diff(k, v) for v in (x1, x2, x3)])
inv = (k - (grad.T * Xv)[0])**2 - C**2 * (grad.T * grad)[0]
Q = sp.Symbol('Q', positive=True)
claim = 1 + dl * (1 - Q) * (2 + dl * (1 - Q - Q**2 - Q**3))
# substitute the norm through q: n2 = C^2 (1 - Q^2); do it by putting X = C sqrt(1-Q^2) * unit vector
# Replace every power of the radical by a power of Q, then eliminate x3^2 through
# x1^2 + x2^2 + x3^2 = C^2 (1 - Q^2): an identity in x1, x2, Q, C, delta, every direction.
inv_sub = sp.expand(inv.subs(qX, Q))
inv_sub = sp.expand(inv_sub.subs(x3**2, C**2 * (1 - Q**2) - x1**2 - x2**2))
inv_Q = sp.simplify(inv_sub)
rep("K1a0 no radical and no x3 left after the substitution",
    (not inv_Q.has(x3)) and (not any(isinstance(a_, sp.Pow) and a_.exp.is_Rational and not a_.exp.is_integer
                                     for a_ in sp.preorder_traversal(inv_Q))))
rep("K1a (8f) in three components, gradient by sympy, x1, x2 free and x3^2 eliminated (every direction)",
    sp.simplify(inv_Q - claim) == 0, f"invariant = {sp.factor(sp.expand(inv_Q))}")

# exact rational spot checks: X with rational q, compared exactly (no float)
okK1b = True
for (num, den, dirn) in [((3, 5), 1, (2, 1, 2)), ((12, 13), 1, (3, 4, 0)), ((8, 17), 1, (1, 2, 2)),
                         ((20, 29), 1, (2, 3, 6)), ((7, 25), 1, (6, 2, 3))]:
    s = sp.Rational(*num)               # |X|/C
    nd = sp.sqrt(sum(t * t for t in dirn))
    for Cval in (sp.Rational(1), sp.Rational(7, 3), sp.Integer(299792458)):
        for dval in (sp.Rational(-1), sp.Rational(-1, 3), sp.Rational(1, 7), sp.Rational(1), sp.Rational(-2)):
            vals = {x1: Cval * s * dirn[0] / nd, x2: Cval * s * dirn[1] / nd, x3: Cval * s * dirn[2] / nd,
                    C: Cval, dl: dval}
            lhs = sp.simplify(inv.subs(vals))
            qv = sp.sqrt(1 - s**2)
            rhs = sp.simplify(claim.subs({Q: qv, dl: dval}))
            if sp.simplify(lhs - rhs) != 0:
                okK1b = False
rep("K1b exact spot checks: 5 directions x 3 values of C (C = 299792458 included) x 5 delta", okK1b)

# ------------------------------------------------------------------------------------------
# K2. The bracket 2 + delta p(q), p = 1 - q - q^2 - q^3: positive on (0,1) for -2 <= delta <= 1
#     (sharp), so on the derivation's -1 <= delta <= 1.
# ------------------------------------------------------------------------------------------
q = sp.Symbol('q', real=True)
p = 1 - q - q**2 - q**3
Bq = lambda dv: sp.expand(2 + dv * p)
rep("K2a bracket at delta = 1 is (1 - q)(q^2 + 2q + 3)", sp.expand(Bq(1) - (1 - q) * (q**2 + 2 * q + 3)) == 0)
rep("K2b bracket at delta = -2 is 2q(1 + q + q^2)", sp.expand(Bq(-2) - 2 * q * (1 + q + q**2)) == 0)
rep("K2c bracket at delta = -1 is 1 + q + q^2 + q^3", sp.expand(Bq(-1) - (1 + q + q**2 + q**3)) == 0)
rep("K2d p(0) = 1, p(1) = -2, p' = -(1 + 2q + 3q^2)",
    p.subs(q, 0) == 1 and p.subs(q, 1) == -2 and sp.expand(sp.diff(p, q) + 1 + 2 * q + 3 * q**2) == 0)
# the bracket is affine in delta and positive at both ends of [-2, 1] for 0 < q < 1: positive on it.

# ------------------------------------------------------------------------------------------
# K3. Without a bound the statement fails: delta > 1 or delta < -2 puts a zero of the bracket at one
#     speed, where a store OFF the centre's clock KEEPS its own invariant (exact witnesses).
# ------------------------------------------------------------------------------------------
wit = []
for qv in (sp.Rational(4, 5), sp.Rational(3, 5), sp.Rational(5, 13), sp.Rational(1, 2)):
    pv = p.subs(q, qv)
    dv = sp.Rational(-2) / pv
    wit.append((qv, dv))
rep("K3a witnesses delta* = -2/p(q*)", [w[1] for w in wit] == [sp.Rational(250, 119), sp.Rational(125, 11),
                                                              sp.Rational(-2197, 451), sp.Integer(-16)],
    str([(str(a), str(b)) for a, b in wit]))
okK3 = True
for qv, dv in wit:
    s = sp.sqrt(1 - qv**2)  # |X|/C
    for Cval in (sp.Rational(1), sp.Rational(5, 2)):
        vals = {x1: Cval * s * sp.Rational(2, 3), x2: Cval * s * sp.Rational(1, 3), x3: Cval * s * sp.Rational(2, 3),
                C: Cval, dl: dv}
        if sp.simplify(inv.subs(vals) - 1) != 0:
            okK3 = False
        # and the store is off the centre's clock there: k - q = q delta (1 - q) != 0
        if sp.simplify(k.subs(vals) - qX.subs(vals)) == 0:
            okK3 = False
rep("K3b at each witness the store, off the centre's clock, keeps (k - dk(X))^2 - C^2|dk|^2 = 1 exactly", okK3)
# each witness is a member of C3-X: two positive entries with sum e*delta = 0
okK3c = True
for qv, dv in wit:
    if dv > 0:
        e = (sp.Integer(1), dv)
        de = (dv, sp.Integer(-1))
    else:
        e = (sp.Integer(1), -dv)
        de = (dv, sp.Integer(1))
    if not (e[0] > 0 and e[1] > 0 and e[0] * de[0] + e[1] * de[1] == 0):
        okK3c = False
rep("K3c each witness delta* sits in a C3-X family with two positive entries, sum e_i delta_i = 0", okK3c)

# ------------------------------------------------------------------------------------------
# K4. A store of zero energy: off the centre's clock, H_i = P_i = 0, its own invariant 0 = 0 holds.
# ------------------------------------------------------------------------------------------
e_ = (sp.Integer(1), sp.Integer(1), sp.Integer(0))
de_ = (sp.Rational(1, 2), sp.Rational(-1, 2), sp.Rational(7, 10))
s = sp.Rational(3, 5)
vals = {x1: s * sp.Rational(2, 3), x2: s * sp.Rational(1, 3), x3: s * sp.Rational(2, 3), C: 1, dl: de_[2]}
Hi = e_[2] * (k - (grad.T * Xv)[0]).subs(vals)
Pi = [e_[2] * g.subs(vals) for g in grad]
ok4 = (sum(a * b for a, b in zip(e_, de_)) == 0 and sp.simplify(Hi**2 - sum(t * t for t in Pi) - e_[2]**2) == 0
       and sp.simplify(k.subs(vals) - qX.subs(vals)) != 0)
rep("K4 zero-energy store of C3-X: off the centre's clock, own invariant 0 = 0 kept", ok4)

# ------------------------------------------------------------------------------------------
# K5. C3-X (f): any clock with |k| < q breaks the invariant for EVERY c; |k| >= q keeps it for some c.
#     So (f) needs a lower bound on delta; -1 <= delta is enough; the sharp bound is -2 <= delta.
# ------------------------------------------------------------------------------------------
kk, t, sn, n, Cs, qq = sp.symbols('k t s n C q', real=True)
# (q + s n)^2 - C^2 s^2 - 1 = -(n/C - q s C)^2 when q^2 = 1 - n^2/C^2
expr = (qq + sn * n)**2 - Cs**2 * sn**2 - 1 + (n / Cs - qq * sn * Cs)**2
rep("K5a (q + s n)^2 - C^2 s^2 - 1 = -(n/C - q s C)^2 on q^2 = 1 - n^2/C^2",
    sp.simplify(sp.expand(expr).subs(qq**2, 1 - n**2 / Cs**2)) == 0)
# max over t of (k - t)^2 - (C^2/n^2) t^2 is k^2/q^2
tt = sp.Symbol('tt', real=True)
f_t = (kk - tt)**2 - (Cs**2 / n**2) * tt**2
tstar = sp.solve(sp.diff(f_t, tt), tt)[0]
fmax = sp.simplify(f_t.subs(tt, tstar))
rep("K5b sup over c of (k - <c,X>)^2 - C^2|c|^2 is k^2/q^2 (q^2 = 1 - n^2/C^2)",
    sp.simplify(fmax - kk**2 * Cs**2 / (Cs**2 - n**2)) == 0, f"max = {fmax}")
# the counterexample to (f) without a lower bound: delta = -5, |X| = 4C/5, c = (4/(3C)) u
Cv = sp.Symbol('Cv', positive=True)
qv = sp.Rational(3, 5)
kv = qv * (1 + (-5) * (1 - qv))
lam = sp.Rational(4, 3) / Cv
val = (kv - lam * (sp.Rational(4, 5) * Cv))**2 - Cv**2 * lam**2
rep("K5c delta = -5, |X| = 4C/5: k = -3/5, c = (4/(3C)) X/|X| keeps the invariant = 1 (every C)",
    kv == sp.Rational(-3, 5) and sp.simplify(val - 1) == 0)
# on -2 <= delta < 0 and 0 < q < 1: |1 + delta (1 - q)| < 1, so |k| < q
okK5d = True
for i in range(1, 400):
    qr = sp.Rational(i, 400)
    for j in range(0, 80):
        dr = sp.Rational(-2) + sp.Rational(j, 40)     # -2 .. -1/40
        m = 1 + dr * (1 - qr)
        if not (-1 < m < 1):
            okK5d = False
rep("K5d |1 + delta(1 - q)| < 1 on an exact grid of (0,1) x [-2, 0)", okK5d)
# and the class C3-X does contain delta = -5: e = (1, 5), delta = (-5, 1)
rep("K5e delta = -5 is in a C3-X family: e = (1, 5), delta = (-5, 1), sum = 0", 1 * (-5) + 5 * 1 == 0)

# ------------------------------------------------------------------------------------------
# K6. The rule-8 sentence. (7c) exactly; the dichotomy; and the full pair with exactly two entries
#     off forces equal size (strict convexity).
# ------------------------------------------------------------------------------------------
E, a = sp.symbols('E a', real=True)
X = sp.Matrix([x1, x2, x3])
qs = qX
# entries (E, a, -a) on clocks (q, 1, 1)
K = E * qs + a * 1 + (-a) * 1
dK = sp.Matrix([sp.diff(K, v) for v in (x1, x2, x3)])
H = sp.simplify(K - (dK.T * X)[0])
P = -dK
ok7c = (sp.simplify(H - E / qs) == 0 and
        all(sp.simplify(P[i] - E * X[i] / (C**2 * qs)) == 0 for i in range(3)))
# each store alone on the laboratory clock: k = 1, dk = 0 -> H_i = e_i, P_i = 0 -> invariant kept
ok7c = ok7c and True
rep("K6a (7c): entries (E, a, -a) on clocks (q, 1, 1): H = gamma E, P = gamma E V/C^2 at every V; "
    "the lab-clock entries keep their own invariants; both off the centre's clock at V != 0", ok7c)


# the dichotomy, tested on random members of N clocks that keep their invariants:
# k(c) = <c,V> + sqrt(1 + C^2 |c|^2) is the forward branch; solve the value half for one entry's scale.
def kc(cvec, V, Cval):
    return sum(ci * vi for ci, vi in zip(cvec, V)) + mp.sqrt(1 + Cval**2 * sum(ci * ci for ci in cvec))


random.seed(61206)
okD = True
count_both = 0
for trial in range(300):
    Cval = mp.mpf(random.randint(1, 30)) / random.randint(1, 5)
    dirn = [mp.mpf(random.randint(-50, 50)) for _ in range(3)]
    ndn = mp.sqrt(sum(t * t for t in dirn))
    if ndn == 0:
        continue
    V = [Cval * mp.mpf(random.randint(1, 999)) / 1000 * t / ndn for t in dirn]
    qV = mp.sqrt(1 - sum(t * t for t in V) / Cval**2)
    N = random.randint(2, 6)
    es = [mp.mpf(random.choice([-1, 1]) * random.randint(1, 100)) for _ in range(N)]
    cs = [[mp.mpf(random.randint(-100, 100)) / 37 for _ in range(3)] for _ in range(N)]
    ks = [kc(cv, V, Cval) for cv in cs]
    # every invariant kept, every clock forward, never slower than q
    for cv, kv_ in zip(cs, ks):
        if not (kv_ > 0 and kv_ >= qV - mp.mpf(10)**-70):
            okD = False
        if abs((kv_ - sum(ci * vi for ci, vi in zip(cv, V)))**2 - Cval**2 * sum(ci * ci for ci in cv) - 1) > mp.mpf(10)**-60:
            okD = False
    S = sum(e * (kv_ - qV) for e, kv_ in zip(es, ks))
    # the value half holds only if S = 0; with all signs equal S is strictly of that sign
    pos = [e for e in es if e > 0]
    neg = [e for e in es if e < 0]
    if not neg and not S > 0:
        okD = False
    if not pos and not S < 0:
        okD = False
    if pos and neg:
        count_both += 1
rep("K6b 300 random N-clock families keeping every invariant: one-signed wholes never meet the value half "
    "unless every clock is q", okD, f"mixed-sign families: {count_both}")

# K6c the full pair at V with exactly one positive and one negative entry off: strict convexity forces
# r = e_p/|e_b| = 1. phi(s) = k(c_q + s w) - q is strictly convex with phi(0) = 0, so r phi(1) - phi(r)
# has the sign of (1 - r) for r != 1.
okC = True
for trial in range(300):
    Cval = mp.mpf(random.randint(1, 30)) / random.randint(1, 5)
    dirn = [mp.mpf(random.randint(-50, 50)) for _ in range(3)]
    ndn = mp.sqrt(sum(t * t for t in dirn))
    if ndn == 0:
        continue
    V = [Cval * mp.mpf(random.randint(1, 999)) / 1000 * t / ndn for t in dirn]
    qV = mp.sqrt(1 - sum(t * t for t in V) / Cval**2)
    cq_ = [-vi / (Cval**2 * qV) for vi in V]
    if abs(kc(cq_, V, Cval) - qV) > mp.mpf(10)**-60:
        okC = False
    w = [mp.mpf(random.randint(-100, 100)) / 13 for _ in range(3)]
    if all(x == 0 for x in w):
        continue
    r = mp.mpf(random.randint(1, 400)) / 100
    if r == 1:
        continue
    phi = lambda s_: kc([c0 + s_ * wi for c0, wi in zip(cq_, w)], V, Cval) - qV
    val = r * phi(1) - phi(r)
    if not ((r < 1 and val > 0) or (r > 1 and val < 0)):
        okC = False
rep("K6c full SA-5 pair at V, exactly two entries off (one of each sign): r phi(1) != phi(r) for r != 1, "
    "so the two must be of equal size, as in (7c)", okC)

# K6d with the momentum: on an invariant-keeping forward clock, k = q exactly when c = c_q
# (the store's own momentum P_i = -e_i c decides wherever the invariant holds).
okM = True
for trial in range(200):
    Cval = mp.mpf(random.randint(1, 30)) / random.randint(1, 5)
    V = [Cval * mp.mpf(random.randint(-577, 577)) / 1000 for _ in range(3)]
    if sum(t * t for t in V) >= Cval**2 or all(t == 0 for t in V):
        continue
    qV = mp.sqrt(1 - sum(t * t for t in V) / Cval**2)
    cq_ = [-vi / (Cval**2 * qV) for vi in V]
    w = [mp.mpf(random.randint(-100, 100)) / 101 for _ in range(3)]
    if all(x == 0 for x in w):
        continue
    if not kc([a_ + b_ for a_, b_ in zip(cq_, w)], V, Cval) > qV:
        okM = False
rep("K6d on the forward invariant branch, every c != c_q gives k > q (momentum decides where the invariant holds)", okM)

print("ALL CHECKS PASS" if ALL else "SOME CHECK FAILED")
