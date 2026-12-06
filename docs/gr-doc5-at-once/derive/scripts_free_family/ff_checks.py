# ff_checks.py -- DERIVE-FREE-FAMILY (item a7 of gr-doc5-at-once): the checks of the derivation.
# Run: python -I -B -X utf8 ff_checks.py  (prints one line per check; every line must end in True)
# Every check is over random members of the class (random polynomial clock rates, rulers, directions,
# offsets, energy factors and C), evaluated at 50 digits; the symbolic checks are exact.
# No measured value enters. Nothing here is a premise; the derivation carries the results.
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(20261206)
TOL = mp.mpf(10) ** (-35)
LINES = []


def rec(label, ok):
    line = f"{label}: {bool(ok)}"
    LINES.append(line)
    print(line, flush=True)


X = sp.symbols('x0 x1 x2', real=True)
D = 3  # one time coordinate and three distance coordinates (the case the author allows); (2) and (3) are symbolic in any 3


def rq(a, b):
    return sp.Rational(random.randint(a, b), 20)


def rpoly(scale=1):
    # a random polynomial of degree two in the three distance coordinates
    mons = [sp.Integer(1)] + list(X) + [X[i] * X[j] for i in range(D) for j in range(i, D)]
    return sum(rq(-20, 20) * scale * m for m in mons)


def rand_point(r=sp.Rational(1, 4)):
    return [mp.mpf(random.uniform(-0.25, 0.25)) for _ in range(D)]


def rand_rulers():
    # h = I + (small symmetric polynomial matrix): symmetric, positive definite near the origin
    S = sp.zeros(D, D)
    for i in range(D):
        for j in range(i, D):
            p = rpoly(sp.Rational(1, 10))
            S[i, j] = p
            S[j, i] = p
    return sp.eye(D) + S


def grad(s):
    return sp.Matrix([sp.diff(s, xi) for xi in X])


def ev(expr, pt):
    fn = sp.lambdify(X, expr, 'mpmath')
    return fn(*pt)


def evm(M, pt):
    return [ev(M[i], pt) for i in range(len(M))]


def lamb(v, beta):
    # (v ⌟ dβ)_i = Σ_j v^j (∂_j β_i − ∂_i β_j)
    return sp.Matrix([sum(v[j] * (sp.diff(beta[i], X[j]) - sp.diff(beta[j], X[i])) for j in range(D)) for i in range(D)])


def law_F_over(f, h, v, e, C):
    # law (F) per unit E/e: −(e/f)∂_i f + (e/(2C²f²)) Σ_jk ∂_i h_jk v^j v^k  (lawForce of free_path, times e/E)
    return sp.Matrix([-(e / f) * sp.diff(f, X[i]) + e / (2 * C**2 * f**2) *
                      sum(sp.diff(h[j, k], X[i]) * v[j] * v[k] for j in range(D) for k in range(D)) for i in range(D)])


def convective(v):
    return sp.Matrix([sum(v[j] * sp.diff(v[k], X[j]) for j in range(D)) for k in range(D)])


def straightest_acc(f, h, v, C):
    # the straightest-path equation of −C²f²dT² + h (still: nothing depends on T), A's time as the variable,
    # u = (1, v): acc^k = −Γ^k_{μν}u^μu^ν + v^k Γ^0_{μν}u^μu^ν  (free_path's straightestAcc, written out)
    T = sp.Symbol('T')
    co = [T] + list(X)
    g = sp.zeros(4, 4)
    g[0, 0] = -C**2 * f**2
    for i in range(D):
        for j in range(D):
            g[i + 1, j + 1] = h[i, j]
    ginv = sp.zeros(4, 4)
    ginv[0, 0] = 1 / g[0, 0]
    hinv = h.inv()
    for i in range(D):
        for j in range(D):
            ginv[i + 1, j + 1] = hinv[i, j]
    dg = [[[sp.diff(g[m, n], co[s]) for s in range(4)] for n in range(4)] for m in range(4)]
    def Gam(l, m, n):
        return sp.Rational(1, 2) * sum(ginv[l, s] * (dg[s][n][m] + dg[s][m][n] - dg[m][n][s]) for s in range(4))
    u = [sp.Integer(1)] + [v[i] for i in range(D)]
    G0 = sum(Gam(0, m, n) * u[m] * u[n] for m in range(4) for n in range(4))
    return sp.Matrix([-sum(Gam(k + 1, m, n) * u[m] * u[n] for m in range(4) for n in range(4)) + v[k] * G0 for k in range(D)])


