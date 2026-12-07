# third_centre_checks.py: the checks of DERIVE-EXC-THIRD-CENTRE (row R554, attr-exclusion C3's boundary).
# Not load bearing: the derivation is algebra; this script recomputes it in exact integer arithmetic.
# Run: python -I -B -X utf8 third_centre_checks.py   (output: third_centre_checks_output.txt beside it)
#
# Representation data (mathematics): every finite-dimensional representation V_J of the rotations'
# Lie algebra is written in the "shift" basis f_m (m = J, J-1, ..., -J, stored as 2m):
#   Jz f_m = m f_m,  J+ f_m = f_{m+1} (0 at m = J),  J- f_m = (J+m)(J-m+1) f_{m-1}.
# Then [J+, J-] = 2 Jz (checked below), every entry is an integer, and no square root enters.
# A vector of a representation is unchanged by every rotation exactly when it has weight 0 and J+
# sends it to 0 (a highest-weight vector of weight 0 spans a one-dimensional, hence trivial, part).
import os
from fractions import Fraction
from itertools import combinations_with_replacement

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "third_centre_checks_output.txt")
LINES = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


def irrep(twoJ):
    """Basis labels (2m) and the three operators of V_J as dicts {col: {row: value}} (exact)."""
    ms = list(range(twoJ, -twoJ - 1, -2))       # 2m from 2J down to -2J
    Jp, Jm, Jz = {}, {}, {}
    for k, m2 in enumerate(ms):
        Jz[k] = {k: Fraction(m2, 2)}
        Jp[k] = {k - 1: Fraction(1)} if k > 0 else {}
        if k < len(ms) - 1:
            # J- f_m = (J+m)(J-m+1) f_{m-1}; with 2J, 2m: ((2J+2m)/2)((2J-2m+2)/2)
            Jm[k] = {k + 1: Fraction((twoJ + m2) * (twoJ - m2 + 2), 4)}
        else:
            Jm[k] = {}
    return ms, Jp, Jm, Jz


def apply(op, vec):
    out = {}
    for c, x in vec.items():
        for r, y in op.get(c, {}).items():
            out[r] = out.get(r, 0) + x * y
    return {k: v for k, v in out.items() if v != 0}


def add(u, v, s=1):
    out = dict(u)
    for k, x in v.items():
        out[k] = out.get(k, 0) + s * x
    return {k: x for k, x in out.items() if x != 0}


def scale(u, s):
    return {k: s * x for k, x in u.items() if s * x != 0}


def direct_sum(blocks):
    """blocks: list of (labels, Jp, Jm, Jz); returns labels (block, local) and the summed operators."""
    labels, ops = [], [{}, {}, {}]
    off = 0
    for b, (lab, *bops) in enumerate(blocks):
        for loc in range(len(lab)):
            labels.append((b, lab[loc]))
        for o, bo in enumerate(bops):
            for c, col in bo.items():
                ops[o][c + off] = {r + off: v for r, v in col.items()}
        off += len(lab)
    return labels, ops


def tensor(A, B):
    """A, B = (labels, [Jp, Jm, Jz]); returns the tensor product with J = J_A (x) 1 + 1 (x) J_B."""
    la, oa = A
    lb, ob = B
    nb = len(lb)
    labels = [(x, y) for x in la for y in lb]
    ops = []
    for o in range(3):
        op = {}
        for i in range(len(la)):
            for k in range(nb):
                col = {}
                for r, v in oa[o].get(i, {}).items():
                    col[r * nb + k] = col.get(r * nb + k, 0) + v
                for r, v in ob[o].get(k, {}).items():
                    col[i * nb + r] = col.get(i * nb + r, 0) + v
                op[i * nb + k] = {r: v for r, v in col.items() if v != 0}
        ops.append(op)
    return labels, ops


def weight2(label):
    """twice the weight of a basis label of a tensor product built from irreps (nested tuples)."""
    if isinstance(label, tuple) and len(label) == 2 and isinstance(label[0], tuple):
        return weight2(label[0]) + weight2(label[1])
    if isinstance(label, tuple) and len(label) == 2 and isinstance(label[0], int) and not isinstance(label[1], tuple):
        return label[1]  # (block, 2m) of a direct sum
    raise ValueError(label)


def rank(rows):
    """exact rank of a list of sparse rows {col: Fraction}."""
    rows = [dict(r) for r in rows if r]
    r = 0
    pivots = []
    work = rows
    basis = []
    for row in work:
        row = dict(row)
        for (pc, prow) in basis:
            if pc in row:
                f = row[pc] / prow[pc]
                row = add(row, prow, -f)
        if row:
            pc = min(row)
            basis.append((pc, row))
    return len(basis)


