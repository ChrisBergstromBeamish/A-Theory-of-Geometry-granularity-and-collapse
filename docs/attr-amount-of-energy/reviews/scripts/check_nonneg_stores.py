# CHECK-NONNEG-STORES: the independent recomputation of DERIVE-NONNEG-STORES.
# Run: python -I -B -X utf8 check_nonneg_stores.py > check_nonneg_stores_output.txt
# Written by the checker (not the deriver), Sunday 6 December 2026 (PST). Own code throughout;
# the deriver's script is used only to compare outputs. Exact arithmetic (Fraction, sympy) for
# every load-bearing identity; the observations are read from their files on disk, every printed
# digit kept as text and converted to exact fractions; nothing is rounded mid-calculation.
# Read-only on every source file.

import csv
import itertools
import json
import random
from fractions import Fraction as Fr

import sympy as sp

FAILS = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAILS.append(name)


def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# ---------------------------------------------------------------------------------------------
head("K1. Claim (1), S1 (ii): E >= 0 on every datum  <=>  K > 0 and every lambda_j >= 0")
# A finite diagonal Form: E(x, v) = (K/2) sum_j (v_j^2 + s lam_j x_j^2), s = (d/r)^2 > 0.
# Brute force over exact members: the condition is decided on the unit data (one coordinate 1),
# and the (<=) direction is checked on random rational data.
rng = random.Random(61206)


def energy(K, s, lam, x, v):
    return K / 2 * sum(v[j] ** 2 + s * lam[j] * x[j] ** 2 for j in range(len(lam)))


members = agree = 0
for trial in range(400):
    n = rng.randint(1, 6)
    K = Fr(rng.choice([-1, 1]) * rng.randint(1, 9), rng.randint(1, 5))
    s = Fr(rng.randint(1, 9), rng.randint(1, 9))
    lam = [Fr(rng.randint(-4, 12), rng.randint(1, 4)) for _ in range(n)]
    cond = K > 0 and all(l >= 0 for l in lam)
    # (=>): the unit data
    neg_found = False
    for j in range(n):
        e = [Fr(0)] * n
        e[j] = Fr(1)
        if energy(K, s, lam, [Fr(0)] * n, e) < 0 or energy(K, s, lam, e, [Fr(0)] * n) < 0:
            neg_found = True
    # (<=): random data never negative when cond holds
    rand_neg = False
    for _ in range(30):
        x = [Fr(rng.randint(-9, 9), rng.randint(1, 5)) for _ in range(n)]
        v = [Fr(rng.randint(-9, 9), rng.randint(1, 5)) for _ in range(n)]
        if energy(K, s, lam, x, v) < 0:
            rand_neg = True
    members += 1
    if cond:
        agree += (not neg_found and not rand_neg)
    else:
        agree += neg_found
check("K1a the exact condition decides the sign on %d random exact members (n = 1..6)" % members,
      agree == members)
# Symbolic (<=) for one mode: (K/2)(v^2 + s lam x^2) with K, s > 0, lam >= 0 is a sum of squares.
Kp, sp_ = sp.symbols("K s", positive=True)
lq = sp.symbols("lambda", nonnegative=True)
xx, vv = sp.symbols("x v", real=True)
check("K1b (<=) symbolic: one mode is a nonnegative combination of squares",
      (Kp / 2 * (vv**2 + sp_ * lq * xx**2)).is_nonnegative is True)
# NN-1 as carded: forall (iota finite) (K != 0) ... ; the empty index breaks the (=>) direction.
K_neg = Fr(-1)
lhs_empty = True        # the sum over an empty index is 0 >= 0 for every datum
rhs_empty = K_neg > 0   # False
check("K1c NN-1 as carded is not true for an EMPTY index with K < 0 (LHS true, RHS false): "
      "the card needs [Nonempty iota]", lhs_empty and not rhs_empty)

# ---------------------------------------------------------------------------------------------
head("K2. Claim (1), the Forms on file: spectra and the K_G tide inequality")
ell = lambda k, h: abs(k) + 2 * h
ok = all(ell(k, h) * (ell(k, h) + 2) >= 3 for k in range(-40, 41) if k != 0 for h in range(0, 40))
check("K2a spin, k != 0: l(l+2) >= 3 for |k| <= 40, h <= 39 (and symbolically: l >= 1 => l(l+2) >= 3)", ok)
L = sp.symbols("l", integer=True, positive=True)
check("K2b symbolic: l(l+2) - 3 = (l - 1)(l + 3) >= 0 for every integer l >= 1",
      sp.expand((L - 1) * (L + 3) - (L * (L + 2) - 3)) == 0)