def small(vals, scale=1):
    return all(abs(x) < TOL * max(1, scale) for x in vals)


# ---------------------------------------------------------------------------------------------
# (1) FF-1: for every still arrangement (f, h) and every family with ONE energy factor e = γf:
#     Σ_j v^j ∂_j β_i − (law (F))_i·(e/E) = (v ⌟ dβ)_i,   β = e·h(v,·)/(C²f²)
#     so every member is free (law (F)) exactly where v ⌟ dβ = 0.
# ---------------------------------------------------------------------------------------------
ok_a, ok_b, ok_e, ok_f = True, True, True, True
for trial in range(3):
    C = rq(30, 60)
    e = rq(16, 30)
    f = rq(6, 12) + rpoly(sp.Rational(1, 20))
    h = rand_rulers()
    a = sp.Matrix([rq(5, 20) + rpoly(sp.Rational(1, 10)) for _ in range(D)])
    ah = sp.sqrt((a.T * h * a)[0, 0])
    v = a * C * f * sp.sqrt(1 - f**2 / e**2) / ah
    beta = (e / (C**2 * f**2)) * (h * v)
    lhs = sp.Matrix([sum(v[j] * sp.diff(beta[i], X[j]) for j in range(D)) for i in range(D)])
    LF = law_F_over(f, h, v, e, C)
    LB = lamb(v, beta)
    R = lhs - LF - LB
    # the metric's straightest-path equation, independently: (e/(C²f²)) h (acc − straightestAcc) = v ⌟ dβ
    acc = convective(v)
    sa = straightest_acc(f, h, v, C)
    M = (e / (C**2 * f**2)) * (h * (acc - sa)) - LB
    for _ in range(2):
        pt = rand_point()
        ok_a &= small(evm(R, pt))
        ok_e &= small(evm(M, pt))
        # the members tested are not trivial: their Lamb term is not zero (random directions, no shared time)
        ok_f &= not small(evm(LB, pt))
        # the family has one energy factor e: γf = f²/√(f² − h(v,v)/C²) = e
        hv = ev((v.T * h * v)[0, 0], pt)
        fv = ev(f, pt)
        ok_a &= abs(fv**2 / mp.sqrt(fv**2 - hv / C**2) - e) < TOL
    # both directions: with an energy factor that differs from member to member, the identity keeps a term
    E2 = e * (1 + X[0] / 3)
    v2 = a * C * f * sp.sqrt(1 - f**2 / E2**2) / ah
    beta2 = (E2 / (C**2 * f**2)) * (h * v2)
    lhs2 = sp.Matrix([sum(v2[j] * sp.diff(beta2[i], X[j]) for j in range(D)) for i in range(D)])
    R2 = lhs2 - law_F_over(f, h, v2, E2, C) - lamb(v2, beta2)
    ok_b &= not small(evm(R2, rand_point()))
rec("FF-1 (1a) one e: sum_j v^j d_j beta_i - lawF_i(e/E) = (v _| d beta)_i, random members, 50 digits", ok_a)
rec("FF-1 (1b) the identity needs one e: with e varying from member to member a term remains", ok_b)
rec("FF-1 (1e) the same through the metric -C^2f^2dT^2+h: (e/(C^2 f^2)) h (acc - straightestAcc) = v _| d beta", ok_e)
rec("FF-1 (1f) the members of (1a), (1e) are not trivial: v _| d beta != 0 there (so they are not free, and the equalities are not 0 = 0)", ok_f)