def one_pattern_space(twoj, ells):
    """W = (V_l1 + ... + V_ln) (x) V_j, as (labels, ops); labels ((family, 2m_orb), 2m_spin)."""
    orb = direct_sum([irrep(2 * l) for l in ells])
    spn_l, *spn_o = irrep(twoj)
    spn = (spn_l, spn_o)
    # spin labels as (0, 2m) so that weight2 reads them
    spn = ([(0, m) for m in spn_l], spn_o)
    return tensor(orb, spn)


def label_w2(lab):
    (fam, m_orb), (zero, m_s) = lab
    return m_orb + m_s


def invariant_dims(twoj, ells):
    """(dim of the invariant pair waves in the + sector, in the - sector) for W (x) W, exactly."""
    labs, (Jp, Jm, Jz) = one_pattern_space(twoj, ells)
    n = len(labs)
    w2 = [label_w2(l) for l in labs]
    # weight-0 pairs
    pairs_sym = [(x, y) for x in range(n) for y in range(x, n) if w2[x] + w2[y] == 0]
    pairs_asym = [(x, y) for x in range(n) for y in range(x + 1, n) if w2[x] + w2[y] == 0]

    def jplus_image(x, y, sign):
        # J+ on x (x) y + sign * y (x) x, coordinates of W (x) W as x*n + y
        out = {}
        for (a, b, s) in ((x, y, 1), (y, x, sign)):
            for r, v in Jp.get(a, {}).items():
                out[r * n + b] = out.get(r * n + b, 0) + s * v
            for r, v in Jp.get(b, {}).items():
                out[a * n + r] = out.get(a * n + r, 0) + s * v
        return {k: v for k, v in out.items() if v != 0}

    # the kernel of J+ on each weight-0 sector: dim = (number of basis vectors) - rank of the image
    # (the image rows are written as columns of the map; rank of the list of images)
    img_s = [jplus_image(x, y, 1) for (x, y) in pairs_sym]
    img_a = [jplus_image(x, y, -1) for (x, y) in pairs_asym]
    ds = len(pairs_sym) - rank_cols(img_s)
    da = len(pairs_asym) - rank_cols(img_a)
    return ds, da


def rank_cols(cols):
    """rank of the linear map whose columns (images of basis vectors) are the given sparse vectors."""
    return rank(cols)


def multiplicities(twoj, ells):
    """2J -> multiplicity in W = (+_a V_la) (x) V_j (the decomposition of a tensor product)."""
    mult = {}
    for l in ells:
        lo = abs(2 * l - twoj)
        hi = 2 * l + twoj
        for twoJ in range(lo, hi + 1, 2):
            mult[twoJ] = mult.get(twoJ, 0) + 1
    return mult


def formula(twoj, ells):
    mult = multiplicities(twoj, ells)
    s = a = 0
    for twoJ, m in mult.items():
        if twoJ % 2 == 0:
            s += m * (m + 1) // 2
            a += m * (m - 1) // 2
        else:
            s += m * (m - 1) // 2
            a += m * (m + 1) // 2
    return s, a


def both_condition(twoj, ells):
    n = len(ells)
    # two families share a total J exactly when |l_a - l_b| <= 2j (twoj = 2j)
    return any(abs(ells[x] - ells[y]) <= twoj for x in range(n) for y in range(x + 1, n))


say("DERIVE-EXC-THIRD-CENTRE checks (exact integer arithmetic; Fractions)")
# 0. the shift basis is a representation: [J+, J-] = 2 Jz on V_J, 2J = 0..8
ok = True
for twoJ in range(0, 9):
    ms, Jp, Jm, Jz = irrep(twoJ)
    for k in range(len(ms)):
        v = {k: Fraction(1)}
        lhs = add(apply(Jp, apply(Jm, v)), apply(Jm, apply(Jp, v)), -1)
        rhs = scale(apply(Jz, v), 2)
        ok = ok and (lhs == rhs)
say("0. [J+, J-] = 2Jz on V_J for 2J = 0..8:", ok)

# 1. the toy of the page (T2): one s and one p family, j = 1/2
ds, da = invariant_dims(1, [0, 1])
say("1. j = 1/2, families l = (0, 1): invariant pair waves + sector", ds, ", - sector", da,
    "(the page's toy T2: 1 and 4)")

