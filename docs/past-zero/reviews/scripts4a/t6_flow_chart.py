"""CHECK-PAST-ZERO-4A, t6: the adapted flow chart of K (regular_flow_chart_HZ and its lemmas).

Chart (r, y1, y2) with F = r; pulled-back one-form b = A dr + B1 dy1 + B2 dy2.
Every check prints True when it holds. Run: python -I -B -X utf8 t6_flow_chart.py
"""
import pathlib
import sympy as sp

out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


r, y1, y2 = sp.symbols("r y1 y2", real=True)
Xs = (r, y1, y2)
A = sp.Function("A")(*Xs)
B1 = sp.Function("B1")(*Xs)
B2 = sp.Function("B2")(*Xs)
b = [A, B1, B2]
F = r


def D(i, j):
    return F * (sp.diff(b[j], Xs[i]) - sp.diff(b[i], Xs[j])) - sp.diff(F, Xs[i]) * b[j] + b[i] * sp.diff(F, Xs[j])


# (a) the contraction with d/dr is r (d_r B_j - d_j A) - B_j: the draft's hR
say("(a) defect(d_r)(d_yj) = r (d_r B_j - d_yj A) - B_j:",
    all(sp.simplify(D(0, j) - (r * (sp.diff(b[j], r) - sp.diff(A, Xs[j])) - b[j])) == 0 for j in (1, 2)))
# (b) the tangential components are r (d_1 B_2 - d_2 B_1): with hR on both sides, the full defect is zero
#     exactly where the transverse derivative of B is symmetric
say("(b) defect(d_y1)(d_y2) = r (d_y1 B2 - d_y2 B1):", sp.simplify(D(1, 2) - r * (sp.diff(B2, y1) - sp.diff(B1, y2))) == 0)
# (c) the period equation r I' = I has I = c r on each side; continuity of I' at 0 equates the constants
I = sp.Function("I")
sol = sp.dsolve(sp.Eq(r * sp.diff(I(r), r), I(r)), I(r))
say("(c) r I' = I gives I = C1 r:", sp.simplify(sol.rhs - sp.Symbol("C1") * r) == 0)
# a function equal to c1 r for r < 0 and c2 r for r > 0 is differentiable at 0 exactly when c1 = c2
c1, c2, h = sp.symbols("c1 c2 h", real=True)
say("(d) left and right derivatives at 0 are c1 and c2 (differentiable only if c1 = c2):",
    sp.limit((c1 * (-h)) / (-h), h, 0, "+") == c1 and sp.limit((c2 * h) / h, h, 0, "+") == c2)
# (e) a member of the chart hypotheses: B = r beta(y) with A = A(r): hR holds, and the triangle
#     periods of B at level r are r times those of beta
beta1, beta2 = sp.Function("beta1")(y1, y2), sp.Function("beta2")(y1, y2)
Ar = sp.Function("a")(r)
b = [Ar, r * beta1, r * beta2]
say("(e) member: b = a(r) dr + r beta(y): hR holds on both sides:",
    all(sp.simplify(r * (sp.diff(b[j], r) - sp.diff(b[0], Xs[j])) - b[j]) == 0 for j in (1, 2)))

p_ = pathlib.Path(__file__).with_name("t6_flow_chart_output.txt")
p_.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
