# u2_exclusion_identities.py -- CHECK-PAST-ZERO-4, checker B, claim N.
# The central identities of the exclusion chain, recomputed exactly (sympy), plus one
# 50-digit check (mpmath) of the normal-offset Laplacian on the torus member.
#  N(b) dphi/sqrt(2 psi) is closed exactly when the alignment holds (flatSystem_unit_coordinate)
#  N(c) Laplacian of f(s) (laplacian_scalar_composition); Hess(s) grad s = 0 for |grad s| = 1;
#       Laplacian s along the normal = sum kappa/(1 + t kappa) (laplacian_along_normal_offset)
#  N(d) the rational form N/D of sum kappa/(1+t kappa); the two-generator identity
#       (normal_restrictions_two_generators); grouping of equal exponents
# Run: python -I -B -X utf8 u2_exclusion_identities.py
import sympy as sp
import mpmath as mp

X, Y, Z = sp.symbols('X Y Z', real=True)
t = sp.symbols('t', real=True)

print("N(b) closedness of k(psi) dphi")
psi = sp.Function('psi')(X, Y)
phi = sp.Function('phi')(X, Y)
k = sp.Function('k')
bx, by = k(psi)*sp.diff(phi, X), k(psi)*sp.diff(phi, Y)
curl = sp.simplify(sp.diff(by, X) - sp.diff(bx, Y))
align = sp.diff(psi, X)*sp.diff(phi, Y) - sp.diff(psi, Y)*sp.diff(phi, X)
kprime_at_psi = sp.Subs(sp.diff(k(t), t), t, psi).doit()
print("curl(k(psi) grad phi) = k'(psi) (psi_x phi_y - psi_y phi_x):",
      sp.simplify(sp.expand(curl - kprime_at_psi*align)) == 0)
Pp = sp.symbols('P', positive=True)
print("with k(P) = 1/sqrt(2P) and |grad phi|^2 = 2P the covector has unit length:",
      sp.simplify((1/sp.sqrt(2*Pp))**2*2*Pp - 1) == 0)

print("N(c) the Laplacian of f(s), three coordinates")
s = sp.Function('s')(X, Y, Z)
f = sp.Function('f')
lhs = sum(sp.diff(f(s), v, 2) for v in (X, Y, Z))
grad2 = sum(sp.diff(s, v)**2 for v in (X, Y, Z))
laps = sum(sp.diff(s, v, 2) for v in (X, Y, Z))
u = sp.symbols('u')
fpp = sp.Subs(sp.diff(f(u), u, 2), u, s).doit()
fp = sp.Subs(sp.diff(f(u), u), u, s).doit()
print("Laplacian f(s) = f''(s)|grad s|^2 + f'(s) Laplacian s:",
      sp.simplify(sp.expand(lhs - (fpp*grad2 + fp*laps))) == 0)

Rt, a = sp.symbols('R_t a', positive=True)
r = sp.sqrt(X**2 + Y**2)
q = sp.sqrt((r - Rt)**2 + Z**2)
sph = sp.sqrt(X**2 + Y**2 + Z**2)
for name, sf in (("sphere distance |x|", sph), ("torus distance q", q)):
    g = [sp.diff(sf, v) for v in (X, Y, Z)]
    H = sp.Matrix(3, 3, lambda i, j: sp.diff(sf, (X, Y, Z)[i], (X, Y, Z)[j]))
    Hg = H*sp.Matrix(g)
    print("Hess(s) grad s = 0 for the", name, ":", all(sp.simplify(e) == 0 for e in Hg))

