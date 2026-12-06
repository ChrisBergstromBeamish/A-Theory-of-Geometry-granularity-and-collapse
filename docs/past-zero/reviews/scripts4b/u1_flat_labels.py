# u1_flat_labels.py -- CHECK-PAST-ZERO-4, checker B, point 3 (O) and the class of N.
# Exact sympy. Every printed line should end in True.
# A. One distance coordinate: what labels the flat witnesses of one source.
# B. Two or more distance coordinates: the round-four tube members (sphere, torus).
# C. The exclusion's class: spanning is needed (one direction admits witnesses).
# D. flat_tube_from_distance's witness.
# Run: python -I -B -X utf8 u1_flat_labels.py
import sympy as sp

x, z, y, t, d, d1, d2, C, G, K, A = sp.symbols('x z y t d d1 d2 C G K A', real=True)
rho = sp.Function('rho')
pi = sp.pi

print("A. One distance coordinate")
# local_flat_prescribed_zero's construction: a = -4 pi G rho, p = d + int_z^t a, psi = C^2/2 + int_z^x p
p = d + sp.Integral(-4*pi*G*rho(y), (y, z, t))
psi = C**2/2 + sp.Integral(p, (t, z, x))
print("A1 psi'' = -4 pi G rho(x):", sp.simplify(sp.diff(psi, x, 2) + 4*pi*G*rho(x)) == 0)
print("A1 psi(z) = C^2/2:", sp.simplify(psi.subs(x, z) - C**2/2) == 0)
print("A1 psi'(z) = d:", sp.simplify(sp.diff(psi, x).subs(x, z) - d) == 0)
F = 1 - 2*psi/C**2          # share with Euclidean rulers, |phi'|^2 = 2 psi
print("A1 F(z) = 0:", sp.simplify(F.subs(x, z)) == 0)
print("A1 F'(z) = -2d/C^2:", sp.simplify(sp.diff(F, x).subs(x, z) + 2*d/C**2) == 0)

# the exp source, two slopes, same zero, same orientation
def psi_exp(dd):
    return C**2/2 + dd*(x - z) - 4*pi*G*(sp.exp(x) - sp.exp(z) - sp.exp(z)*(x - z))
for dd in (d1, d2):
    q = psi_exp(dd)
    ok = (sp.simplify(sp.diff(q, x, 2) + 4*pi*G*sp.exp(x)) == 0 and sp.simplify(q.subs(x, z) - C**2/2) == 0
          and sp.simplify(sp.diff(q, x).subs(x, z) - dd) == 0)
    print("A2 exp source, slope %s: Poisson, zero at z, slope %s:" % (dd, dd), ok)
print("A2 the two witnesses differ by (d1 - d2)(x - z):",
      sp.simplify(psi_exp(d1) - psi_exp(d2) - (d1 - d2)*(x - z)) == 0)

# uniqueness from (psi(z), psi'(z)): the difference h solves h'' = 0
h = sp.Function('h')
sol = sp.dsolve(sp.Eq(h(x).diff(x, 2), 0), h(x), ics={h(z): 0, h(x).diff(x).subs(x, z): 0})
print("A3 h'' = 0, h(z) = 0, h'(z) = 0 gives h = 0:", sp.simplify(sol.rhs) == 0)
# the two orientations: phi' = +sqrt(2 psi) and -sqrt(2 psi) both meet |phi'|^2 = 2 psi
P = sp.symbols('P', positive=True)
print("A4 both signs of phi' meet the energy equation:",
      all(sp.simplify((s*sp.sqrt(2*P))**2 - 2*P) == 0 for s in (1, -1)))
# the general solution has exactly two constants: Cauchy data (psi(z), psi'(z))
c1, c2 = sp.symbols('c1 c2')
gen = sp.dsolve(sp.Eq(h(x).diff(x, 2), -4*pi*G*sp.exp(x)), h(x))
print("A5 general solution of psi'' = -4 pi G e^x has two free constants:",
      len(gen.rhs.free_symbols - {x, G}) == 2, "  (", gen.rhs, ")")

