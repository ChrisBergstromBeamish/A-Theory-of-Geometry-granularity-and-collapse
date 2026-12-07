# CHECK-GYRO-TURN, script A: an independent recomputation of GT-2, GT-3 and of the step "K changes no path".
# Not load bearing. Written by the checker; nothing of the deriver's scripts is imported or copied.
# Run: python -I -B -X utf8 check_gyro_turn_general.py > check_gyro_turn_general_output.txt
#
# Route (different from the deriver's): for a circular free path the carriage of a vector is a linear
# equation with constant coefficients, dS/dtau = -M S; its frequency omega comes from the characteristic
# polynomial of M. Per revolution the spin turns, relative to the coordinate directions that turn with the
# body's centre line, by omega * (time of one revolution); relative to directions at infinite distance the
# turn is 2 pi - omega * 2 pi / (dpsi/dtau).
# Then: a numerical carriage (classical Runge-Kutta, double precision) along an eccentric free path for a
# clock rate and rulers with Y != f (a case the deriver's numerical check did not cover), against the
# quadrature of the deriver's in-plane rate w (mpmath, 30 digits).
import sympy as sp
import numpy as np
import mpmath as mp

results = []
def check(name, ok, extra=''):
    results.append((name, bool(ok)))
    print(f"{name}: {'True' if ok else 'FALSE'} {extra}")

C = sp.Symbol('C', positive=True)
s = sp.Symbol('s', positive=True)
th = sp.Symbol('theta', real=True)
L = sp.Symbol('L', positive=True)
f = sp.Function('f')(s)
Y = sp.Function('Y')(s)
T, psi = sp.symbols('T psi', real=True)
X = [T, s, th, psi]
g = sp.diag(-C**2*f**2, 1/Y**2, s**2, s**2*sp.sin(th)**2)
gi = g.inv()

def gamma(a, b, c):
    return sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(4))/2)

G = [[[gamma(a, b, c) for c in range(4)] for b in range(4)] for a in range(4)]
Gp = [[[sp.simplify(G[a][b][c].subs(th, sp.pi/2)) for c in range(4)] for b in range(4)] for a in range(4)]

print("== A1 circular free paths, every clock rate f and rulers Y (exact)")
Td, Pd = sp.symbols('Tdot psidot', positive=True)
U = [Td, 0, 0, Pd]
# free path: the s-component of D U / dtau is zero with U^s = 0:
rad = sp.simplify(Gp[1][0][0]*Td**2 + Gp[1][3][3]*Pd**2)
Om2 = sp.simplify(sp.solve(sp.Eq(rad.subs(Pd, sp.Symbol('Om')*Td), 0), sp.Symbol('Om')**2)[0])
print("   Omega_A^2 = (dpsi/dT)^2 =", Om2)
check("A1a Omega_A^2 = C^2 f f'/s", sp.simplify(Om2 - C**2*f*sp.diff(f, s)/s) == 0)
# the other components of the free-path condition vanish identically on the circle:
check("A1b the T, theta, psi components of D U/dtau vanish on the circle",
      all(sp.simplify(sum(Gp[a][b][c]*U[b]*U[c] for b in range(4) for c in range(4))) == 0 for a in (0, 2, 3)))
# carriage matrix on (S^T, S^s, S^theta, S^psi): dS^a/dtau = -M^a_c S^c, M^a_c = Gamma^a_bc U^b
M = sp.Matrix(4, 4, lambda a, c: sum(Gp[a][b][c]*U[b] for b in range(4)))
check("A1c the theta (normal) component decouples and stays constant (row and column of theta are zero)",
      all(sp.simplify(M[2, c]) == 0 for c in range(4)) and all(sp.simplify(M[a, 2]) == 0 for a in range(4)))
