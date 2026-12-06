"""CHECK-PAST-ZERO-3, t3: claim G3, the f . dr rulers' condition.

(a) B2's split h = sigma + b (x) b/(C^2 F), b = sigma(V, .), F = 1 - sigma(V,V)/C^2:
    h(V, .) = b/F for every sigma, V (three coordinates); with F = Gamma^-2 (BRIDGE C6), h(V, .) = Gamma^2 b.
(b) the work-ruler identity: for b = F a, F db - dF^b = F^2 da, every F, a (three coordinates).
(c) so where F != 0: HZ (F db = dF^b) holds exactly when d(b/F) = 0, i.e. exactly when b/(C^2 F) is closed;
    locally that is b = C^2 F dw (the shared time), with zero periods for one single-valued w.
(d) a member where the exterior HZ fails: flat rulers, V = Om (-y, x, 0) (a term joining the time and a place
    once written in the family's description): d(h(V, .)) != 0.

Run: python -I -B -X utf8 t3_work_ruler.py
"""
import pathlib
import sympy as sp

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


C, Gam = sp.symbols("C Gamma", positive=True)
X = sp.symbols("x0:3")
sig = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"s{min(i, j)}{max(i, j)}"))
V = sp.Matrix(sp.symbols("v0:3"))
b = sig * V
F = 1 - (V.T * sig * V)[0, 0] / C**2
h = sig + b * b.T / (C**2 * F)
hV = h * V
say("(a1) h(V, .) = b/F for every sigma, V:", all(sp.simplify(hV[i] - b[i] / F) == 0 for i in range(3)))
Fs = sp.Symbol("Fs", positive=True)
say("(a2) with F = Gamma^-2 (a renaming of 1/F, BRIDGE C6): b/F = Gamma^2 b:",
    all(sp.simplify((b[i] / Fs).subs(Fs, Gam**-2) - Gam**2 * b[i]) == 0 for i in range(3)))

Ff = sp.Function("F")(*X)
a = [sp.Function(f"a{i}")(*X) for i in range(3)]
bb = [Ff * ai for ai in a]
ok = True
for i in range(3):
    for j in range(3):
        dbij = sp.diff(bb[j], X[i]) - sp.diff(bb[i], X[j])
        lhs = Ff * dbij - (sp.diff(Ff, X[i]) * bb[j] - sp.diff(Ff, X[j]) * bb[i])
        da = sp.diff(a[j], X[i]) - sp.diff(a[i], X[j])
        ok = ok and sp.simplify(lhs - Ff**2 * da) == 0
say("(b) b = F a: F db - dF^b = F^2 da, every F, a:", ok)

# (c) quotient form
bq = [sp.Function(f"b{i}")(*X) for i in range(3)]
ok = True
for i in range(3):
    for j in range(3):
        lhs = Ff * (sp.diff(bq[j], X[i]) - sp.diff(bq[i], X[j])) - (sp.diff(Ff, X[i]) * bq[j] - sp.diff(Ff, X[j]) * bq[i])
        rhs = Ff**2 * (sp.diff(bq[j] / Ff, X[i]) - sp.diff(bq[i] / Ff, X[j]))
        ok = ok and sp.simplify(lhs - rhs) == 0
say("(c) every b, F: F db - dF^b = F^2 d(b/F); so where F != 0, HZ <=> d(b/F) = 0 <=> b/(C^2 F) closed:", ok)

# (d) a member where exterior HZ fails
Om = sp.symbols("Omega", positive=True)
x, y, z = X
Vd = sp.Matrix([-Om * y, Om * x, 0])
bd = Vd                         # flat rulers
Fd = 1 - (Vd.T * Vd)[0, 0] / C**2
aq = [bd[i] / Fd for i in range(3)]          # h(V, .) = b/F
curl_xy = sp.simplify(sp.diff(aq[1], x) - sp.diff(aq[0], y))
say("(d) flat rulers, V = Omega(-y, x, 0): d(h(V,.))(e_x, e_y) =", curl_xy, "!= 0:", curl_xy != 0)

pathlib.Path(__file__).with_name("t3_work_ruler_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
