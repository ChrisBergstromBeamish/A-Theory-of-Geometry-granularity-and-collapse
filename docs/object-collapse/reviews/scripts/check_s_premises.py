# CHECK-S-PREMISES: the independent check's own recomputation of DERIVE-S-PREMISES.
# Run: python -I -B -X utf8 check_s_premises.py
# Written by the checker; the deriver's script is used only to compare outputs.
# EXACT lines use sympy with exact rationals, exact radicals and symbols. Each line prints PASS or
# FAIL. A FAIL line is a finding of the check, not an error of this script.

import sympy as sp

results = []


def report(tag, ok, note):
    ok = bool(ok)
    results.append(ok)
    print(f"{tag} [EXACT] {'PASS' if ok else 'FAIL'}: {note}")


I = sp.I
t, tau, T = sp.symbols('t tau T', real=True)
phi = sp.symbols('phi', real=True)


def inner(u, v, w=None):
    # conjugate-linear in the first argument (Mathlib's convention); w: positive volume weights
    if w is None:
        w = [1] * len(u)
    return sp.expand(sum(wi * sp.conjugate(a) * b for wi, a, b in zip(w, u, v)))


def psi(parts, freqs, time):
    m = len(parts[0])
    return [sum(sp.exp(-I * om * time) * p[i] for p, om in zip(parts, freqs)) for i in range(m)]


def overlap_at(parts, freqs, time, shift):
    return sp.expand(inner(psi(parts, freqs, time), psi(parts, freqs, time - shift)))


def share_pairing(parts, freqs, shift):
    return sp.expand(sum(sp.exp(I * om * shift) * inner(p, p) for p, om in zip(parts, freqs)))


def split_by_rate(expr, var):
    """Write expr as a sum of c * exp(i * rate * var); return {rate: c}."""
    e = sp.expand(sp.powsimp(sp.expand(expr), combine='exp'))
    out = {}
    for term in sp.Add.make_args(e):
        coeff, vpart = term.as_independent(var, as_Add=False)
        if vpart == 1:
            out[0] = out.get(0, 0) + coeff
            continue
        vpart = sp.powsimp(vpart, combine='exp')
        assert vpart.func == sp.exp, vpart
        arg = sp.expand(vpart.args[0])
        rate = sp.simplify(sp.diff(arg, var) / I)
        assert sp.diff(arg, var, 2) == 0
        rest = sp.exp(sp.expand(arg - I * rate * var))
        out[rate] = out.get(rate, 0) + coeff * rest
    return {k: sp.simplify(v) for k, v in out.items()}


# K1 (S-O's mathematics): Re(e^{i phi} z) = 0 at phi = 0 and at phi = pi/2 leaves only z = 0.
a, b = sp.symbols('a b', real=True)
z = a + I * b
eqs = [sp.re(sp.expand(sp.exp(I * ph) * z)) for ph in (0, sp.pi / 2)]
sol = sp.solve(eqs, [a, b], dict=True)
report("K1", sol == [{a: 0, b: 0}], f"Re(e^(i phi) z) = 0 at phi = 0, pi/2 gives {sol}: z = 0")

# K2 (entry 2.7's words to the cross term): |psi + e^{i phi} chi|^2 - |psi|^2 - |chi|^2
# = 2 Re(e^{i phi} <psi, chi>), for any positive volume weights (symbolic, three places).
xr = sp.symbols('x1:4', real=True); xi = sp.symbols('y1:4', real=True)
yr = sp.symbols('u1:4', real=True); yi = sp.symbols('v1:4', real=True)
wts = sp.symbols('w1:4', positive=True)
P = [xr[k] + I * xi[k] for k in range(3)]
C = [yr[k] + I * yi[k] for k in range(3)]
S = [P[k] + sp.exp(I * phi) * C[k] for k in range(3)]
lhs = inner(S, S, wts) - inner(P, P, wts) - inner(C, C, wts)
rhs = 2 * sp.re(sp.expand(sp.exp(I * phi) * inner(P, C, wts)))
report("K2", sp.simplify(sp.expand(sp.expand_complex(lhs - rhs))) == 0,
       "no interference at relative phase phi (intensity of the sum = sum of intensities) <=> 2 Re(e^(i phi) <psi, chi>) = 0, any weights")

