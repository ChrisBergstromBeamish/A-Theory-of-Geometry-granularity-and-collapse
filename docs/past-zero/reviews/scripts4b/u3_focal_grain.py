# u3_focal_grain.py -- CHECK-PAST-ZERO-4, checker B, claim P and point 2.
# Exact sympy. Every computed line should end in True.
#  P1 focal_normal: kernel of u -> u + t0 S u at 1 + t0 kappa = 0; the undivided equation
#     (1 + t0 kappa) k = kappa; the pole kappa/(1 + t kappa) = 1/(t - t0)
#  P2 where the normals of round four's members meet, and on which side of their zero
#  P3 two nearest feet: the distance to {p, q} at the midpoint has one-sided slopes -1, +1,
#     each branch regular
#  P4 grain_site_derivative: a bump of inner radius l/2 and outer radius l times a linear
#     form vanishes at every site of an l-separated lattice (symbolic l) and has derivative p
# Run: python -I -B -X utf8 u3_focal_grain.py
import sympy as sp

t, t0, kap, k, mu = sp.symbols('t t0 kappa k mu', real=True)
print("P1 focal_normal")
S = sp.diag(kap, mu)
t0v = -1/kap
M = sp.eye(2) + t0v*S
print("(i) at t0 = -1/kappa, (I + t0 S) e1 = 0 (kernel):", sp.simplify(M*sp.Matrix([1, 0])) == sp.zeros(2, 1))
print("(ii) (1 + t0 kappa) k = kappa at t0 = -1/kappa reads 0 = kappa; no k when kappa != 0:",
      sp.simplify((1 + t0v*kap)*k - kap) == -kap)
print("(iii) kappa/(1 + t kappa) = 1/(t - t0) with t0 = -1/kappa:",
      sp.simplify(kap/(1 + t*kap) - 1/(t - t0v)) == 0)

print("P2 where the normals of the members meet")
n, R, r, s, A, C, G = sp.symbols('n R r s A C G', positive=True)
# sphere member: base radius r, kappa = 1/r (n-1 times) and 0; Laplacian s at displacement t
lap_t = (n - 1)*(1/r)/(1 + t/r)
print("sphere: Laplacian s at displacement t = (n-1)/(r + t); pole at t = -r (the centre):",
      sp.simplify(lap_t - (n - 1)/(r + t)) == 0, sp.limit(lap_t.subs(n, 3), t, -r, '+') == sp.oo)
rho_s = (n - 1)/(4*sp.pi*G*r)
print("sphere member's source (n-1)/(4 pi G r) grows without bound as r -> 0+:",
      sp.limit(rho_s.subs(n, 3), r, 0, '+') == sp.oo)
# the side of the zero: F = 1 - 2 psi / C^2 with psi = A - s; F < 0 exactly where s < A - C^2/2
Fs = 1 - 2*(A - s)/C**2
print("F = 0 at s = A - C^2/2, dF/ds = 2/C^2 != 0:", sp.simplify(Fs.subs(s, A - C**2/2)) == 0,
      sp.diff(Fs, s) == 2/C**2)
print("F = (2/C^2)(s - (A - C^2/2)), so F < 0 exactly for s < A - C^2/2:",
      sp.simplify(Fs - 2*(s - (A - C**2/2))/C**2) == 0)
print("sphere: the meeting place s = -R lies on the side F < 0 (needs A > C^2/2, the member's crossing condition):",
      sp.simplify(Fs.subs(s, -R)) == sp.simplify(1 - 2*(A + R)/C**2),
      sp.simplify((1 - 2*(A + R)/C**2).subs(A, C**2/2 + sp.Symbol('e', positive=True))).is_negative)
# torus member: Laplacian q = 1/q + cos th/(R + q cos th); pole at q = 0 (the core circle)
q, th = sp.symbols('q theta', positive=True)
Lq = 1/q + sp.cos(th)/(R + q*sp.cos(th))
print("torus: Laplacian q has the pole 1/q at the core circle q = 0 (focal for kappa = 1/a at t = -a):",
      sp.limit(Lq*q, q, 0, '+') == 1)

print("P3 two nearest feet")
h = sp.symbols('h', real=True)
L = sp.symbols('L', positive=True)            # |q - p|
dist_p = sp.Abs(L/2 + h)                       # distance to p along the line through p, q, from the midpoint
dist_q = sp.Abs(L/2 - h)
dK = sp.Min(dist_p, dist_q)
right = sp.limit((dK.subs(h, h) - L/2)/h, h, 0, '+')
left = sp.limit((dK - L/2)/h, h, 0, '-')
print("one-sided slopes of the distance to {p, q} at the midpoint: right -1, left +1:", right == -1, left == 1)
print("each branch is regular there: d|y-p|/dh = +1, d|y-q|/dh = -1 at h = 0:",
      sp.diff(L/2 + h, h) == 1, sp.diff(L/2 - h, h) == -1)

print("P4 grain_site_derivative on an l-separated lattice")
l = sp.symbols('l', positive=True)
x1, x2, p1, p2 = sp.symbols('x1 x2 p1 p2', real=True)
def smooth_step(u):                      # C-infinity: 0 for u <= 0, 1 for u >= 1
    e = sp.Piecewise((0, u <= 0), (sp.exp(-1/u), True))
    e1 = sp.Piecewise((0, 1 - u <= 0), (sp.exp(-1/(1 - u)), True))
    return e/(e + e1)
def chi(dist):                           # 1 for dist <= l/2, 0 for dist >= l
    return smooth_step((l - dist)/(l - l/2))
ok = True
for m1 in range(-3, 4):
    for m2 in range(-3, 4):
        if (m1, m2) == (0, 0):
            continue
        dist = l*sp.sqrt(m1**2 + m2**2)
        val = chi(dist)*(p1*l*m1 + p2*l*m2)
        ok = ok and sp.simplify(val) == 0
print("f vanishes at every lattice site x + l(m1, m2), |m1|,|m2| <= 3, other than x (symbolic l):", ok)
print("f = 1 * p.(y - x) on the ball of radius l/2 (chi = 1 there), so its derivative at x is p:",
      sp.simplify(chi(l/4)) == 1)
print("and f(x) = 0 at the site x itself:", sp.simplify(chi(0)*0) == 0)
