# check_v01_findings.py: checks of Codex's findings on COLLAPSE_MATH_UNDER_EACH_SENTENCE_v0.1.md
# Run: python -I -B -X utf8 check_v01_findings.py <path of msg_46 file>
# Exact arithmetic with fractions where the quantities are rational; complex floats only for
# the group checks of N19d (a check of an identity, not a value that is carried anywhere).
import sys, itertools, cmath, math
from fractions import Fraction as Fr

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and cond

# N2a: O = {a}, passes(a) false, b_a = 1  ->  Q_pass = 0, odds undefined
b = {'a': 1}; passes = {'a': False}
Q_pass = sum((b[o] ** 2 if passes[o] else 0) for o in b)
check('N2a: Q_pass = 0 when the only label does not pass', Q_pass == 0)

# N2b: P = (1, 0), K = {1}: s = 1 and Q = P (factor 1, the zero stays zero)
P = [Fr(1), Fr(0)]; K = [0]; s = sum(P[i] for i in K)
Q = [P[i] / s if i in K else Fr(0) for i in range(2)]
check('N2b: s = 1 gives Q = P', s == 1 and Q == P)

# N2g: the class statement on a small finite model: Pass sets as finite sets of lengths
# A sequence meeting SUCC-OPT and failing NEAREST exists iff some Pass_k has two different lengths.
def exists_bad(pass_lengths):
    # choose one element per k; NEAREST holds iff each choice is the minimum of its set
    for choice in itertools.product(*pass_lengths):
        if any(c > min(S) for c, S in zip(choice, pass_lengths)):
            return True
    return False
cases = [[[1], [2]], [[1, 1], [3]], [[1, 3], [2]], [[2], [2, 5], [1]], [[4]]]
check('N2g class: bad sequence exists iff some Pass_k has two lengths',
      all(exists_bad(c) == any(len(set(S)) > 1 for S in c) for c in cases))
# two-mode toy: |A| = |cos(W t / 2)|, t_eta = 2 arccos(eta)/W, 3 pi / W passes
W = 2.0
for eta in [0.0, 0.3, 0.9]:
    t_eta = 2 * math.acos(eta) / W
    A = lambda t: abs((cmath.exp(-1j * 1.0 * t) + cmath.exp(-1j * (1.0 + W) * t)) / 2)
    check(f'N2g toy eta={eta}: |A(t_eta)| = eta and 3pi/W passes, t_eta <= pi/W',
          abs(A(t_eta) - eta) < 1e-12 and A(3 * math.pi / W) <= eta + 1e-12 and t_eta <= math.pi / W + 1e-15)

# N13a: exact decimals as fractions; msg_46 prints 0.52 twice
before = [Fr(-1), Fr(0), Fr(1)]
after_i = [Fr('-0.56'), Fr('0.5'), Fr('0.52')]
after_ii = [Fr('-0.56'), Fr('0.5'), Fr('1.52')]
ch_i = [a - b for a, b in zip(after_i, before)]
ch_ii = [a - b for a, b in zip(after_ii, before)]
check('N13a changes (i) = 0.44, 0.5, -0.48', ch_i == [Fr('0.44'), Fr('0.5'), Fr('-0.48')])
check('N13a changes (ii) = 0.44, 0.5, 0.52', ch_ii == [Fr('0.44'), Fr('0.5'), Fr('0.52')])
check('N13a differences (i) 1.06, 0.02; (ii) 1.06, 1.02',
      [after_i[1] - after_i[0], after_i[2] - after_i[1]] == [Fr('1.06'), Fr('0.02')] and
      [after_ii[1] - after_ii[0], after_ii[2] - after_ii[1]] == [Fr('1.06'), Fr('1.02')])
if len(sys.argv) > 1:
    txt = open(sys.argv[1], encoding='utf-8').read()
    check('N13b: msg_46 prints "(0,0,0.52,1)" and "(0,0,0.52)", and no 1.52',
          '(0,0,0.52,1)' in txt and '(0,0,0.52)' in txt and '1.52' not in txt)

# N14a / S14: with three changes the balance needs only the sum at each reading
d = Fr(1); changes = [(0, d), (0, -d / 2), (0, -d / 2)]
check('S14: d, -d/2, -d/2 at one reading balance with no pairwise match',
      sum(x for _, x in changes) == 0)

# N19b: per-space versus per-dimension maps, all maps enumerated on small sets
def configs(sizes):
    return list(itertools.product(*[range(n) for n in sizes]))
def classes_differ(blocks):
    # blocks: list of lists of value-set sizes; return (per-space set != per-dimension set)
    dims = [(a, d) for a, blk in enumerate(blocks) for d in range(len(blk))]
    sizes = [blocks[a][d] for a, d in dims]
    X = configs(sizes)
    idx = {x: i for i, x in enumerate(X)}
    def block_of(x, a):
        return tuple(x[k] for k, (aa, dd) in enumerate(dims) if aa == a)
    # per-dimension maps: one map per dimension
    pd = set()
    for fs in itertools.product(*[list(itertools.product(range(n), repeat=n)) for n in sizes]):
        pd.add(tuple(tuple(fs[k][x[k]] for k in range(len(dims))) for x in X))
    # per-space maps: one map per block on the block's configurations
    bl_conf = [configs(blk) for blk in blocks]
    ps = set()
    for cs in itertools.product(*[list(itertools.product(range(len(C)), repeat=len(C))) for C in bl_conf]):
        out = []
        for x in X:
            y = []
            for a, blk in enumerate(blocks):
                xa = block_of(x, a); ia = bl_conf[a].index(xa)
                y.extend(bl_conf[a][cs[a][ia]])
            out.append(tuple(y))
        ps.add(tuple(out))
    return ps != pd, pd <= ps
