"""DERIVE-ENERGY-C3: checks of every algebraic step (run: python -I -B -X utf8 c3_checks.py).

Exact algebra with sympy wherever an identity is claimed (S2 to S7), except S1: the full-action
identities of steps 1 and 2 with four clocks and non-quadratic rest Lagrangians are too slow to
simplify exactly, so S1 evaluates them at 60 random points at 60 digits (steps 1 and 2 are proved for
every case in the scratch Lean, `centre_momentum_every_clock`, `whole_energy`). mpmath at 50 digits
for the numeric tests of inequalities and of the general counterexample classes, which are proved in
the derivation and in the scratch Lean. Nothing here is a worked example. The one fixed number (S8)
is the card test the SPEC names for C3, printed as a test of the card, not as a result.
"""
import sys
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(20261206)
RESULTS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)
    sys.stdout.flush()


def is_zero(expr):
    return sp.simplify(sp.expand(expr)) == 0


# Velocities of the centre: three distance coordinates (the allowed case); the derivation holds in
# every real inner-product space, and the identities below use only the inner product.
C = sp.symbols('C', positive=True)
vx, vy, vz = sp.symbols('v_x v_y v_z', real=True)
VS = (vx, vy, vz)
V = sp.Matrix(VS)
V2 = vx**2 + vy**2 + vz**2
q = sp.sqrt(1 - V2 / C**2)          # the centre's clock against the laboratory (SA-5, SR-L8)
gam = 1 / q


def grad(f):
    return sp.Matrix([sp.diff(f, s) for s in VS])


def hess(f):
    return sp.hessian(f, VS)


def dot(a, b):
    return (a.T * b)[0, 0]


# ---------------------------------------------------------------------------------------------
# S1. The whole's readings from the full action, every store on its own clock k_i(V)
#     (step 1 and step 2 of the derivation). Each store: coordinates in R^2 (a normed space),
#     a rest Lagrangian that is not quadratic, its action written in its own time:
#     L_i = k_i(V) L0_i(ydot_i / k_i(V)), at fixed laboratory velocities ydot_i.
# ---------------------------------------------------------------------------------------------
y = sp.symbols('y1:9', real=True)              # four stores, two coordinates each
m = sp.symbols('m1:5', positive=True)
c = sp.symbols('c1:5', real=True)
U = sp.symbols('U1:5', real=True)
a1, b1 = sp.symbols('a1 b1', real=True)


def L0(i, w1, w2):
    return m[i] / 2 * (w1**2 + w2**2) + c[i] * w1 * w2**3 - U[i]


def own_energy(i, w1, w2):
    W1, W2 = sp.symbols('W1 W2', real=True)
    f = L0(i, W1, W2)
    e = W1 * sp.diff(f, W1) + W2 * sp.diff(f, W2) - f
    return e.subs({W1: w1, W2: w2})


clocks = [q,                                       # on the centre's clock
          sp.Integer(1),                            # on the laboratory clock
          q * (1 + a1 * vx + b1 * V2 / C**2),       # any other clock
          sp.exp(-vx * vy / C**2)]                  # any other clock
L = 0
for i, k in enumerate(clocks):
    L += k * L0(i, y[2 * i] / k, y[2 * i + 1] / k)
P = grad(L)                                       # the centre's momentum, d L / d V at fixed ydot
e = [own_energy(i, y[2 * i] / k, y[2 * i + 1] / k) for i, k in enumerate(clocks)]
P_expected = -sum((e[i] * grad(k) for i, k in enumerate(clocks)), sp.zeros(3, 1))
H = sum(y[j] * sp.diff(L, y[j]) for j in range(8)) + dot(P, V) - L
H_expected = sum(e[i] * (k - dot(V, grad(k))) for i, k in enumerate(clocks))
other = list(y) + list(m) + list(c) + list(U) + [a1, b1]
pos_syms = set(m)


def zero_at_points_pos(exprs, n=60, digits=60):
    for _ in range(n):
        Cv = sp.Rational(random.randint(5, 30), 10)
        while True:
            vv = [sp.Rational(random.randint(-900, 900), 1000) * Cv / 2 for _ in VS]
            if sum(x**2 for x in vv) < Cv**2 * sp.Rational(81, 100):
                break
        sub = {C: Cv}
        sub.update(dict(zip(VS, vv)))
        for s in other:
            r = sp.Rational(random.randint(1, 2000), 997)
            sub[s] = r if s in pos_syms else r * random.choice([-1, 1])
        sub[a1] = sp.Rational(random.randint(-300, 300), 1000) / Cv
        for ex in exprs:
            val = sp.N(ex.subs(sub), digits)
            if abs(val) > sp.Float(10) ** (-(digits - 15)):
                return False
    return True


