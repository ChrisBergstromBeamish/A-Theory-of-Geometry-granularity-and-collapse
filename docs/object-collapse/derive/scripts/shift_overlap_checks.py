"""DERIVE-SHIFT-OVERLAP: checks of the derivation (sympy exact; mpmath at 60 digits).

Run as: python -I -B -X utf8 shift_overlap_checks.py
Each line prints PASS or FAIL with its label. EXACT lines are symbolic identities; COR lines are
corroboration only (not load bearing; the general statements are proved by hand in the derivation).
"""
import sys
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
results = []


def report(label, kind, ok, note=""):
    results.append(ok)
    print(f"{label} [{kind}] {'PASS' if ok else 'FAIL'} {note}")


I = sp.I
# Symbols: a step X = (s1, s2, s3, tau); a place y = (x1, x2, x3, t); a four-wavevector (k1, k2, k3, w).
s1, s2, s3, tau = sp.symbols('s1 s2 s3 tau', real=True)
x1, x2, x3, t = sp.symbols('x1 x2 x3 t', real=True)
k1, k2, k3, w = sp.symbols('k1 k2 k3 w', real=True)
G = sp.symbols('Gamma', positive=True)


def phase(kv, wv, xv, tv):
    return kv[0] * xv[0] + kv[1] * xv[1] + kv[2] * xv[2] - wv * tv


K = (k1, k2, k3)
Y = (x1, x2, x3)
S = (s1, s2, s3)

# V1: a plane-wave mode under the coordinate translate by X: the ratio is one number, of modulus
# one, bilinear in (K, X): e_K(y - X) = exp(-i theta_K(X)) e_K(y).
eK = sp.exp(I * phase(K, w, Y, t))
eK_shift = sp.exp(I * phase(K, w, [Y[i] - S[i] for i in range(3)], t - tau))
ratio = sp.simplify(eK_shift / eK)
target = sp.exp(-I * phase(K, w, S, tau))
ok1 = sp.simplify(ratio - target) == 0
ok1b = all(sp.diff(ratio, v) == 0 or sp.simplify(sp.diff(ratio, v)) == 0 for v in (x1, x2, x3, t))
ok1c = sp.simplify(sp.Abs(target).rewrite(sp.exp)) == 1 or sp.simplify(target * sp.conjugate(target)) == 1
report("V1", "EXACT", ok1 and ok1b and ok1c,
       "plane wave: translate = unit phase exp(-i(<k,s> - w tau)), independent of the place")

# V2: the character law: the phase of X + X' is the sum (exp of a linear form composes).
s1p, s2p, s3p, taup = sp.symbols('s1p s2p s3p taup', real=True)
lamX = sp.exp(-I * phase(K, w, S, tau))
lamXp = sp.exp(-I * phase(K, w, (s1p, s2p, s3p), taup))
lamSum = sp.exp(-I * phase(K, w, (s1 + s1p, s2 + s2p, s3 + s3p), tau + taup))
report("V2", "EXACT", sp.simplify(lamSum - lamX * lamXp) == 0, "lambda(X + X') = lambda(X) lambda(X')")

# V3: off SR. The same wave placed where the clock rate differs: by A3.2 its frequency in one
# frame's units is multiplied by the ratio Gamma of the clock rates. The image of e_K is then
# e_{K'} with w' = Gamma w; the ratio image / e_K depends on the moment t unless Gamma = 1 or w = 0,
# so e_K is not multiplied by one number: no unit phase per mode.
eK_moved = sp.exp(I * phase(K, G * w, [Y[i] - S[i] for i in range(3)], t - tau))
r3 = sp.simplify(eK_moved / eK)
d3 = sp.simplify(sp.diff(r3, t) / r3)
ok3 = sp.simplify(d3 - (-I * (G - 1) * w)) == 0
report("V3", "EXACT", ok3, "d/dt log(image/e_K) = -i (Gamma - 1) w: zero only for Gamma = 1 or w = 0")

# V4: two modes with one wave vector and two frequencies (b1, b2; w1 != w2). The overlap on M3 at
# the moment t, per unit volume (the mean over M3), with the copy shifted by X = (s, tau):
# sum_{n,m} conj(b_n) b_m exp(i(w_n - w_m) t) exp(i(w_m tau - <k,s>)).
b1, b2 = sp.symbols('b1 b2')
w1, w2 = sp.symbols('w1 w2', real=True)
ks = k1 * s1 + k2 * s2 + k3 * s3
bs = [b1, b2]
ws = [w1, w2]
O_t = sum(sp.conjugate(bs[n]) * bs[m] * sp.exp(I * (ws[n] - ws[m]) * t) * sp.exp(I * (ws[m] * tau - ks))
          for n in range(2) for m in range(2))