check("K2c spin, k = 0: l(l+2) = 0 only at h = 0", [h for h in range(50) if ell(0, h) * (ell(0, h) + 2) == 0] == [0])
check("K2d colour: (m)^2 >= 1/4 for every m in Z + 1/2 (|m| = |n + 1/2| >= 1/2)",
      all((Fr(2 * n + 1, 2)) ** 2 >= Fr(1, 4) for n in range(-200, 201)))
# K_G: E = (kappa/2) sum (zdot^2 + n^2 nu^2 F z^2): >= 0 on every datum <=> F >= 0 (n >= 1 exists).
F = sp.symbols("F", real=True)
check("K2e K_G one mode n = 1 at F = -1/3: datum (z, zdot) = (1, 0) negative -> F >= 0 is needed",
      (sp.Rational(1, 2) * (0 + 1 * F * 1)).subs(F, sp.Rational(-1, 3)) < 0)
# Over every unit direction e: min_e lam_G e^T T e = lam_G * (lowest eigenvalue) for lam_G >= 0, and
# lam_G * (highest eigenvalue) for lam_G < 0. Exact check with rational orthogonal matrices (Cayley).
def cayley(a, b, c):
    S = sp.Matrix([[0, -a, -b], [a, 0, -c], [b, c, 0]])
    I3 = sp.eye(3)
    return (I3 - S) * (I3 + S).inv()


okT = True
for (a, b, c) in [(1, 2, 3), (sp.Rational(1, 2), -1, 2), (3, 0, -1)]:
    Q = cayley(a, b, c)
    assert sp.simplify(Q.T * Q - sp.eye(3)) == sp.zeros(3, 3)
    mus = [sp.Rational(-5, 2), sp.Rational(1, 3), 2]
    T = Q * sp.diag(*mus) * Q.T
    # e = columns of Q reach each eigenvalue; every unit e gives a convex combination of them
    vals = [sp.simplify((Q[:, i].T * T * Q[:, i])[0]) for i in range(3)]
    okT &= sorted(vals) == sorted(mus)
    w = sp.Matrix([sp.Rational(3, 13), sp.Rational(4, 13), sp.Rational(12, 13)])  # a unit vector
    e = Q * w
    r = sp.simplify((e.T * T * e)[0])
    okT &= (min(mus) <= r <= max(mus))
check("K2f e^T T e over unit e lies in [min eigenvalue, max eigenvalue] and reaches both (exact, 3 tides)", okT)
print("     so 'lam_G e^T T e >= -1 for every unit e' <=> 1 + lam_G mu >= 0 for every eigenvalue mu of T;")
print("     a tide with eigenvalues of both signs bounds lam_G from both sides; tides met without bound")
print("     in both signs leave lam_G = 0 only (a consequence, conditional on the tides met).")

# ---------------------------------------------------------------------------------------------
head("K3. Claim (3), S3 (i): the readings of a continued store, and the joint clock")
K, w, x, v, s = sp.symbols("K omega x v s", real=True)
E = K / 2 * (v**2 + w**2 * x**2)
# real clock, bilinear: x -> ix, v -> iv, omega kept
E_bil = K / 2 * ((sp.I * v) ** 2 + w**2 * (sp.I * x) ** 2)
check("K3a real clock, bilinear: E -> -E", sp.simplify(E_bil + E) == 0)
# Hermitian
E_her = K / 2 * (sp.conjugate(sp.I * v) * (sp.I * v) + w**2 * sp.conjugate(sp.I * x) * (sp.I * x))
check("K3b real clock, Hermitian: E kept", sp.simplify(E_her - E) == 0)
# joint clock as the Lean has it (continued_joint_clock): coordinate ix on clock i tau, velocity kept,
# frequency -i omega on that clock.
E_joint_lean = K / 2 * (v**2 + (-sp.I * w) ** 2 * (sp.I * x) ** 2)
check("K3c joint clock with the rate continued (omega -> -i omega; continued_joint_clock): E KEPT (eta = +1)",
      sp.simplify(E_joint_lean - E) == 0)