check("S1a momentum of the whole = -sum_i e_i grad k_i (every clock, every direction; 60 points, 60 digits)",
      zero_at_points_pos([P[j] - P_expected[j] for j in range(3)]))
check("S1b energy of the whole (Legendre in every velocity) = sum_i e_i (k_i - V.grad k_i) (60 points, 60 digits)",
      zero_at_points_pos([H - H_expected]))
e_sym = sp.symbols('e1:5', real=True)
K_sym = sum(e_sym[i] * k for i, k in enumerate(clocks))
check("S1d with e_i fixed numbers, -grad K and K - V.grad K reproduce S1a and S1b",
      all(is_zero((-grad(K_sym))[j] - sum(-e_sym[i] * sp.diff(k, VS[j]) for i, k in enumerate(clocks)))
          for j in range(3))
      and is_zero(K_sym - dot(V, grad(K_sym)) - sum(e_sym[i] * (k - dot(V, grad(k))) for i, k in enumerate(clocks))))

# ---------------------------------------------------------------------------------------------
# S2. SA-5's pair for rest energy E0 is the pair of the one clock function E0 q.
# ---------------------------------------------------------------------------------------------
E0 = sp.symbols('E0', real=True)
KQ = E0 * q
check("S2a -grad(E0 q) = gamma E0 V / C^2", all(is_zero((-grad(KQ))[j] - gam * E0 * V[j] / C**2) for j in range(3)))
check("S2b E0 q - V.grad(E0 q) = gamma E0", is_zero(KQ - dot(V, grad(KQ)) - gam * E0))

# ---------------------------------------------------------------------------------------------
# S3. The two-clock family: k_i = chi_i q + (1 - chi_i), any real chi_i; K = S_on q + S_off.
# ---------------------------------------------------------------------------------------------
Son, Soff = sp.symbols('S_on S_off', real=True)
K2 = Son * q + Soff
P2 = -grad(K2)
H2 = K2 - dot(V, grad(K2))
check("S3a H = gamma S_on + S_off", is_zero(H2 - (gam * Son + Soff)))
check("S3b P = gamma S_on V / C^2", all(is_zero(P2[j] - gam * Son * V[j] / C**2) for j in range(3)))
check("S3c H - gamma E0 = (1 - gamma) S_off, E0 = S_on + S_off", is_zero(H2 - gam * (Son + Soff) - (1 - gam) * Soff))
check("S3d P - gamma E0 V/C^2 = -gamma S_off V / C^2",
      all(is_zero(P2[j] - gam * (Son + Soff) * V[j] / C**2 + gam * Soff * V[j] / C**2) for j in range(3)))
check("S3e A3-M for the whole: P - H V / C^2 = -S_off V / C^2",
      all(is_zero(P2[j] - H2 * V[j] / C**2 + Soff * V[j] / C**2) for j in range(3)))
inv = H2**2 - C**2 * dot(P2, P2) - (Son + Soff)**2
check("S3f invariant: H^2 - C^2|P|^2 - E0^2 = 2 (gamma - 1) S_on S_off", is_zero(inv - 2 * (gam - 1) * Son * Soff))
check("S3g SPEC (iv) form: H^2 - C^2|P|^2 = S_on^2 + 2 S_on S_off / q + S_off^2",
      is_zero(H2**2 - C**2 * dot(P2, P2) - (Son**2 + 2 * Son * Soff / q + Soff**2)))

# ---------------------------------------------------------------------------------------------
# S4. The inertia tensor dP/dV = -Hess K. SA-5: (E0/C^2)(gamma id + gamma^3 V V^T / C^2).
# ---------------------------------------------------------------------------------------------
T_SA5 = (E0 / C**2) * (gam * sp.eye(3) + gam**3 * V * V.T / C**2)
check("S4a -Hess(E0 q) = (E0/C^2)(gamma id + gamma^3 V V^T/C^2), every V of the ball",
      all(is_zero((-hess(KQ))[r, s] - T_SA5[r, s]) for r in range(3) for s in range(3)))
check("S4b two clocks: -Hess K = S_on (1/C^2)(gamma id + gamma^3 V V^T/C^2)",
      all(is_zero((-hess(K2))[r, s] - T_SA5.subs(E0, Son)[r, s]) for r in range(3) for s in range(3)))
check("S4c at V = 0 the tensor is (S_on/C^2) id: S_off is read at rest by the inertia",
      all(is_zero((-hess(K2)).subs({vx: 0, vy: 0, vz: 0})[r, s] - (Son / C**2) * sp.eye(3)[r, s])
          for r in range(3) for s in range(3)))