M3 = M.extract([0, 1, 3], [0, 1, 3])
lam = sp.Symbol('lam')
cp = sp.expand(sp.simplify((M3 - lam*sp.eye(3)).det()))
# cp = -lam^3 - omega^2 lam  (eigenvalues 0, +/- i omega)
omega2 = sp.simplify(sp.expand(-cp/lam - lam**2))
print("   omega^2 (own time) =", omega2)
check("A1d characteristic polynomial is -lam (lam^2 + omega^2)", sp.simplify(cp + lam*(lam**2 + omega2)) == 0)
# on the free circle: psidot = Om Tdot, and the normalisation -C^2 f^2 Tdot^2 + s^2 psidot^2 = -C^2
Om = sp.sqrt(C**2*f*sp.diff(f, s)/s)
Td_c = C/sp.sqrt(C**2*f**2 - s**2*Om**2)
omega_c = sp.sqrt(sp.simplify(omega2.subs(Pd, Om*Td).subs(Td, Td_c)))
turn_rev = 2*sp.pi*(1 - omega_c/(Om*Td_c))
deriver = 2*sp.pi*(1 - (Y/f)*sp.sqrt(f**2 - s**2*Om**2/C**2))
# compare squares of the ratio omega/(psidot) (both positive): omega^2/psidot^2 against (Y/f)^2 (f^2 - s^2 Om^2/C^2)
lhs = sp.simplify(omega2.subs(Pd, Om*Td)/(Om*Td)**2)
rhs = sp.simplify((Y/f)**2*(f**2 - s**2*Om**2/C**2))
print("   (omega / (dpsi/dtau))^2 =", sp.simplify(lhs))
check("A1e my turn per revolution = the deriver's 2 pi [1 - (Y/f) sqrt(f^2 - s^2 Omega_A^2/C^2)] (ratio squared equal)",
      sp.simplify(lhs - rhs) == 0)
check("A1f equivalently: per revolution 2 pi [1 - Y sqrt(1 - s f'/f)]", sp.simplify(lhs - Y**2*(1 - s*sp.diff(f, s)/f)) == 0)
fo = sp.sqrt(1 - L/s)
out = sp.simplify((Y**2*(1 - s*sp.diff(f, s)/f)).subs(Y, fo).subs(f, fo).doit())
check("A1g outside the content (Y = f, f^2 = 1 - L/s): ratio^2 = 1 - 3L/(2s)", sp.simplify(out - (1 - 3*L/(2*s))) == 0)
# Rulers along the force as Y = f^p (a family used only to show what the observation constrains; not load bearing):
p = sp.Symbol('p', real=True)
outp = sp.simplify((Y**2*(1 - s*sp.diff(f, s)/f)).subs(Y, fo**p).subs(f, fo).doit())
print("   with Y = f^p outside: ratio^2 =", sp.factor(outp))
x = sp.Symbol('x', positive=True)   # x = G M/(C^2 s) = L/(2 s)
ser = sp.series(1 - sp.sqrt(outp.subs(L, 2*x*s)), x, 0, 3).removeO()
print("   turn per revolution / (2 pi), as a series in x = G M/(C^2 s) (display only):", sp.expand(sp.simplify(ser)))
check("A1h the leading term is (p + 1/2) x: p = 1 gives Schiff's printed 3/2", sp.simplify(sp.diff(ser, x).subs(x, 0) - (p + sp.Rational(1, 2))) == 0)

# Both directions (point 8): if the turn per revolution is 2 pi (1 - sqrt(1 - 3L/(2s))) at every s, with Kepler's
# Omega_A^2 = G M/s^3 = C^2 L/(2 s^3) (so f f' = L/(2 s^2), f -> 1 at infinite distance: f^2 = 1 - L/s), then Y^2 is forced:
Ysq = sp.simplify(((1 - 3*L/(2*s))/(1 - s*sp.diff(f, s)/f)).subs(f, fo).doit())
check("A1i conversely, the same turn at every s with f^2 = 1 - L/s forces Y^2 = 1 - L/s = f^2", sp.simplify(Ysq - (1 - L/s)) == 0)
ff = sp.Function('F')(s)   # F = f^2
sol = sp.dsolve(sp.Eq(sp.diff(ff, s)/2, L/(2*s**2)), ff)
print("   f f' = L/(2 s^2) gives f^2 =", sol.rhs, "(the constant is 1 for f -> 1 at infinite distance)")