# 2. the grid: every j with 2j = 0..5, every multiset of 1 to 3 families with l in 0..4
mismatch = 0
iff_fail = 0
cases = 0
for twoj in range(0, 6):
    for n in (1, 2, 3):
        for ells in combinations_with_replacement(range(0, 5), n):
            ells = list(ells)
            if n == 3 and twoj > 3:
                continue  # keep the exact computation short; the n = 1, 2 cases cover 2j = 4, 5
            ds, da = invariant_dims(twoj, ells)
            fs, fa = formula(twoj, ells)
            cases += 1
            if (ds, da) != (fs, fa):
                mismatch += 1
                say("   MISMATCH", twoj, ells, (ds, da), (fs, fa))
            both = ds > 0 and da > 0
            if both != both_condition(twoj, ells):
                iff_fail += 1
                say("   IFF FAIL", twoj, ells, (ds, da))
            # the sign that occurs when only one does: (-1)^(2j)
            if not both and (ds > 0 or da > 0):
                only_plus = ds > 0
                if only_plus != (twoj % 2 == 0):
                    iff_fail += 1
                    say("   SIGN FAIL", twoj, ells, (ds, da))
say("2. grid of", cases, "cases: exact dimensions equal the multiplicity formula in every case:", mismatch == 0,
    "; both sectors hold invariants exactly when two families have |l_a - l_b| <= 2j:", iff_fail == 0)

# 3. a few printed lines
for twoj, ells in [(0, [0, 1]), (0, [1, 1]), (1, [0, 2]), (1, [0, 1]), (1, [2, 2]), (2, [0, 2]),
                   (2, [0, 3]), (3, [0, 3]), (3, [0, 4]), (1, [1])]:
    ds, da = invariant_dims(twoj, ells)
    say("   2j = %d, l = %s: + %d, - %d; multiplicities 2J:m = %s" % (twoj, ells, ds, da,
        dict(sorted(multiplicities(twoj, ells).items()))))


# 4. the construction of the general statement, done explicitly on instances: two equivariant copies
#    iota_a, iota_b of one V_J inside W, an invariant u in V_J (x) V_J, and w_pm = (ia(x)ib)u +- (ib(x)ia)u
def hw_vectors(labs, ops, twoJ):
    """basis of {v : weight 2J, J+ v = 0} in a representation, exactly (sparse vectors)."""
    Jp = ops[0]
    w2 = [label_w2(l) for l in labs]
    idx = [i for i in range(len(labs)) if w2[i] == twoJ]
    # solve J+ (sum c_i e_i) = 0 by exact elimination over the columns idx
    cols = [apply(Jp, {i: Fraction(1)}) for i in idx]
    # null space of the matrix with these columns
    rows_keys = sorted(set(k for c in cols for k in c))
    M = [[c.get(r, Fraction(0)) for c in cols] for r in rows_keys]
    # rref
    ncol = len(cols)
    piv = []
    R = [row[:] for row in M]
    rr = 0
    for cc in range(ncol):
        p = None
        for i in range(rr, len(R)):
            if R[i][cc] != 0:
                p = i
                break
        if p is None:
            continue
        R[rr], R[p] = R[p], R[rr]
        pv = R[rr][cc]
        R[rr] = [x / pv for x in R[rr]]
        for i in range(len(R)):
            if i != rr and R[i][cc] != 0:
                f = R[i][cc]
                R[i] = [x - f * y for x, y in zip(R[i], R[rr])]
        piv.append(cc)
        rr += 1
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fcol in free:
        vec = {idx[fcol]: Fraction(1)}
        for i, pc in enumerate(piv):
            val = -R[i][fcol]
            if val != 0:
                vec[idx[pc]] = val
        basis.append(vec)
    return basis


def embedding(labs, ops, twoJ, v_hw):
    """iota : V_J -> W with iota(f_J) = v_hw, iota(f_{m-1}) = J- iota(f_m) / ((J+m)(J-m+1))."""
    Jm = ops[1]
    images = [v_hw]
    m2 = twoJ
    while m2 > -twoJ:
        c = Fraction((twoJ + m2) * (twoJ - m2 + 2), 4)
        images.append(scale(apply(Jm, images[-1]), 1 / c))
        m2 -= 2
    return images  # images[k] = iota(f_{J - k})


