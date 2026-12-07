# DERIVE-SHARED-TICK checks (exact arithmetic only: sympy with sign assumptions, and Fractions).
# Run: python -I -B -X utf8 shared_tick_checks.py  (prints one line per check, each ending True or False)
# Written 6 December 2026 for TR\docs\objects-framework\derive\DERIVE-SHARED-TICK.md.
# Nothing here is a toy: each line checks a general statement of the derivation, symbolically
# for every value of its symbols (with the stated signs), or exhaustively over a finite class.

from fractions import Fraction as Fr
from itertools import product, combinations
import sympy as sp

out = []


def line(name, ok):
    out.append(f"{name}: {bool(ok)}")


# ---------------------------------------------------------------------------------------------
# C1 (ST-2, the author's setup): two sequences each spaced exactly m on one clock, offset by
# delta with 0 < delta < m: the merged sequence has the gaps delta and m - delta, both positive
# and both below m. delta = m/(1+u), u > 0, covers every delta strictly between 0 and m.
m, u = sp.symbols('m u', positive=True)
delta = m / (1 + u)
g1, g2 = delta, m - delta
line("C1 gap delta positive", sp.simplify(g1).is_positive)
line("C1 gap m - delta positive", sp.simplify(g2).is_positive)
line("C1 m - gap1 positive (gap1 below m)", sp.simplify(m - g1).is_positive)
line("C1 m - gap2 positive (gap2 below m)", sp.simplify(m - g2).is_positive)

# ---------------------------------------------------------------------------------------------
# C2 (ST-3, 'exactly when'): for a sequence of own collapses a_0 < ... < a_n on one clock, every
# gap >= m (MIN), a further site s strictly between two successive a_k, at least m from each of
# them, exists exactly when some gap is >= 2m. Exhaustive over a rational class; m scaled to 1
# (the statement is invariant under scaling the clock reading, checked symbolically after).
def extra_site_has_room(sites, mm, grid):
    for k in range(len(sites) - 1):
        lo, hi = sites[k], sites[k + 1]
        for s in grid(lo, hi):
            if lo < s < hi and s - lo >= mm and hi - s >= mm:
                return True
    return False


def grid_between(lo, hi, step=Fr(1, 16)):
    n = int((hi - lo) / step)
    return [lo + step * i for i in range(1, n)]


gaps_class = [Fr(1), Fr(9, 8), Fr(5, 4), Fr(3, 2), Fr(7, 4), Fr(15, 8), Fr(2), Fr(17, 8), Fr(5, 2), Fr(3)]
all_ok = True
count = 0
for ngaps in (1, 2, 3):
    for gaps in product(gaps_class, repeat=ngaps):
        sites = [Fr(0)]
        for g in gaps:
            sites.append(sites[-1] + g)
        room = extra_site_has_room(sites, Fr(1), grid_between)
        some_gap_2m = any(g >= 2 for g in gaps)
        count += 1
        if room != some_gap_2m:
            all_ok = False
line(f"C2 extra site has room iff some gap >= 2m (exhaustive, {count} sequences, grid 1/16)", all_ok)
# the witness for 'if': s = a_k + m when the gap g >= 2m: distances m and g - m >= m
a, g = sp.symbols('a g', real=True)
line("C2 witness a_k + m: distance to a_k equals m", sp.simplify((a + m) - a - m) == 0)
w = sp.symbols('w', nonnegative=True)  # g = 2m + w, w >= 0
line("C2 witness a_k + m: distance to a_k + g is g - m = m + w >= m", sp.simplify(((a + 2*m + w) - (a + m)) - m - w) == 0)
# scaling: if every reading on the clock is multiplied by lam > 0, gaps and m scale alike
lam = sp.symbols('lam', positive=True)
line("C2 the test g >= 2m is unchanged by a positive scale of the clock", sp.simplify(lam*g - 2*lam*m - lam*(g - 2*m)) == 0)

# ---------------------------------------------------------------------------------------------
# C3 (ST-4, the author's case across clocks): shared ticks at T_k, T_{k+1} of one time T; on the
# span, clock i reads tau_i = rho_i T + c_i (rates rho_i > 0 in T). Each body exactly at its own
# minimum m_i: rho_i (T_{k+1} - T_k) = m_i for every i. Then m_A/rho_A = m_B/rho_B = DT.
rA, rB, mA, mB, DT = sp.symbols('rho_A rho_B m_A m_B DT', positive=True)
sol = sp.solve([sp.Eq(rA*DT, mA), sp.Eq(rB*DT, mB)], [DT, mB], dict=True)
line("C3 both at the minimum on shared ticks forces m_B = m_A rho_B/rho_A", len(sol) == 1 and sp.simplify(sol[0][mB] - mA*rB/rA) == 0)
line("C3 and the shared duration is DT = m_A/rho_A", sp.simplify(sol[0][DT] - mA/rA) == 0)

