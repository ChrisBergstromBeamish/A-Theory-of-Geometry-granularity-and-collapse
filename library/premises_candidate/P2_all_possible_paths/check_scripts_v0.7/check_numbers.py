import itertools, re, sys
from fractions import Fraction
from math import comb
import mpmath
import sympy as sp

doc_path = sys.argv[1]
doc = open(doc_path, encoding='utf-8').read()

print('=== refused words in v0.6 (whole-word, case-insensitive) ===')
words = ['field', 'fields', 'operator', 'operators', 'flux', 'law', 'laws', 'pull', 'pulls',
         'weight', 'weights', 'matter', 'matters', 'history', 'histories', 'store', 'stored',
         'merge', 'merged', 'count', 'counts', 'counted', 'counting', 'process', 'processes',
         'stage', 'stages', 'shape', 'shapes', 'bookkeeping', 'record', 'records', 'recorded',
         'event horizon', 'light cone', 'gravitational coupling', 'charge coupling']
lines = doc.split('\n')
for w in words:
    pat = re.compile(r'(?<![A-Za-z])' + re.escape(w) + r'(?![A-Za-z])', re.I)
    for i, ln in enumerate(lines, 1):
        for m in pat.finditer(ln):
            s = max(0, m.start() - 60); e = min(len(ln), m.end() + 60)
            print(f'{w!r} line {i}: ...{ln[s:e]}...')

print('=== M10c: G_2 ===')
mpmath.mp.dps = 60
q = Fraction(6090**2, 795 * 15000000)
print('h^2/(lambda dz) =', q)
G2 = 1 + 2 * mpmath.fsum(mpmath.exp(2j * mpmath.pi * mpmath.mpf(41209) * k * k / 13250000) for k in range(1, 9))
print('Re', mpmath.nstr(G2.real, 50)); print('Im', mpmath.nstr(G2.imag, 50))
print('|G2|', mpmath.nstr(abs(G2), 50)); print('|G2|^-2', mpmath.nstr(1 / abs(G2) ** 2, 50))
# check: path a->m->a with phase 2*pi*(dx)^2/(lambda dz) total (two steps, each pi dx^2/(lambda dz))
print('=== M10c smallest instance (2 places, swap table) ===')
K = [[0, 1], [1, 0]]
full = sum(K[0][m] * K[m][0] for m in range(2))
noturn = sum(K[0][m] * K[m][0] for m in range(2) if (m - 0) * (0 - m) >= 0)
print('full', full, 'no turn', noturn)

print('=== M10d brute force ===')
P = 17; mid = 8; n = 5
tot = 0; noturn = 0
for seq in itertools.product(range(P), repeat=n):
    xs = (mid,) + seq
    signs = [1 if b > a else -1 for a, b in zip(xs, xs[1:]) if b != a]
    t = sum(1 for a, b in zip(signs, signs[1:]) if a != b)
    tot += 1
    if t == 0:
        noturn += 1
print('total', tot, 'no turn', noturn, 'turn', tot - noturn, 'C(13,5)', comb(13, 5))
print('102^5 =', 102 ** 5)
# general start: alpha above, beta below
for (Pp, a_, n_) in [(5, 1, 3), (6, 4, 4), (7, 0, 3), (17, 8, 5), (4, 2, 2)]:
    b_ = Pp - 1 - a_
    cnt = 0
    for seq in itertools.product(range(Pp), repeat=n_):
        xs = (b_,) + seq  # start index b_ has b_ below and a_ above
        signs = [1 if y > x else -1 for x, y in zip(xs, xs[1:]) if y != x]
        if all(s == signs[0] for s in signs):
            cnt += 1
    print(f'P={Pp} above={a_} below={b_} n={n_}: no-turn {cnt}, formula {comb(a_ + n_, n_) + comb(b_ + n_, n_) - 1}')

print('=== M11c: T_N(j; tau) ===')
tau = sp.symbols('tau')
def T(N):
    d = {}
    for s in itertools.product([1, -1], repeat=N):
        j = sum(s)
        ch = sum(1 for a, b in zip(s, s[1:]) if a != b)
        d[j] = sp.expand(d.get(j, 0) + tau ** ch)
    return d
for N in range(0, 6):
    print(N, T(N))
# N=3 pairs: tau and -2 - tau
T3 = T(3)
for j, p in T3.items():
    print('N=3 j', j, 'p(tau) - p(-2-tau) =', sp.simplify(p - p.subs(tau, -2 - tau)))
# N=4: omega and omega^2
w = sp.exp(2 * sp.pi * sp.I / 3)
T4 = T(4)
for j, p in T4.items():
    print('N=4 j', j, sp.nsimplify(sp.simplify(sp.expand(p.subs(tau, w)))), sp.nsimplify(sp.simplify(sp.expand(p.subs(tau, w ** 2)))))
# N=2: tau/2 at j = 0
T2 = T(2)
print('N=2: 2^-2 T_2(0) =', sp.simplify(T2[0] / 4))
# M16 trip with the M11c steps: n forward then n back, one turn
for nn in range(1, 4):
    s = [1] * nn + [-1] * nn
    ch = sum(1 for a, b in zip(s, s[1:]) if a != b)
    print('trip n', nn, 'changes', ch, 'factor 2^-2n tau^ch =', sp.Rational(1, 4 ** nn) * tau ** ch)

print('=== M14 ===')
dx = Fraction(9744, 10 ** 8); dz = Fraction(15, 1000); lam = Fraction(795, 10 ** 9)
b = dx ** 4 / (8 * dz ** 3)
print('bound', b, '=', mpmath.nstr(mpmath.mpf(b.numerator) / b.denominator, 30))
print('bound/lambda', b / lam, ' phase bound = pi *', 2 * b / lam)
print('decimal exact?', b.denominator, sp.factorint(b.denominator))
print('=== M15 ===')
u = (sp.sqrt(5) - 1) / 2
print('u^2+u', sp.simplify(u ** 2 + u), ' u/(1-u^2)', sp.simplify(u / (1 - u ** 2)))
d = sp.symbols('d', positive=True)
for dd in [3, 4, 5]:
    print(dd, sp.simplify(sp.gamma(sp.Rational(dd, 2) - 1) / (4 * sp.pi ** sp.Rational(dd, 2))))
# M7c exact formula check
for th in [0.3, 1.7, 2.9]:
    for R in [1, 5, 12]:
        z = mpmath.exp(1j * th)
        S = mpmath.fsum(z ** r for r in range(R))
        print(th, R, mpmath.nstr(abs(S) / R, 20), mpmath.nstr(abs(mpmath.sin(R * th / 2)) / (R * abs(mpmath.sin(th / 2))), 20))
# M7c |z|>1 lower bound and |z|<1 bound
for zz in [1.3 + 0.2j, 0.5 - 0.6j, -0.9j]:
    z = mpmath.mpc(zz)
    for R in [1, 4, 9]:
        S = mpmath.fsum(z ** r for r in range(R))
        print(zz, R, '|S|', mpmath.nstr(abs(S), 15), ' 2/|1-z|', mpmath.nstr(2 / abs(1 - z), 15), ' (|z|^R-1)/(1+|z|)', mpmath.nstr((abs(z) ** R - 1) / (1 + abs(z)), 15))