print("B. Two or more distance coordinates: round four's tube members")
# B1 sphere: s = r - R, Laplacian s = (n-1)/r in n Cartesian coordinates
for n in (2, 3, 4, 5):
    X = sp.symbols('x0:%d' % n, real=True)
    r = sp.sqrt(sum(v**2 for v in X))
    lap = sum(sp.diff(r, v, 2) for v in X)
    print("B1 n = %d: Laplacian r = (n-1)/r:" % n, sp.simplify(lap - (n - 1)/r) == 0,
          "  |grad r| = 1:", sp.simplify(sum(sp.diff(r, v)**2 for v in X) - 1) == 0)
# psi = f(s) on the spherical tube with the member's source rho = (n-1)/(4 pi G r):
# f'' + f' (n-1)/(R+s) = -(n-1)/(R+s); f' = -1 + K (R+s)^(1-n) solves it for every K.
n, R, s = sp.symbols('n R s', positive=True)
fp = -1 + K*(R + s)**(1 - n)
print("B1 f' = -1 + K (R+s)^(1-n) solves the spherical-tube equation for every K, n:",
      sp.simplify(sp.diff(fp, s) + fp*(n - 1)/(R + s) + (n - 1)/(R + s)) == 0)
f = sp.Function('f')
for nn in (2, 3, 4):
    so = sp.dsolve(sp.Eq(f(s).diff(s, 2) + f(s).diff(s)*(nn - 1)/(R + s), -(nn - 1)/(R + s)), f(s))
    print("B1 n = %d: dsolve gives a two-constant family:" % nn,
          len(so.rhs.free_symbols - {s, R}) == 2, "  (", sp.simplify(so.rhs), ")")
print("B1 so on the spherical tube the slope at the zero is free (K), as on the line (summary of the lines above, not a computation)")

# B2 torus member: three orthonormal coordinates X0, X1, X2 (+ one flat coordinate X3)
X0, X1, X2, X3 = sp.symbols('X0 X1 X2 X3', real=True)
Rt = sp.symbols('R_t', positive=True)
rr = sp.sqrt(X0**2 + X1**2)
qq = sp.sqrt((rr - Rt)**2 + X2**2)
lapq3 = sum(sp.diff(qq, v, 2) for v in (X0, X1, X2))
lapq4 = sum(sp.diff(qq, v, 2) for v in (X0, X1, X2, X3))
target = (1 + (rr - Rt)/rr)/qq
print("B2 Laplacian q = (1 + (r-R)/r)/q in three coordinates:", sp.simplify(lapq3 - target) == 0)
print("B2 the same with a fourth flat coordinate:", sp.simplify(lapq4 - target) == 0)
print("B2 |grad q| = 1:", sp.simplify(sum(sp.diff(qq, v)**2 for v in (X0, X1, X2)) - 1) == 0)
# the two places of the Lean member: w_k = (R+k) b0 + sqrt(a^2-k^2) b2, r = R+k, q = a
a, hh, k = sp.symbols('a h k', positive=True)
def rho_t(rv, qv):
    return (1 + (rv - Rt)/rv)/(qv*4*pi*G)
for kk in (hh, a):
    pt = {X0: Rt + kk, X1: 0, X2: sp.sqrt(a**2 - kk**2)}
    print("B2 place k = %s: r = R+k, q = a:" % kk,
          sp.simplify(rr.subs(pt) - (Rt + kk)) == 0, sp.simplify(qq.subs(pt) - a) == 0)
diff_rho = sp.simplify(rho_t(Rt + a, a) - rho_t(Rt + hh, a))
print("B2 rho(p) - rho(w) = R (a - h) / (4 pi G a (R+a)(R+h)):",
      sp.simplify(diff_rho - Rt*(a - hh)/(4*pi*G*a*(Rt + a)*(Rt + hh))) == 0,
      " (> 0 for 0 < h < a, G > 0)")