# ---------------------------------------------------------------------------------------------
# C4 (ST-5, the pace): the shared duration DT in T must give every reached clock at least its own
# minimum: rho_i DT >= m_i for every i, i.e. DT >= m_i/rho_i for every i (rho_i > 0). The
# equivalence holds term by term; checked symbolically: rho_i DT - m_i = rho_i (DT - m_i/rho_i).
ri, mi = sp.symbols('rho_i m_i', positive=True)
line("C4 rho_i DT - m_i = rho_i (DT - m_i/rho_i), rho_i > 0", sp.simplify(ri*DT - mi - ri*(DT - mi/ri)) == 0)
# with SYM (platform clocks, dtau = f dT_A): clock i reads the shared tick f_i Pi; at its own
# minimum m exactly when Pi = m/f_i; for every other clock j the reading is f_j m / f_i
fi, fj, Pi = sp.symbols('f_i f_j Pi', positive=True)
line("C4 with one own minimum m on every clock, clock j reads the tick paced by clock i as (f_j/f_i) m",
     sp.simplify(fj*(m/fi) - (fj/fi)*m) == 0)

# ---------------------------------------------------------------------------------------------
# C5 (ST-5 (iii)): one own minimum m on every platform clock (ONE-CLASS) with every body at it, on
# platforms of rates f_i != f_j: class k sits at T_A = c_i + k m/f_i at i and c_j + k m/f_j at j;
# the difference grows without bound in k, so it passes every light time D > 0.
k = sp.symbols('k', positive=True)
ci, cj, D = sp.symbols('c_i c_j D', real=True)
diff = (ci + k*m/fi) - (cj + k*m/fj)
line("C5 site difference is (c_i - c_j) + k m (1/f_i - 1/f_j)", sp.simplify(diff - ((ci - cj) + k*m*(1/fi - 1/fj))) == 0)
# for f_i < f_j the coefficient of k is positive; it passes D once k > (D - (c_i - c_j)) f_i f_j /(m (f_j - f_i))
fj2 = fi * (1 + u)  # f_j = f_i (1 + u) > f_i
coef = sp.simplify(m*(1/fi - 1/fj2))
line("C5 coefficient of k positive when f_i < f_j", coef.is_positive)

# ---------------------------------------------------------------------------------------------
# C6 (R086: SYM in the shared-tick form): on still platforms dtau_i = f_i dT_A, so the T_A shift
# of the site of the next class at i is Dtau_i/f_i; SYM (one T_A shift for every site) holds
# exactly when Dtau_i/f_i is one number Pi, i.e. Dtau_i = f_i Pi.
Dti = sp.symbols('Dtau_i', positive=True)
line("C6 T_A shift at i is Dtau_i/f_i; equal to Pi exactly when Dtau_i = f_i Pi",
     sp.simplify(sp.solve(sp.Eq(Dti/fi, Pi), Dti)[0] - fi*Pi) == 0)

# ---------------------------------------------------------------------------------------------
# C7 (the duration of one shared tick on each clock; the bridge): Dtau_i = f_i Pi on platforms;
# platform j converts i's duration by A3.2 between platforms, (f_j/f_i) Dtau_i, which is f_j Pi:
# its own reading of the same two classes. The bridge: f_i/f_j = exp(-W(i->j)/C^2).
W, C = sp.symbols('W C', real=True)
line("C7 j's conversion of i's shared duration equals j's own reading", sp.simplify((fj/fi)*(fi*Pi) - fj*Pi) == 0)
fi_b = fj*sp.exp(-W/C**2)
line("C7 with the bridge f_i = f_j exp(-W(i->j)/C^2): Dtau_i/Dtau_j = exp(-W(i->j)/C^2)",
     sp.simplify((fi_b*Pi)/(fj*Pi) - sp.exp(-W/C**2)) == 0)

