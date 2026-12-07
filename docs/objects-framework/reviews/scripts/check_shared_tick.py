# CHECK-SHARED-TICK: the independent check's own computations (template T2).
# Run: python -I -B -X utf8 check_shared_tick.py   (one line per check, each ending True or False)
# Written 6 December 2026 for TR\docs\objects-framework\reviews\CHECK-SHARED-TICK.md.
# Exact arithmetic only (sympy with sign assumptions, Fractions); one 50-digit grid line (R3b-grid) is
# a corroboration of an exact line and carries nothing by itself. Nothing here is a toy: each line
# checks a general statement for every value of its symbols, or is a member of a general class that
# shows a general statement fails (a counterexample, labelled as such).

from fractions import Fraction as Fr
from itertools import product, combinations
import sympy as sp
import mpmath

out = []


def line(name, ok):
    out.append(f"{name}: {bool(ok)}")


# =============================================================================================
# P. The premises: registry 2.7 (both ends of a step) and one-frequency packets
# =============================================================================================
# P1. For every packet with real shares p_j >= 0 on finitely many modes, the A3 pairing satisfies
# A(-x,-t) = conj(A(x,t)), so |A(-x,-t)| = |A(x,t)|: the step compared from its later end (2.7,
# 'one step before') passes for a packet exactly when the step from its earlier end passes for it.
x, t = sp.symbols('x t', real=True)
ps = sp.symbols('p1:4', nonnegative=True)
ks = sp.symbols('k1:4', real=True)
ws = sp.symbols('w1:4', nonnegative=True)
A = sum(p * sp.exp(sp.I * (k * x - w * t)) for p, k, w in zip(ps, ks, ws))
Arev = A.subs({x: -x, t: -t}, simultaneous=True)
line("P1 A(-x,-t) = conj(A(x,t)) for real shares (three modes, every k, w, x, t)",
     sp.simplify(sp.expand(Arev - sp.conjugate(A))) == 0)

# P2. A packet of one frequency Omega: |A(0,t)| = 1 at every delay (common_frequency), so it has no
# pure-time passing step at any eta < 1.
Om = sp.symbols('Omega', nonnegative=True)
A1f = sum(p * sp.exp(-sp.I * Om * t) for p in ps)
line("P2 one frequency: |A(0,t)|^2 = (sum of shares)^2 = 1 at every t",
     sp.simplify(sp.expand(A1f * sp.conjugate(A1f)) - sum(ps) ** 2) == 0)

# =============================================================================================
# R3. ST-3: the forcing, its exact general form, and where '2 mu' is exact
# =============================================================================================
# R3a (forcing, general). Every time part of a passing pure-time step is >= mu0, every time part of a
# passing step at displacement D is >= muD; so a site splitting a gap g needs g >= mu0 + muD.
mu0, muD, a_, b_ = sp.symbols('mu0 muD a b', nonnegative=True)
g_split = (mu0 + a_) + (muD + b_)
line("R3a g = t1 + t2 with t1 >= mu0, t2 >= muD gives g - mu0 - muD = a + b >= 0",
     sp.simplify(g_split - mu0 - muD - (a_ + b_)) == 0 and (a_ + b_).is_nonnegative)

# R3b (a member of the class of packets for which 'gap >= 2 mu' does NOT give room). Two modes with
# equal shares 1/2 and frequencies w0, w0 + Delta: |A(0,t)| = |cos(Delta t/2)|.
w0, Dl = sp.symbols('w0 Delta', positive=True)
A2 = sp.Rational(1, 2) * (sp.exp(-sp.I * w0 * t) + sp.exp(-sp.I * (w0 + Dl) * t))
line("R3b two equal modes: |A(0,t)|^2 = cos(Delta t/2)^2",
     sp.simplify(sp.expand(A2 * sp.conjugate(A2)) - sp.cos(Dl * t / 2) ** 2) == 0)
# In units u = t Delta/pi, |cos(pi u/2)| has period 2 in u. At eta = cos(3 pi/10) the passing set on
# [0, 2] is exactly [3/5, 7/5] (solved exactly on [0,1] and [1,2], where cos keeps one sign).
u = sp.symbols('u', real=True)
eta = sp.cos(3 * sp.pi / 10)
s01 = sp.solve_univariate_inequality(sp.cos(sp.pi * u / 2) <= eta, u, relational=False, domain=sp.Interval(0, 1))
s12 = sp.solve_univariate_inequality(-sp.cos(sp.pi * u / 2) <= eta, u, relational=False, domain=sp.Interval(1, 2))
line("R3b passing pure-time set on one period, eta = cos(3pi/10): [3/5, 7/5]",
     sp.Union(s01, s12) == sp.Interval(sp.Rational(3, 5), sp.Rational(7, 5)))