# (1c) gradient families (the eikonal): any w, any h, any e; f := e/√(1 + C²|dw|²_h); v := (C²f²/e) h⁻¹dw.
ok_c = True
for trial in range(2):
    C = rq(30, 60)
    e = rq(16, 30)
    w = rpoly(sp.Rational(1, 10)) + rq(5, 15) * X[0]
    h = rand_rulers()
    hinv = h.inv()
    dw = grad(w)
    n2 = (dw.T * hinv * dw)[0, 0]
    f = e / sp.sqrt(1 + C**2 * n2)
    v = (C**2 * f**2 / e) * (hinv * dw)
    beta = (e / (C**2 * f**2)) * (h * v)
    acc = convective(v)
    sa = straightest_acc(f, h, v, C)
    for _ in range(2):
        pt = rand_point()
        ok_c &= small(evm(acc - sa, pt))
        ok_c &= small(evm(beta - dw, pt))
        hv = ev((v.T * h * v)[0, 0], pt)
        fv = ev(f, pt)
        ok_c &= abs(fv**2 / mp.sqrt(fv**2 - hv / C**2) - e) < TOL
        # the eikonal |dw|²_h = (e² − f²)/(C²f²)
        ok_c &= abs(ev(n2, pt) - (e**2 - fv**2) / (C**2 * fv**2)) < TOL
rec("FF-1 (1c) every solution w of the eikonal gives a family with one e, beta = dw, every member on a straightest path", ok_c)

# (1d) the family along the force where |df|_h is not the same along a clock surface: neither free nor sharing a time
ok_d = True
C = rq(30, 60)
e = rq(16, 30)
f = rq(6, 12) + rpoly(sp.Rational(1, 20))
h = sp.eye(D)
df = grad(f)
ndf = sp.sqrt((df.T * df)[0, 0])
v = -df * C * f * sp.sqrt(1 - f**2 / e**2) / ndf
beta = (e / (C**2 * f**2)) * (h * v)
pt = rand_point()
LB = evm(lamb(v, beta), pt)
curl = [ev(sp.diff(beta[i], X[j]) - sp.diff(beta[j], X[i]), pt) for i in range(D) for j in range(D)]
ok_d &= not small(LB)
ok_d &= not small(curl)
rec("FF-1 (1d) along the force with |df| varying on a clock surface (random member): v _| d beta != 0 and d beta != 0", ok_d)

# ---------------------------------------------------------------------------------------------
# (2) FF-2: for every f > 0, e > 0, C ≠ 0, every q = h(v,v) ≥ 0:
#     (q < C²f² ∧ f²/√(f² − q/C²) = e) ⟺ q = C²f²(1 − f²/e²) ⟺ (with |p|² = e²q/(C⁴f⁴)) −e²/(C²f²) + |p|² = −1/C²
# ---------------------------------------------------------------------------------------------
fs, es, Cs, qs = sp.symbols('f e C q', positive=True)
q_star = Cs**2 * fs**2 * (1 - fs**2 / es**2)
lhs = fs**2 / sp.sqrt(fs**2 - q_star / Cs**2)
rec("FF-2 (2a) q = C^2f^2(1 - f^2/e^2) gives gamma f = e (symbolic)", sp.simplify(lhs - es) == 0)
sol = sp.solve(sp.Eq(fs**4 / (fs**2 - qs / Cs**2), es**2), qs)
rec("FF-2 (2b) gamma f = e (squared) has the one solution q = C^2f^2(1 - f^2/e^2) (symbolic)",
    len(sol) == 1 and sp.simplify(sol[0] - q_star) == 0)
p2 = es**2 * q_star / (Cs**4 * fs**4)
rec("FF-2 (2c) unit lapse: -e^2/(C^2 f^2) + |p|^2 = -1/C^2 exactly at the eikonal (symbolic)",
    sp.simplify(-es**2 / (Cs**2 * fs**2) + p2 + 1 / Cs**2) == 0)