def check_construction(twoj, la, lb, twoJ):
    labs, ops = one_pattern_space(twoj, [la, lb])
    n = len(labs)
    fam = [l[0][0] for l in labs]
    hws = hw_vectors(labs, ops, twoJ)
    va = [v for v in hws if all(fam[i] == 0 for i in v)]
    vb = [v for v in hws if all(fam[i] == 1 for i in v)]
    if not va or not vb:
        return None
    ia = embedding(labs, ops, twoJ, va[0])
    ib = embedding(labs, ops, twoJ, vb[0])
    # equivariance of the embeddings: iota J = J iota for J+, J-, Jz
    Vl, *Vo = irrep(twoJ)
    eq = True
    for o in range(3):
        for k in range(len(Vl)):
            lhs = {}
            for r, x in Vo[o].get(k, {}).items():
                lhs = add(lhs, scale(ia[r], x))
            eq = eq and lhs == apply(ops[o], ia[k])
            lhs = {}
            for r, x in Vo[o].get(k, {}).items():
                lhs = add(lhs, scale(ib[r], x))
            eq = eq and lhs == apply(ops[o], ib[k])
    # the invariant u of V_J (x) V_J (one, up to a factor): weight 0, J+ u = 0
    VJ = (Vl, Vo)
    VJ_lab = [(0, m) for m in Vl]
    T2 = tensor((VJ_lab, Vo), (VJ_lab, Vo))
    dJ = len(Vl)
    w2 = {i * dJ + k: Vl[i] + Vl[k] for i in range(dJ) for k in range(dJ)}
    idx0 = [x for x in w2 if w2[x] == 0]
    cols = [apply(T2[1][0], {i: Fraction(1)}) for i in idx0]
    # u = sum_i c_i e_i, with J+ u = 0: solve by the same elimination as above
    keys = sorted(set(k for c in cols for k in c))
    M = [[c.get(r, Fraction(0)) for c in cols] for r in keys]
    # one-dimensional kernel; find it by back substitution with the last coordinate free
    from itertools import product
    # Gaussian elimination
    R = [row[:] for row in M]
    piv, rr = [], 0
    for cc in range(len(cols)):
        p = next((i for i in range(rr, len(R)) if R[i][cc] != 0), None)
        if p is None:
            continue
        R[rr], R[p] = R[p], R[rr]
        pv = R[rr][cc]
        R[rr] = [x / pv for x in R[rr]]
        for i in range(len(R)):
            if i != rr and R[i][cc] != 0:
                f = R[i][cc]
                R[i] = [x - f * y for x, y in zip(R[i], R[rr])]
        piv.append(cc)
        rr += 1
    free = [c for c in range(len(cols)) if c not in piv]
    assert len(free) == 1
    u = {idx0[free[0]]: Fraction(1)}
    for i, pc in enumerate(piv):
        if R[i][free[0]] != 0:
            u[idx0[pc]] = -R[i][free[0]]
    # swap sign of u
    Tu = {(k % dJ) * dJ + (k // dJ): x for k, x in u.items()}
    eps = 1 if Tu == u else (-1 if Tu == scale(u, -1) else 0)

    def push(iota1, iota2, vec):
        out = {}
        for k, x in vec.items():
            i, kk = divmod(k, dJ)
            for r1, y1 in iota1[i].items():
                for r2, y2 in iota2[kk].items():
                    out[r1 * n + r2] = out.get(r1 * n + r2, 0) + x * y1 * y2
        return {k: v for k, v in out.items() if v != 0}

    pab = push(ia, ib, u)
    pba = push(ib, ia, u)
    res = {}
    for s in (1, -1):
        w = add(pab, pba, s)
        # invariant: killed by the total J+, J-, Jz of W (x) W
        TW = tensor(([(l) for l in labs], ops), ([(l) for l in labs], ops))
        inv = all(apply(TW[1][o], w) == {} for o in range(3))
        Tw = {(k % n) * n + (k // n): x for k, x in w.items()}
        sw = 1 if Tw == w else (-1 if Tw == scale(w, -1) else 0)
        res[s] = (w != {}, inv, sw)
    return eq, eps, res


say("4. the construction w_pm = (ia (x) ib)u +- (ib (x) ia)u on instances (2j, l_a, l_b, 2J):")
for (twoj, la, lb, twoJ) in [(1, 0, 1, 1), (0, 2, 2, 4), (2, 0, 1, 2), (2, 1, 3, 4), (3, 0, 3, 3), (1, 2, 3, 5)]:
    r = check_construction(twoj, la, lb, twoJ)
    if r is None:
        say("   2j=%d l=(%d,%d) 2J=%d: J not in both families" % (twoj, la, lb, twoJ))
        continue
    eq, eps, res = r
    say("   2j=%d l=(%d,%d) 2J=%d: embeddings equivariant %s; swap sign of u = %d (expected (-1)^2J = %d);"
        " w+ nonzero %s invariant %s swap %d; w- nonzero %s invariant %s swap %d" % (
            twoj, la, lb, twoJ, eq, eps, (-1) ** twoJ,
            res[1][0], res[1][1], res[1][2], res[-1][0], res[-1][1], res[-1][2]))

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")