# K3 (both readings of msg_1491's question give S-O's hypothesis): the place-by-place reading
# (conj psi * chi = 0 at every place) gives <psi, chi> = 0 for every positive weight; the integrated
# reading does not give the place-by-place one (a member with <psi, chi> = 0 and nonzero products).
pw = [sp.Integer(2), sp.Integer(0), I]
cw = [sp.Integer(0), sp.Rational(3, 5) + I, sp.Integer(0)]
pointwise_zero = all(sp.conjugate(p) * c == 0 for p, c in zip(pw, cw))
pa = [sp.Integer(1), sp.Integer(1)]
ca = [sp.Integer(1), sp.Integer(-1)]
report("K3", pointwise_zero and inner(pw, cw, wts) == 0 and inner(pa, ca) == 0
       and any(sp.conjugate(p) * c != 0 for p, c in zip(pa, ca)),
       "place-by-place zero => integrated zero for every weight; integrated zero does not give place-by-place zero")

# K4 (E1, exact, on a family of four parts with every pairing nonzero): the mean over [-T, T] of the
# one-moment overlap with the copy shifted by tau tends to sum_j e^{i w_j tau} |phi_j|^2.
parts4 = [[sp.Integer(1), I, sp.Rational(1, 2), sp.Integer(0)],
          [sp.Rational(1, 3), sp.Integer(1), sp.Integer(-1), I],
          [I, sp.Rational(2, 7), sp.Integer(1), sp.Integer(1)],
          [sp.Integer(1), sp.Integer(1), I, sp.Rational(-5, 4)]]
fr4 = [sp.Rational(0), sp.Rational(3, 2), sp.Rational(-2, 5), sp.Rational(7, 3)]
gram_nonzero = all(inner(parts4[j], parts4[k]) != 0 for j in range(4) for k in range(4) if j != k)
tau4 = sp.Rational(5, 7)
O4 = overlap_at(parts4, fr4, t, tau4)
by_rate = split_by_rate(O4, t)
Tp = sp.symbols('Tp', positive=True)
lim4 = 0
terms_ok = True
for rate, c in by_rate.items():
    if rate == 0:
        integral = sp.integrate(sp.Integer(1), (t, -Tp, Tp))
        lim4 += c * sp.limit(integral / (2 * Tp), Tp, sp.oo)
        continue
    integral = sp.integrate(sp.exp(I * rate * t), (t, -Tp, Tp))
    # the integral is 2 sin(rate T) / rate exactly; its mean sin(rate T)/(rate T) tends to 0
    terms_ok &= sp.simplify((integral - 2 * sp.sin(rate * Tp) / rate).rewrite(sp.exp)) == 0
    terms_ok &= sp.limit(sp.sin(rate * Tp) / (rate * Tp), Tp, sp.oo) == 0
target4 = share_pairing(parts4, fr4, tau4)
report("K4", gram_nonzero and terms_ok and sp.simplify(sp.expand_complex(lim4 - target4)) == 0,
       f"four parts, every pairing nonzero, rates {sorted(by_rate)}: time mean -> share pairing exactly")

# K5 (E2 (i), both directions, on the spectrum (0, 1, 2), which has a repeated difference): the
# one-moment overlap has no t for every tau exactly when every pairing of distinct parts is zero.
G = {}
for j in range(3):
    for k in range(3):
        if j < k:
            G[(j, k)] = sp.Symbol(f'G{j}{k}')
def gram(j, k):
    if j == k:
        return sp.Integer(1)
    return G[(j, k)] if j < k else sp.conjugate(G[(k, j)])
fr5 = [0, 1, 2]
coef = {}
for j in range(3):
    for k in range(3):
        if j != k:
            d = fr5[j] - fr5[k]
            coef[d] = coef.get(d, 0) + sp.exp(I * fr5[k] * tau) * gram(j, k)
# for each d != 0: the coefficient must vanish for every tau; it is a combination of e^{i w_k tau}
# with distinct w_k, so each pairing in it is zero: read it at the distinct exponentials
forced = set()
for d, c in coef.items():
    cc = split_by_rate(c, tau)
    for rate, val in cc.items():
        for s_ in val.free_symbols:
            forced.add(str(s_))