print("== A2 a totally antisymmetric K changes no path, free or forced, and no light path (exact, n = 4)")
k = sp.symbols('k0:4', real=True)
eta = sp.diag(-1, 1, 1, 1)
# K_abc totally antisymmetric: K_abc = eps_abcd A^d
A = sp.symbols('A0:4', real=True)
def Klow(a, b, c):
    return sum(sp.LeviCivita(a, b, c, d)*A[d] for d in range(4))
Kup = lambda a, b, c: sum(eta.inv()[a, e]*Klow(e, b, c) for e in range(4))
Uv = sp.symbols('U0:4', real=True)
KUU = [sp.simplify(sum(Kup(a, b, c)*Uv[b]*Uv[c] for b in range(4) for c in range(4))) for a in range(4)]
check("A2a K^a_bc V^b V^c = 0 for every vector V (a body's four-velocity, light's direction, any other): every path's acceleration and every light path are the same for Gamma_LC and Gamma_LC + K", all(e == 0 for e in KUU))
# the action on U's rest space: K(U)^a_b = K^a_cb U^c; the part of A along U does not act
KU = sp.Matrix(4, 4, lambda a, b: sum(Kup(a, c, b)*Uv[c] for c in range(4)))
KU_alongU = KU.subs({A[i]: Uv[i] for i in range(4)})
check("A2b A parallel to U gives K(U) = 0 (the part of the axial vector along U does not act)", sp.simplify(KU_alongU) == sp.zeros(4, 4))
KUlow = sp.simplify(eta*KU)
check("A2c K(U) lowered is antisymmetric (a turn: it keeps the form)", sp.simplify(KUlow + KUlow.T) == sp.zeros(4, 4))

print("== A3 numerical carriage along an eccentric free path with Y != f (units C = 1)")
# f^2 = 1 - 1/s + 0.3/s^2, Y^2 = 1 - 0.5/s : any positive functions will do; these are only a test case.
fN = sp.sqrt(1 - 1/s + sp.Rational(3, 10)/s**2)
YN = sp.sqrt(1 - sp.Rational(1, 2)/s)
subsN = {f: fN, Y: YN}
GNZ = []   # the nonzero Christoffel symbols only, for speed
for a in range(4):
    for b in range(4):
        for c in range(4):
            ex = sp.simplify(G[a][b][c].subs(C, 1).subs(subsN).doit())
            if ex != 0:
                GNZ.append((a, b, c, sp.lambdify((s, th), ex, 'math')))
print(f"   {len(GNZ)} nonzero Christoffel symbols")
gN = sp.lambdify((s, th), g.subs(C, 1).subs(subsN).doit(), 'numpy')
fn = sp.lambdify(s, fN, 'mpmath'); Yn = sp.lambdify(s, YN, 'mpmath')
mp.mp.dps = 30
s1, s2 = mp.mpf(8), mp.mpf(14)
# turning points: eps^2/f_k^2 - 1 - j^2/s_k^2 = 0 (C = 1), k = 1, 2: linear in (eps^2, j^2)
Mx = mp.matrix([[1/fn(s1)**2, -1/s1**2], [1/fn(s2)**2, -1/s2**2]])
e2, j2 = mp.lu_solve(Mx, mp.matrix([1, 1]))
eps, jj = mp.sqrt(e2), mp.sqrt(j2)
sdot2 = lambda q: Yn(q)**2*(e2/fn(q)**2 - 1 - j2/q**2)
sq = lambda c: (s1 + s2)/2 - (s2 - s1)/2*mp.cos(c)          # c from 0 (s1) to pi (s2)
ds = lambda c: (s2 - s1)/2*mp.sin(c)
def half(fun):
    # abs(): at the quadrature nodes closest to a turning point the rounding of sdot^2 (about 1e-30) can
    # change its sign; the integrand there is finite (sdot^2 ~ (s - s1)(s2 - s)), so abs() changes nothing else.
    return mp.quad(lambda c: fun(sq(c))*ds(c)/mp.sqrt(abs(sdot2(sq(c)))), [0, mp.pi])