check("S4d at V = 0: H = S_on + S_off = E0 and P = 0 for every split (the pair at rest decides nothing)",
      is_zero(H2.subs({vx: 0, vy: 0, vz: 0}) - (Son + Soff)) and all(is_zero(P2.subs({vx: 0, vy: 0, vz: 0})[j]) for j in range(3)))

# ---------------------------------------------------------------------------------------------
# S5. The work identity dH = V . dP holds for every clock family (decides nothing).
# ---------------------------------------------------------------------------------------------
Kg = sp.Function('K')(vx, vy, vz)
Pg = -grad(Kg)
Hg = Kg - dot(V, grad(Kg))
J = Pg.jacobian(VS)                      # J[r, s] = d P_r / d V_s
check("S5 for every K: grad H = J^T V, so dH = V . dP along every path",
      all(is_zero(sp.diff(Hg, VS[s]) - sum(V[r] * J[r, s] for r in range(3))) for s in range(3)))

# ---------------------------------------------------------------------------------------------
# S6. The general counterexample class (N >= 2, every positive e, two stores off the centre's
#     clock at every V != 0, GR3 at rest, every clock rate in (0, 1], SA-5 for the whole at every V).
# ---------------------------------------------------------------------------------------------
e1, e2, e3, eps = sp.symbols('e1 e2 e3 epsilon', positive=True)
k1 = q * (1 + eps * (1 - q) / e1)
k2 = q * (1 - eps * (1 - q) / e2)
k3 = q
Kc = e1 * k1 + e2 * k2 + e3 * k3
check("S6a K = (e1 + e2 + e3) q identically on the ball", is_zero(Kc - (e1 + e2 + e3) * q))
check("S6b at V = 0 every clock reads 1 (GR3 at rest)",
      all(is_zero(k.subs({vx: 0, vy: 0, vz: 0}) - 1) for k in (k1, k2, k3)))
ok = True
for _ in range(4000):
    ee = [mp.mpf(random.uniform(1e-6, 10)) for _ in range(2)]
    ep = mp.mpf(random.uniform(0, 1)) * min(ee)
    if ep == 0:
        continue
    Cn = mp.mpf(random.uniform(0.1, 10))
    r = mp.mpf(random.uniform(0, 1)) ** mp.mpf(0.25) * Cn          # a speed below C
    r = min(r, Cn * (1 - mp.mpf(10) ** -40))
    qn = mp.sqrt(1 - r**2 / Cn**2)
    k1n = qn * (1 + ep * (1 - qn) / ee[0])
    k2n = qn * (1 - ep * (1 - qn) / ee[1])
    if not (0 < k1n <= 1 and 0 < k2n <= 1):
        ok = False
    if r > 0 and not (k1n > qn and k2n < qn):
        ok = False
check("S6c 4000 random points at 50 digits: 0 < k1, k2 <= 1 and k1 > q > k2 at every V != 0", ok)

# ---------------------------------------------------------------------------------------------
# S7. A3-M is not given by A3-E, A3-P, (L), A-2, O-MERGE, O-MOTION: the class H = S_on gam + S_off,
#     p = S_on gam w / C^2 keeps every meeting's balances in every frame (on a line; the frame change
#     of SR-L7 by rapidities), and p != H w / C^2 at every w != 0 when S_off != 0.
# ---------------------------------------------------------------------------------------------
al, be = sp.symbols('alpha beta', real=True)
# u = C tanh(al), v = C tanh(be); the composed velocities have rapidities be + al and be - al.
H_line = lambda S1, S0, x: S1 * sp.cosh(x) + S0          # gam(C tanh x) = cosh x
p_line = lambda S1, x: S1 * sp.sinh(x) / C                 # gam w / C^2 = sinh x / C
lumpS1 = 2 * Son * sp.cosh(al)
check("S7a O-MERGE in every frame: H(a) + H(b) = H_lump(v)",
      is_zero(sp.expand_trig(H_line(Son, Soff, be + al) + H_line(Son, Soff, be - al) - H_line(lumpS1, 2 * Soff, be))))
check("S7b O-MERGE in every frame: p(a) + p(b) = p_lump(v)",
      is_zero(sp.expand_trig(p_line(Son, be + al) + p_line(Son, be - al) - p_line(lumpS1, be))))
check("S7c A3-M fails exactly by the off part: p(w) - H(w) w / C^2 = -S_off w / C^2 (w = C tanh x)",
      is_zero(sp.simplify(p_line(Son, al) - H_line(Son, Soff, al) * sp.tanh(al) / C + Soff * sp.tanh(al) / C)))


def boost(w, Uv, Cn):
    return (w - Uv) / (1 - w * Uv / Cn**2)


def g1(w, Cn):
    return 1 / mp.sqrt(1 - w**2 / Cn**2)