report("K5", forced == {'G01', 'G02', 'G12'},
       f"spectrum (0,1,2): coefficients of e^(i d t) per d: each pairing appears alone at one e^(i w tau); forced to zero: {sorted(forced)}")

# K6 (E3): spectra with pairwise distinct differences (0,1,3) and (0,1,4,9,11): every nonzero
# difference is carried by one ordered pair, so a constant action forces every pairing to zero.
def one_pair_per_difference(fr):
    seen = {}
    for j in range(len(fr)):
        for k in range(len(fr)):
            if j != k:
                seen.setdefault(fr[j] - fr[k], []).append((j, k))
    return all(len(v) == 1 for v in seen.values())
report("K6", one_pair_per_difference([0, 1, 3]) and one_pair_per_difference([0, 1, 4, 9, 11])
       and not one_pair_per_difference([0, 1, 2]) and not one_pair_per_difference([0, 1, 5, 6]),
       "(0,1,3), (0,1,4,9,11): one pair per difference; (0,1,2), (0,1,5,6): a repeated difference")

# K7 (E4, the general counterexample class, in its own normalization: every |phi|^2 = 1):
# spectrum (0, 1, 5, 6) (repeated difference 1: pairs (1,0) and (3,2)), g = (1 + i)/4, |g| < 1/2;
# Gram matrix positive definite; vectors realized by Cholesky (exact); the action is the same at
# every moment; FREQ-ORTH fails; the one-moment overlap changes with the moment at tau = 1.
g = (1 + I) / 4
fr7 = [0, 1, 5, 6]
M = sp.eye(4)
M[1, 0] = g; M[0, 1] = sp.conjugate(g)
M[3, 2] = -g; M[2, 3] = -sp.conjugate(g)
# M[j, k] = <phi_j, phi_k>; Hermitian with unit diagonal
pd = all(sp.simplify(M[:n, :n].det()) > 0 for n in range(1, 5))
L = M.cholesky(hermitian=True)  # M = L L^*  =>  v_j = conj(row j of L) has <v_j, v_k> = M[j, k]
vecs = [[sp.conjugate(L[j, c]) for c in range(4)] for j in range(4)]
gram_ok = all(sp.simplify(inner(vecs[j], vecs[k]) - M[j, k]) == 0 for j in range(4) for k in range(4))
norm_t = overlap_at(vecs, fr7, t, 0)
norm_const = sp.simplify(sp.diff(sp.expand_complex(norm_t), t)) == 0
O7 = overlap_at(vecs, fr7, t, sp.Integer(1))
dO7 = sp.diff(O7, t)
val7 = sp.N(dO7.subs(t, sp.Rational(1, 3)), 30)
report("K7", pd and gram_ok and norm_const and M[1, 0] != 0 and abs(val7) > 0,
       f"E4 member on (0,1,5,6), unit norms: Gram PD, action {sp.simplify(sp.expand_complex(norm_t))} at every moment, d/dt of the one-moment overlap at tau=1, t=1/3: |.| = {sp.N(abs(val7), 12)} (12 digits shown)")

# K7b (E4 on the progression (0,1,2), unit norms, g = 2/5: row 2 carries 2|g| = 4/5 < 1).
g2 = sp.Rational(2, 5)
M2 = sp.eye(3); M2[1, 0] = g2; M2[0, 1] = g2; M2[2, 1] = -g2; M2[1, 2] = -g2
pd2 = all(M2[:n, :n].det() > 0 for n in range(1, 4))
L2 = M2.cholesky(hermitian=True)
v2 = [[sp.conjugate(L2[j, c]) for c in range(3)] for j in range(3)]
n2 = overlap_at(v2, [0, 1, 2], t, 0)
O2 = overlap_at(v2, [0, 1, 2], t, sp.Integer(1))
report("K7b", pd2 and sp.simplify(sp.diff(sp.expand_complex(n2), t)) == 0
       and abs(sp.N(sp.diff(O2, t).subs(t, sp.Rational(1, 4)), 30)) > 0,
       f"E4 on (0,1,2), unit norms, g=2/5: action {sp.simplify(sp.expand_complex(n2))} at every moment; the one-moment overlap changes with t")