# Laplacian along the normal on the torus member, 50 digits: base place on the level q = a
mp.mp.dps = 50
lapq = sum(sp.diff(q, v, 2) for v in (X, Y, Z))
gq = [sp.diff(q, v) for v in (X, Y, Z)]
Hq = sp.Matrix(3, 3, lambda i, j: sp.diff(q, (X, Y, Z)[i], (X, Y, Z)[j]))
fl = sp.lambdify((X, Y, Z, Rt), lapq, 'mpmath')
fg = sp.lambdify((X, Y, Z, Rt), gq, 'mpmath')
fH = sp.lambdify((X, Y, Z, Rt), Hq, 'mpmath')
worst = mp.mpf(0)
for (Rv, av, th, tv) in [(mp.mpf(3), mp.mpf(1), mp.mpf('0.3'), mp.mpf('0.25')),
                         (mp.mpf(5), mp.mpf(2), mp.mpf('-1.1'), mp.mpf('-0.5')),
                         (mp.mpf('7.5'), mp.mpf('0.5'), mp.mpf('1.4'), mp.mpf('1.75'))]:
    p = [Rv + av*mp.cos(th), mp.mpf(0), av*mp.sin(th)]
    n = fg(*p, Rv)
    y = [p[i] + tv*n[i] for i in range(3)]
    Hm = mp.matrix(fH(*p, Rv))
    E, _ = mp.eigsy(Hm)
    pred = sum(E[i]/(1 + tv*E[i]) for i in range(3))
    worst = max(worst, abs(fl(*y, Rv) - pred))
    exp_k = sorted([mp.mpf(0), 1/av, mp.cos(th)/(Rv + av*mp.cos(th))])
    worst = max(worst, max(abs(sorted(E)[i] - exp_k[i]) for i in range(3)))
print("torus: Laplacian q(p + t n) = sum kappa/(1 + t kappa), eigenvalues {0, 1/a, cos th/(R + a cos th)},"
      " three places, max error at 50 digits < 1e-45:", worst < mp.mpf('1e-45'))

print("N(d) the rational form and the two-generator identity")
J = 3
kap = sp.symbols('k0:%d' % J)
Lf = [1 + t*kk for kk in kap]
Dd = sp.prod(Lf)
Nn = sum(kap[j]*sp.prod([Lf[m] for m in range(J) if m != j]) for j in range(J))
print("sum kappa/(1+t kappa) = N/D:", sp.simplify(sum(kk/(1 + t*kk) for kk in kap) - Nn/Dd) == 0)
Aa, Bb = sp.symbols('A B')
places = [sp.symbols('a0:%d' % J), sp.symbols('b0:%d' % J), sp.symbols('c0:%d' % J)]
ND = []
for ks in places:
    Lk = [1 + t*kk for kk in ks]
    ND.append((sum(ks[j]*sp.prod([Lk[m] for m in range(J) if m != j]) for j in range(J)), sp.prod(Lk)))
gfun = [Aa + Bb*Nk/Dk for (Nk, Dk) in ND]
def det(i, j):
    return ND[i][0]*ND[j][1] - ND[j][0]*ND[i][1]
i0, i1, i = 0, 1, 2
lhs = det(i1, i0)*ND[i][1]*gfun[i]
rhs = det(i1, i)*ND[i0][1]*gfun[i0] + det(i, i0)*ND[i1][1]*gfun[i1]
print("det(i1,i0) D_i g_i = det(i1,i) D_i0 g_i0 + det(i,i0) D_i1 g_i1 (every A, B, every kappas):",
      sp.simplify(sp.expand(sp.together(lhs - rhs))) == 0)
print("the multiplier det(i1,i0) D_i is a nonzero polynomial when the rational functions differ (example):",
      sp.expand(det(1, 0).subs({places[0][0]: 1, places[0][1]: 0, places[0][2]: 0,
                                places[1][0]: 2, places[1][1]: 0, places[1][2]: 0})) != 0)
# grouping equal exponents (group_positive_exponents): weights add, stay positive
c = sp.symbols('c0:4', positive=True)
rates = [sp.Integer(1), sp.Integer(2), sp.Integer(1), sp.Rational(-1, 2)]
tot = sum(c[j]*sp.exp(rates[j]*t) for j in range(4))
grp = (c[0] + c[2])*sp.exp(t) + c[1]*sp.exp(2*t) + c[3]*sp.exp(-t/2)
print("grouped sum equals the sum, grouped weight c0 + c2 > 0:",
      sp.simplify(tot - grp) == 0, (c[0] + c[2]).is_positive)