w = lambda q: eps*jj*Yn(q)/(fn(q)*(q**2 + j2))             # the deriver's w with C = 1
Dtau = 2*half(lambda q: 1)
Dpsi = 2*half(lambda q: jj/q**2)
Dphi = 2*half(w)
DT = 2*half(lambda q: eps/fn(q)**2)
print(f"   eps = {mp.nstr(eps, 20)}, j = {mp.nstr(jj, 20)}; quadrature: Dtau = {mp.nstr(Dtau, 20)}, Dpsi = {mp.nstr(Dpsi, 20)}, Dphi = {mp.nstr(Dphi, 20)}")

def rhs(y):
    x, u, S = y[0:4], y[4:8], y[8:12]
    du = [0.0]*4; dS = [0.0]*4
    for (a, b, c, fun) in GNZ:
        v = fun(x[1], x[2])
        du[a] -= v*u[b]*u[c]
        dS[a] -= v*u[b]*S[c]
    return np.concatenate([u, np.array(du), np.array(dS)])
x0 = np.array([0.0, 8.0, np.pi/2, 0.0])
u0 = np.array([float(eps/fn(s1)**2), 0.0, 0.0, float(jj/s1**2)])
gm0 = gN(8.0, np.pi/2)
# rest-space pair at the start: la ~ projection of d/dpsi orthogonal to U; lb the unit radial direction (U^s = 0 there)
def restpair(xx, uu):
    gm = gN(xx[1], xx[2])
    epsi = np.array([0, 0, 0, 1.0])
    la = epsi + (gm @ epsi) @ uu*uu                      # + g(e_psi, U) U  (C = 1, g(U,U) = -1)
    la = la/np.sqrt(la @ gm @ la)
    nrm = np.array([0, 0, 1/xx[1], 0])
    # lb: orthogonal to U, la, n; built from d/ds and d/dT
    es = np.array([0, 1.0, 0, 0]); eT = np.array([1.0, 0, 0, 0])
    cand = es + (gm @ es) @ uu*uu
    cand = cand - (cand @ gm @ la)*la
    lb = cand/np.sqrt(cand @ gm @ cand)
    return la, lb, nrm
la0, lb0, n0 = restpair(x0, u0)
phi0, sn = 0.3, 0.2
S0 = np.cos(phi0)*np.sqrt(1 - sn**2)*la0 + np.sin(phi0)*np.sqrt(1 - sn**2)*lb0 + sn*n0
y = np.concatenate([x0, u0, S0])
N = 60000
h = float(Dtau)/N
for i in range(N):
    k1 = rhs(y); k2 = rhs(y + h/2*k1); k3 = rhs(y + h/2*k2); k4 = rhs(y + h*k3)
    y = y + h/6*(k1 + 2*k2 + 2*k3 + k4)
xe, ue, Se = y[0:4], y[4:8], y[8:12]
la1, lb1, n1 = restpair(xe, ue)
gm1 = gN(xe[1], xe[2])
ca, cb, cn = Se @ gm1 @ la1, Se @ gm1 @ lb1, Se @ gm1 @ n1
phi1 = np.arctan2(cb, ca)
dphi_num = (phi1 - phi0) % (2*np.pi)
dphi_quad = float(Dphi) % (2*np.pi)
print(f"   after one radial period: s = {xe[1]:.12f} (start 8), psi = {xe[3]:.12f} (quadrature {float(Dpsi):.12f}), T = {xe[0]:.12f} (quadrature {float(DT):.12f})")
print(f"   in-plane spin angle change mod 2 pi: carriage {dphi_num:.13f}, quadrature of w {dphi_quad:.13f}, difference {dphi_num - dphi_quad:.3e}")
print(f"   normal part: start {sn}, end {cn:.15f}; g(S,S) - 1 = {Se @ gm1 @ Se - 1:.3e}; g(S,U) = {Se @ gm1 @ ue:.3e}")
check("A3a the carried spin's in-plane angle changes by the quadrature of w (Y != f), to 1e-9", abs(dphi_num - dphi_quad) < 1e-9)
check("A3b the normal part is carried unchanged, to 1e-12", abs(cn - sn) < 1e-12)
check("A3c psi and T after one radial period match the quadratures, to 1e-8", abs(xe[3] - float(Dpsi)) < 1e-8 and abs(xe[0] - float(DT)) < 1e-8)
print()
print(f"SUMMARY: {sum(1 for _, ok in results if ok)} of {len(results)} True")