# K8 (the deriver's V4 member, read for its normalization): p2 = (s, -s) has |p2|^2 = 2 s^2, so the
# member V4 checks is in the wider class (any norms), not in E4's unit-norm class as worded.
s = sp.symbols('s', positive=True)
report("K8", sp.simplify(inner([s, -s], [s, -s]) - 2 * s**2) == 0,
       "V4's second part has |phi_2|^2 = 2 s^2: V4 is a member of the class with any norms (E4's device uses unit norms)")

# K9 (L1): frequencies on A's clock w_j; read locally at y they are w_j / f(y); LOC's copy reads at
# y + X what the wave read at y, so on A's clock it carries f(y+X) w_j / f(y) = Gamma w_j; the amount
# sum w_j |b_j|^2 becomes Gamma times it; the balance needs another entry to change by (1 - Gamma) E.
fy, fyX = sp.symbols('f_y f_yX', positive=True)
w = sp.symbols('w1:4', positive=True); B = sp.symbols('B1:4', positive=True)
E0 = sum(wj * Bj for wj, Bj in zip(w, B))
E_loc = sum(fyX * (wj / fy) * Bj for wj, Bj in zip(w, B))
Gam = fyX / fy
other = sp.symbols('Delta_other')
bal = sp.solve(sp.Eq(E0, E_loc + other), other)[0]
report("K9", sp.simplify(E_loc - Gam * E0) == 0 and sp.simplify(bal - (1 - Gam) * E0) == 0,
       "LOC's copy carries Gamma*E on A's clock; A3.1 holds exactly when another entry changes by (1 - Gamma) E")

# K10 (L1's class): one factor Gamma per step along a ray y + m s on which the clock rate tends to 1
# at infinite distance forces Gamma = 1 (u(m+1) = Gamma u(m), u -> 1). Lean: ratio_one_of_tendsto.
m = sp.symbols('m', integer=True, positive=True)
u0 = sp.symbols('u0', positive=True)
lim_up = sp.limit(sp.Rational(3, 2)**m * u0, m, sp.oo)
lim_dn = sp.limit(sp.Rational(2, 3)**m * u0, m, sp.oo)
Gs, Ls = sp.symbols('Gamma L')
fixed = sp.solve(sp.Eq(Gs * Ls, Ls), Gs)
report("K10", lim_up == sp.oo and lim_dn == 0 and fixed == [1],
       f"Gamma = 3/2: u -> {lim_up}; Gamma = 2/3: u -> {lim_dn}; Gamma L = L with L != 0 gives Gamma = {fixed}")

# K11 (the extent in time): over a finite extent [a, b] of M1, the overlap of two parts of
# frequencies 0 and 1 with equal shares and pairing g != 0 is not (b - a) times the share pairing;
# at tau = pi the share pairing is zero and the finite-extent overlap is not. With pairing zero it is.
gg = sp.Rational(1, 3)
ph1 = [sp.Integer(1), sp.Integer(0)]
ph2 = [gg, sp.sqrt(1 - gg**2)]           # <ph1, ph2> = 1/3, both of norm one
fr11 = [0, 1]
def window_overlap(parts, fr, shift, lo, hi):
    o = overlap_at(parts, fr, t, shift)
    return sp.simplify(sp.integrate(o, (t, lo, hi)))
Ow = window_overlap([ph1, ph2], fr11, sp.pi, 0, 1)
share_pi = sp.simplify(share_pairing([ph1, ph2], fr11, sp.pi))
ph2o = [sp.Integer(0), sp.Integer(1)]
Ow_o = window_overlap([ph1, ph2o], fr11, sp.pi, 0, 1)
report("K11", share_pi == 0 and abs(complex(sp.N(Ow, 30))) > 0.1 and sp.simplify(Ow_o) == 0,
       f"extent [0,1]: share pairing at tau=pi is {share_pi}; overlap over the extent = {sp.nsimplify(sp.simplify(sp.expand_complex(Ow)))} exactly, not 0; with pairing zero it is 0")

