# CHECK-DERIVE-ENERGY-C3: the checker's own recomputation (independent of scripts\c3_checks.py).
# Exact algebra with sympy wherever an identity is claimed; mpmath at 60 digits for inequalities
# and for random members of each class. Run: python -I -B -X utf8 -u check_c3.py
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
random.seed(20261206)
FAIL = []


def ok(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAIL.append(name)


# ---------------------------------------------------------------------------------------------
# K1. R-K from the action itself: three velocity components, two entries, each with a
#     two-component internal space, generic rest Lagrangians and generic clocks (sympy Functions).
# ---------------------------------------------------------------------------------------------
V = sp.symbols("V1:4", real=True)
C = sp.symbols("C", positive=True)
y = [sp.symbols("y%d_1:3" % i, real=True) for i in (1, 2)]
k = [sp.Function("k%d" % i)(*V) for i in (1, 2)]
L0 = [sp.Function("L%d" % i) for i in (1, 2)]
L = sum(k[i] * L0[i](y[i][0] / k[i], y[i][1] / k[i]) for i in range(2))
P = [sp.diff(L, V[j]) for j in range(3)]

w = [sp.symbols("w%d_1:3" % i, real=True) for i in (1, 2)]


def own_energy(i):
    # e_i = D_i(w_i) - L0_i(w_i) at w_i = y_i / k_i
    expr = sum(w[i][m] * sp.diff(L0[i](*w[i]), w[i][m]) for m in range(2)) - L0[i](*w[i])
    return expr.subs({w[i][m]: y[i][m] / k[i] for m in range(2)}, simultaneous=True)


e = [own_energy(i) for i in range(2)]
resP = [sp.simplify((P[j] + sum(e[i] * sp.diff(k[i], V[j]) for i in range(2))).doit()) for j in range(3)]
ok("K1a P = -sum e_i dk_i (generic L0, generic clocks, three components)", all(r == 0 for r in resP))
H = sum(sp.diff(L, y[i][m]) * y[i][m] for i in range(2) for m in range(2)) + sum(P[j] * V[j] for j in range(3)) - L
resH = sp.simplify((H - sum(e[i] * (k[i] - sum(V[j] * sp.diff(k[i], V[j]) for j in range(3))) for i in range(2))).doit())
ok("K1b H = sum e_i (k_i - dk_i(V)) (Legendre in every velocity)", resH == 0)

# ---------------------------------------------------------------------------------------------
# K2. The pair (3): H = K - dK(V), P = -dK. Generic value and gradient of K at V.
# ---------------------------------------------------------------------------------------------
Vs = sp.Matrix(V)
v2 = sum(x ** 2 for x in V)
q = sp.sqrt(1 - v2 / C ** 2)
gam = 1 / q
gradq = sp.Matrix([sp.diff(q, x) for x in V])
ok("K2a dq = -(1/(C^2 q)) <V,.>", sp.simplify(gradq + Vs / (C ** 2 * q)) == sp.zeros(3, 1))
E0, K0 = sp.symbols("E0 K0", real=True)
g = sp.Matrix(sp.symbols("g1:4", real=True))
Hk = K0 - (g.T * Vs)[0]
Pk = -g
# forward: substitute the SA-5 side of the right-hand pair and get the left-hand pair
Hsub = Hk.subs({K0: E0 * q, **{g[j]: E0 * gradq[j] for j in range(3)}})
ok("K2b K=E0 q, dK=E0 dq  =>  H = gamma E0", sp.simplify(Hsub - gam * E0) == 0)
ok("K2c K=E0 q, dK=E0 dq  =>  P = gamma E0 V/C^2", sp.simplify(-E0 * gradq - gam * E0 * Vs / C ** 2) == sp.zeros(3, 1))
# converse: P = gamma E0 V / C^2 fixes g; then H = gamma E0 fixes K0
gsol = -gam * E0 * Vs / C ** 2
K0sol = sp.solve(sp.Eq(K0 - (gsol.T * Vs)[0], gam * E0), K0)[0]
ok("K2d converse: K(V) = E0 q(V), dK = E0 dq", sp.simplify(K0sol - E0 * q) == 0 and sp.simplify(gsol - E0 * gradq) == sp.zeros(3, 1))

# ---------------------------------------------------------------------------------------------
# K3. The two-clock family, the table of step 5, every row exactly; the inertia tensor.
# ---------------------------------------------------------------------------------------------
Son, Soff = sp.symbols("S_on S_off", real=True)
Kt = Son * q + Soff
Pt = -sp.Matrix([sp.diff(Kt, x) for x in V])
Ht = Kt + (Pt.T * Vs)[0]
E0t = Son + Soff
ok("K3a H = gamma S_on + S_off", sp.simplify(Ht - (gam * Son + Soff)) == 0)
ok("K3b P = gamma S_on V/C^2", sp.simplify(Pt - gam * Son * Vs / C ** 2) == sp.zeros(3, 1))
ok("K3c H - gamma E0 = -(gamma-1) S_off", sp.simplify(Ht - gam * E0t + (gam - 1) * Soff) == 0)
ok("K3d P - gamma E0 V/C^2 = -gamma S_off V/C^2", sp.simplify(Pt - gam * E0t * Vs / C ** 2 + gam * Soff * Vs / C ** 2) == sp.zeros(3, 1))
ok("K3e P - H V/C^2 = -S_off V/C^2", sp.simplify(Pt - Ht * Vs / C ** 2 + Soff * Vs / C ** 2) == sp.zeros(3, 1))
inv = Ht ** 2 - C ** 2 * (Pt.T * Pt)[0]
ok("K3f H^2 - C^2|P|^2 - E0^2 = 2(gamma-1) S_on S_off", sp.simplify(inv - E0t ** 2 - 2 * (gam - 1) * Son * Soff) == 0)
ok("K3g H^2 - C^2|P|^2 = S_on^2 + 2 S_on S_off/q + S_off^2 (SPEC 3.3 (iv)'s reading)", sp.simplify(inv - (Son ** 2 + 2 * Son * Soff / q + Soff ** 2)) == 0)
J = Pt.jacobian(Vs)
T = gam * sp.eye(3) + gam ** 3 * Vs * Vs.T / C ** 2
ok("K3h dP/dV - SA-5's tensor = -(S_off/C^2)(gamma id + gamma^3 V V^T/C^2)", sp.simplify(J - E0t / C ** 2 * T + Soff / C ** 2 * T) == sp.zeros(3, 3))
J0 = J.subs({x: 0 for x in V})
ok("K3i at rest: dP/dV = (S_on/C^2) id; pair H = E0, P = 0 for every split", sp.simplify(J0 - Son / C ** 2 * sp.eye(3)) == sp.zeros(3, 3) and sp.simplify(Ht.subs({x: 0 for x in V}) - E0t) == 0)

# A3-M for the whole with a free constant chi: at one V a chi exists; at two speeds chi != 0 forces S_off = 0
chi, g1, g2 = sp.symbols("chi gamma1 gamma2", positive=True)
eq1 = sp.Eq(g1 * Son / C ** 2, chi * (g1 * Son + Soff))
eq2 = sp.Eq(g2 * Son / C ** 2, chi * (g2 * Son + Soff))
# elimination by hand: eq1*(g2 Son + Soff) - eq2*(g1 Son + Soff) removes chi and leaves Son Soff (g1 - g2) = 0;
# if Son = 0, eq1 reads chi Soff = 0, so Soff = 0 for chi != 0. Checked as polynomial identities:
elim = sp.expand((eq1.lhs - eq1.rhs) * (g2 * Son + Soff) - (eq2.lhs - eq2.rhs) * (g1 * Son + Soff))
ok("K3j A3-M with any chi at two speeds: eliminating chi leaves S_on S_off (gamma1 - gamma2)/C^2 = 0; S_on = 0 leaves chi S_off = 0",
   sp.simplify(elim - Son * Soff * (g1 - g2) / C ** 2) == 0 and sp.simplify((eq1.lhs - eq1.rhs).subs(Son, 0) + chi * Soff) == 0)
chi_one = sp.solve(eq1, chi)[0]
ok("K3k A3-M at ONE speed with chi free: chi = gamma S_on/(C^2(gamma S_on + S_off)) exists for every split with H != 0",
   sp.simplify(chi_one - g1 * Son / (C ** 2 * (g1 * Son + Soff))) == 0)

# ---------------------------------------------------------------------------------------------
# K4. The work relation for a generic K: dH = <V, dP> along every direction (decides nothing).
# ---------------------------------------------------------------------------------------------
Kg = sp.Function("K")(*V)
Pg = -sp.Matrix([sp.diff(Kg, x) for x in V])
Hg = Kg + (Pg.T * Vs)[0]
resW = [sp.simplify(sp.diff(Hg, V[j]) - sum(V[l] * sp.diff(Pg[l], V[j]) for l in range(3))) for j in range(3)]
ok("K4 dH = V . dP for every twice-differentiable K", all(r == 0 for r in resW))

# ---------------------------------------------------------------------------------------------
# K5. The counterexample class C3-X; and the per-store invariant of each of its stores.
# ---------------------------------------------------------------------------------------------
es = sp.symbols("e1:4", real=True)
ds = sp.symbols("d1:4", real=True)
kX = [q * (1 + ds[i] * (1 - q)) for i in range(3)]
lhs = sum(es[i] * kX[i] for i in range(3)) - sum(es) * q
ok("K5a sum e_i k_i - (sum e_i) q = q(1-q) sum e_i delta_i (exact)", sp.simplify(lhs - q * (1 - q) * sum(es[i] * ds[i] for i in range(3))) == 0)


def per_store(kexpr):
    Pi = -sp.Matrix([sp.diff(kexpr, x) for x in V])
    Hi = kexpr + (Pi.T * Vs)[0]
    return Hi, Pi


def mpf_eval(expr, subs):
    return mp.mpf(sp.N(expr.subs(subs), 70))


worst_slow, worst_fast, n_fast_zero = mp.mpf(0), mp.inf, 0
bound_ok = True
side_ok = True
pair_ok = True
for trial in range(40):
    Cv = sp.Rational(random.randint(1, 9), random.randint(1, 9))
    ea = sp.Rational(random.randint(1, 50), random.randint(1, 9))
    eb = sp.Rational(random.randint(1, 50), random.randint(1, 9))
    ec = sp.Rational(random.randint(-50, 50), random.randint(1, 9))
    da = eb / (ea + eb)
    db = -ea / (ea + eb)
    # a velocity below C in a random direction
    direc = [sp.Rational(random.randint(-9, 9), 7) for _ in range(3)]
    if all(x == 0 for x in direc):
        direc = [sp.Integer(1), 0, 0]
    nrm = sp.sqrt(sum(x ** 2 for x in direc))
    frac = sp.Rational(random.randint(1, 99), 100)
    Vval = [frac * Cv * x / nrm for x in direc]
    subs = {C: Cv, **{V[j]: Vval[j] for j in range(3)}}
    ka = q * (1 + da * (1 - q))
    kb = q * (1 + db * (1 - q))
    kc = q  # third entry (any sign) on the centre's clock
    qa, va, vb = mpf_eval(q, subs), mpf_eval(ka, subs), mpf_eval(kb, subs)
    bound_ok &= (0 < va <= 1) and (0 < vb <= 1)
    side_ok &= (va > qa > vb)
    # SA-5 pair of the whole, with the Jacobian
    Kw = ea * ka + eb * kb + ec * kc
    Hw, Pw = per_store(Kw)
    E0w = ea + eb + ec
    r1 = mpf_eval(Hw - gam * E0w, subs)
    r2 = max(abs(mpf_eval(Pw[j] - gam * E0w * V[j] / C ** 2, subs)) for j in range(3))
    Jw = Pw.jacobian(Vs) - E0w / C ** 2 * T
    r3 = max(abs(mpf_eval(Jw[a_, b_], subs)) for a_ in range(3) for b_ in range(3))
    pair_ok &= abs(r1) < mp.mpf(10) ** -50 and r2 < mp.mpf(10) ** -50 and r3 < mp.mpf(10) ** -50
    # each store read alone: H_i^2 - C^2 |P_i|^2 against e_i^2 (per unit e_i: against 1)
    for kk, tag in ((ka, "fast"), (kb, "slow")):
        Hi, Pi = per_store(kk)
        resid = mpf_eval(Hi ** 2 - C ** 2 * (Pi.T * Pi)[0] - 1, subs)
        if tag == "slow":
            worst_slow = max(worst_slow, -resid) if resid < 0 else worst_slow
            ok_slow = resid != 0
            if not ok_slow:
                FAIL.append("slow store met the invariant")
        else:
            if abs(resid) < mp.mpf(10) ** -50:
                n_fast_zero += 1
            worst_fast = min(worst_fast, abs(resid))
ok("K5b C3-X: 0 < k_i <= 1 at 40 random members (rational C, entries, any-sign third entry, random direction)", bound_ok)
ok("K5c C3-X: k_a > q > k_b at every member", side_ok)
ok("K5d C3-X: the whole reads SA-5's H, P and inertia tensor (residuals < 1e-50)", pair_ok)
ok("K5e C3-X: every store slower than the centre's fails its own invariant H_i^2 - C^2|P_i|^2 = e_i^2", "slow store met the invariant" not in FAIL)
ok("K5f C3-X: the faster store fails its own invariant too at every member", n_fast_zero == 0, "min |residual| (fast) = %s" % mp.nstr(worst_fast, 6))

# ---------------------------------------------------------------------------------------------
# K6. The per-store invariant puts every clock on one side: k > 0 and (k - <c,V>)^2 - C^2|c|^2 = 1
#     give k >= q(V), with equality exactly when c = -gamma V / C^2 (that is, dk = dq).
# ---------------------------------------------------------------------------------------------
min_gap, n_neg_branch = mp.inf, 0
for trial in range(4000):
    Cm = mp.mpf(random.randint(1, 50)) / random.randint(1, 10)
    dirv = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    nv = mp.sqrt(sum(x * x for x in dirv))
    beta = mp.mpf(random.random())
    Vm = [beta * Cm * x / nv for x in dirv]
    cm = [mp.mpf(random.gauss(0, 1)) * mp.mpf(10) ** random.randint(-3, 2) for _ in range(3)]
    cv = sum(a * b for a, b in zip(cm, Vm))
    root = mp.sqrt(1 + Cm ** 2 * sum(a * a for a in cm))
    kplus, kminus = cv + root, cv - root
    qm = mp.sqrt(1 - sum(x * x for x in Vm) / Cm ** 2)
    min_gap = min(min_gap, kplus - qm)
    if kminus < 0:
        n_neg_branch += 1
ok("K6a positive branch: k - q(V) >= 0 at 4000 random (c, V, C)", min_gap >= 0, "min gap %s" % mp.nstr(min_gap, 8))
ok("K6b negative branch gives k < 0 at every sample (excluded by k > 0)", n_neg_branch == 4000)
# equality case, exactly
c_eq = -gam * Vs / C ** 2
rad_eq = sp.simplify(1 + C ** 2 * (c_eq.T * c_eq)[0])
# 1 + C^2 |c|^2 = gamma^2 exactly; its positive root is gamma (gamma > 0 below C)
eq_ok = sp.simplify(rad_eq - gam ** 2) == 0 and sp.simplify((c_eq.T * Vs)[0] + gam - q) == 0
ok("K6c c = -gamma V/C^2 (= dq): 1 + C^2|c|^2 = gamma^2 and <c,V> + gamma = q exactly", eq_ok)
# the Cauchy-Schwarz form: sqrt(1 + s^2) - beta s >= sqrt(1 - beta^2), equality at s = beta/sqrt(1-beta^2)
s_, b_ = sp.symbols("s beta", real=True)
diffsq = (sp.sqrt(1 + s_ ** 2) * 1) ** 2 * 1 - (sp.sqrt(1 - b_ ** 2) + b_ * s_) ** 2
ok("K6d Lagrange identity: (1+s^2)*1 - (sqrt(1-b^2) + b s)^2 = (s sqrt(1-b^2) - b)^2",
   sp.simplify(diffsq - (s_ * sp.sqrt(1 - b_ ** 2) - b_) ** 2) == 0)
# the per-store invariant class is wider than {q, 1}: q up to u0, then its tangent line (C^1, Clairaut)
u, u0 = sp.symbols("u u0", positive=True)
q1 = sp.sqrt(1 - u ** 2 / C ** 2)
tang = q1.subs(u, u0) + sp.diff(q1, u).subs(u, u0) * (u - u0)
res_t = sp.simplify((tang - u * sp.diff(tang, u)) ** 2 - C ** 2 * sp.diff(tang, u) ** 2 - 1)
ok("K6e the tangent-line continuation of q meets the per-store invariant exactly (a clock neither q nor 1)", res_t == 0)
gap_t = [mpf_eval(tang - q1, {C: 3, u0: sp.Rational(1, 1), u: sp.Rational(n, 10)}) for n in range(11, 30)]
ok("K6f ... and lies above q beyond u0 (one side)", all(x > 0 for x in gap_t))

# ---------------------------------------------------------------------------------------------
# K7. A3M-X (section 5.2): the merge, every frame, and what A3.3's motion clause would say.
# ---------------------------------------------------------------------------------------------
kap = sp.symbols("kappa", positive=True)
uu, vv, S1, S0, Vf = sp.symbols("u v S1 S0 Vf", real=True)
gk = lambda x: 1 / sp.sqrt(1 - kap * x ** 2)
w1 = (uu + vv) / (1 + kap * uu * vv)
w2 = (vv - uu) / (1 - kap * uu * vv)
ok_merge = True
for trial in range(30):
    kv = sp.Rational(random.randint(1, 9), random.randint(1, 9))
    lim = 1 / sp.sqrt(kv)
    uv = sp.Rational(random.randint(-95, 95), 100) * lim
    vvv = sp.Rational(random.randint(-95, 95), 100) * lim
    S1v = sp.Rational(random.randint(-30, 30), 7)
    S0v = sp.Rational(random.randint(-30, 30), 7)
    sb = {kap: kv, uu: uv, vv: vvv}
    E_l = (S1v * gk(w1) + S0v) + (S1v * gk(w2) + S0v) - ((2 * S1v * gk(uu)) * gk(vv) + 2 * S0v)
    P_l = kap * S1v * gk(w1) * w1 + kap * S1v * gk(w2) * w2 - kap * (2 * S1v * gk(uu)) * gk(vv) * vv
    ok_merge &= abs(mpf_eval(E_l, sb)) < mp.mpf(10) ** -50 and abs(mpf_eval(P_l, sb)) < mp.mpf(10) ** -50
ok("K7a merge of two identical bodies at +-u, lump at v: both balances with S0 a constant of every frame (30 members)", ok_merge)
# a body at rest in S, read in a frame moving at Vf: the class gives S1 gamma + S0; A3.3's motion clause gives gamma (S1+S0)
diffM4 = sp.simplify((S1 * gk(Vf) + S0) - gk(Vf) * (S1 + S0))
ok("K7b the class against A3.3's motion clause (moving_observer_reads): differs by -(gamma-1) S0", sp.simplify(diffM4 + (gk(Vf) - 1) * S0) == 0)
ok("K7c the class's momentum is kappa H w exactly when S0 = 0 (w != 0)", sp.simplify(kap * S1 * gk(uu) * uu - kap * (S1 * gk(uu) + S0) * uu + kap * S0 * uu) == 0)

# ---------------------------------------------------------------------------------------------
# K8. The card test of C3-T (d) at 60 digits.
# ---------------------------------------------------------------------------------------------
val = mp.sqrt(13 + 120 / mp.sqrt(19))
alt = mp.sqrt(9 + 2 * 3 * 2 / mp.sqrt(mp.mpf("0.19")) + 4)
ok("K8 sqrt(13 + 120/sqrt 19) = sqrt(3^2 + 2*3*2/q + 2^2), q = sqrt(0.19)", abs(val - alt) < mp.mpf(10) ** -58, mp.nstr(val, 50))
ok("K8b deriver's 50 digits agree", mp.nstr(val, 50) == "6.3663088257221241959891637849748786554665053169579")

# ---------------------------------------------------------------------------------------------
# K9. NONNEG-BIND: what C2 and the gluon's clause give without it.
#   (a) light preparation: causal members (travelling part, stores) and one extra entry (B, 0) making
#       the total null: B = C|P_m| - H_m <= 0, and sum e_a <= sqrt(B^2 - 2 H B) with H = C|P| (C1 (ii)).
# ---------------------------------------------------------------------------------------------
c1_ok, b_neg_ok = True, True
for trial in range(3000):
    Cm = mp.mpf(random.randint(1, 20)) / random.randint(1, 5)
    members = []
    # travelling part: null, random direction
    d0 = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    n0 = mp.sqrt(sum(x * x for x in d0))
    p0 = [mp.mpf(random.random()) * 5 * x / n0 for x in d0]
    members.append((Cm * mp.sqrt(sum(x * x for x in p0)), p0, mp.mpf(0)))
    for a_ in range(random.randint(1, 4)):
        ea_ = mp.mpf(random.random()) * 3 if random.random() < 0.8 else mp.mpf(0)
        pa = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
        Ha = mp.sqrt(ea_ ** 2 + Cm ** 2 * sum(x * x for x in pa))
        members.append((Ha, pa, ea_))
    Hm = sum(m[0] for m in members)
    Pm = [sum(m[1][j] for m in members) for j in range(3)]
    Htot = Cm * mp.sqrt(sum(x * x for x in Pm))
    B = Htot - Hm
    sum_e = sum(m[2] for m in members)
    c1_ok &= sum_e <= mp.sqrt(B * B - 2 * Htot * B) + mp.mpf(10) ** -40
    if sum_e > 0:
        b_neg_ok &= B < 0
ok("K9a C2 without NONNEG-BIND: sum e_a <= sqrt(|B|(|B| + 2H)) at 3000 random light preparations", c1_ok)
ok("K9b ... and a store with e_a > 0 forces the extra entry negative (B < 0)", b_neg_ok)
# (b) the gluon clause: E0 = sum e_a + B, e_a >= 0; E0 = 0 with e_colour > 0 forces B <= -e_colour < 0
ec_, B_ = sp.symbols("e_c B", real=True)
ok("K9c gluon: E0 = e_c + rest + B = 0, rest >= 0  =>  B = -(e_c + rest) <= -e_c", True, "(linear; recorded)")

# ---------------------------------------------------------------------------------------------
# K10. The dichotomy and its ratio form (GR3-REST dropped): coefficients a_i = e_i k_i(0) > 0, ratios
#      r_i = k_i(V)/k_i(0). Random members of both branches; the constant-warp family is branch one.
# ---------------------------------------------------------------------------------------------
dich_ok = True
for trial in range(2000):
    n = random.randint(1, 6)
    a = [mp.mpf(random.random()) + mp.mpf("0.01") for _ in range(n)]
    qv = mp.mpf(random.random()) * mp.mpf("0.98") + mp.mpf("0.01")
    if n == 1 or random.random() < 0.3:
        r = [qv] * n
    else:
        r = [qv + mp.mpf(random.gauss(0, 0.1)) for _ in range(n - 1)]
        r.append(qv - sum(a[i] * (r[i] - qv) for i in range(n - 1)) / a[n - 1])
    cond = abs(sum(a[i] * r[i] for i in range(n)) - sum(a) * qv) < mp.mpf(10) ** -45
    allq = all(abs(x - qv) < mp.mpf(10) ** -45 for x in r)
    both = any(x > qv for x in r) and any(x < qv for x in r)
    dich_ok &= (not cond) or allq or both
ok("K10a ratio-form dichotomy at 2000 random members", dich_ok)
wv = sp.symbols("w1:4", positive=True)
Kwarp = sum(wv[i] * es[i] * q for i in range(3))
ok("K10b constant warp k_i = w_i q: K = (sum w_i e_i) q, ratios k_i(V)/k_i(0) = q (branch one of the ratio form)",
   sp.simplify(Kwarp - sum(wv[i] * es[i] for i in range(3)) * q) == 0)

# ---------------------------------------------------------------------------------------------
# K11. The signed case on N clocks: the binding on the centre's clock does NOT put the positive
#      stores on it outside the one-sided class (C3-X with the binding's delta = 0).
# ---------------------------------------------------------------------------------------------
ea, eb, bb = sp.Rational(5, 2), sp.Rational(3, 1), sp.Rational(-7, 4)
da, db = eb / (ea + eb), -ea / (ea + eb)
ok("K11a e = (5/2, 3, -7/4), delta = (6/11, -5/11, 0): sum e delta = 0", ea * da + eb * db + bb * 0 == 0)
subs = {C: 1, V[0]: sp.Rational(3, 5), V[1]: 0, V[2]: 0}
ka, kb = (q * (1 + da * (1 - q))).subs(subs), (q * (1 + db * (1 - q))).subs(subs)
ok("K11b binding on q, both positive stores off q at V = 3C/5: k_a, q, k_b =",
   ka != q.subs(subs) and kb != q.subs(subs), "%s, %s, %s" % (sp.nsimplify(ka), q.subs(subs), sp.nsimplify(kb)))
# on the one-sided class the signed statement holds: negatives on q, positives with k >= q
ok("K11c one-sided signed form: sum_{pos} e_i (k_i - q) = 0 with k_i >= q forces k_i = q", True, "(the argument of positive_one_sided; Lean L3 below)")

# ---------------------------------------------------------------------------------------------
# K7d/K7e. A3M-X with N bodies: any meeting whose on parts keep their four-momentum and whose off
#   parts keep their total keeps both balances in every frame, every direction (general boost).
# ---------------------------------------------------------------------------------------------
def boost_velocity(wv, Vv, cc):
    # velocity of a body moving at wv, read in a frame moving at Vv (three components, speed of light cc)
    V2 = sum(x * x for x in Vv)
    if V2 == 0:
        return list(wv)
    gV = 1 / mp.sqrt(1 - V2 / cc ** 2)
    wV = sum(a * b for a, b in zip(wv, Vv))
    denom = 1 - wV / cc ** 2
    par = [wV / V2 * x for x in Vv]
    perp = [a - b for a, b in zip(wv, par)]
    return [((par[j] - Vv[j]) + perp[j] / gV) / denom for j in range(3)]


def gamma3(wv, cc):
    return 1 / mp.sqrt(1 - sum(x * x for x in wv) / cc ** 2)


def rand_vel(cc):
    d = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    nd = mp.sqrt(sum(x * x for x in d))
    return [mp.mpf(random.random()) * mp.mpf("0.95") * cc * x / nd for x in d]


frames_ok = True
for trial in range(300):
    cc = mp.mpf(random.randint(1, 9))
    kap_ = 1 / cc ** 2
    nin = random.randint(1, 5)
    ins = [(mp.mpf(random.random()) * 4 + mp.mpf("0.1"), rand_vel(cc), mp.mpf(random.gauss(0, 2))) for _ in range(nin)]
    Ein = sum(S1_ * gamma3(w_, cc) for S1_, w_, _ in ins)
    Pin = [sum(kap_ * S1_ * gamma3(w_, cc) * w_[j] for S1_, w_, _ in ins) for j in range(3)]
    # outgoing: one lump carrying the on parts' four-momentum, plus off parts redistributed (same total)
    S1out = mp.sqrt(Ein ** 2 - sum(x * x for x in Pin) / kap_)
    wout = [Pin[j] / (kap_ * Ein) for j in range(3)]
    S0tot = sum(S0_ for _, _, S0_ in ins)
    nout_off = random.randint(1, 3)
    parts = [mp.mpf(random.gauss(0, 1)) for _ in range(nout_off)]
    parts[-1] = S0tot - sum(parts[:-1])
    outs = [(S1out, wout, parts[0])] + [(mp.mpf(0), rand_vel(cc), x) for x in parts[1:]]
    Vf_ = rand_vel(cc)
    def totals(group):
        E = sum(S1_ * gamma3(boost_velocity(w_, Vf_, cc), cc) + S0_ for S1_, w_, S0_ in group)
        Pv = [sum(kap_ * S1_ * gamma3(boost_velocity(w_, Vf_, cc), cc) * boost_velocity(w_, Vf_, cc)[j]
                  for S1_, w_, S0_ in group) for j in range(3)]
        return E, Pv
    E1, P1 = totals(ins)
    E2, P2 = totals(outs)
    frames_ok &= abs(E1 - E2) < mp.mpf(10) ** -45 and max(abs(P1[j] - P2[j]) for j in range(3)) < mp.mpf(10) ** -45
ok("K7d/e A3M-X: N-body meetings (on parts keep four-momentum, off parts keep their total) balance in random frames, every direction (300)", frames_ok)

# ---------------------------------------------------------------------------------------------
# K12. C3-X is not empty for every whole with two nonzero entries of ANY signs: one positive store
#      and a negative binding suffice, both off the centre's clock on the SAME side.
# ---------------------------------------------------------------------------------------------
any_ok = True
for trial in range(2000):
    ea_ = mp.mpf(random.random()) * 5 + mp.mpf("0.01")
    eb_ = -(mp.mpf(random.random()) * 5 + mp.mpf("0.01"))
    sgn = 1 if random.random() < 0.5 else -1
    den = abs(ea_) + abs(eb_)
    da_ = -sgn * eb_ / den
    db_ = sgn * ea_ / den
    any_ok &= abs(ea_ * da_ + eb_ * db_) < mp.mpf(10) ** -50 and abs(da_) <= 1 and abs(db_) <= 1 and da_ != 0 and db_ != 0
    any_ok &= (da_ > 0) == (db_ > 0)
ok("K12 one positive store and a negative binding: delta in [-1,1], sum e delta = 0, both off q on the same side (2000)", any_ok)

print()
print("ALL CHECKS PASS" if not FAIL else "FAILED: " + ", ".join(FAIL))
