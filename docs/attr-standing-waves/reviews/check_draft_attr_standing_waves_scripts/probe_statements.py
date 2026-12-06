"""Independent probes of four statements of the draft (CHECK-DRAFT-ATTR-STANDING-WAVES, 4 Dec 2026).

Standard library only. Run: python -I -B -X utf8 probe_statements.py

1. C5 `existing_readings_carry_iff` and the STOP: every map R : H -> B, Y : H -> V on all finite
   sets of sizes 0..2 (and B up to 3); each of the draft's three parts checked by enumeration, and
   the SPEC's unrestricted clause "(exists total b : B -> V, Y = b o R) <-> Y factors through R"
   checked too: the cases where it does not hold are listed.
2. C1 `turn_action_general`: the integral of sum_n <R_t P_n, D R_t X_n> over [0, T] against
   T * sum_n <P_n, D X_n>, for random skew-symmetric D on R^4 (R_t = exp(tD) an isometry), by
   Simpson's rule with exact-series matrix exponentials in decimal; a NEGATIVE CONTROL with a D that
   is not skew (exp(tD) not an isometry) shows the identity then does not hold.
3. C3 `domain_tests_general`: the four equivalences on random rational readings J (exact
   fractions), with s = 1 and s = 3/7, including the empty family.
4. C2 `tripPhase_not_implied_general`: for every off-lattice J of a grid, the return-only routes
   (each trip multiplies by 1) have averages 1 (a nonzero limit), while e^{2 pi i J/s} != 1.
"""
import cmath
import itertools
import math
import random
from fractions import Fraction as F

random.seed(20261204)
out = []


def say(s=""):
    print(s)
    out.append(s)


# ---------------------------------------------------------------- 1. C5 and the STOP
def maps(dom, cod):
    """All maps dom -> cod as tuples (index = element of dom)."""
    return list(itertools.product(range(cod), repeat=dom))


def factors_through(Y, R):
    return all(Y[x] == Y[y] for x in range(len(R)) for y in range(len(R)) if R[x] == R[y])


def exists_total(Y, R, nB, nV):
    return any(all(b[R[h]] == Y[h] for h in range(len(R))) for b in maps(nB, nV))


def exists_on_range(Y, R, nV):
    rng = sorted(set(R))
    return any(all(b[rng.index(R[h])] == Y[h] for h in range(len(R)))
               for b in itertools.product(range(nV), repeat=len(rng)))


bad_unrestricted = set()
cases = 0
for nH in range(0, 3):
    for nB in range(0, 4):
        for nV in range(0, 3):
            for R in maps(nH, nB):
                for Y in maps(nH, nV):
                    cases += 1
                    ft = factors_through(Y, R)
                    p1 = exists_on_range(Y, R, nV) == ft
                    nonempty_BV = (nB == 0) or (nV > 0)
                    p2 = exists_total(Y, R, nB, nV) == (ft and nonempty_BV)
                    p3 = (nV == 0) or (exists_total(Y, R, nB, nV) == ft)
                    assert p1 and p2 and p3, (nH, nB, nV, R, Y)
                    if exists_total(Y, R, nB, nV) != ft:
                        bad_unrestricted.add((nH, nB, nV))
say(f"1. C5: {cases} cases (|H| <= 2, |B| <= 3, |V| <= 2): the draft's parts 1, 2 and 3 hold in every case.")
say(f"   The SPEC's unrestricted clause does not hold exactly at (|H|, |B|, |V|) in {sorted(bad_unrestricted)}:")
say("   that is, no preparation, an inhabited reading type and an empty output type (the STOP's corner).")

# ---------------------------------------------------------------- 2. C1, numerically
from decimal import Decimal as Dd, getcontext
getcontext().prec = 40


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_vec(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]


def expm(A, t):
    n = len(A)
    M = [[A[i][j] * t for j in range(n)] for i in range(n)]
    term = [[Dd(1) if i == j else Dd(0) for j in range(n)] for i in range(n)]
    S = [row[:] for row in term]
    for k in range(1, 80):
        term = mat_mul(term, M)
        term = [[x / k for x in row] for row in term]
        S = [[S[i][j] + term[i][j] for j in range(n)] for i in range(n)]
    return S


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def c1_check(D, X, P, T, steps=40):
    h = T / steps
    total = Dd(0)
    for i in range(steps + 1):
        t = h * i
        E = expm(D, t)
        val = sum(dot(mat_vec(E, P[n]), mat_vec(D, mat_vec(E, X[n]))) for n in range(len(X)))
        w = 1 if i in (0, steps) else (4 if i % 2 else 2)
        total += w * val
    integral = total * h / 3
    rhs = T * sum(dot(P[n], mat_vec(D, X[n])) for n in range(len(X)))
    return integral, rhs


def rnd():
    return Dd(random.randint(-9, 9)) / 7


n = 4
A = [[rnd() for _ in range(n)] for _ in range(n)]
skew = [[(A[i][j] - A[j][i]) / 2 for j in range(n)] for i in range(n)]
X = [[rnd() for _ in range(n)] for _ in range(3)]
P = [[rnd() for _ in range(n)] for _ in range(3)]
T = Dd("2") * Dd("3.14159265358979323846264338327950288")
I1, r1 = c1_check(skew, X, P, T)
say(f"2. C1 with a skew D on R^4, three modes, T = 2 pi: integral {I1:.15f}, T*sum <P,DX> {r1:.15f}, "
    f"difference {abs(I1 - r1):.2e}")
notskew = [[A[i][j] for j in range(n)] for i in range(n)]
I2, r2 = c1_check(notskew, X, P, Dd(1))
say(f"   NEGATIVE CONTROL, D not skew (no isometry), T = 1: integral {I2:.6f}, T*sum <P,DX> {r2:.6f}, "
    f"difference {abs(I2 - r2):.3e} (the isometry hypothesis is needed)")

# ---------------------------------------------------------------- 3. C3, exactly
def in_lattice(s, J):
    q = J / s
    return q.denominator == 1


def turn_one(x):  # e^{2 pi i x} = 1 exactly when x is an integer (x rational)
    return F(x).denominator == 1


bad = 0
trials = 0
for s in (F(1), F(3, 7)):
    for size in range(0, 6):
        for _ in range(300):
            J = [F(random.randint(-12, 12), random.choice([1, 1, 2, 3])) * s for _ in range(size)]
            per = all(turn_one(j / s) for j in J)
            joint = turn_one(sum(J, F(0)) / s)
            c1 = per == all(in_lattice(s, j) for j in J)
            c2 = joint == in_lattice(s, sum(J, F(0)))
            c3 = (not per) or joint
            c4 = (joint and not per) == (in_lattice(s, sum(J, F(0))) and any(not in_lattice(s, j) for j in J))
            trials += 1
            bad += not (c1 and c2 and c3 and c4)
say(f"3. C3: {trials} random families (sizes 0 to 5, s = 1 and 3/7, exact fractions): {bad} exceptions.")

# ---------------------------------------------------------------- 4. C2
ok = True
for k in range(1, 40):
    J = k / 40.0
    if abs(J - round(J)) < 1e-12:
        continue
    s = 1.0
    amps = [1.0 + 0j] * 2000                      # return-only routes: every trip multiplies by 1
    avg = sum(amps) / len(amps)
    phase = cmath.exp(2j * math.pi * J / s)
    ok &= abs(avg - 1) < 1e-12 and abs(phase - 1) > 1e-6
say(f"4. C2: for the 39 off-lattice readings J = k/40, the return-only routes average 1 and e^(2 pi i J) != 1: {ok}")

with open("probe_statements_output.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