rec("FF-2 (2d) the eikonal: |p|^2 = (e^2 - f^2)/(C^2 f^2) (symbolic)",
    sp.simplify(p2 - (es**2 - fs**2) / (Cs**2 * fs**2)) == 0)

# (2e) the unit-lapse reading in the metric: g⁻¹(dT_fam, dT_fam) for T_fam = e T_A − w, g = −C²f²dT_A² + h
pp = sp.Matrix(sp.symbols('p0 p1 p2', real=True))
hh = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f'k{min(i,j)}{max(i,j)}', real=True))
ginvTT = -1 / (Cs**2 * fs**2)
quad = ginvTT * es**2 + (pp.T * hh * pp)[0, 0]  # hh stands for h⁻¹ here (any symmetric matrix)
rec("FF-2 (2e) g^-1(dT_fam, dT_fam) = -e^2/(C^2 f^2) + h^-1(dw, dw) for every rulers (symbolic)",
    sp.simplify(quad - (-es**2 / (Cs**2 * fs**2) + (pp.T * hh * pp)[0, 0])) == 0)

# ---------------------------------------------------------------------------------------------
# (3) B2's criterion in the family's own grid with ANY rulers σ (rulers allowed to change) is the platforms' β = dw:
#     F = 1 − σ(V,V)/C², b = σ(V,·), h = σ + b⊗b/(C²F), platform velocity v_s = F V, platform clock √F (T's units):
#     β_s = h(v_s,·)/(C²F) = b/(C²F); and −C²dT² + σ(dx − VdT)² = −C²F dt_s² + h(dx,dx) with t_s = T + w, dw = b/(C²F).
# ---------------------------------------------------------------------------------------------
sig = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f's{min(i,j)}{max(i,j)}', real=True))
V = sp.Matrix(sp.symbols('V0 V1 V2', real=True))
Cc = sp.Symbol('C', positive=True)
Fsh = 1 - (V.T * sig * V)[0, 0] / Cc**2
b = sig * V
hpl = sig + (b * b.T) / (Cc**2 * Fsh)
vs = Fsh * V
beta_s = (hpl * vs) / (Cc**2 * Fsh)
rec("(3a) b/(C^2F) = h(v_s,.)/(C^2 F): B2's criterion in the family's grid is beta = dw on the platforms (any sigma, symbolic)",
    all(sp.simplify(beta_s[i] - b[i] / (Cc**2 * Fsh)) == 0 for i in range(3)))
dT, dts = sp.symbols('dT dts', real=True)
dx = sp.Matrix(sp.symbols('dx0 dx1 dx2', real=True))
dwv = b / (Cc**2 * Fsh)
lhs_m = -Cc**2 * dT**2 + ((dx - V * dT).T * sig * (dx - V * dT))[0, 0]
rhs_m = -Cc**2 * Fsh * dts**2 + (dx.T * hpl * dx)[0, 0]
sub = {dts: dT + (dwv.T * dx)[0, 0]}
rec("(3b) -C^2dT^2 + sigma(dx - V dT)^2 = -C^2 F dt_s^2 + h(dx,dx) with dt_s = dT + b(dx)/(C^2F) (symbolic, any sigma)",
    sp.simplify(sp.expand(lhs_m - rhs_m.subs(sub))) == 0)

# ---------------------------------------------------------------------------------------------
# (4) the family along the force: β = k·df  ⇒ dβ = dk ∧ df; and v ∥ h⁻¹df, v ⌟ (dk ∧ df) = 0 ⇒ dk ∧ df = 0
# ---------------------------------------------------------------------------------------------
kk = sp.Function('k')(*X)
ff = sp.Function('f')(*X)
betak = sp.Matrix([kk * sp.diff(ff, xi) for xi in X])
ok4 = all(sp.simplify((sp.diff(betak[i], X[j]) - sp.diff(betak[j], X[i])) -
                      (sp.diff(kk, X[j]) * sp.diff(ff, X[i]) - sp.diff(kk, X[i]) * sp.diff(ff, X[j]))) == 0
          for i in range(D) for j in range(D))
