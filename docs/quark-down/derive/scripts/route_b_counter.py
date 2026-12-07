"""DERIVE-ROUTE-B-COUNTER: exact checks (HOLD-DERIVE-P, 6 December 2026).

Exact arithmetic only (fractions.Fraction and sympy rationals); no floating point.
Run: python -I -B -X utf8 route_b_counter.py
Checks:
  A. the general solution of H-ADD with a run of M readings r, r-1, ..., r-M+1 at k0 (symbolic);
  B. the general NUCLEON-ADD condition N(P+1) = 3(r+k0) (symbolic);
  C. the instance r = 2, M = 4, P = 1, enumerated for every N up to NMAX and every k0:
     every family meets H-ADD and holds 2, 1, 0, -1 at k0..k0+3; its shares are the formulas of A;
     the values of q_d are exactly {-j/N : 1 <= j <= N-2};
     every rational -p/q in (-1, 0) with q up to NMAX/2 occurs, at exactly the N = t q with (q - p) t >= 2;
     NUCLEON-ADD keeps exactly 3 | N, k0 = 2N/3 - 2, and there q_u = 2/3, q_d = -1/3;
  D. the four witnesses on file as instances.
"""
from fractions import Fraction as Fr
import sympy as sp

NMAX = 240
ok = True

def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

# A. symbolic: H-ADD (qu = qd + 1, Q(k) = (N-k) qu + k qd) with Q(k0) = r
N, k0, r, qu, qd, P, i = sp.symbols('N k0 r q_u q_d P i')
Q = lambda k: (N - k) * qu + k * qd
sol = sp.solve([sp.Eq(qu, qd + 1), sp.Eq(Q(k0), r)], [qu, qd], dict=True)
check(len(sol) == 1, "A: H-ADD with one reading has one solution")
s = sol[0]
check(sp.simplify(s[qu] - (r + k0) / N) == 0, "A: q_u = (r + k0)/N")
check(sp.simplify(s[qd] - (r + k0 - N) / N) == 0, "A: q_d = (r + k0 - N)/N")
# every later reading of the run follows: Q(k0 + i) = r - i
check(sp.simplify(Q(k0 + i).subs(s) - (r - i)) == 0, "A: Q(k0+i) = r - i")
print("A. q_u =", sp.simplify(s[qu]), "; q_d =", sp.simplify(s[qd]), "; Q(k0+i) =", sp.simplify(Q(k0 + i).subs(s)))

# B. NUCLEON-ADD on H-ADD: 2 qu + qd = P  =>  qd = (P - 2)/3; kept iff N(P+1) = 3(r + k0)
solB = sp.solve([sp.Eq(qu, qd + 1), sp.Eq(2 * qu + qd, P)], [qu, qd], dict=True)[0]
check(sp.simplify(solB[qd] - (P - 2) / 3) == 0, "B: q_d = (P-2)/3")
kept = sp.simplify(s[qd] - solB[qd])
# kept == 0  <=>  3(r + k0 - N) = N (P - 2)  <=>  N (P + 1) = 3 (r + k0)
check(sp.simplify(sp.expand(3 * N * kept) - (3 * (r + k0) - N * (P + 1))) == 0, "B: kept iff N(P+1) = 3(r+k0)")
print("B. NUCLEON-ADD: q_d = (P-2)/3; kept iff N(P+1) = 3(r+k0)")

# C. the instance r = 2, M = 4, P = 1
qd_values = {}
kept_members = []
for n in range(3, NMAX + 1):
    vals = set()
    for k in range(0, n - 3 + 1):
        u = Fr(2 + k, n)
        d = u - 1
        fam = [(n - kk) * u + kk * d for kk in range(n + 1)]
        check(u == d + 1, f"C: spacing at N={n}, k0={k}")
        check(fam[k:k + 4] == [2, 1, 0, -1], f"C: run at N={n}, k0={k}")
        # uniqueness: the run's first reading alone fixes the shares (A)
        check(u == Fr(2 + k, n) and d == Fr(2 + k - n, n), f"C: shares at N={n}, k0={k}")
        vals.add(d)
        qd_values.setdefault(d, []).append((n, k))
        if 2 * u + d == 1:
            kept_members.append((n, k, u, d))
    check(vals == {Fr(-j, n) for j in range(1, n - 1)}, f"C: q_d set at N={n}")