cases19 = [[[2, 2]], [[2, 1]], [[1, 1]], [[2], [2]], [[3]], [[2, 2, 1]], [[2, 2, 0]], [[0, 2]], [[]], [[2, 3]]]
for blocks in cases19:
    nonempty = all(n >= 1 for blk in blocks for n in blk)
    cond = any(sum(1 for n in blk if n >= 2) >= 2 for blk in blocks)
    differ, incl = classes_differ(blocks)
    check(f'N19b {blocks}: per-dim within per-space; differ = (nonempty and condition)',
          incl and differ == (nonempty and cond))

# N19c: identity map on {0,1} meets the hypothesis for Cand = {0,1} and contains no constant map
Xc = [0, 1]; fam = [{0: 0, 1: 1}]
produced = {f[x] for f in fam for x in Xc}
check('N19c: family {identity} produces all of Cand without a constant map',
      produced == set(Xc) and all(len(set(f.values())) > 1 for f in fam))

# N19d: right multiplication in the spin factor passes to G/H iff M is diagonal; k_S = I is identity
z = cmath.exp(2j * math.pi / 3)
def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def close(A, B):
    return all(abs(A[i][j] - B[i][j]) < 1e-12 for i in range(len(A)) for j in range(len(A[0])))
Dl = [[z, 0], [0, 1 / z]]
def hpow(a, b):
    Da = [[z ** a, 0], [0, z ** (-a)]]
    return (Da, z ** (a + b), z ** b)   # colour factor as the scalar of zeta^(a+b) I3
def same_class(g1, g2):
    # g = (S, c, u) with colour factor c*U0 for a fixed U0: compare S, the scalar c and u
    for a in range(3):
        for b in range(3):
            Da, cz, uz = hpow(a, b)
            if close(mm(g1[0], Da), g2[0]) and abs(g1[1] * cz - g2[1]) < 1e-12 and abs(g1[2] * uz - g2[2]) < 1e-12:
                return True
    return False
S0 = [[math.cos(0.7), -math.sin(0.7)], [math.sin(0.7), math.cos(0.7)]]
g = (S0, 1.0, cmath.exp(0.3j))
gh1 = (mm(S0, Dl), z, cmath.exp(0.3j))
def right(gg, M):
    return (mm(gg[0], M), gg[1], gg[2])
Mdiag = [[cmath.exp(0.4j), 0], [0, cmath.exp(-0.4j)]]
Moff = [[math.cos(0.4), -math.sin(0.4)], [math.sin(0.4), math.cos(0.4)]]
check('N19d (ii): diagonal M passes to G/H', same_class(right(g, Mdiag), right(gh1, Mdiag)))
check('N19d (ii): a non-diagonal M does not', not same_class(right(g, Moff), right(gh1, Moff)))
I2 = [[1, 0], [0, 1]]
check('N19d (i): k_S = I leaves every representative unchanged', close(mm(I2, S0), S0))

# N20b: product of marginals versus the joint outcome; Codex's other joint distribution
J = {('+', '+'): Fr(3, 4), ('-', '-'): Fr(1, 4), ('+', '-'): Fr(0), ('-', '+'): Fr(0)}
def marg(Jd, k, v):
    return sum(p for key, p in Jd.items() if key[k] == v)
mixed_ind = sum(marg(J, 0, a) * marg(J, 1, b) for a, b in [('+', '-'), ('-', '+')])
check('N20b toy: independent draws give mixed 3/8', mixed_ind == Fr(3, 8))
J2 = {('+', '+'): Fr(1, 2), ('+', '-'): Fr(1, 4), ('-', '+'): Fr(1, 4), ('-', '-'): Fr(0)}
check('N20b: same marginals 3/4, 1/4, mixed 1/2',
      marg(J2, 0, '+') == Fr(3, 4) and marg(J2, 1, '+') == Fr(3, 4) and J2[('+', '-')] + J2[('-', '+')] == Fr(1, 2))

# N21b: factors (1,2) -> (2,4) with equal shares keep the odds
p = [Fr(1), Fr(1)]; vm = [Fr(1), Fr(2)]; vp = [Fr(2), Fr(4)]
odds = lambda v: [p[i] * v[i] / sum(p[j] * v[j] for j in range(2)) for i in range(2)]
check('N21b: unequal increments, equal ratios, odds kept (1/3, 2/3)', odds(vm) == odds(vp) == [Fr(1, 3), Fr(2, 3)])

# N22d class: two passing modes with all the action and different readings: average strictly between
for (s1, q1, q2) in [(Fr(1, 2), Fr(0), Fr(2)), (Fr(1, 3), Fr(5), Fr(-1)), (Fr(9, 10), Fr(1), Fr(2))]:
    wt = q1 * s1 + q2 * (1 - s1)
    check(f'N22d class: share {s1}, readings {q1},{q2}: total strictly between', min(q1, q2) < wt < max(q1, q2))
check('N22d toy: b=(1/sqrt2,1/sqrt2), q=(0,2): total 1, roll e_1 gives 0',
      Fr(0) * Fr(1, 2) + Fr(2) * Fr(1, 2) == 1)

print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED')