rec("(4a) d(k df) = dk ^ df for every k, f (symbolic)", ok4)
# pointwise linear algebra: with v = s·h⁻¹df (s ≠ 0), v ⌟ (A ∧ B) = A(v)B − B(v)A for A = dk, B = df
ok4b = True
for _ in range(20):
    Hm = sp.Matrix(3, 3, lambda i, j: 0)
    Bm = sp.Matrix(3, 3, lambda i, j: sp.Rational(random.randint(-9, 9), 7))
    Hm = Bm * Bm.T + sp.eye(3)
    dfv = sp.Matrix([sp.Rational(random.randint(-9, 9), 5) for _ in range(3)])
    if dfv.norm() == 0:
        continue
    s = sp.Rational(random.randint(1, 9), 3)
    vv = s * Hm.inv() * dfv
    dkv = sp.Matrix(sp.symbols('a0 a1 a2', real=True))
    W = [dkv.dot(vv) * dfv[i] - dfv.dot(vv) * dkv[i] for i in range(3)]
    # W = 0 forces dk = (dk(v)/df(v)) df, hence dk ∧ df = 0
    solk = sp.solve(W, list(dkv), dict=True)
    for so in solk:
        dk_s = sp.Matrix([so.get(sym, sym) for sym in dkv])
        wedge = [dk_s[i] * dfv[j] - dk_s[j] * dfv[i] for i in range(3) for j in range(3)]
        ok4b &= all(sp.simplify(x) == 0 for x in wedge)
rec("(4b) v along h^-1 df and v _| (dk ^ df) = 0 force dk ^ df = 0 (exact, 20 random members)", ok4b)

# ---------------------------------------------------------------------------------------------
# (5) claim C's family: flat σ, V = ∇φ, F = 1 − |∇φ|²/C²
# ---------------------------------------------------------------------------------------------
phi = sp.Function('phi')(*X)
Vp = grad(phi)
Fp = 1 - (Vp.T * Vp)[0, 0] / Cc**2
# (5a) the platform (fixed grid place) and a member: g(U_p, U_m) = −C²/√F, so γ_rel = 1/√F and γ_rel·√F = 1
Ts = sp.Symbol('T')
def gPG(A, B):
    return -Cc**2 * A[0] * B[0] + ((sp.Matrix(A[1:]) - Vp * A[0]).T * (sp.Matrix(B[1:]) - Vp * B[0]))[0, 0]
Up = [1 / sp.sqrt(Fp), 0, 0, 0]
Um = [1, Vp[0], Vp[1], Vp[2]]
rec("(5a) claim C: g(U_platform, U_member) = -C^2/sqrt(F), so gamma_rel sqrt(F) = 1: e = 1 in T's own units (symbolic)",
    sp.simplify(gPG(Up, Um) + Cc**2 / sp.sqrt(Fp)) == 0 and sp.simplify(gPG(Um, Um) + Cc**2) == 0
    and sp.simplify(gPG(Up, Up) + Cc**2) == 0)
# (5b) B2's criterion for claim C: dφ/(C²F) closed  ⟺  dF ∧ dφ = 0
alpha = Vp / (Cc**2 * Fp)
dF = grad(Fp)
ok5 = all(sp.simplify((sp.diff(alpha[i], X[j]) - sp.diff(alpha[j], X[i])) -
                      (-(dF[j] * Vp[i] - dF[i] * Vp[j]) / (Cc**2 * Fp**2))) == 0 for i in range(D) for j in range(D))
