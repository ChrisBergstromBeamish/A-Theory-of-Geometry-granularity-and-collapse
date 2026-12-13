"""rax1_continuum.py -- DERIVE-RULERS-ACROSS, route (a): the continuum limit of the cluster (sympy, exact).

Run: python -I -B -X utf8 rax1_continuum.py   (writes rax1_continuum_output.txt beside itself)

Every symbol is general (q, c, N, angles, coefficients). No number picks a case. Each check prints True or
False; the summary line says whether every check is True. The script carries nothing: each result is carried
by its proof in DERIVE-RULERS-ACROSS.md, section 3.1.

Notation (RULERS_BY_POINT_AMOUNTS T7.1, T7.2, in the flat grid of the elements, as on file for C1 to C5):
an element k lends q_k := 1 - Gamma_k^-2 = 2 G dM_k/(C^2 s_k) along its own line n_k and nothing across.

(a1) Merging in the limit. A point amount (lending q on its line) divided into N pieces at its place, each
     lending q/N. C2 (direct form) sums Gamma_k^2 - 1 = (q/N)/(1 - q/N): the sum is N q/(N - q), whose limit
     is q, not the point amount's own q/(1 - q). C1 (inverse form) sums q/N: exactly q for every N, and
     (I - q n n^T)^-1 = I + q/(1 - q) n n^T: the point amount's own rods for every N.
(a2) Order in the limit. C4 composes the carriers one after another. N collinear pieces, each of speed
     C sqrt(q/N): the rapidities add to N atanh(sqrt(q/N)) >= sqrt(N q), which has no bound as N grows:
     the composed carrier's gamma has no limit, while the point amount's own is 1/sqrt(1 - q).
(a3) Self terms and pair terms. For N pieces of a content each lending c/N: the self terms sum to c^2/N -> 0;
     the pair terms (j != k) sum to c^2 - c^2/N -> c^2: finite. For any lendings, sum q_k^2 <= max q_k sum q_k.
(a4) Every single-element integral reduces to Q in the limit: sum psi(q_k) n_k n_k^T -> psi'(0) Q for every
     psi with psi(0) = 0 differentiable at 0 (shown for the two forms on file, psi = q/(1-q) and psi = q).
(a5) The limit's composition: h = R(Q). Merging fixes R on Q of rank one only. Two isotropic functions that agree
     on every Q of rank one, R1 = (I - Q)^-1 and R2 = R1 + kappa sigma2(Q) I (sigma2 the second elementary
     symmetric function of Q's eigenvalues), differ for every Q = q1 n1 n1^T + q2 n2 n2^T with q1 q2 > 0 and
     n1 not parallel to n2: sigma2 = q1 q2 sin^2(alpha). So the limit leaves R off rank one: how lendings on
     different lines combine.
(a6) The linear part of every isotropic R = a0 I + a1 Q + a2 Q^2 (a_i functions of the invariants I1, I2, I3)
     that meets the rank-one condition is Q: a0(q, 0, 0) = 1 for all q forces d a0/d I1 (0) = 0, and the
     coefficient of q gives a1(0) = 1 (checked on a general polynomial form of a0, a1, a2 to the order needed).
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rax1_continuum_output.txt")
lines, results = [], []


def check(label, ok):
    ok = bool(ok)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


q, c = sp.symbols("q c", positive=True)
N = sp.Symbol("N", positive=True, integer=True)

# (a1) merging in the limit
S_C2 = N * (q / N) / (1 - q / N)
check("(a1a) C2: N pieces sum to N q/(N - q)", zero(S_C2 - N * q / (N - q)))
check("(a1b) C2: the limit N -> oo of the sum is q", zero(sp.limit(S_C2, N, sp.oo) - q))
check("(a1c) the point amount's own Gamma^2 - 1 is q/(1 - q); C2's limit differs by q^2/(1 - q), nonzero for 0 < q < 1",
      zero(q / (1 - q) - q - q**2 / (1 - q)))
S_C1 = N * (q / N)
check("(a1d) C1: N pieces sum to q for every N (merging exact)", zero(S_C1 - q))
n1 = sp.Matrix(sp.symbols("u1:4", real=True))
I3 = sp.eye(3)
Rq = (I3 - q * n1 * n1.T)
cand = I3 + q / (1 - q) * n1 * n1.T
unit = {n1[2]: sp.sqrt(1 - n1[0]**2 - n1[1]**2)}
prod = (Rq * cand - I3).subs(unit)
check("(a1e) (I - q n n^T)(I + q/(1-q) n n^T) = I for every unit n: C1's limit is the point amount's rods",
      all(zero(x) for x in prod))

# (a2) order in the limit: C4
eta = N * sp.atanh(sp.sqrt(q / N))
check("(a2a) C4: the rapidity N atanh(sqrt(q/N)) has no bound as N -> oo", sp.limit(eta, N, sp.oo) == sp.oo)
x = sp.Symbol("x", positive=True)
check("(a2b) atanh(x) >= x on (0,1): d/dx (atanh x - x) = x^2/(1 - x^2) >= 0 and both vanish at 0",
      zero(sp.diff(sp.atanh(x) - x, x) - x**2 / (1 - x**2)))
check("(a2c) the point amount's own gamma is 1/sqrt(1 - q), finite for 0 < q < 1: cosh(atanh(sqrt q)) = 1/sqrt(1-q)",
      zero(sp.cosh(sp.atanh(sp.sqrt(q))).rewrite(sp.sqrt) - 1 / sp.sqrt(1 - q)) or
      zero(sp.simplify(sp.cosh(sp.atanh(sp.sqrt(q)))**2 - 1 / (1 - q))))

# (a3) self terms and pair terms
self_sum = N * (c / N)**2
pair_sum = (N * (c / N))**2 - self_sum
check("(a3a) self terms: N (c/N)^2 -> 0", sp.limit(self_sum, N, sp.oo) == 0)
check("(a3b) pair terms: (sum)^2 - sum of squares -> c^2, finite", zero(sp.limit(pair_sum, N, sp.oo) - c**2))
qs = sp.symbols("q1:5", positive=True)
mx = sp.Symbol("M", positive=True)
bound = sum(mx * qi - qi**2 for qi in qs)   # each term >= 0 when q_i <= M
check("(a3c) sum q_k^2 <= max q_k * sum q_k: max*sum - sum of squares = sum q_k (M - q_k) >= 0 when every q_k <= M",
      zero(bound - sum(qi * (mx - qi) for qi in qs)))

# (a4) single-element integrals reduce to Q
for name, psi in (("q/(1-q)", q / (1 - q)), ("q", q)):
    S = N * psi.subs(q, c / N)
    check(f"(a4) psi = {name}: N psi(c/N) -> psi'(0) c = c", zero(sp.limit(S, N, sp.oo) - sp.diff(psi, q).subs(q, 0) * c))

# (a5) R off rank one
q1, q2, kap = sp.symbols("q1 q2 kappa", positive=True)
al = sp.Symbol("alpha", real=True)
e1 = sp.Matrix([1, 0, 0])
e2 = sp.Matrix([sp.cos(al), sp.sin(al), 0])
Q = q1 * e1 * e1.T + q2 * e2 * e2.T


def sigma2(M):
    ev = M.charpoly(sp.Symbol("t")).all_coeffs()   # t^3 - I1 t^2 + I2 t - I3
    return ev[2]


def R1(M):
    return (I3 - M).inv()


def R2(M):
    return R1(M) + kap * sigma2(M) * I3


Qr1 = q * n1 * n1.T
s2r1 = sp.simplify(sigma2(Qr1).subs(unit))
check("(a5a) sigma2(q n n^T) = 0 for every unit n: R1 and R2 agree on every Q of rank one", zero(s2r1))
check("(a5b) R1 on rank one is the point amount's rods (as (a1e)); so is R2", all(zero(x) for x in (R2(Qr1) - cand).subs(unit)))
s2 = sp.simplify(sigma2(Q))
check("(a5c) for Q = q1 e1 e1^T + q2 e2 e2^T (angle alpha): sigma2 = q1 q2 sin(alpha)^2", zero(s2 - q1 * q2 * sp.sin(al)**2))
diff = sp.simplify(R2(Q) - R1(Q))
check("(a5d) R2(Q) - R1(Q) = kappa q1 q2 sin(alpha)^2 I: nonzero whenever kappa q1 q2 sin(alpha) != 0",
      all(zero(x) for x in (diff - kap * q1 * q2 * sp.sin(al)**2 * I3)))
# the across division differs: the ratio of the rods' eigenvalues across differs between R1 and R2
check("(a5e) R2 - R1 is not a multiple of R1: the ratio of the rods along e3 to along e1 changes (the division between directions)",
      not zero((R2(Q)[2, 2] / R2(Q)[0, 0]) - (R1(Q)[2, 2] / R1(Q)[0, 0])))

# (a6) the linear part of every isotropic R meeting the rank-one condition is Q
I1, I2, I3s, eps = sp.symbols("I1 I2 I3 epsilon")
cs = sp.symbols("b0:12")
a0 = 1 + cs[0] * I1 + cs[1] * I1**2 + cs[2] * I2 + cs[3] * I1**3 + cs[4] * I1 * I2 + cs[5] * I3s
a1 = cs[6] + cs[7] * I1 + cs[8] * I1**2 + cs[9] * I2
a2 = cs[10] + cs[11] * I1
# rank one: I1 = q, I2 = I3 = 0; R(q n n^T) = a0 I + (a1 q + a2 q^2) n n^T must be I + q/(1-q) n n^T
cond_iso = sp.expand(a0.subs({I1: q, I2: 0, I3s: 0}) - 1)
cond_nn = sp.series(a1.subs({I1: q, I2: 0, I3s: 0}) * q + a2.subs({I1: q, I2: 0, I3s: 0}) * q**2 - q / (1 - q), q, 0, 4).removeO()
sol = sp.solve(sp.Poly(cond_iso, q).coeffs() + sp.Poly(sp.expand(cond_nn), q).coeffs(), cs, dict=True)
ok6 = len(sol) > 0
if ok6:
    s0 = sol[0]
    lin_iso = sp.diff(a0.subs(s0).subs({I1: eps * I1, I2: eps**2 * I2, I3s: eps**3 * I3s}), eps).subs(eps, 0)
    lin_Q = a1.subs(s0).subs({I1: 0, I2: 0, I3s: 0})
    ok6 = zero(lin_iso) and zero(lin_Q - 1)
check("(a6) rank-one condition => d a0/d I1 (0) = 0 and a1(0) = 1: the linear part of R(eps Q) at eps = 0 is Q", ok6)

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