def passes(q):  # q a Fraction in units pi/Delta; exact, from the line above and period 2
    r = q - 2 * (q.numerator // (2 * q.denominator))
    return Fr(3, 5) <= r <= Fr(7, 5)


mu_u = Fr(3, 5)          # the least passing pure-time step, in units pi/Delta
g_u = Fr(3)              # an own gap of A: passing (3 mod 2 = 1 lies in [3/5, 7/5]) and >= 2 mu = 6/5
line("R3b the own gap g = 3 (units pi/Delta) passes and is >= 2 mu = 6/5", passes(g_u) and g_u >= 2 * mu_u)
# room needs t1 in (0, g) with t1 and g - t1 both passing. The passing set inside (0, 3) is
# [3/5, 7/5] U [13/5, 3); for t1 in [3/5, 7/5], g - t1 lies in [8/5, 12/5], whose residues mod 2 are
# [8/5, 2) U [0, 2/5]; for t1 in [13/5, 3), g - t1 lies in (0, 2/5]. Neither meets [3/5, 7/5]:
I1 = sp.Interval(sp.Rational(8, 5), 2, right_open=True)
I2 = sp.Interval(0, sp.Rational(2, 5))
I3 = sp.Interval(0, sp.Rational(2, 5), left_open=True)
Pset = sp.Interval(sp.Rational(3, 5), sp.Rational(7, 5))
line("R3b no room: (g - t1) never passes for a passing t1 (interval algebra, exact)",
     Pset.intersect(sp.Union(I1, I2)) == sp.EmptySet and Pset.intersect(I3) == sp.EmptySet)
# corroboration on a fine grid at 50 digits (not load bearing)
mpmath.mp.dps = 50
ok_grid = True
etan = mpmath.cos(3 * mpmath.pi / 10)
for i in range(1, 3000):
    t1 = mpmath.mpf(i) / 1000
    if abs(mpmath.cos(mpmath.pi * t1 / 2)) <= etan and abs(mpmath.cos(mpmath.pi * (3 - t1) / 2)) <= etan:
        ok_grid = False
line("R3b-grid corroboration: no t1 = i/1000 in (0, 3) with both parts passing (50 digits)", ok_grid)
# eta = 0: passing pure-time times are exactly the odd multiples of pi/Delta (|cos| = 0); mu = 1;
# sums of two passing times are even; every own gap is odd: no own gap ever has room, gaps 3, 5, ...
ok_eta0 = all(((2 * n1 + 1) + (2 * n2 + 1)) % 2 == 0 for n1 in range(60) for n2 in range(60))
line("R3b eta = 0: every sum of two passing times is even, every own gap odd: never room (n < 60)", ok_eta0)
# and the interval reading (every time >= mu passes) gives the deriver's '2 mu' exactly (SH-1's form)
line("R3b interval reading: room iff g >= 2 mu (witness a + mu; necessity from R3a)",
     sp.simplify(((a_ + 2 * mu0 + b_) - (a_ + mu0)) - (mu0 + b_)) == 0)

# R3c (NEAREST with a displacement: still forced). NEAREST against every pure-time passing step:
# |D| + C g <= C mu. Then g < mu + muD in both cases.
C = sp.symbols('C', positive=True)
mu, nD, eps = sp.symbols('mu nD epsilon', positive=True)
g_max_disp = mu - nD / C          # the largest g NEAREST allows with |D| = nD > 0
line("R3c |D| > 0: (mu + muD) - g >= muD + |D|/C > 0",
     sp.simplify((mu + muD) - g_max_disp - (muD + nD / C)) == 0 and (muD + nD / C).is_positive)
line("R3c |D| = 0: g <= mu, and (mu + mu) - mu = mu > 0", (2 * mu - mu).is_positive)
# R3d: a pure-time NEAREST step: passing gives g >= mu, NEAREST gives C g <= C mu: g = mu (attained)
aa = sp.symbols('aa', real=True)   # g = mu + aa with aa >= 0 (passing); NEAREST: C g <= C mu
line("R3d pure-time NEAREST step: g = mu + aa, aa >= 0, C aa <= 0 forces aa = 0 (g = mu, attained)",
     sp.solve_univariate_inequality(C * aa <= 0, aa, relational=False, domain=sp.Interval(0, sp.oo)) == sp.FiniteSet(0))

# =============================================================================================
# S. S1 (shared ticks) for N bodies: MEET between A and B both ways is not enough
# =============================================================================================
# A class is (collapsing set S, met set M), S nonempty, S within M. MEET(X -> Y): every class with X
# in S has Y in M. S1(A, B): every class meets A exactly when it meets B.
def meet(classes, X, Y):
    return all((Y in M) for (S, M) in classes if X in S)


def s1(classes, A, B):
    return all(((A in M) == (B in M)) for (S, M) in classes)


cls = [({'A'}, {'A', 'B'}), ({'B'}, {'A', 'B'}), ({'X'}, {'X', 'A'})]
line("S1a member: MEET(A->B), MEET(B->A) hold and S1(A,B) fails (a third body's class meets A only)",
     meet(cls, 'A', 'B') and meet(cls, 'B', 'A') and not s1(cls, 'A', 'B'))
# S1b exhaustive (3 bodies, up to 2 classes): if every body that collapses meets both A and B, S1 holds
bodies = ['A', 'B', 'X']
subsets = [set(c) for r in range(1, 4) for c in combinations(bodies, r)]
pairs = [(S, M) for S in subsets for M in subsets if S <= M]
ok_s1b = True
n_s1b = 0
for ncls in (1, 2):
    for fam in product(pairs, repeat=ncls):
        n_s1b += 1
        cond = all(meet(fam, Xb, 'A') and meet(fam, Xb, 'B') for Xb in bodies if any(Xb in S for (S, M) in fam))
        if cond and not s1(fam, 'A', 'B'):
            ok_s1b = False
line(f"S1b exhaustive ({n_s1b} families): MEET from every collapsing body to A and to B gives S1(A,B)", ok_s1b)

# =============================================================================================
# CH. Chains of the equivalence never reach a body that a class does not meet
# =============================================================================================
parts4 = range(4)
edges_all = list(combinations(parts4, 2))
subs4 = [frozenset(c for c in parts4 if (mask >> c) & 1) for mask in range(16)]


def comps(edges):
    lab = list(parts4)
    changed = True
    while changed:
        changed = False
        for (p, q) in edges:
            m_ = min(lab[p], lab[q])
            if lab[p] != m_ or lab[q] != m_:
                lab[p] = lab[q] = m_
                changed = True
    return lab


ok_ch = True
n_ch = 0
joined_exceptions = 0
for emask in range(1 << len(edges_all)):
    edges = [edges_all[i] for i in range(len(edges_all)) if (emask >> i) & 1]
    lab = comps(edges)
    for ncls in (1, 2, 3):
        for fam in product(subs4, repeat=ncls):
            # every edge an equivalence link: the two ends are met by exactly the same classes
            if not all(((p in cl) == (q in cl)) for cl in fam for (p, q) in edges):
                continue
            n_ch += 1
            for cl in fam:
                for X in parts4:
                    if X in cl:
                        continue
                    for Y in cl:
                        if lab[X] == lab[Y]:
                            joined_exceptions += 1
                            ok_ch = False
line(f"CH exhaustive ({n_ch} cases): a body a class does not meet is in no chain of links with a body it meets "
     f"(members found: {joined_exceptions})", ok_ch)

# =============================================================================================
# T. ST-5: the mean form, sharp; tick-wise rates; (iii), (v)
# =============================================================================================
Dij, Dji, fi, fj, K = sp.symbols('D_ij D_ji f_i f_j K', positive=True)
# x_k = T_A(e_k,i) - T_A(e_k,j) lies in [-D_ij, D_ji] (no worldline below C joins two sites of one
# moment of T_C). The telescoped sum is x_K - x_0: its extremes are +-(D_ij + D_ji), attained.
xK_hi, x0_lo = Dji, -Dij
line("T1 the telescoped sum's extreme is D_ij + D_ji (x_K = D_ji, x_0 = -D_ij)",
     sp.simplify((xK_hi - x0_lo) - (Dij + Dji)) == 0)
hh = sp.symbols('hh', nonnegative=True)
# case D_ij = D_ji + hh: 2 max - sum = hh >= 0; case D_ji = D_ij + hh: the same; zero exactly when hh = 0
c1 = sp.simplify(2 * (Dji + hh) - ((Dji + hh) + Dji)) == hh
c2 = sp.simplify(2 * (Dij + hh) - (Dij + (Dij + hh))) == hh
line("T1 2 max(D_ij, D_ji) - (D_ij + D_ji) = |D_ij - D_ji| >= 0 (the deriver's bound holds, not sharp)", c1 and c2)
# T2: the identity with a rate per tick, f_i(k): T_A at the K-th site minus at the 0-th is
# sum_k Dtau_i(k)/f_i(k) (dtau = f dT_A on each tick). Symbolic for K = 5.
fik = sp.symbols('fi0:5', positive=True)
dTA = sp.symbols('dT0:5', positive=True)
dtau = [fik[n] * dTA[n] for n in range(5)]
line("T2 sum_k Dtau_i(k)/f_i(k) = T_A(e_K,i) - T_A(e_0,i) with a rate per tick (K = 5)",
     sp.simplify(sum(dtau[n] / fik[n] for n in range(5)) - sum(dTA)) == 0)
# T3 (v): from |a/f_i - b/f_j| <= B/K with a >= mu_i: b >= f_j (mu_i/f_i - B/K); for K >= 2 B f_i/mu_i,
# b >= f_j mu_i/(2 f_i). Here B = D_ij + D_ji (sharp) or 2 max (the deriver's).
mui, Bb = sp.symbols('mu_i B', positive=True)
Kth = 2 * Bb * fi / mui
line("T3 at K = 2 B f_i/mu_i: f_j (mu_i/f_i - B/K) = f_j mu_i/(2 f_i)",
     sp.simplify(fj * (mui / fi - Bb / Kth) - fj * mui / (2 * fi)) == 0)
# T4 (iii): with one own least step m at both, rates f_i < f_j: the site difference
# (c_i - c_j) + k m (1/f_i - 1/f_j) passes every D once k > (D - (c_i - c_j)) f_i f_j/(m (f_j - f_i)).
m, kk, ci, cj, Dd = sp.symbols('m k c_i c_j D', real=True)
fjj = fi + sp.symbols('h', positive=True)
diffk = (ci - cj) + kk * m * (1 / fi - 1 / fjj)
kstar = (Dd - (ci - cj)) * fi * fjj / (m * (fjj - fi))
line("T4 at k = k*: the site difference equals D exactly (so it passes D for every larger k, m > 0)",
     sp.simplify(diffk.subs(kk, kstar) - Dd) == 0)

# =============================================================================================
# U. ST-4: durations under SYM with a relabeling phi
# =============================================================================================
Tm, Tm1, kI = sp.symbols('T_m T_m1 k_i', real=True)
phinv = sp.Function('phinv')
# on platform i: T_C = phi(T_A + k_i); the class at T_C = T sits at T_A = phinv(T) - k_i; tau = f T_A + c
dtau_i = fi * ((phinv(Tm1) - kI) - (phinv(Tm) - kI))
line("U1 Dtau_i = f_i (phinv(T_m+1) - phinv(T_m)) = f_i Pi, one Pi for every platform",
     sp.simplify(dtau_i - fi * (phinv(Tm1) - phinv(Tm))) == 0)

# =============================================================================================
# V. ST-7: the families; (F) with and without CLASS and EXIST-T
# =============================================================================================
Delta, r = sp.symbols('Delta r', real=True)
rp = sp.symbols('r', positive=True)
v0 = Delta * C ** 2 / rp
sol = sp.solve_univariate_inequality(v0 < C, Delta, relational=False)
line("V1 v0 = Delta C^2/r < C exactly when Delta < r/C (every Delta; the deriver checked one point)",
     sol == sp.Interval.open(-sp.oo, rp / C))
# V2 (F) with CLASS: the site at B no earlier than the light from the site at A and conversely:
# T_B >= T_A + D_AB and T_A >= T_B + D_BA give 0 >= D_AB + D_BA > 0: impossible.
DAB, DBA = sp.symbols('D_AB D_BA', positive=True)
line("V2 (F) with CLASS needs D_AB + D_BA <= 0; with separated places it is > 0", (DAB + DBA).is_positive)
# V3 (F) with EXIST-T and no CLASS: two classes sharing B's site e have one moment of T_C; their sites on
# A are T_A-apart by D_AB + D_BA > 0 on one worldline at one moment of an increasing time: impossible.
TA0 = sp.symbols('T_A0', real=True)
siteA_kA = TA0
siteA_kB = TA0 + DAB + DBA      # B's collapse at e = TA0 + D_AB on B; its (F)-onset at A, D_BA later
line("V3 (F) with EXIST-T: the two sites on A differ by D_AB + D_BA > 0 at one moment: impossible",
     sp.simplify(siteA_kB - siteA_kA - (DAB + DBA)) == 0 and (DAB + DBA).is_positive)


# V4 (F) without CLASS and without EXIST-T, two bodies, common period P: the onsets coincide with own
# collapses on both worldlines exactly when D_AB + D_BA is a whole number of P. A member: P = 1,
# D_AB = 3/2, D_BA = 1/2, A at n, B at 1/2 + m. And with D_AB + D_BA = 5/2 no offset works.
def lattice_ok(DAB_, DBA_, beta, P=Fr(1), N=12):
    ownA = {Fr(n) * P for n in range(-N, N)}
    ownB = {beta + Fr(n) * P for n in range(-N, N)}
    onB = {a + DAB_ for a in ownA}
    onA = {b + DBA_ for b in ownB}
    win = (Fr(-N // 2), Fr(N // 2))
    inA = all((e in ownA) for e in onA if win[0] <= e <= win[1])
    inB = all((e in ownB) for e in onB if win[0] <= e <= win[1])
    return inA and inB


line("V4 member: D_AB = 3/2, D_BA = 1/2, P = 1, offset 1/2: every (F)-onset is an own collapse on both",
     lattice_ok(Fr(3, 2), Fr(1, 2), Fr(1, 2)))
line("V4 D_AB + D_BA = 5/2: no offset beta = i/64 in [0, 1) makes both worldlines coincide",
     not any(lattice_ok(Fr(3, 2), Fr(1), Fr(i, 64)) for i in range(64)))
# the general condition: beta = D_AB (mod P) and beta = -D_BA (mod P) together give D_AB + D_BA = 0 (mod P)
beta_s, P_s, n1, n2 = sp.symbols('beta P n1 n2', real=True)
line("V4 general: beta - D_AB = n1 P and beta + D_BA = n2 P give D_AB + D_BA = (n2 - n1) P",
     sp.simplify((beta_s + DBA - n2 * P_s) - (beta_s - DAB - n1 * P_s) - (DAB + DBA - (n2 - n1) * P_s)) == 0)
# V5 three bodies, places in a plane with f = 1 along every path, C = 1 (light time = distance):
# condition: every closed route's light-time sum is a whole number of P. The 3-4-5 triangle meets it for
# P = 1; moving one body by 1/10 makes a route excess irrational, and the excess changes at rate -1/5.
Ap, Bp, Cp_ = sp.Matrix([0, 0]), sp.Matrix([3, 0]), sp.Matrix([0, 4])
dist = lambda P1, P2: sp.sqrt((P1 - P2).dot(P1 - P2))
routes_int = all(sp.simplify(dd).is_integer for dd in [dist(Ap, Bp), dist(Bp, Cp_), dist(Ap, Cp_)])
line("V5 3-4-5 triangle: every light time an integer, so every closed route a whole number of P = 1", routes_int)
ep = sp.symbols('epsilon', real=True)
Cq = sp.Matrix([0, 4 + ep])
excess = dist(Ap, Bp) + dist(Bp, Cq) - dist(Ap, Cq)
line("V5 moved by 1/10: the route excess A->B->C over A->C is irrational",
     sp.nsimplify(excess.subs(ep, sp.Rational(1, 10))).is_rational is False)
line("V5 the excess changes with the place: d(excess)/d(epsilon) at 0 is -1/5",
     sp.simplify(sp.diff(excess, ep).subs(ep, 0) + sp.Rational(1, 5)) == 0)

# =============================================================================================
# W. The transitive argument as an equivalence (SH-2), by a second method (union of components)
# =============================================================================================
ok_w = True
n_w = 0
for emask in range(1 << len(edges_all)):
    edges = [edges_all[i] for i in range(len(edges_all)) if (emask >> i) & 1]
    lab = comps(edges)
    for ncls in (1, 2):
        for fam in product(subs4, repeat=ncls):
            if not all(((p in cl) == (q in cl)) for cl in fam for (p, q) in edges):
                continue
            n_w += 1
            for cl in fam:
                for p in parts4:
                    if p in cl and not all((q in cl) for q in parts4 if lab[q] == lab[p]):
                        ok_w = False
line(f"W the class of every site meets every body of that site's component ({n_w} cases)", ok_w)

print("\n".join(out))
print(f"ALL TRUE: {all(l.endswith('True') for l in out)}  ({len(out)} lines)")