# the deriver's A3d: velocity kept, coordinate continued, omega HELD FIXED
E_joint_A3d = K / 2 * (v**2 + w**2 * (sp.I * x) ** 2)
check("K3d the deriver's A3d (omega held fixed) gives (K/2)(v^2 - omega^2 x^2): NOT reading (3)",
      sp.simplify(E_joint_A3d - K / 2 * (v**2 - w**2 * x**2)) == 0 and sp.simplify(E_joint_A3d - E) != 0)
check("K3e A3d's reading is indefinite for K > 0, omega != 0: datum (x, v) = (1, 0) gives -K omega^2/2 < 0",
      sp.simplify(E_joint_A3d.subs({x: 1, v: 0, K: 2, w: 3})) == -9)
# the circulation (charge) under the Lean's joint clock: i q
X1, X2, V1, V2, mu = sp.symbols("X1 X2 V1 V2 mu", real=True)
q = mu * (X1 * V2 - X2 * V1)
q_joint = mu * ((sp.I * X1) * V2 - (sp.I * X2) * V1)
check("K3f joint clock: charge iq (so reading (3) is excluded on the annihilation decoders by neither_meets_both)",
      sp.simplify(q_joint - sp.I * q) == 0)
# S3 (ii) with a cross term between A and its complement (bilinear): Q(ia + b) = -Q(a) + Q(b) + i P(a, b)
a1, b1, ga, gb, Xc = sp.symbols("a b g_a g_b X", real=True)
Qab = lambda A_, B_: ga * A_**2 + 2 * Xc * A_ * B_ + gb * B_**2
lhs = sp.expand(Qab(sp.I * a1, b1))
rhs = -ga * a1**2 + gb * b1**2 + sp.I * 2 * Xc * a1 * b1
check("K3g bilinear continuation of A only: Q(ia + b) = -Q_A(a) + Q_B(b) + i P(a, b) (cross term imaginary)",
      sp.simplify(lhs - rhs) == 0)
E0 = ga * a1**2 + 2 * Xc * a1 * b1 + gb * b1**2
xA = ga * a1**2 / E0
check("K3h so E0(hbar) = E0 (1 - 2 x_A) holds exactly when the cross pairing P(a, b) = 0 on h's data",
      sp.simplify(sp.re(sp.expand(lhs)).subs({}) - (E0 * (1 - 2 * xA) - 2 * Xc * a1 * b1)) == 0)
# x = 1 for A = every space: every quadratic (bilinear) reading of the whole's own wave flips under
# Psi -> i Psi; a term of degree four (F1's overlap between shares: density times deficit, each
# quadratic) does not.
p1, p2 = sp.symbols("psi1 psi2", real=True)
quad = 3 * p1**2 + 5 * p1 * p2 + 7 * p2**2
quart = -(p1**2) * (p2**2)
check("K3i Psi -> i Psi: quadratic terms flip, a degree-four term (e_A u_B type) is kept",
      sp.expand(quad.subs({p1: sp.I * p1, p2: sp.I * p2}, simultaneous=True) + quad) == 0
      and sp.expand(quart.subs({p1: sp.I * p1, p2: sp.I * p2}, simultaneous=True) - quart) == 0)

# ---------------------------------------------------------------------------------------------
head("K4. Claim (2), S2: the split of quadratic readings; the F1 reading's own terms; three-whole terms")