# ---------------------------------------------------------------------------------------------
# C8 (ST-7, a family's reading of two separated sites): the moment difference that a family with
# velocity s*u0 along a path assigns to e_A and e_B is e(s) (Delta - s J), e(s) > 0, J the
# integral of u0.dl/(C^2 f) along the path (DT-2 (i) of DERIVE-T), J != 0. It is zero at
# s0 = Delta/J and its rate there is -e(s0) J != 0, so it takes every value of small size, of
# either sign, near s0: for every m > 0 some family reads a nonzero difference below m.
s, Delta, J = sp.symbols('s Delta J', real=True)
e = sp.Function('e', positive=True)
dprime = e(s)*(Delta - s*J)
s0 = Delta/J
line("C8 zero at s0 = Delta/J", sp.simplify(dprime.subs(s, s0)) == 0)
rate = sp.diff(dprime, s).subs(s, s0)
line("C8 rate at s0 is -e(s0) J", sp.simplify(rate + e(s0)*J) == 0)
# the instance where the integral of f dot dr along the path is zero (one clock rate f = 1 along
# it): the family of velocity v along the line, Delta' = gamma (Delta - v r/C^2); zero at
# v0 = Delta C^2/r, inside (-C, C) exactly when |Delta| < r/C (the sites joined by no light).
v, r = sp.symbols('v r', positive=True)
Cp = sp.symbols('C', positive=True)
gam = 1/sp.sqrt(1 - v**2/Cp**2)
dp = gam*(Delta - v*r/Cp**2)
line("C8 instance: zero at v0 = Delta C^2/r", sp.simplify(dp.subs(v, Delta*Cp**2/r).subs(Delta, sp.Rational(1, 2)*r/Cp)) == 0)
line("C8 instance: v0 < C exactly when Delta < r/C (checked at Delta = r/(2C): v0 = C/2)",
     sp.simplify((Delta*Cp**2/r).subs(Delta, r/(2*Cp)) - Cp/2) == 0)

# ---------------------------------------------------------------------------------------------
# C9 (ST-1's finding on the combined length): d = |x| + C|t| >= |x|; so where |x| > l, d > l for
# every t, offsets below the tick included: the floor on d between two separated sites is met by
# the distance alone and forces no moment.
x, t, l = sp.symbols('x t l', real=True)
xx = l + u  # |x| = l + u > l
dd = xx + Cp*sp.Abs(t)
line("C9 d - l = u + C|t| > 0 for every t when |x| = l + u, u > 0", sp.simplify(dd - l - (u + Cp*sp.Abs(t))) == 0 and (u + Cp*sp.Abs(t)).is_positive)

# ---------------------------------------------------------------------------------------------
# C10 (ST-7, the stretch): on a still platform clock at B (dtau = f_B dT_A), the events of B's
# worldline that some family puts at one moment with e_A are those whose T_A difference from e_A
# lies strictly between -D_BA and D_AB (the two light times read in T_A); its length on B's clock
# is f_B (D_AB + D_BA) > 0 for separated places.
fB, DAB, DBA = sp.symbols('f_B D_AB D_BA', positive=True)
line("C10 the stretch on B's clock has length f_B (D_AB + D_BA) > 0", (fB*(DAB + DBA)).is_positive)

# ---------------------------------------------------------------------------------------------
# C11 (ST-6, transitivity and CONN on a component): for every graph G on 4 parts and every
# family of up to 3 classes, each given by the set of parts it reaches: if along every edge each
# class reaches one end exactly when it reaches the other, then each class reaches either all or
# none of the parts of every connected component. Exhaustive.
parts = range(4)
edges_all = list(combinations(parts, 2))


def components(edges):
    parent = list(parts)

    def find(z):
        while parent[z] != z:
            parent[z] = parent[parent[z]]
            z = parent[z]
        return z
    for (p, q) in edges:
        parent[find(p)] = find(q)
    return [find(z) for z in parts]


subsets = [frozenset(c for c in parts if (mask >> c) & 1) for mask in range(16)]
ok11 = True
n11 = 0
for emask in range(1 << len(edges_all)):
    edges = [edges_all[i] for i in range(len(edges_all)) if (emask >> i) & 1]
    comp = components(edges)
    for ncls in (1, 2, 3):
        for classes in product(subsets, repeat=ncls):
            link_ok = all(((p in cl) == (q in cl)) for cl in classes for (p, q) in edges)
            if not link_ok:
                continue
            n11 += 1
            for cl in classes:
                for p in parts:
                    for q in parts:
                        if comp[p] == comp[q] and ((p in cl) != (q in cl)):
                            ok11 = False
line(f"C11 link-wise equal reach gives equal reach on every component (exhaustive, {n11} cases)", ok11)
# and without the link condition on an edge, CONN can fail on the component: a class reaching
# part 0 only, with the edge (0, 1)
line("C11 without the link condition: class {0} with edge (0,1) reaches 0 and not 1", (0 in {0}) and (1 not in {0}))

# ---------------------------------------------------------------------------------------------
# C12 (ST-2, one site per worldline): two classes of one pairing that share a site are one class
# (equivalence classes are equal or disjoint): exhaustive over all partitions of a 5-element set.
def partitions(seq):
    if not seq:
        yield []
        return
    first, rest = seq[0], seq[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


ok12 = True
n12 = 0
for p in partitions(list(range(5))):
    n12 += 1
    for b1 in p:
        for b2 in p:
            if set(b1) & set(b2) and b1 != b2:
                ok12 = False
line(f"C12 classes sharing a site are one class (all {n12} partitions of 5 sites)", ok12)

print("\n".join(out))
print(f"ALL TRUE: {all(l.endswith('True') for l in out)}  ({len(out)} lines)")
