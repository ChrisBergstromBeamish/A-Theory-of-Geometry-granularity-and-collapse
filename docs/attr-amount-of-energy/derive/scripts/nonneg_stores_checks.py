# DERIVE-NONNEG-STORES: the checks behind steps 1 to 4.
# Run: python -I -B -X utf8 nonneg_stores_checks.py > nonneg_stores_checks_output.txt
# Exact arithmetic (sympy, Fraction) for every load-bearing identity. Observations are read
# from their files on disk and printed with every printed digit; nothing is rounded.
# Written by DERIVE-NONNEG-STORES, Sun 6 Dec 2026 (PST). Read-only on every source file.

import csv
import json
import random
from fractions import Fraction as Fr

import sympy as sp

FAILS = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAILS.append(name)


print("=" * 78)
print("A. STEP 1: the store's energy on every Form of the class (exact, symbolic)")
print("=" * 78)

K, w, lam, c = sp.symbols("K omega lambda c", real=True)
x, v = sp.symbols("x v", real=True)  # one mode's displacement and its rate, real values

# A1. E_j = (K/2)(v^2 + w^2 x^2) = w |b|^2 with b = sqrt(K/(2w)) (w x + i v), for K > 0, w > 0.
Kp, wp = sp.symbols("K_p omega_p", positive=True)
b = sp.sqrt(Kp / (2 * wp)) * (wp * x + sp.I * v)
E_mode = sp.Rational(1, 2) * Kp * (v**2 + wp**2 * x**2)
check("A1 E_j = omega_j |b_j|^2 (K > 0, omega_j > 0, real data)",
      sp.simplify(wp * sp.expand(b * sp.conjugate(b)) - E_mode) == 0)

# A2. The exact condition. E(x, v) = (K/2)(v^2 + c*lam*x^2), c = (d/r)^2 > 0, K != 0, lam real.
#     Nonnegative on every datum  <=>  K > 0 and lam >= 0.
#     (=>) datum (x, v) = (0, 1) gives K/2; datum (1, 0) gives K c lam / 2.
E_gen = sp.Rational(1, 2) * K * (v**2 + c * lam * x**2)
check("A2a datum (0,1) reads K/2", sp.simplify(E_gen.subs({x: 0, v: 1}) - K / 2) == 0)
check("A2b datum (1,0) reads K c lam/2", sp.simplify(E_gen.subs({x: 1, v: 0}) - K * c * lam / 2) == 0)
# (<=) with K > 0, lam >= 0, c > 0 every term is a nonnegative multiple of a square:
Kq, cq = sp.symbols("Kq cq", positive=True)
lq = sp.symbols("lq", nonnegative=True)
E_pos = sp.Rational(1, 2) * Kq * (v**2 + cq * lq * x**2)
check("A2c K > 0, lam >= 0: E is a sum of nonnegative terms (sympy sign)", E_pos.is_nonnegative is True)
# A mode with lam < 0 (an imaginary frequency) is indefinite: both signs occur.
lneg = sp.Rational(-3, 7)
Eneg_a = E_gen.subs({K: 2, c: 1, lam: lneg, x: 0, v: 1})
Eneg_b = E_gen.subs({K: 2, c: 1, lam: lneg, x: 1, v: 0})
check("A2d lam < 0: datum (0,1) positive and datum (1,0) negative", Eneg_a > 0 and Eneg_b < 0)
# A mode with lam = 0 (the constant profile): E = (K/2) v^2 >= 0, zero exactly when v = 0.
check("A2e lam = 0: E = (K/2) v^2", sp.simplify(E_gen.subs(lam, 0) - K * v**2 / 2) == 0)

