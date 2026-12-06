# a3_check.py: the specification's list (a) item a3, checked once: the two substitutions of 3.5 (a) and (c),
# in exact rational arithmetic, on random members of the class (nothing beyond substitution).
# (a) 3.1 with w > 0 at every option: odds_i = 0 exactly when p_i g_i = 0 (p >= 0, 0 <= g <= 1, sum p w g > 0).
# (c) signed_binding (B = D - sum of the stores, the unique B) for a whole N and its parts k, all read by one
#     observer: E0(N) - sum_k E0(k) = [sum_a e_a(N) - sum_k sum_a e_a(k)] + [B(N) - sum_k B(k)].
# Writes ..\CHECKS_a3.txt. Prints ALL CHECKS PASS, or the first member that fails.
# Run: python -I -B -X utf8 a3_check.py
import os
import random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(HERE)
rng = random.Random(20261206)


def rat(lo, hi, den=97):
    return F(rng.randint(lo * den, hi * den), den)


def check_a(members):
    for _ in range(members):
        n = rng.randint(1, 9)
        p = [F(0) if rng.random() < 0.25 else rat(0, 5) for _ in range(n)]
        g = [rng.choice([F(0), F(1), rat(0, 1)]) for _ in range(n)]
        w = [rat(0, 7) + F(1, 1000) for _ in range(n)]          # w > 0 at every option
        tot = sum(pi * wi * gi for pi, wi, gi in zip(p, w, g))
        if tot <= 0:
            continue
        for i in range(n):
            odds = p[i] * w[i] * g[i] / tot
            if (odds == 0) != (p[i] * g[i] == 0):
                return "(a) fails at p=%s w=%s g=%s i=%d" % (p, w, g, i)
    return None


def check_c(members):
    for _ in range(members):
        stores = rng.randint(1, 7)
        parts = rng.randint(1, 9)
        eN = [rat(-3, 9) for _ in range(stores)]
        DN = rat(-5, 60)
        ek = [[rat(-3, 9) for _ in range(stores)] for _ in range(parts)]
        Dk = [rat(-5, 20) for _ in range(parts)]
        BN = DN - sum(eN)                                   # the unique B of signed_binding
        Bk = [d - sum(e) for d, e in zip(Dk, ek)]
        lhs = DN - sum(Dk)
        rhs = (sum(eN) - sum(sum(e) for e in ek)) + (BN - sum(Bk))
        if lhs != rhs:
            return "(c) fails"
    return None


def main():
    out = []
    ra = check_a(4000)
    rc = check_c(4000)
    out.append("(a) 4000 members: " + ("PASS" if ra is None else ra))
    out.append("(c) 4000 members: " + ("PASS" if rc is None else rc))
    out.append("ALL CHECKS PASS" if ra is None and rc is None else "A CHECK FAILS")
    print("\n".join(out))
    with open(os.path.join(ART, "CHECKS_a3.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")
    return 0 if ra is None and rc is None else 1


if __name__ == "__main__":
    raise SystemExit(main())