mode_pair = sum(sp.conjugate(bs[n]) * bs[n] * sp.exp(I * (ws[n] * tau - ks)) for n in range(2))
cross = sp.simplify(sp.expand(O_t - mode_pair))
cross_expected = (sp.conjugate(b1) * b2 * sp.exp(I * (w1 - w2) * t) * sp.exp(I * (w2 * tau - ks))
                  + sp.conjugate(b2) * b1 * sp.exp(I * (w2 - w1) * t) * sp.exp(I * (w1 * tau - ks)))
ok4a = sp.simplify(sp.expand(cross - cross_expected)) == 0
# the cross term depends on t when w1 != w2 and b1 b2 != 0: its t-derivative at t = 0 is not zero
dcross = sp.diff(cross_expected, t).subs({t: 0, tau: 0, s1: 0, s2: 0, s3: 0, b1: 1, b2: 1})
ok4b = sp.simplify(dcross - (I * (w1 - w2) + I * (w2 - w1))) == 0  # = 0 identically at b1=b2=1? check below
# use b1 = 1, b2 = i to show the t-dependence does not cancel
dcross2 = sp.simplify(sp.diff(cross_expected, t).subs({t: 0, tau: 0, s1: 0, s2: 0, s3: 0, b1: 1, b2: I}))
ok4c = sp.simplify(dcross2 - (-2 * (w1 - w2))) == 0
# the mean over t in [-T, T] removes the cross term (w1 != w2): the integral is exactly
# 2 sin(dw T)/dw, so the mean is sin(dw T)/(dw T), of modulus at most 1/(|dw| T) -> 0.
T = sp.symbols('T', positive=True)
dw = sp.symbols('dw', real=True, nonzero=True)
int4 = sp.integrate(sp.exp(I * dw * t), (t, -T, T))
ok4d = sp.simplify((int4 - 2 * sp.sin(dw * T) / dw).rewrite(sp.exp)) == 0
report("V4", "EXACT", ok4a and ok4c and ok4d,
       "one wave vector, two frequencies: overlap at a moment = mode pairing + a cross term that depends on t; the mean over time removes it")

# V5: a measure on M3 that is not the same at every place: w(x) = 1 + a cos(q x) along one
# direction. Two plane waves whose wave vectors differ by q have mean pairing a/2 != 0, so the
# overlap is not the mode pairing there (the general statement: the pairing of e_k, e_k' is the
# Fourier coefficient of w at k - k').
xx = sp.symbols('xx', real=True)
a, q, kk = sp.symbols('a q kk', real=True, nonzero=True)
L = sp.symbols('L', positive=True)
integrand = sp.exp(-I * kk * xx) * sp.exp(I * (kk + q) * xx) * (1 + a * sp.cos(q * xx))
# integral over [-L, L], exactly: a L + B(L) with B = 2 sin(qL)/q + a sin(2qL)/(2q), |B| bounded,
# so the mean over [-L, L] is a/2 + B/(2L) -> a/2.
I5 = sp.integrate(sp.expand(integrand.rewrite(sp.exp)), (xx, -L, L))
B5 = 2 * sp.sin(q * L) / q + a * sp.sin(2 * q * L) / (2 * q)
ok5 = sp.simplify((I5 - a * L - B5).rewrite(sp.exp)) == 0
report("V5", "EXACT", ok5, "nonuniform volume w = 1 + a cos(qx): pairing of e_k and e_(k+q) is a/2, not zero")

# V6: polarization, two modes with pairing g = <e1, e2> and unit phases l1, l2:
# overlap(b) - mode_pairing(b) = conj(b1) b2 l2 g + conj(b2) b1 l1 conj(g).
g = sp.symbols('g')
l1, l2 = sp.symbols('l1 l2')
def diff_at(c1, c2):
    return sp.conjugate(c1) * c2 * l2 * g + sp.conjugate(c2) * c1 * l1 * sp.conjugate(g)
d11 = sp.expand(diff_at(1, 1))
d1i = sp.expand(diff_at(1, I))
combo = sp.simplify(sp.expand((d11 - I * d1i) / 2))
ok6 = sp.simplify(combo - l2 * g) == 0
report("V6", "EXACT", ok6, "(D(1,1) - i D(1,i))/2 = l2 g: zero cross terms for every b force g = 0")

