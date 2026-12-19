# Corroboration only (not load bearing) for CHECK_eta_max_literal_reading.md
import sympy as sp
import mpmath as mp
import random

ok = []

# I1: Lemma 1: Re(e^{i phi} A) = 0 for phi = 0 and phi = pi/2 forces A = 0
a, b, phi = sp.symbols('a b phi', real=True)
A = a + sp.I*b
r0 = sp.re(sp.exp(sp.I*0)*A)
r1 = sp.simplify(sp.re(sp.expand(sp.exp(sp.I*sp.pi/2)*A)))
ok.append(("I1 Re at 0 is a, Re at pi/2 is -b", sp.simplify(r0 - a) == 0 and sp.simplify(r1 + b) == 0))
# norm identity ||psi + e^{i phi} psi_a||^2 = 2 + 2 Re(e^{i phi} A) for unit psi, psi_a with <psi,psi_a> = A (C^2 check)
x1, y1, x2, y2 = sp.symbols('x1 y1 x2 y2', real=True)

# I2: the instance: N = 2, shares 1/2, frequencies Omega, 3 Omega, k = 0, step t = pi/(2 Omega)
Om, t = sp.symbols('Omega t', positive=True)
w = [sp.Rational(1, 2), sp.Rational(1, 2)]
om = [Om, 3*Om]
tstep = sp.pi/(2*Om)
Ainst = sum(w[j]*sp.exp(-sp.I*om[j]*tstep) for j in range(2))
ok.append(("I2 A(0, pi/(2 Omega)) = 0", sp.simplify(Ainst) == 0))
# two internal directions u1=(1,0), u2=(0,1), box volume V: psi = (u1+u2)/sqrt(2V), psi_a = (e^{-i pi/2} u1 + e^{-3 i pi/2} u2)/sqrt(2V)
V = sp.symbols('V', positive=True)
psi = sp.Matrix([1, 1])/sp.sqrt(2*V)
psia = sp.Matrix([sp.exp(-sp.I*om[0]*tstep), sp.exp(-sp.I*om[1]*tstep)])/sp.sqrt(2*V)
psia = psia.applyfunc(sp.simplify)
n1 = sp.simplify((psi.H*psi)[0])
n2 = sp.simplify((psia.H*psia)[0])
pt = sp.simplify((psi.H*psia)[0])
ok.append(("I3 |psi(x)|^2 = 1/V", sp.simplify(n1 - 1/V) == 0))
ok.append(("I4 |psi_a(x)|^2 = 1/V", sp.simplify(n2 - 1/V) == 0))
ok.append(("I5 <psi(x),psi_a(x)>_W = 0 at every x (so A = V*0 = 0)", pt == 0))
Bocc = sp.simplify(V*sp.sqrt(n1)*sp.sqrt(n2))
ok.append(("I6 B_occ = 1", Bocc == 1))
E = sp.simplify(sum(w[j]*om[j] for j in range(2)))
ok.append(("I7 E/Q = 2 Omega", sp.simplify(E - 2*Om) == 0))

# I8: scalar contrast: (1 + e^{i s})/sqrt(2) vanishes at s = pi
s = sp.symbols('s', real=True)
ok.append(("I8 scalar equal shares vanish at relative phase pi", sp.simplify(1 + sp.exp(sp.I*sp.pi)) == 0))

# I9: Lemma 2 (a): |A| >= 2 w_max - 1, at 60 digits, random shares and phases (corroboration)
mp.mp.dps = 60
random.seed(20261218)
good = True
for trial in range(2000):
    N = random.randint(1, 7)
    raw = [mp.mpf(random.random()) + mp.mpf('1e-6') for _ in range(N)]
    S = sum(raw)
    ws = [r/S for r in raw]
    th = [mp.mpf(random.random())*2*mp.pi for _ in range(N)]
    Aval = sum(ws[j]*mp.e**(1j*th[j]) for j in range(N))
    if abs(Aval) < 2*max(ws) - 1 - mp.mpf('1e-50'):
        good = False
ok.append(("I9 |A| >= 2 w_max - 1 on 2000 random packets", good))

# I10: Lemma 6's inequality: w_max <= 1/2 => sqrt(w_max) <= sum_{j != m} sqrt(w_j)
good = True
for trial in range(2000):
    N = random.randint(2, 7)
    raw = [mp.mpf(random.random()) + mp.mpf('1e-6') for _ in range(N)]
    S = sum(raw)
    ws = [r/S for r in raw]
    m = max(range(N), key=lambda j: ws[j])
    if ws[m] <= mp.mpf(1)/2:
        if mp.sqrt(ws[m]) > sum(mp.sqrt(ws[j]) for j in range(N) if j != m) + mp.mpf('1e-50'):
            good = False
ok.append(("I10 w_max <= 1/2 implies sqrt amplitudes close a polygon", good))

# I11: polygon lemma constructive check: for shares with w_max <= 1/2, find phases with A = 0 by the induction of Lemma 2
def close(r):
    # returns phases phi with sum r_j e^{i phi_j} = 0 for r with max <= sum of others, len >= 2
    idx = sorted(range(len(r)), key=lambda j: -r[j])
    rs = [r[j] for j in idx]
    ph = close_sorted(rs)
    out = [None]*len(r)
    for pos, j in enumerate(idx):
        out[j] = ph[pos]
    return out

def two_to_length(a_, b_, rho):
    # gamma in [0, pi] with |a + b e^{i gamma}| = rho; returns (phase of a term, phase of b term) giving sum = rho (real positive)
    # cos gamma = (rho^2 - a^2 - b^2)/(2ab)
    c = (rho**2 - a_**2 - b_**2)/(2*a_*b_)
    c = max(min(c, mp.mpf(1)), mp.mpf(-1))
    g = mp.acos(c)
    z = a_ + b_*mp.e**(1j*g)
    beta = mp.arg(z)
    return (-beta, g - beta)

def close_sorted(rs):
    n = len(rs)
    if n == 2:
        return [mp.mpf(0), mp.pi]
    if n == 3:
        p2, p3 = two_to_length(rs[1], rs[2], rs[0])  # r2 e^{ip2} + r3 e^{ip3} = r1
        return [mp.mpf(0), p2 + mp.pi, p3 + mp.pi]
    rho = rs[-2] + rs[-1]
    sub = rs[:-2] + [rho]
    phs = close(sub)
    return phs[:-1] + [phs[-1], phs[-1]]

good = True
worst = mp.mpf(0)
for trial in range(500):
    N = random.randint(2, 8)
    while True:
        raw = [mp.mpf(random.random()) + mp.mpf('1e-6') for _ in range(N)]
        S = sum(raw)
        ws = [r_/S for r_ in raw]
        if max(ws) <= mp.mpf(1)/2 or N == 2:
            break
    if N == 2:
        ws = [mp.mpf(1)/2, mp.mpf(1)/2]
    ph = close(ws)
    Aval = sum(ws[j]*mp.e**(1j*ph[j]) for j in range(N))
    worst = max(worst, abs(Aval))
    if abs(Aval) > mp.mpf('1e-45'):
        good = False
ok.append(("I11 induction of Lemma 2 closes A = 0 on 500 random share vectors (worst |A| %s)" % mp.nstr(worst, 5), good))

for name, v in ok:
    print(("PASS " if v else "FAIL ") + name)
print("%d of %d PASS" % (sum(1 for _, v in ok if v), len(ok)))