# every rational -p/q in (-1,0) (lowest terms) with q <= NMAX/2 occurs; its occurrences are
# exactly N = t q with (q - p) t >= 2, so the least N is q when q - p >= 2 and 2q when q - p = 1,
# and every larger multiple t q occurs too (so each value occurs for infinitely many N)
for q in range(2, NMAX // 2 + 1):
    for p in range(1, q):
        x = Fr(-p, q)
        if x.denominator != q:
            continue
        check(x in qd_values, f"C: {x} occurs")
        ns = sorted({n for (n, _) in qd_values.get(x, [])})
        expect_ns = [t * q for t in range(1, NMAX // q + 1) if (q - p) * t >= 2]
        check(ns == expect_ns, f"C: the N carrying {x} are exactly t*q with (q-p)t >= 2")
        least = q if q - p >= 2 else 2 * q
        check(ns and ns[0] == least, f"C: least N for {x}")
check(all(-1 < x < 0 for x in qd_values), "C: every q_d lies in (-1, 0)")
# NUCLEON-ADD keeps exactly 3 | N with k0 = 2N/3 - 2
expected = [(n, 2 * n // 3 - 2) for n in range(3, NMAX + 1) if n % 3 == 0]
check([(n, k) for (n, k, _, _) in kept_members] == expected, "C: kept members")
check(all(u == Fr(2, 3) and d == Fr(-1, 3) for (_, _, u, d) in kept_members), "C: kept shares 2/3, -1/3")
print(f"C. N = 3..{NMAX}: {sum(len(v) for v in qd_values.values())} families; "
      f"{len(qd_values)} distinct q_d, exactly the set {{-j/N : 1 <= j <= N-2}}; "
      f"every rational -p/q in (-1,0) with q <= {NMAX // 2} occurs, at exactly the N = t q with (q-p) t >= 2 "
      f"(least N = q if q-p >= 2, 2q if q-p = 1); "
      f"NUCLEON-ADD keeps {len(kept_members)} families: N = 3, 6, 9, ..., k0 = 2N/3 - 2, all at (2/3, -1/3)")

# D. the witnesses on file, as instances (N, k0) -> (q_u, q_d)
def shares(n, k):
    u = Fr(2 + k, n)
    return u, u - 1
check(shares(4, 1) == (Fr(3, 4), Fr(-1, 4)), "D: five_member_upper (N=4, k0=1)")
check(shares(4, 0) == (Fr(1, 2), Fr(-1, 2)), "D: five_member_lower (N=4, k0=0)")
check(shares(3, 0) == (Fr(2, 3), Fr(-1, 3)), "D: delta_inverse (N=3, k0=0, DN_exhaust)")
check(2 * Fr(3, 4) + Fr(-1, 4) == Fr(5, 4) and 2 * Fr(1, 2) + Fr(-1, 2) == Fr(1, 2), "D: extensions_against_nucleon's proton readings 5/4, 1/2")
check(4 % 3 != 0, "D: N = 4 is not kept (3 does not divide 4)")
# the upper five-member family reads 3 - k, the lower 2 - k (five_member_keeps_rows)
check([4 * Fr(3, 4) - k for k in range(5)] == [3 - k for k in range(5)], "D: upper reads 3 - k")
check([4 * Fr(1, 2) - k for k in range(5)] == [2 - k for k in range(5)], "D: lower reads 2 - k")
print("D. witnesses: five_member_upper = (4,1) -> (3/4,-1/4); five_member_lower = (4,0) -> (1/2,-1/2); "
      "DN_exhaust (M = N+1 = 4) -> (3,0) -> (2/3,-1/3); both five-member families excluded by NUCLEON-ADD")

print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