# K12 (HW-1's spread form): a wave whose part at z turns at w0 f(z) on the step frame's clock has a
# one-moment overlap with no t at every place, for every f; with f continuous and not constant on
# the support its law of frequencies is continuous (no finite set of parts).
zz, w0 = sp.symbols('z omega0', real=True)
fz = sp.Function('f', real=True)(zz)
az = sp.Function('a')(zz)
val12 = sp.conjugate(az * sp.exp(-I * w0 * fz * t)) * az * sp.exp(-I * w0 * fz * (t - tau))
val12 = sp.simplify(sp.powsimp(sp.expand(val12), combine='exp'))
cont = sp.integrate(sp.exp(I * 2 * (1 + zz) * tau), (zz, 0, 1))
report("K12", sp.diff(val12, t) == 0,
       f"pointwise product = {val12} (no t); f = 1 + z on [0,1], w0 = 2: pairing {sp.simplify(cont)}, a continuous law (E1 (a) does not cover it; no theorem is needed for its t-independence)")

# K13 (the instance: a part carrying more than half the mean action): |p1 + p2 e^{i theta}|^2 >=
# (p1 - p2)^2 = (2 p1 - 1)^2 > 0 for p1 > 1/2.
p1 = sp.symbols('p1', positive=True); th = sp.symbols('theta', real=True)
p2 = 1 - p1
sq = sp.expand(sp.expand_complex((p1 + p2 * sp.exp(I * th)) * sp.conjugate(p1 + p2 * sp.exp(I * th))))
diff13 = sp.simplify(sq - (2 * p1 - 1)**2 - 2 * p1 * p2 * (1 + sp.cos(th)))
report("K13", diff13 == 0,
       "|p1 + p2 e^(i theta)|^2 = (2p1 - 1)^2 + 2 p1 p2 (1 + cos theta) >= (2p1 - 1)^2")

# K14 (point 5: D2 depends on the moment off FREQ-ORTH, and so does its zero set): psi(t) = 1 + e^{-it}
# (two parts of pairing one). At t = 0 the one-moment overlap vanishes at tau = pi and not at
# tau = 3 pi / 2; at t = pi/2 it vanishes at tau = 3 pi / 2 and not at tau = pi.
one = [sp.Integer(1)]
def O14(tt, sh):
    return sp.simplify(sp.expand_complex(overlap_at([one, one], [0, 1], tt, sh)))
z_a = (O14(0, sp.pi), O14(0, 3 * sp.pi / 2))
z_b = (O14(sp.pi / 2, sp.pi), O14(sp.pi / 2, 3 * sp.pi / 2))
report("K14", z_a[0] == 0 and z_a[1] != 0 and z_b[0] != 0 and z_b[1] == 0,
       f"moment 0: overlap at tau = pi, 3pi/2: {z_a}; moment pi/2: {z_b}: the step that passes depends on the moment")

# K15 (E2 (ii) is weaker than FREQ-ORTH): three parts, spectrum (0, 1, 3), pairings i r, -i r, i r
# (r = 1/5): at the moment 0 the overlap equals the share pairing for every tau; at the moment 1 not.
r = sp.Rational(1, 5)
M15 = sp.eye(3)
M15[0, 1] = I * r; M15[1, 0] = -I * r
M15[0, 2] = -I * r; M15[2, 0] = I * r
M15[1, 2] = I * r; M15[2, 1] = -I * r
L15 = M15.cholesky(hermitian=True)
v15 = [[sp.conjugate(L15[j, c]) for c in range(3)] for j in range(3)]
g15 = all(sp.simplify(inner(v15[j], v15[k]) - M15[j, k]) == 0 for j in range(3) for k in range(3))
fr15 = [0, 1, 3]
d0 = sp.simplify(sp.expand_complex(overlap_at(v15, fr15, 0, tau) - share_pairing(v15, fr15, tau)))
d1 = sp.simplify(sp.expand_complex(overlap_at(v15, fr15, 1, tau) - share_pairing(v15, fr15, tau)))
report("K15", g15 and d0 == 0 and d1 != 0,
       "E2 (ii) holds at the moment 0 without FREQ-ORTH and fails at the moment 1 on the same member")

print(f"{sum(results)} PASS of {len(results)}")