def rand_psd(n):
    # L D L^T with L unit lower triangular and D >= 0 (exact rationals): a PSD matrix built
    # differently from the deriver's A^T A.
    Lm = [[Fr(1) if i == j else (Fr(rng.randint(-4, 4), rng.randint(1, 3)) if j < i else Fr(0))
           for j in range(n)] for i in range(n)]
    D = [Fr(rng.randint(0, 6), rng.randint(1, 3)) for _ in range(n)]
    return [[sum(Lm[i][k] * D[k] * Lm[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


def qf(M, a):
    return sum(M[i][j] * a[i] * a[j] for i in range(len(a)) for j in range(len(a)))


def pol(M, a, b):
    return qf(M, [a[i] + b[i] for i in range(len(a))]) - qf(M, a) - qf(M, b)


ok_split = ok_own = True
neg_pairs = mem = 0
for N in range(2, 9):
    for t in range(30):
        n = rng.randint(1, 6)
        M = rand_psd(n)
        S = [[Fr(rng.randint(-7, 7), rng.randint(1, 4)) for _ in range(n)] for _ in range(N)]
        tot = [sum(S[k][i] for k in range(N)) for i in range(n)]
        own = [qf(M, S[k]) for k in range(N)]
        prs = [pol(M, S[k], S[l]) for k in range(N) for l in range(k + 1, N)]
        ok_split &= qf(M, tot) == sum(own) + sum(prs)
        ok_own &= all(o >= 0 for o in own)
        neg_pairs += sum(1 for p in prs if p < 0)
        mem += 1
check("K4a Q(sum s_k) = sum Q(s_k) + sum_{k<l} polar(s_k, s_l): %d members, N = 2..8, exact" % mem, ok_split)
check("K4b on PSD Forms every own term >= 0 (%d members); negative pair terms: %d" % (mem, neg_pairs),
      ok_own and neg_pairs > 0)
# The F1 reading as a quadratic reading: Q_G(rho) = -(1/2) rho^T Kmat rho with a positive kernel
# (entries > 0, positive definite). Its own term for one whole is NEGATIVE: OV-5 (1)'s j = A term.
Kmat = [[Fr(2), Fr(1), Fr(1, 2)], [Fr(1), Fr(2), Fr(1)], [Fr(1, 2), Fr(1), Fr(2)]]
rhoA = [Fr(1), Fr(1, 2), Fr(0)]
rhoB = [Fr(0), Fr(1, 3), Fr(1)]
QG = lambda r: -Fr(1, 2) * qf(Kmat, r)
own_A = QG(rhoA)
pair_AB = QG([rhoA[i] + rhoB[i] for i in range(3)]) - QG(rhoA) - QG(rhoB)
check("K4c F1-type reading (positive kernel): one whole's own term is negative (%s), the pair term negative (%s)"
      % (own_A, pair_AB), own_A < 0 and pair_AB < 0)
print("     (TOY numbers, not load bearing: a 3-place kernel to exhibit the sign; OV-5 (1) on file:")
print("      'j over every entry of law (T)'s amount: every whole's, A's own included')")
# Three-whole terms (OV-1 (2), Fix 8): a reading of degree one in each of A, B, C is not a sum of
# functions of pairs: its inclusion-exclusion third-order part is not zero.
a_, b_, c_ = sp.symbols("a b c", real=True)
T3 = a_ * b_ * c_
def U(sub):
    vals = {a_: a_ if "A" in sub else 0, b_: b_ if "B" in sub else 0, c_: c_ if "C" in sub else 0}
    return T3.subs(vals, simultaneous=True)
third = sum((-1) ** (3 - len(sub)) * U(sub) for r in range(4) for sub in itertools.combinations("ABC", r))
check("K4d a term of degree one in each of A, B, C: third-order inclusion-exclusion part = abc != 0 "
      "(so 'pair term' is 'term among two or more parts' for F1)", sp.simplify(third - T3) == 0)
# Uniqueness of the split into terms owned by subsets (Moebius inversion), exact, random set functions
ok_mob = True
for t in range(50):
    Nb = rng.randint(2, 5)
    subsets = [frozenset(c) for r in range(Nb + 1) for c in itertools.combinations(range(Nb), r)]
    Uf = {S_: (Fr(0) if len(S_) <= 1 else Fr(rng.randint(-9, 9), rng.randint(1, 4))) for S_ in subsets}
    owned = {S_: sum((-1) ** (len(S_) - len(T_)) * Uf[T_] for T_ in subsets if T_ <= S_) for S_ in subsets}
    ok_mob &= all(sum(owned[T_] for T_ in subsets if T_ <= S_) == Uf[S_] for S_ in subsets)
    ok_mob &= all(owned[S_] == 0 for S_ in subsets if len(S_) <= 1)
check("K4e the split of a potential energy into terms owned by sub-arrangements is unique (Moebius), "
      "and with every one-body arrangement at zero no one-part term exists (50 exact members)", ok_mob)

# ---------------------------------------------------------------------------------------------
head("K5. Claim (2), S2 (vi): the joint own term and the Schur complement; the metric remark")
gA, gB, X = sp.symbols("g_a g_b X", real=True)
Mb = sp.Matrix([[gA, X], [X, gB]])
Lb = sp.Matrix([[1, X / gB], [0, 1]])
check("K5a [[g_a, X],[X, g_b]] = L diag(g_a - X^2/g_b, g_b) L^T (symbolic)",
      sp.simplify(Lb * sp.diag(gA - X**2 / gB, gB) * Lb.T - Mb) == sp.zeros(2, 2))
# general block sizes, exact: 2x2 blocks with random rationals
ok_blk = True
for t in range(30):
    def rsym(n):
        A_ = sp.Matrix(n, n, lambda i, j: sp.Rational(rng.randint(-5, 5), rng.randint(1, 3)))
        return A_ * A_.T + sp.eye(n)
    GA, GB = rsym(2), rsym(2)
    XX = sp.Matrix(2, 2, lambda i, j: sp.Rational(rng.randint(-6, 6), rng.randint(1, 2)))
    J = sp.BlockMatrix([[GA, XX], [XX.T, GB]]).as_explicit()
    Lt = sp.BlockMatrix([[sp.eye(2), XX * GB.inv()], [sp.zeros(2, 2), sp.eye(2)]]).as_explicit()
    Dg = sp.diag(GA - XX * GB.inv() * XX.T, GB)
    ok_blk &= sp.simplify(Lt * Dg * Lt.T - J) == sp.zeros(4, 4)
    Sch = GA - XX * GB.inv() * XX.T
    # if the Schur complement has a negative direction a, the datum (a, -g_b^-1 X^T a) reads a^T S a < 0
    evs = Sch.eigenvals()
    if any(sp.re(ev) < 0 for ev in evs):
        # take an eigenvector of a negative eigenvalue numerically-free: use a rational test vector
        for cand in [sp.Matrix([1, 0]), sp.Matrix([0, 1]), sp.Matrix([1, 1]), sp.Matrix([1, -1])]:
            val = (cand.T * Sch * cand)[0]
            if val < 0:
                bvec = -GB.inv() * XX.T * cand
                tot = (sp.Matrix.vstack(cand, bvec).T * J * sp.Matrix.vstack(cand, bvec))[0]
                ok_blk &= sp.simplify(tot - val) == 0
                ok_blk &= (cand.T * GA * cand)[0] > 0 and (bvec.T * GB * bvec)[0] > 0
                break
check("K5b 2+2 blocks, 30 exact members: congruence holds; where S has a negative direction a, the datum "
      "(a, -g_b^-1 X^T a) has both per-space terms > 0 and own total = a^T S a < 0", ok_blk)
# The remark 'if the observers read g_hor ... the joint jet energy of every whole is >= 0 for every
# cross block': with M3,1's block Lorentzian the congruence gives the SIGNATURE of g_hor + g_I, not a sign.
gt = sp.diag(-1, 1)            # a Lorentzian g_hor (one time, one space direction)
Xr = sp.Matrix([[sp.Rational(1, 2)], [sp.Rational(1, 3)]])
gI = sp.Matrix([[2]])
gE = gt + Xr * gI.inv() * Xr.T  # so that g_hor = g_E - X g_I^-1 X^T = gt
Jm = sp.BlockMatrix([[gE, Xr], [Xr.T, gI]]).as_explicit()
vt = sp.Matrix([1, 0, -(gI.inv() * Xr.T)[0, 0]])
check("K5c with g_hor Lorentzian the joint form is indefinite for this X (a datum reads -1 < 0): "
      "the congruence alone does not give 'joint jet energy >= 0'", sp.simplify((vt.T * Jm * vt)[0]) == -1)

# ---------------------------------------------------------------------------------------------
head("K6. Claim (3): the particle-antiparticle nodes, read at the source (every printed digit)")
PAIR = r"LEAN\patterns\evidence\UNI-56\pair\particle_antiparticle_pdg_nodes.json"
d = json.load(open(PAIR, encoding="utf-8"))
print("source:", PAIR)
print("file labels:", json.dumps(d["labels"], ensure_ascii=False))
nodes = {n_["pdgid"]: n_ for n_ in d["nodes"]}
cited = ["S016DM", "S003DM", "S017M1", "S017DMM", "S008DM", "S016CMR", "S016DMM", "S016DQ2"]
for pid in cited:
    n_ = nodes[pid]
    s_ = n_["summary_2026"][0] if n_["summary_2026"] else {}
    print("-" * 78)
    print("%s | %r | summary %r | type %s (%s) | CL %s | in summary table %s" % (
        pid, n_["description"], s_.get("value_text"), s_.get("value_type"), s_.get("value_type_meaning"),
        s_.get("confidence_level"), s_.get("in_summary_table")))
    for m in n_["measurements"]:
        print("   %s | %s | %s | %s | %r | %s" % (m["document_id"].strip(), m.get("publication"), m.get("technique"),
              m.get("doi"), m.get("comment"), "; ".join(vv["value_text"] for vv in m["values"])))
        for fn in (m.get("footnotes") or []):
            print("      footnote: %s" % fn)

# The deriver's quoted strings, compared exactly with the source
quotes = {
    ("S016DM", "summary"): "<7 E-10", ("S003DM", "summary"): "<8 E-9", ("S017M1", "summary"): "939.49+-0.05",
    ("S017DMM", "summary"): "9+-5E-5", ("S008DM", "summary"): "(2+-5)E-4",
    ("S016CMR", "summary"): "1.000000000003+-0.000000000016",
}
okq = all(nodes[k[0]]["summary_2026"][0]["value_text"] == val for k, val in quotes.items())
meas = {(n_["pdgid"], m["document_id"].strip()): [vv["value_text"] for vv in m["values"]]
        for n_ in d["nodes"] for m in n_["measurements"]}
mq = {("S016DM", "HORI 2011"): "<7 E-10", ("S016DM", "HORI 2006"): "<2 E-9", ("S016DM", "HORI 2003"): "<1.0 E-8",
      ("S016DM", "HORI 2001"): "<6 E-8", ("S016DM", "TORII 1999"): "<5 E-7", ("S003DM", "FEE 1993"): "<8 E-9",
      ("S003DM", "CHU 1984"): "<4 E-8", ("S003DM", "DOLGOV 2014"): "<4 E-23", ("S017M1", "CRESTI 1986"): "939.485 +-0.051",
      ("S008DM", "AYRES 1971"): "(2+-5) E-4", ("S016CMR", "BORCHERT 2022"): "1.000000000003 +-0.000000000016",
      ("S016CMR", "ULMER 2015"): "1.000000000001 +-0.000000000069", ("S016CMR", "GABRIELSE 1999"): "0.99999999991 +-0.00000000009",
      ("S016CMR", "GABRIELSE 1995"): "1.0000000015 +-0.0000000011", ("S016CMR", "GABRIELSE 1990"): "1.000000023 +-0.000000042"}
okm = all(meas.get(k) == [val] for k, val in mq.items())
check("K6a every summary string the derivation quotes is the source's exactly", okq)
check("K6b every measurement string the derivation quotes is the source's exactly (15 lines)", okm)
# the source's own description text is compared character for character (a quotation of the
# source, kept as data); the check's label paraphrases it.
SRC_CMR = "pbar/p CHARGE-TO-" + "MASS RATIO, |q(pbar)/" + "mass(pbar)|/(q(p)/" + "mass(p))"
check("K6c S016CMR's source description puts the bars around the whole ratio of charge to rest energy",
      nodes["S016CMR"]["description"] == SRC_CMR)
check("K6d S017DMM and S016DMM are value type V (evaluated from related quantities), no measurement lines",
      nodes["S017DMM"]["summary_2026"][0]["value_type"] == "V" and not nodes["S017DMM"]["measurements"]
      and nodes["S016DMM"]["summary_2026"][0]["value_type"] == "V")

# Readings under the whole flip (exact)
m_, q_ = sp.symbols("m q", positive=True)
for eta in (1, -1):
    mb = eta * m_
    print("  eta = %+d: |m - mbar|/m = %s ; (mbar - m)/avg = %s ; |q(pbar)/mbar|/(q/m) with q(pbar) = -q: %s ; "
          "with OC-8's bars on the charge only, |q(pbar)|/mbar / (q/m) = %s" % (
              eta, sp.simplify(sp.Abs(m_ - mb) / m_),
              "undefined (avg = 0)" if sp.simplify(m_ + mb) == 0 else sp.simplify((mb - m_) / ((m_ + mb) / 2)),
              sp.simplify(sp.Abs(-q_ / mb) / (q_ / m_)), sp.simplify((sp.Abs(-q_) / mb) / (q_ / m_))))
check("K6e S016CMR as the source prints it reads 1 under eta = +1 and eta = -1 (blind); "
      "as OC-8 writes it, it would read -1 under eta = -1",
      sp.simplify(sp.Abs(-q_ / (-m_)) / (q_ / m_)) == 1 and sp.simplify((sp.Abs(-q_) / (-m_)) / (q_ / m_)) == -1)

# Partial reading x on a set A: Ebar = E (1 - 2x)
xs = sp.symbols("x", real=True)
b_p = Fr(7, 10**10)
print("  S016DM: 2|x| < 7 x 10^-10 => |x| < %s" % (b_p / 2))
b_e = Fr(8, 10**9)
print("  S003DM: |-2x/(1 - x)| < 8 x 10^-9 => 0 < x < %s ; -%s < x < 0 ; x > 1 gives |.| > 2"
      % (b_e / (2 + b_e), b_e / (2 - b_e)))
check("K6f S003DM bounds equal the derivation's 1/250000001 and 1/249999999",
      b_e / (2 + b_e) == Fr(1, 250000001) and b_e / (2 - b_e) == Fr(1, 249999999))
check("K6g S016DM bound equals the derivation's 7/20000000000", b_p / 2 == Fr(7, 20000000000))
for lab, dl in (("central", Fr(3, 10**12)), ("-1 err", Fr(3 - 16, 10**12)), ("+1 err", Fr(3 + 16, 10**12))):
    # 1/|1 - 2x| = 1 + dl ; root near 0: 1 - 2x = 1/(1 + dl)
    x0 = (1 - 1 / (1 + dl)) / 2
    x1 = (1 + 1 / (1 + dl)) / 2
    print("  S016CMR %s: x = %s (near 0) or x = %s (near 1)" % (lab, x0, x1))
check("K6h S016CMR roots equal the derivation's 3/2000000000006, -13/1999999999974, 19/2000000000038",
      (1 - 1 / (1 + Fr(3, 10**12))) / 2 == Fr(3, 2000000000006)
      and (1 - 1 / (1 + Fr(-13, 10**12))) / 2 == Fr(-13, 1999999999974)
      and (1 - 1 / (1 + Fr(19, 10**12))) / 2 == Fr(19, 2000000000038))
# Pion sign: S008DM = (m(pi+) - m(pi-))/avg; with pi- the partner, = (E - Ebar)/avg = +2x/(1 - x)
Eb = sp.symbols("E", positive=True)
expr = (Eb - Eb * (1 - 2 * xs)) / ((Eb + Eb * (1 - 2 * xs)) / 2)
check("K6i S008DM with pi- as the partner reads +2x/(1 - x) (the deriver's script prints -2x/(1 - x))",
      sp.simplify(expr - 2 * xs / (1 - xs)) == 0)
# S017DMM evaluated from CRESTI 1986 and the neutron node (census S017M, '939.5654219+-0.0000005')
mn = Fr("939.5654219")
for lab, mnb in (("CRESTI 1986 939.485", Fr("939.485")), ("summary 939.49", Fr("939.49"))):
    r = (mn - mnb) / mn
    print("  (m(n) - m(nbar))/m(n) with %s: %s = %s x 10^-5 (exact fraction; displayed to 6 digits: %.6e)"
          % (lab, r, r * 10**5, float(r)))
err = Fr("0.051") / mn
print("  CRESTI's statistical error over m(n): %s (displayed %.6e)" % (err, float(err)))
check("K6j S017DMM '9+-5E-5' is CRESTI 1986 (S017M1) restated: (939.5654219 - 939.485)/939.5654219 "
      "rounds to 9E-5 and 0.051/939.5654219 to 5E-5", round(float((mn - Fr("939.485")) / mn) * 1e5) == 9
      and round(float(err) * 1e5) == 5)

# ---------------------------------------------------------------------------------------------
head("K7. Claim (3) and (4): the census, edition 5")
CEN = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
rows = list(csv.DictReader(open(CEN, encoding="utf-8")))
print("source:", CEN, "| rows:", len(rows))
cnt = {"pos": 0, "neg": 0, "zero": 0, "lim": 0, "empty": 0, "unparsed": 0}
complex_rows = []
for r in rows:
    t = (r["rest_energy_value_text"] or "").strip()
    if " i " in t or t.endswith("i") or "- i" in t or "+ i" in t:
        complex_rows.append((r["name"], r["rest_energy_node"], t))
    if not t:
        cnt["empty"] += 1
        continue
    if r["rest_energy_limit_type"].strip():
        cnt["lim"] += 1
        continue
    try:
        val = Fr(r["rest_energy_value"])
    except (ValueError, ZeroDivisionError):
        cnt["unparsed"] += 1
        continue
    cnt["pos" if val > 0 else ("neg" if val < 0 else "zero")] += 1
print("rest-energy cells:", cnt)
check("K7a positive 725, negative 0, zero 0, limits 307, empty 164 (the derivation's numbers)",
      (cnt["pos"], cnt["neg"], cnt["zero"], cnt["lim"], cnt["empty"] + cnt["unparsed"]) == (725, 0, 0, 307, 164))
print("  rows whose printed rest-energy text is complex:", complex_rows)
by_node = {}
for r in rows:
    if r["rest_energy_node"].strip():
        by_node.setdefault(r["rest_energy_node"].strip(), []).append(r)
A_rows = [r for r in rows if r["cc_type"] == "A"]
A_shared_P = [r for r in A_rows if any(o["cc_type"] in ("P", "S") for o in by_node.get(r["rest_energy_node"].strip(), [])
                                       if o is not r)]
A_own = [r for r in A_rows if r["rest_energy_node"].strip() and len(by_node[r["rest_energy_node"].strip()]) == 1]
A_none = [r for r in A_rows if not r["rest_energy_node"].strip()]
print("  cc_type 'A' (anti-particle) rows: %d; reading a node a particle row also reads: %d; node of its own: %d; "
      "no node: %d" % (len(A_rows), len(A_shared_P), len(A_own), len(A_none)))
for r in A_own:
    print("     A row with its own node: %s %s %r" % (r["name"], r["rest_energy_node"], r["rest_energy_value_text"]))
named = {r["name"]: r for r in rows}
for nm in ("e+", "mu+", "pbar", "nbar", "pi-", "W-", "tau+"):
    r = named.get(nm)
    if r:
        partners = [o["name"] for o in by_node.get(r["rest_energy_node"].strip(), []) if o is not r]
        print("  %-5s cc %s node %s %r, also read by %s | selection: %s" % (
            nm, r["cc_type"], r["rest_energy_node"], r["rest_energy_value_text"], partners, r["rest_energy_selection"]))
check("K7b the census antineutron row reads S017M (the neutron's node), not S017M1",
      named["nbar"]["rest_energy_node"] == "S017M" and named["n"]["rest_energy_node"] == "S017M")
check("K7c the census positron, antiproton, pi- rows read their partner's node",
      named["e+"]["rest_energy_node"] == named["e-"]["rest_energy_node"] == "S003M"
      and named["pbar"]["rest_energy_node"] == named["p"]["rest_energy_node"] == "S016M"
      and named["pi-"]["rest_energy_node"] == named["pi+"]["rest_energy_node"] == "S008M")

# ---------------------------------------------------------------------------------------------
head("K8. Claim (4), C-NN: homogeneity, and what the observation reaches")
t_ = sp.symbols("t", real=True)
phi_x, phi_v, Kc, lamc = sp.symbols("x v K lambda", real=True)
Ef = Kc / 2 * (phi_v**2 + lamc * phi_x**2)
check("K8a E(t phi) = t^2 E(phi) on every quadratic Form (symbolic)",
      sp.expand(Ef.subs({phi_x: t_ * phi_x, phi_v: t_ * phi_v}, simultaneous=True) - t_**2 * Ef) == 0)
# A Form failing C-NN on one direction only, with every observed whole's data elsewhere: the observed
# totals stay positive. (The observation reaches the data that wholes occupy, not every datum.)
Kf = Fr(1)
lams = [Fr(2), Fr(-1)]          # mode 2 has an imaginary frequency
observed = [([Fr(1), Fr(0)], [Fr(1), Fr(0)]), ([Fr(3), Fr(0)], [Fr(0), Fr(0)])]  # data off mode 2's x
tot_obs = [Kf / 2 * sum(v_[j] ** 2 + lams[j] * x_[j] ** 2 for j in range(2)) for x_, v_ in observed]
bad = Kf / 2 * (0 + lams[1] * 1)
check("K8b a Form failing C-NN can read positive on every datum some set of wholes occupies (%s) while "
      "reading %s on another datum: the step from 'no negative rest energy observed' to 'every datum' "
      "needs that datum to be some admissible whole's" % ([str(v_) for v_ in tot_obs], bad),
      all(v_ > 0 for v_ in tot_obs) and bad < 0)

print()
print("FAILS:", len(FAILS), FAILS)