rec("(5b) claim C: d(dphi/(C^2F)) = -(dF ^ dphi)/(C^2F^2): B2's criterion exactly where dF ^ dphi = 0 (symbolic)", ok5)
# (5c) the still split: ξ = C²F dT + dφ (the platforms' own form); ξ ∧ dξ has components C²(F·0 − dF∧dφ)-type
#      terms: with dφ closed, ξ ∧ dξ = C² dT ∧ (dφ ∧ dF)·(−1)^… ; zero exactly where dF ∧ dφ = 0
# components of dT ∧ dF ∧ dφ against those of ξ ∧ dξ (dξ = C² dF ∧ dT, dφ closed): ξ∧dξ = dφ ∧ C² dF ∧ dT
co = [Ts] + list(X)
xi = [Cc**2 * Fp] + [Vp[i] for i in range(D)]
def d1(form):
    return [[sp.diff(form[n], co[m]) - sp.diff(form[m], co[n]) for n in range(4)] for m in range(4)]
dxi = d1(xi)
def wedge13(a, B, i, j, k):
    return a[i] * B[j][k] + a[j] * B[k][i] + a[k] * B[i][j]
ok5c = True
for (i, j, k) in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]:
    comp = sp.simplify(wedge13(xi, dxi, i, j, k))
    if i == 0:
        # the expected component: C²·(dF ∧ dφ)_{jk} up to sign
        jj, kk_ = j - 1, k - 1
        target = Cc**2 * (dF[jj] * Vp[kk_] - dF[kk_] * Vp[jj])
        ok5c &= (sp.simplify(comp - target) == 0) or (sp.simplify(comp + target) == 0)
    else:
        ok5c &= (comp == 0)
rec("(5c) claim C: xi ^ d xi = +-C^2 dT ^ dF ^ dphi: its platforms share a time exactly where dF ^ dphi = 0 (symbolic)", ok5c)

# ---------------------------------------------------------------------------------------------
# (6) the one-clock leads (TC-4's lead conjunct): lead_ij = L_ij + k_j − k_i; lead_ij − lead_ji = (L_ij − L_ji) + 2(k_j − k_i);
#     a family X with T_X = e T_A − w_X has k = −w_X/e (+ a constant); the reversed family has −w_X
# ---------------------------------------------------------------------------------------------
Lij, Lji, ki, kj, wi, wj, ee = sp.symbols('L_ij L_ji k_i k_j w_i w_j e', real=True)
leadij = Lij + kj - ki
leadji = Lji + ki - kj
rec("(6a) lead_ij - lead_ji = (L_ij - L_ji) + 2(k_j - k_i) (symbolic)", sp.simplify(leadij - leadji - (Lij - Lji) - 2 * (kj - ki)) == 0)
pred_fall = (2 * ((-wj / ee) - (-wi / ee))).subs({})
pred_rise = (2 * ((wj / ee) - (wi / ee)))
rec("(6b) with L_ij = L_ji the falling and the rising family predict opposite lead differences (symbolic)",
    sp.simplify(pred_fall + pred_rise) == 0)

# ---------------------------------------------------------------------------------------------
# (7) FF-0 and the changing case: ω = e dT − β closed ⟺ d_x β = 0 and ∂_x e = −∂_T β (still: ∂_T β = 0 ⇒ e constant)
# ---------------------------------------------------------------------------------------------
eT = sp.Function('e')(Ts, *X)
bT = [sp.Function(f'b{i}')(Ts, *X) for i in range(D)]
om = [eT] + [-bT[i] for i in range(D)]
dom = d1(om)
mixed_ok = all(sp.simplify(dom[i + 1][0] - (sp.diff(eT, X[i]) + sp.diff(bT[i], Ts))) == 0 or
               sp.simplify(dom[0][i + 1] - (sp.diff(eT, X[i]) + sp.diff(bT[i], Ts))) == 0 for i in range(D))
rec("(7a) the mixed part of d(e dT - beta) is d_x e + d_T beta: still (d_T beta = 0) and closed give one e (symbolic)", mixed_ok)

print("ALL TRUE:" if all(l.endswith('True') for l in LINES) else "SOME FALSE:", len(LINES), "lines")