# psi = f(q): f'' + f' L = -L with L = Laplacian q; at two places of one level with L1 != L2
f1, f2, L1, L2 = sp.symbols('f1 f2 L1 L2')
solv = sp.solve([f2 + f1*L1 + L1, f2 + f1*L2 + L2], [f1, f2], dict=True)
print("B2 two values of Laplacian q on one level force f' = -1, f'' = 0:",
      solv == [{f1: -1, f2: 0}])
Lp = sp.simplify(target.subs({X0: Rt + a, X1: 0, X2: 0}))
Lw = sp.simplify(target.subs({X0: Rt + hh, X1: 0, X2: sp.sqrt(a**2 - hh**2)}))
print("B2 Laplacian q takes two values on the level q = a (h < a):",
      sp.simplify(Lp - Lw - Rt*(a - hh)/(a*(Rt + a)*(Rt + hh))) == 0)
print("B2 so among witnesses psi = f(q) of the torus source only psi = A - q: the slope is fixed (summary of the lines above, not a computation)")

print("C. The class of the exclusion: spanning is needed")
X, Y = sp.symbols('X Y', real=True)
psi1 = C**2/2 + d*(X - z) - 4*pi*G*(sp.exp(X) - sp.exp(z) - sp.exp(z)*(X - z))
g = sp.Function('g')
phi1 = g(X)                    # g' = sqrt(2 psi1)
lap = sp.diff(psi1, X, 2) + sp.diff(psi1, Y, 2)
print("C1 two coordinates, rho = e^X (one direction): Laplacian psi = -4 pi G rho:",
      sp.simplify(lap + 4*pi*G*sp.exp(X)) == 0)
grad_phi_sq = (sp.diff(phi1, X)**2 + sp.diff(phi1, Y)**2).subs(sp.Derivative(g(X), X), sp.sqrt(2*psi1))
print("C1 |grad phi|^2 = 2 psi with phi = g(X), g' = sqrt(2 psi):", sp.simplify(grad_phi_sq - 2*psi1) == 0)
align = sp.diff(psi1, X)*sp.diff(phi1, Y) - sp.diff(psi1, Y)*sp.diff(phi1, X)
print("C1 alignment d psi ^ d phi = 0:", sp.simplify(align) == 0)
# the strict midpoint identity for positive exponential sums
c = sp.symbols('c0:3', positive=True)
av = [(sp.Integer(1), sp.Integer(0)), (sp.Integer(0), sp.Integer(1)), (sp.Rational(-2, 3), sp.Rational(5, 7))]
v1, v2 = sp.symbols('v1 v2', real=True)
def rhoE(px, py):
    return sum(c[i]*sp.exp(av[i][0]*px + av[i][1]*py) for i in range(3))
mid = rhoE(X + v1, Y + v2) + rhoE(X - v1, Y - v2) - 2*rhoE(X, Y)
rhs = sum(c[i]*sp.exp(av[i][0]*X + av[i][1]*Y)*(sp.exp(av[i][0]*v1 + av[i][1]*v2)
          + sp.exp(-(av[i][0]*v1 + av[i][1]*v2)) - 2) for i in range(3))
print("C2 midpoint identity rho(x+v) + rho(x-v) - 2 rho(x) = sum c e^<a,x> (e^<a,v> + e^-<a,v> - 2):",
      sp.simplify(sp.expand(mid - rhs)) == 0)

print("D. flat_tube_from_distance's witness")
sv = sp.Function('s')(X, Y)
psiT = A - sv
phiT = -sp.Rational(2, 3)*psiT*sp.sqrt(2*psiT)
gx = sp.simplify(sp.diff(phiT, X) - sp.sqrt(2*psiT)*sp.diff(sv, X))
gy = sp.simplify(sp.diff(phiT, Y) - sp.sqrt(2*psiT)*sp.diff(sv, Y))
print("D1 grad phi = sqrt(2 psi) grad s:", gx == 0 and gy == 0)
print("D1 share zero exactly at s = A - C^2/2 (|grad s| = 1):",
      sp.simplify((1 - 2*psiT/C**2).subs(sv, A - C**2/2)) == 0)