# V7: positive definiteness. A group of maps that keeps the inner product (a diagonal unit phase per
# mode) gives a positive-semidefinite matrix [phi(X_b - X_a)]; a group that does not (T_X = e^{cX})
# gives phi(X) = e^{cX} |psi|^2, whose 2x2 matrix is not Hermitian.
mp.mp.dps = 60
import random
random.seed(20261206)
okPD = True
for trial in range(200):
    n_modes = random.randint(2, 6)
    shares = [mp.mpf(random.random()) for _ in range(n_modes)]
    tot = sum(shares)
    shares = [p / tot for p in shares]
    Ks = [mp.mpf(random.uniform(-3, 3)) for _ in range(n_modes)]
    pts = [mp.mpf(random.uniform(-5, 5)) for _ in range(random.randint(2, 6))]
    def phi(X):
        return sum(p * mp.expj(Kj * X) for p, Kj in zip(shares, Ks))
    Mx = mp.matrix(len(pts), len(pts))
    for i_, Xa in enumerate(pts):
        for j_, Xb in enumerate(pts):
            Mx[i_, j_] = phi(Xb - Xa)
    ev = mp.eighe(Mx)[0] if hasattr(mp, 'eighe') else mp.eig(Mx)[0]
    if min(mp.re(e_) for e_ in ev) < mp.mpf('-1e-50'):
        okPD = False
cx = sp.symbols('cx', real=True, nonzero=True)
dd = sp.symbols('dd', real=True, nonzero=True)
M2 = sp.Matrix([[1, sp.exp(cx * dd)], [sp.exp(-cx * dd), 1]])
okH = sp.simplify(M2 - M2.H) != sp.zeros(2, 2)
report("V7", "60 digits + EXACT", okPD and okH,
       "unit phases: [phi(Xb - Xa)] positive semidefinite (200 random families); e^{cX}: not Hermitian")

# V8: the integrated cross term can vanish where the pointwise product does not. Two modes of equal
# share, k and -k (the particle's own frame), at the zero 2 k s = pi of the pairing:
# conj(psi(x)) psi(x - s) is not zero at x = 0, while the mean over x is zero.
kq = sp.symbols('kq', positive=True)
psi = lambda xv: (sp.exp(I * kq * xv) + sp.exp(-I * kq * xv)) / sp.sqrt(2)
sz = sp.pi / (2 * kq)
pointwise = sp.simplify(sp.conjugate(psi(xx)) * psi(xx - sz))
ok8a = sp.simplify(pointwise.subs(xx, sp.pi / (4 * kq))) != 0
I8 = sp.integrate(sp.expand((sp.conjugate(psi(xx)) * psi(xx - sz)).rewrite(sp.exp)), (xx, -L, L))
ok8b = sp.simplify(I8.rewrite(sp.exp)) == 0  # zero for every L (the product is sin(2 kq x), odd)
report("V8", "EXACT", ok8a and ok8b,
       "equal shares k, -k at 2ks = pi: pointwise product nonzero somewhere, integrated overlap zero")

# V9 (COR, 60 digits): Plancherel in one distance coordinate for a packet of two Gaussians with
# different centres of wave number (not load bearing; the general statement is Plancherel's theorem):
# int conj(psi(x)) psi(x - s) dx = (1/2pi) int |psihat(k)|^2 e^{-iks} dk.
def psi_x(xv):
    return mp.exp(-xv**2 / 2) * (mp.expj(mp.mpf('0.7') * xv) + mp.mpf('0.4') * mp.expj(mp.mpf('-1.9') * xv))
def psihat(kv):
    g0 = lambda kc: mp.sqrt(2 * mp.pi) * mp.exp(-(kv - kc)**2 / 2)
    return g0(mp.mpf('0.7')) + mp.mpf('0.4') * g0(mp.mpf('-1.9'))
ok9 = True
for sv in [mp.mpf('0.3'), mp.mpf('1.7'), mp.mpf('-2.2')]:
    lhs = mp.quad(lambda xv: mp.conj(psi_x(xv)) * psi_x(xv - sv), [-mp.inf, 0, mp.inf])
    rhs = mp.quad(lambda kv: abs(psihat(kv))**2 * mp.expj(-kv * sv), [-mp.inf, 0, mp.inf]) / (2 * mp.pi)
    if abs(lhs - rhs) > mp.mpf('1e-45'):
        ok9 = False
report("V9", "COR 60 digits", ok9, "translate overlap = mode pairing of |psihat|^2 (Plancherel), three steps")

# V10 (EXACT): the clock rate along a ray: f(y + (n+1)s) = f(y + ns) for every n and f -> 1 along
# the ray give f(y) = 1 (logic; the scratch Lean `clock_one_of_shift_invariant`). Checked here on
# the closed form f = exp(-W/C^2) with W the integral of f . dr from y to infinity: a shift that
# keeps f at every place of the ray keeps W, and W -> 0 along the ray, so W(y) = 0.
Wsym = sp.symbols('W', real=True)
fW = sp.exp(-Wsym)
ok10 = sp.solve(sp.Eq(fW, 1), Wsym) == [0]
report("V10", "EXACT", ok10, "f = exp(-W/C^2) = 1 exactly when W = 0")

print(f"{sum(results)} PASS of {len(results)}")
sys.exit(0 if all(results) else 1)