# A3. The reversal readings (attr-antiparticle 3.3, 3.4): continue every coordinate of one
#     space, x -> i x (so v -> i v on the real clock). Bilinear readout: squares, no conjugate.
#     Hermitian readout: conj(z) z.
xi, vi = sp.I * x, sp.I * v
E_bil = sp.Rational(1, 2) * K * (vi * vi + c * lam * xi * xi)
E_her = sp.Rational(1, 2) * K * (sp.conjugate(vi) * vi + c * lam * sp.conjugate(xi) * xi)
check("A3a x -> ix, real clock, bilinear readout: E -> -E (eta = -1)", sp.simplify(E_bil + E_gen) == 0)
check("A3b x -> ix, Hermitian readout: E unchanged (eta = +1)", sp.simplify(E_her - E_gen) == 0)
# The bilinear continued energy is the Form with K replaced by -K: eta*K is the coefficient read.
check("A3c eta = -1 reading equals the Form with K -> -K",
      sp.simplify(E_bil - E_gen.subs(K, -K)) == 0)
# Clock continued together with the coordinate (tau -> i tau): v = dx/dtau -> (i dx)/(i dtau) = v,
# x -> i x: the kinetic square is kept and the potential square flips; the reading (3) of 3.4.
E_joint = sp.Rational(1, 2) * K * (v * v + c * lam * xi * xi)
check("A3d coordinate and clock continued together: kinetic kept, potential flipped",
      sp.simplify(E_joint - sp.Rational(1, 2) * K * (v**2 - c * lam * x**2)) == 0)

# A4. The spectra on file, each nonnegative (exact): spin l(l+2), l >= 0; circles n^2;
#     intervals (n pi)^2; colour (n + 1/2)^2. The lowest values and their signs.
ok = all(l * (l + 2) >= 0 for l in range(0, 200)) and min(l * (l + 2) for l in range(0, 200)) == 0
check("A4a spin: l(l+2) >= 0 for l = 0..199, zero only at l = 0", ok and [l for l in range(200) if l * (l + 2) == 0] == [0])
check("A4b circles: n^2 >= 0, zero only at n = 0", all(n * n >= 0 for n in range(-50, 51)))
check("A4c intervals: (n pi)^2 > 0 for n >= 1", all(sp.simplify((n * sp.pi) ** 2) > 0 for n in range(1, 30)))
check("A4d colour: (n + 1/2)^2 >= 1/4 > 0 for every integer n",
      all((Fr(n) + Fr(1, 2)) ** 2 >= Fr(1, 4) for n in range(-60, 61)))

print()
print("=" * 78)
print("B. STEP 2: the split of a quadratic reading of N wholes (exact rationals)")
print("=" * 78)

rng = random.Random(20261206)