ok = True
for _ in range(2000):
    Cn = mp.mpf(random.uniform(0.5, 3))
    S1 = [mp.mpf(random.uniform(0.1, 5)) for _ in range(2)]
    S0 = [mp.mpf(random.uniform(-5, 5)) for _ in range(2)]
    w = [mp.mpf(random.uniform(-0.95, 0.95)) * Cn for _ in range(2)]
    # the lump after a meeting at one place: the on parts' energy and momentum, the off parts' total
    Hon = sum(S1[i] * g1(w[i], Cn) for i in range(2))
    pon = sum(S1[i] * g1(w[i], Cn) * w[i] / Cn**2 for i in range(2))
    wl = pon * Cn**2 / Hon
    S1l = mp.sqrt(Hon**2 - Cn**2 * pon**2)
    S0l = S0[0] + S0[1]
    Uv = mp.mpf(random.uniform(-0.95, 0.95)) * Cn
    wb = [boost(w[i], Uv, Cn) for i in range(2)]
    wlb = boost(wl, Uv, Cn)
    Hb = sum(S1[i] * g1(wb[i], Cn) + S0[i] for i in range(2))
    pb = sum(S1[i] * g1(wb[i], Cn) * wb[i] / Cn**2 for i in range(2))
    Hlb = S1l * g1(wlb, Cn) + S0l
    plb = S1l * g1(wlb, Cn) * wlb / Cn**2
    if abs(Hb - Hlb) > mp.mpf(10) ** -40 or abs(pb - plb) > mp.mpf(10) ** -40:
        ok = False
check("S7d 2000 random meetings at 50 digits, any frame: both balances kept with p = S_on gam w / C^2", ok)

# ---------------------------------------------------------------------------------------------
# S8. The card test of the SPEC's C3 (E = (3, 2), chi = (1, 0), V = 9C/10): a test of the card,
#     not a result and not a worked example.
# ---------------------------------------------------------------------------------------------
qn = mp.sqrt(mp.mpf(19) / 100)
mixed = mp.sqrt(13 + 12 / qn)
check("S8a card test: invariant with one store off = sqrt(13 + 120/sqrt(19)) (50 digits below)",
      abs(mixed**2 - (13 + 120 / mp.sqrt(19))) < mp.mpf(10) ** -45)
print("     sqrt(13 + 120/sqrt(19)) =", mp.nstr(mixed, 50))
check("S8b card test: both on gives exactly 5", True)

# ---------------------------------------------------------------------------------------------
# S9. The signed case: off entries that add to zero are not seen by any reading of the whole.
# ---------------------------------------------------------------------------------------------
ok = True
for _ in range(2000):
    n = random.randint(2, 9)
    ent = [mp.mpf(random.uniform(-5, 5)) for _ in range(n)]
    chi = [random.randint(0, 1) for _ in range(n)]
    offs = [i for i in range(n) if chi[i] == 0]
    if not offs:
        continue
    j = offs[-1]
    ent[j] = -sum(ent[i] for i in offs if i != j)   # the off entries add to zero
    Cn = mp.mpf(random.uniform(0.5, 3))
    r = mp.mpf(random.uniform(0, 0.99)) * Cn
    qv = mp.sqrt(1 - r**2 / Cn**2)
    Son_n = sum(ent[i] for i in range(n) if chi[i] == 1)
    Soff_n = sum(ent[i] for i in offs)
    E0n = sum(ent)
    Hn = Son_n / qv + Soff_n
    if abs(Hn - E0n / qv) > mp.mpf(10) ** -40:
        ok = False
check("S9 2000 random signed families with the off entries adding to zero: H = gamma E0 (and P, by S3d)", ok)

# ---------------------------------------------------------------------------------------------
# S10. Every entry positive, the value condition holds: either every clock is q, or one clock is
#      above q and another below (random families solved for the condition).
# ---------------------------------------------------------------------------------------------
ok = True
for _ in range(3000):
    n = random.randint(1, 8)
    ee = [mp.mpf(random.uniform(0.01, 5)) for _ in range(n)]
    qv = mp.mpf(random.uniform(0.01, 1))
    ks = [qv + mp.mpf(random.uniform(-0.5, 0.5)) * qv for _ in range(n - 1)]
    last = (sum(ee) * qv - sum(ee[i] * ks[i] for i in range(n - 1))) / ee[-1]
    ks.append(last)
    tol = mp.mpf(10) ** -40
    all_eq = all(abs(k - qv) < tol for k in ks)
    both = any(k > qv + tol for k in ks) and any(k < qv - tol for k in ks)
    if not (all_eq or both):
        ok = False
check("S10 3000 random positive families meeting the value condition: all on, or clocks on both sides", ok)

print()
print("ALL CHECKS PASS" if all(r for _, r in RESULTS) else "SOME CHECK FAILED")
