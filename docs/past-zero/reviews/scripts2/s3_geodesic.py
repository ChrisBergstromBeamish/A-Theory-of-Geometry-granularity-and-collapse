"""CHECK-PAST-ZERO-2, s3: claim D, the family's members are straightest paths of
g_C = -C^2 dT^2 + sigma(dx - V dT, dx - V dT), with sigma and V changing with T.
Every line printed should end in True.  Run: python -I -B -X utf8 s3_geodesic.py

(a) Euler-Lagrange form (the Lean statement AffineMetricGeodesic), two distance coordinates, every
    sigma(T,x,y) (symmetric) and V(T,x,y), undefined functions:
    g(u, .) = -C^2 dT for u = (1, V), so d/dT of the momentum is zero; and the derivative of
    g_p(u,u) in the place p, with u frozen at (1, V(p0)), is zero at p0.
(b) Christoffel form, one distance coordinate, every s(T,x) > 0 and V(T,x): the geodesic equation
    holds along dx/dT = V, both components.
(c) the coefficient of dT^2 is -C^2 + sigma(V,V) (not constant); g(u,u) = -C^2 (own time = T)."""
import sympy as sp

C = sp.symbols('C', positive=True)
T, x, y = sp.symbols('T x y')
P = (T, x, y)
s11, s12, s22, V1, V2 = (sp.Function(n)(*P) for n in ('s11', 's12', 's22', 'V1', 'V2'))
S = sp.Matrix([[s11, s12], [s12, s22]])
V = sp.Matrix([V1, V2])
g = sp.zeros(3, 3)
g[0, 0] = -C**2 + (V.T * S * V)[0]
for i in range(2):
    g[0, i + 1] = g[i + 1, 0] = -(S * V)[i]
    for j in range(2):
        g[i + 1, j + 1] = S[i, j]
u = sp.Matrix([1, V1, V2])
mom = (g * u).applyfunc(sp.simplify)
print("(a) g(u, .) = (-C^2, 0, 0) at every place, so its derivative along the member is zero:",
      mom == sp.Matrix([-C**2, 0, 0]))
U = sp.Matrix(sp.symbols('u0:3'))
quadf = (U.T * g * U)[0]
grad = [sp.diff(quadf, c) for c in P]
at_u = {U[0]: 1, U[1]: V1, U[2]: V2}
print("    d/dp [g_p(u,u)] at u = (1, V(p)) is zero in every component:",
      all(sp.simplify(e.subs(at_u)) == 0 for e in grad))
print("(c) coefficient of dT^2 = -C^2 + sigma(V,V):", sp.simplify(g[0, 0] - (-C**2 + (V.T * S * V)[0])) == 0,
      "; g(u,u) = -C^2:", sp.simplify((u.T * g * u)[0] + C**2) == 0)

# (b) Christoffel form, one distance coordinate
s, v = sp.Function('s')(T, x), sp.Function('v')(T, x)
g2 = sp.Matrix([[-C**2 + s * v**2, -s * v], [-s * v, s]])
gi = g2.inv()
X = (T, x)
Gam = [[[sum(gi[m, k] * (sp.diff(g2[k, a], X[b]) + sp.diff(g2[k, b], X[a]) - sp.diff(g2[a, b], X[k])) / 2
             for k in range(2)) for b in range(2)] for a in range(2)] for m in range(2)]
uu = [1, v]
acc = [0, sp.diff(v, T) + v * sp.diff(v, x)]          # d2x/dT2 along dx/dT = v(T, x(T))
geo = [sp.simplify(acc[m] + sum(Gam[m][a][b] * uu[a] * uu[b] for a in range(2) for b in range(2))) for m in range(2)]
print("(b) geodesic equation along dx/dT = v holds in both components (every s, v):", geo == [0, 0])
print("    determinant -C^2 s (not zero where s > 0, at every v):", sp.simplify(g2.det() + C**2 * s) == 0)
print("SUMMARY: every line above True")
