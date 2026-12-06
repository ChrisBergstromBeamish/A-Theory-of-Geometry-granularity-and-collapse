"""CHECK-PAST-ZERO-4A, t5: claim M, the "no outward return" theorems, recomputed.

inward_path (draft line 1853): g' = drift - k s(v, v + w), k > 0, C^2 < s(v,v), s(w,w) <= C^2,
drift < k (s(v,v) - C^2)/2  =>  g decreases.
longitudinal_signal (line 1875): past z, path velocity V + w with a^2 w^2 <= C^2  =>  the path
moves to larger x.
Every check prints True when it holds. Run: python -I -B -X utf8 t5_return_paths.py
"""
import pathlib
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


A, B, D, C = sp.symbols("A B D C", positive=True)   # A = s(v,v), D = s(w,w), C the speed
# (a) the draft's bound: s(v, v+w) = A + B with B = s(v,w); positivity of s(v+w,v+w) gives
#     B >= -(A + D)/2 >= -(A + C^2)/2, so s(v, v+w) >= (A - C^2)/2.
# (b) the sharp bound (Cauchy-Schwarz for a positive semidefinite symmetric s): B >= -sqrt(A D) >= -C sqrt(A),
#     so s(v, v+w) >= sqrt(A)(sqrt(A) - C). The gap between the two bounds:
gap = sp.sqrt(A) * (sp.sqrt(A) - C) - (A - C**2) / 2
say("(a) sharp bound minus the draft's bound = (sqrt(s(v,v)) - C)^2 / 2:",
    sp.simplify(gap - (sp.sqrt(A) - C)**2 / 2) == 0)
# the sharp bound is attained: w = -C v/|v|_s gives s(w,w) = C^2 and s(v, v+w) = A - C sqrt(A)
say("(b) attained at w = -C v/sqrt(s(v,v)):", sp.simplify((A - C * sp.sqrt(A)) - sp.sqrt(A) * (sp.sqrt(A) - C)) == 0)
# random test of the sharp inequality for positive definite s in three coordinates (exact rationals)
random.seed(4)
ok = True
for _ in range(300):
    M = sp.Matrix(3, 3, lambda i, j: sp.Rational(random.randint(-5, 5), random.randint(1, 4)))
    S = M.T * M + sp.eye(3) / 10
    v = sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 3)) for _ in range(3)])
    wv = sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 3)) for _ in range(3)])
    Avv = (v.T * S * v)[0, 0]
    Dww = (wv.T * S * wv)[0, 0]
    Cc = sp.sqrt(Dww) + sp.Rational(random.randint(0, 3), 5)      # so that s(w,w) <= C^2
    lhs = (v.T * S * (v + wv))[0, 0]
    ok = ok and bool(sp.N(lhs - sp.sqrt(Avv) * (sp.sqrt(Avv) - Cc), 50) >= -sp.Rational(1, 10**40))
say("(c) s(v, v+w) >= sqrt(s(v,v)) (sqrt(s(v,v)) - C) whenever s(w,w) <= C^2, 300 exact random cases:", ok)

# (d) longitudinal_signal, one coordinate: past z, a^2 V^2 > C^2 and a^2 w^2 <= C^2 give |w| < V, so V + w > 0
ok = True
for _ in range(1000):
    aa = sp.Rational(random.randint(1, 50), random.randint(1, 50))
    Cc = sp.Rational(random.randint(1, 50), random.randint(1, 50))
    VV = Cc / aa + sp.Rational(random.randint(1, 50), random.randint(1, 500))        # a^2 V^2 > C^2
    ww = (Cc / aa) * sp.Rational(random.randint(-100, 100), 100)                      # a^2 w^2 <= C^2
    ok = ok and (aa**2 * ww**2 <= Cc**2 < aa**2 * VV**2) and (VV + ww > 0) and (-VV + ww < 0)
say("(d1) a^2 w^2 <= C^2 < a^2 V^2, V > 0 give V + w > 0 and -V + w < 0, 1000 exact random cases:", ok)
# (d2) the reversed member (sigma, -V) is a solution of the same slice system (opposite_solution); past z
#      every path velocity -V + w with |w| <= C/a < V is negative: it moves toward z, the opposite conclusion.
x = sp.symbols("x", real=True)
Vp = sp.exp(-sp.Rational(3, 2) * x)       # p = 0 member, C = 1, z = 0: V = exp(-3x/2), a = exp(2x)
ap = sp.exp(2 * x)
xs = [sp.Rational(1, 10), sp.Rational(1), sp.Rational(3)]
say("(d2) p = 0 member, C = 1: past z, C/a < V at x = 1/10, 1, 3:", all(sp.N((1 / ap - Vp).subs(x, xx), 50) < 0 for xx in xs))
say("note (from d1, d2): with V every path past z moves to larger x; with -V (the reversed solution of the same"
    " slice system) every path past z moves to smaller x, toward z; the 'no outward return' rests on the orientation of V")

p_ = pathlib.Path(__file__).with_name("t5_return_paths_output.txt")
p_.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