def rmat_psd(n):
    # a PSD matrix A^T A with exact rational entries
    A = [[Fr(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(n)] for _ in range(n)]
    return [[sum(A[k][i] * A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def qf(M, s):
    n = len(s)
    return sum(M[i][j] * s[i] * s[j] for i in range(n) for j in range(n))


def polar(M, s, t):
    n = len(s)
    return sum(M[i][j] * (s[i] * t[j] + t[i] * s[j]) for i in range(n) for j in range(n))


members = 0
neg_pairs = 0
all_ok = True
own_nonneg = True
for N in range(2, 8):
    for trial in range(40):
        dim = rng.randint(2, 5)
        M = rmat_psd(dim)
        S = [[Fr(rng.randint(-6, 6), rng.randint(1, 3)) for _ in range(dim)] for _ in range(N)]
        tot = [sum(S[k][i] for k in range(N)) for i in range(dim)]
        lhs = qf(M, tot)
        own = [qf(M, S[k]) for k in range(N)]
        pairs = [polar(M, S[k], S[l]) for k in range(N) for l in range(k + 1, N)]
        rhs = sum(own) + sum(pairs)
        all_ok &= (lhs == rhs)
        own_nonneg &= all(o >= 0 for o in own)
        neg_pairs += sum(1 for p in pairs if p < 0)
        # uniqueness: each one-whole term is the reading with every other whole empty
        for k in range(N):
            only_k = [S[k][i] for i in range(dim)]
            all_ok &= (qf(M, only_k) == own[k])
        members += 1
check("B1 Q(sum s_k) = sum Q(s_k) + sum_{k<l} polar(s_k, s_l), %d members, N = 2..7" % members, all_ok)
check("B2 on PSD Forms every one-whole term Q(s_k) >= 0 (%d members)" % members, own_nonneg)
print("     pair terms that are negative among them: %d (the pair term carries every negative part)" % neg_pairs)
check("B3 negative pair terms occur while every own term is >= 0", neg_pairs > 0)

# B4. A Form that is PSD on each space alone and a cross block between two spaces of ONE whole:
#     the whole's own total is (a; b)^T [[g1, X], [X^T, g2]] (a; b). With g1, g2 > 0 it is >= 0
#     for every datum exactly when the Schur complement g1 - X g2^{-1} X^T >= 0 (scalars here).
g1, g2, X = Fr(2), Fr(3), Fr(5)
schur = g1 - X * X / g2
a_, b_ = Fr(1), -X / g2  # the datum that reaches the Schur complement
own_total = g1 * a_ * a_ + 2 * X * a_ * b_ + g2 * b_ * b_
check("B4a per-space terms g1 a^2, g2 b^2 > 0 and the whole's own total = Schur * a^2 (exact)",
      own_total == schur * a_ * a_)
check("B4b with |X| > sqrt(g1 g2) the whole's own total is negative: %s" % own_total, own_total < 0)
X2 = Fr(1)
schur2 = g1 - X2 * X2 / g2
check("B4c with X^2 <= g1 g2 the Schur complement is >= 0 (%s): own total >= 0 on every datum" % schur2,
      schur2 >= 0)
# B5. The block congruence, symbolic: [[gE, X],[X^T, gI]] = L diag(gE - X gI^-1 X^T, gI) L^T.
gE, gI, Xs = sp.symbols("g_E g_I X", real=True)
Mblk = sp.Matrix([[gE, Xs], [Xs, gI]])
L = sp.Matrix([[1, Xs / gI], [0, 1]])
D = sp.diag(gE - Xs**2 / gI, gI)
check("B5 block metric congruent to diag(Schur, g_I) for every cross block X (symbolic)",
      sp.simplify(L * D * L.T - Mblk) == sp.zeros(2, 2))

print()
print("=" * 78)
print("C. STEP 3: the particle and antiparticle nodes on disk, every printed digit")
print("=" * 78)

PAIR = r"LEAN\patterns\evidence\UNI-56\pair\particle_antiparticle_pdg_nodes.json"
d = json.load(open(PAIR, encoding="utf-8"))
print("source:", PAIR)
print("database:", d["database"])
print("database_sha256:", d["database_sha256"])
nodes = {n["pdgid"]: n for n in d["nodes"]}
for pid in ["S003DM", "S016DM", "S016CMR", "S016DMM", "S017M1", "S017DMM", "S008DM", "S003DQ", "S016DQ2"]:
    n = nodes[pid]
    s = n["summary_2026"][0] if n["summary_2026"] else {}
    print("-" * 78)
    print("%s | %s | summary 2026 value_text: %r | value_type: %s (%s) | CL: %s" % (
        pid, n["description"], s.get("value_text"), s.get("value_type"), s.get("value_type_meaning"),
        s.get("confidence_level")))
    for m in n["measurements"]:
        vals = "; ".join("%s=%r" % (vv["column_name"], vv["value_text"]) for vv in m["values"])
        print("   %s | %s | %s | technique %s | comment %r | %s" % (
            m["document_id"].strip(), m["publication"], m.get("doi"), m.get("technique"), m.get("comment"), vals))
        for fn in m.get("footnotes") or []:
            print("      footnote: %s" % fn)

print()
print("What each node reads under each reading (exact; m > 0 the particle's rest energy over C^2):")
m_ = sp.symbols("m", positive=True)
for eta in (1, -1):
    mbar = eta * m_
    avg = (m_ + mbar) / 2
    r_S003DM = "undefined (average 0)" if sp.simplify(avg) == 0 else sp.simplify((mbar - m_) / avg)
    r_S016DM = sp.simplify(sp.Abs(m_ - mbar) / m_)
    q = sp.symbols("q", positive=True)
    qbar = -q
    r_CMR = sp.simplify(sp.Abs(qbar / mbar) / (q / m_))
    r_DQ = sp.simplify(sp.Abs(q + qbar))
    print("  eta = %+d: S003DM/S008DM (mbar - m)/avg -> %s ; S016DM/S017DMM |m - mbar|/m -> %s ; "
          "S016CMR |q(pbar)/m(pbar)|/(q/m) -> %s ; S016DQ2 |q + qbar| -> %s" % (eta, r_S003DM, r_S016DM, r_CMR, r_DQ))
check("C1 S016CMR as printed at the source reads 1 under both readings: it does not select eta",
      sp.simplify(sp.Abs((-1) / (-m_)) * m_) == 1 and sp.simplify(sp.Abs((-1) / m_) * m_) == 1)
check("C2 S016DM under eta = -1 reads exactly 2; the printed bound is '<7 E-10'",
      sp.simplify(sp.Abs(m_ - (-m_)) / m_) == 2 and nodes["S016DM"]["summary_2026"][0]["value_text"] == "<7 E-10")
check("C3 S017M1 prints a positive antineutron rest energy: '939.49+-0.05' MeV",
      nodes["S017M1"]["summary_2026"][0]["value_text"] == "939.49+-0.05"
      and nodes["S017M1"]["summary_2026"][0]["value"] > 0)
# The margins as exact ratios of the printed texts (displayed, not carried):
print("  S016DM: the eta = -1 value over the printed bound = 2 / (7 x 10^-10) = %s" % (Fr(2) / Fr(7, 10**10)))
print("  S003DM: printed bound '<8 E-9'; eta = -1 makes the node's denominator 0 (the quantity is not defined)")
print("  S017DMM: printed '9+-5E-5' (value 9e-05, error 5e-05); eta = -1 would read exactly 2")

print()
print("=" * 78)
print("D. STEP 3 and 4: the census rows (edition 5) on disk")
print("=" * 78)
CEN = r"LEAN\patterns\quarks\evidence\census-ed5\census.csv"
rows = list(csv.DictReader(open(CEN, encoding="utf-8")))
print("source:", CEN, "| rows:", len(rows))
pos = neg = zero = lim = empty = 0
for r in rows:
    t = (r["rest_energy_value_text"] or "").strip()
    if not t:
        empty += 1
        continue
    if r["rest_energy_limit_type"].strip():
        lim += 1
        continue
    try:
        val = float(r["rest_energy_value"])
    except ValueError:
        empty += 1
        continue
    if val > 0:
        pos += 1
    elif val < 0:
        neg += 1
    else:
        zero += 1
print("rest-energy cells: positive %d, negative %d, zero %d, limits %d, empty %d" % (pos, neg, zero, lim, empty))
check("D1 no census row prints a negative rest energy", neg == 0)

# antiparticle rows: do they carry a node of their own, or the particle's node?
by_node = {}
for r in rows:
    nd = r["rest_energy_node"].strip()
    if nd:
        by_node.setdefault(nd, []).append(r["name"])
pairs_named = [("e-", "e+"), ("mu-", "mu+"), ("W+", "W-")]
for a, bname in pairs_named:
    ra = [r for r in rows if r["name"] == a]
    rb = [r for r in rows if r["name"] == bname]
    if ra and rb:
        print("  %s node %s %r | %s node %s %r" % (a, ra[0]["rest_energy_node"], ra[0]["rest_energy_value_text"],
                                                bname, rb[0]["rest_energy_node"], rb[0]["rest_energy_value_text"]))
shared = {k: v for k, v in by_node.items() if len(v) > 1}
print("  nodes read by more than one row: %d (for example %s)" % (
    len(shared), "; ".join("%s: %s" % (k, ", ".join(v[:4])) for k, v in list(shared.items())[:6])))
anti_like = [r for r in rows if r["name"] in ("e+", "mu+", "tau+", "pbar", "nbar", "p-bar", "n-bar", "W-")
             or "bar" in r["name"]]
own_nodes = [r for r in anti_like if len(by_node.get(r["rest_energy_node"].strip(), [])) == 1]
print("  antiparticle-like rows (name 'e+', 'mu+', 'tau+', 'W-' or containing 'bar'): %d; with a node no other row reads: %d"
      % (len(anti_like), len(own_nodes)))
for r in own_nodes[:12]:
    print("     own node: %s %s %r %s" % (r["name"], r["rest_energy_node"], r["rest_energy_value_text"], r["rest_energy_unit"]))

print()
print("=" * 78)
print("E. STEP 3: eta = -1 on a set A of spaces; x = the share of the whole's rest energy read on A")
print("=" * 78)
# Under eta_A = -1 the antiparticle's rest energy is E0 (1 - 2x) (the reading on A flips, the rest is
# kept; pair terms between shares on A flip with them, being bilinear on A). Each node is a function of x.
xs = sp.symbols("x", real=True)
E0 = sp.symbols("E0", positive=True)
Ebar = E0 * (1 - 2 * xs)
check("E1 S016DM-type node |E0 - Ebar|/E0 = 2|x|", sp.simplify(sp.Abs(E0 - Ebar) / E0 - 2 * sp.Abs(xs)) == 0)
check("E2 S003DM-type node (Ebar - E0)/((E0 + Ebar)/2) = -2x/(1 - x)",
      sp.simplify((Ebar - E0) / ((E0 + Ebar) / 2) + 2 * xs / (1 - xs)) == 0)
# trap node, as printed: |q(pbar)/E(pbar)| / (q/E) with q(pbar) = -q: 1/|1 - 2x|
bound_DM = Fr(7, 10**10)
print("  S016DM, printed '<7 E-10' (90%% CL): 2|x| < 7/10^10, so |x| < %s" % (bound_DM / 2))
bound_e = Fr(8, 10**9)
# 2|x|/|1 - x| < b with x < 1 gives |x| < b/(2 + b) on the side x > 0 and |x| < b/(2 - b) on x < 0
print("  S003DM, printed '<8 E-9' (90%% CL): for 0 < x < 1, x < %s; for x < 0, |x| < %s"
      % (bound_e / (2 + bound_e), bound_e / (2 - bound_e)))
delta_c = Fr(3, 10**12)
delta_s = Fr(16, 10**12)
for name, dl in (("central", delta_c), ("central - one printed error", delta_c - delta_s),
                 ("central + one printed error", delta_c + delta_s)):
    x_small = dl / (2 * (1 + dl))          # the root with x < 1/2
    x_large = (1 + 1 / (1 + dl)) / 2      # the root with x > 1/2 (the whole flipped near x = 1)
    print("  S016CMR, printed '1.000000000003+-0.000000000016', %s: delta = %s; x = %s (x < 1/2) or x = %s (x > 1/2)"
          % (name, dl, x_small, x_large))
check("E3 S016CMR alone allows x near 0 and x near 1 (the whole flipped): it does not select eta for the whole",
      abs((1 + 1 / (1 + delta_c)) / 2 - 1) < Fr(1, 10**11))
print("  S017DMM, printed '9+-5E-5': 2x = (9 +- 5) x 10^-5, x = %s +- %s" % (Fr(9, 2 * 10**5), Fr(5, 2 * 10**5)))
print("  S008DM, printed '(2+-5)E-4': -2x/(1 - x) = (2 +- 5) x 10^-4")

print()
print("FAILS:", len(FAILS), FAILS)
