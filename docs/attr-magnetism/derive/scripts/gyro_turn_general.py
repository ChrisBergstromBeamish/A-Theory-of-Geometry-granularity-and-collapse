# DERIVE-GYRO-TURN, script 1: the general statement, exact (sympy).
# Not load bearing: it checks the algebra of sections 3 and 4 of DERIVE-GYRO-TURN.md.
# Run: python -I -B -X utf8 gyro_turn_general.py > gyro_turn_general_output.txt
#
# The class: a round arrangement every part of which is still (Document 9's case), with ANY
# clock rate f(s) > 0 and ANY rulers Y(s) > 0 (inside the content and outside it):
#   g = -C^2 f(s)^2 dT^2 + ds^2/Y(s)^2 + s^2 (dtheta^2 + sin^2 theta dpsi^2),  s the area radius.
# A free path is a straightest path of g (FREE: Document 6, 3.5 (ii); Document 9, 3.5 (ii)).
# Its constants: eps = f^2 dT/dtau (A3.1, A3.2: gamma f the same along a free path) and
# j = s^2 dpsi/dtau (GO-1 with the turn in the plane). The plane is theta = pi/2 (GO-1, three turns).
import sympy as sp

C, eps, j, L = sp.symbols('C epsilon j L', positive=True)
s, sd = sp.symbols('s sdot', real=True)
th = sp.Symbol('theta', real=True)
f = sp.Function('f')(s)
Y = sp.Function('Y')(s)

X = [sp.Symbol('T'), s, th, sp.Symbol('psi')]
g = sp.diag(-C**2*f**2, 1/Y**2, s**2, s**2*sp.sin(th)**2)
ginv = g.inv()

def christoffel(g, ginv, X):
    n = 4
    G = [[[0]*n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                G[a][b][c] = sp.simplify(sum(ginv[a, d]*(sp.diff(g[d, c], X[b]) + sp.diff(g[d, b], X[c]) - sp.diff(g[b, c], X[d])) for d in range(n))/2)
    return G

Gam = christoffel(g, ginv, X)
Gp = [[[Gam[a][b][c].subs(th, sp.pi/2) for c in range(4)] for b in range(4)] for a in range(4)]
gp = g.subs(th, sp.pi/2)

# the radial relation from the normalisation g(U, U) = -C^2:
Rs = Y**2*(C**2*eps**2/f**2 - C**2 - j**2/s**2)          # = sdot^2
sdd = sp.diff(Rs, s)/2                                    # sdot-dot, from d/dtau (sdot^2 = Rs)
U = [eps/f**2, sd, 0, j/s**2]

def ddtau(F):
    """d/dtau of a function of (s, sdot) along the path."""
    return sp.diff(F, s)*sd + sp.diff(F, sd)*sdd

def reduce(expr):
    """Reduce a rational expression modulo sdot^2 = Rs and simplify."""
    expr = sp.together(sp.expand(expr))
    num, den = sp.fraction(expr)
    num = sp.expand(num)
    r = sp.rem(sp.Poly(num, sd), sp.Poly(sd**2 - Rs, sd)).as_expr()
    return sp.simplify(r/den)

def dot(A, B):
    return sum(gp[a, b]*A[a]*B[b] for a in range(4) for b in range(4))

def covd(V):
    """D V / dtau along U, V a list of functions of (s, sdot)."""
    return [ddtau(V[a]) + sum(Gp[a][b][c]*U[b]*V[c] for b in range(4) for c in range(4)) for a in range(4)]

results = []
def check(name, expr):
    z = reduce(expr)
    ok = (z == 0)
    results.append((name, ok))
    print(f"{name}: {'True' if ok else 'FALSE, remainder = ' + str(z)}")

print("== (a) the path: g(U,U) = -C^2 and D U/dtau = 0 (a straightest path) for every f, Y")
check("a0 g(U,U) + C^2", dot(U, U) + C**2)
acc = covd(U)
for a in range(4):
    check(f"a1 (D U/dtau)^{a}", acc[a])

print("== (b) the rest pair in the plane, and the normal")
Na = sp.sqrt(s**2 + j**2/C**2)
lam_a = [(j/C**2)*U[0]/Na, (j/C**2)*U[1]/Na, 0, (1 + (j/C**2)*U[3])/Na]
lam_s = Y*eps*s/(f*Na)
lam_b = [sd*lam_s/(Y**2*C**2*eps), lam_s, 0, 0]
nrm = [0, 0, 1/s, 0]
check("b0 g(la,la) - 1", dot(lam_a, lam_a) - 1)
check("b1 g(lb,lb) - 1", dot(lam_b, lam_b) - 1)
check("b2 g(la,lb)", dot(lam_a, lam_b))
check("b3 g(la,U)", dot(lam_a, U))
check("b4 g(lb,U)", dot(lam_b, U))
check("b5 g(n,n) - 1", dot(nrm, nrm) - 1)
check("b6 g(n,U)", dot(nrm, U))
check("b7 g(n,la)", dot(nrm, lam_a))
check("b8 g(n,lb)", dot(nrm, lam_b))

print("== (c) the Levi-Civita carriage of the rest pair along the free path")
Dla = covd(lam_a)
Dlb = covd(lam_b)
Dn = covd(nrm)
w_expected = C**2*eps*j*Y/(f*(C**2*s**2 + j**2))
check("c0 g(D la, lb) + w   [w = C^2 eps j Y / (f (C^2 s^2 + j^2))]", dot(Dla, lam_b) + w_expected)
check("c1 g(D la, la)", dot(Dla, lam_a))
check("c2 g(D la, U)", dot(Dla, U))
check("c3 (D la)^theta", Dla[2])
check("c4 g(D lb, la) - w", dot(Dlb, lam_a) - w_expected)
check("c5 g(D lb, U)", dot(Dlb, U))
for a in range(4):
    check(f"c6 (D n)^{a}  [the normal is carried unchanged]", Dn[a])
# So D la = -w lb and D lb = +w la: a spin s = cos(phi) la + sin(phi) lb carried unchanged
# (D s = 0) has dphi/dtau = +w.  Check it directly:
phi = sp.Symbol('phi')
# D s = (-sin phi la + cos phi lb) phidot + cos phi D la + sin phi D lb with phidot = w:
Ds = [(-sp.sin(phi)*lam_a[a] + sp.cos(phi)*lam_b[a])*w_expected + sp.cos(phi)*Dla[a] + sp.sin(phi)*Dlb[a] for a in range(4)]
for a in range(4):
    check(f"c7 (D s)^{a} with dphi/dtau = +w", Ds[a])
print("   la is (d/dpsi + (j/C^2) U), normalised: the rest-space direction of the turn about the centre;")
print("   lb has no psi part and lam^s > 0: the outward direction in the rest space.")
print("   dphi/dtau = +w turns s from la towards lb, that is against the sense of the path (psi increasing).")

print("== (d) rates in A's time; the circular paths")
dTdtau = eps/f**2
w_T = sp.simplify(w_expected/dTdtau)
psi_T = sp.simplify((j/s**2)/dTdtau)
print("   dphi/dT =", w_T)
print("   dpsi/dT =", psi_T)
# circular: sdot = 0 at every point, so Rs = 0 and dRs/ds = 0 at s.
Om = sp.Symbol('Omega_A', positive=True)
# with dpsi/dT = Om: j = s^2 Om eps/f^2, and Rs = 0 gives eps; the straightest-path condition gives Om.
eps_c = f**2*C/sp.sqrt(C**2*f**2 - s**2*Om**2)       # eps = f^2 dT/dtau, dT/dtau from g(U,U) = -C^2 with sdot = 0
j_c = s**2*Om*eps_c/f**2
Rs_c = sp.simplify(Rs.subs({eps: eps_c, j: j_c}))
check("d0 Rs = 0 on the circular path (normalisation)", Rs_c)
cond = sp.simplify(sp.diff(Rs, s).subs({eps: eps_c, j: j_c}))
Om2 = sp.solve(sp.Eq(sp.numer(sp.together(cond)), 0), Om**2)
print("   straightest-path condition gives Omega_A^2 =", [sp.simplify(o) for o in Om2])
check("d1 Omega_A^2 = C^2 f f'/s (Document 9, 3.5 (iv) / ROUND_STAR 4.6 (f))", Om2[0] - C**2*f*sp.diff(f, s)/s)
# turn of the carried spin relative to la per revolution, and the turn relative to directions
# at infinite distance (la is carried by the turn symmetry): 2 pi - Delta_phi.
dphi_rev = sp.simplify((w_expected.subs({eps: eps_c, j: j_c}))*(2*sp.pi*s**2/j_c))
check("d2 Delta_phi per revolution = 2 pi (Y/f) sqrt(f^2 - s^2 Omega_A^2/C^2)",
      dphi_rev - 2*sp.pi*(Y/f)*sp.sqrt(f**2 - s**2*Om**2/C**2))
# outside the content: Y = f, f^2 = 1 - L/s, Omega_A^2 = C^2 L/(2 s^3) (= G M / s^3 with L = 2 G M/C^2)
fo = sp.sqrt(1 - L/s)
sub_out = {Y: fo, f: fo}
Om_out = sp.sqrt(C**2*L/(2*s**3))
dphi_out = sp.simplify((2*sp.pi*(Y/f)*sp.sqrt(f**2 - s**2*Om**2/C**2)).subs(sub_out).subs(Om, Om_out))
check("d3 outside: Delta_phi per revolution = 2 pi sqrt(1 - 3L/(2s))", dphi_out - 2*sp.pi*sp.sqrt(1 - 3*L/(2*s)))
check("d4 outside: Omega_A^2 = C^2 f f'/s = C^2 L/(2 s^3)", (C**2*f*sp.diff(f, s)/s).subs(f, fo).doit() - C**2*L/(2*s**3))
print("   so outside the content the turn relative to directions at infinite distance is")
print("   2 pi (1 - sqrt(1 - 3L/(2s))) per revolution, in the sense of the path, and the rate in A's time is")
print("   Omega_A (1 - sqrt(1 - 3 G M/(C^2 s))), Omega_A = sqrt(G M/s^3).")

print("== (e) every bound path outside the content: the radial polynomial in u = 1/s")
u, u1, u2 = sp.symbols('u u1 u2', positive=True)
Rs_out = sp.expand(sp.simplify(Rs.subs(sub_out)))     # sdot^2 as a function of s
Ru = sp.expand(Rs_out.subs(s, 1/u))
# eps and j from the two turning points u1 (perigee) and u2 (apogee):
F1, F2 = 1 - L*u1, 1 - L*u2
j2 = C**2*(F2 - F1)/(F1*u1**2 - F2*u2**2)
e2 = F1*(1 + j2*u1**2/C**2)
Ru_tp = sp.simplify(Ru.subs({j**2: j2, eps**2: e2}).subs({j: sp.sqrt(j2), eps: sp.sqrt(e2)}))
u3 = 1/L - u1 - u2
check("e0 sdot^2 = L j^2 (u - u1)(u - u2)(u - u3), u3 = 1/L - u1 - u2",
      sp.simplify(Ru_tp - L*j2*(u - u1)*(u - u2)*(u - u3)))
check("e1 the same at the other turning point: F2 (1 + j^2 u2^2/C^2) = eps^2", sp.simplify(F2*(1 + j2*u2**2/C**2) - e2))
print("   With u = (u1+u2)/2 + ((u1-u2)/2) cos(chi), chi from 0 to pi (perigee to apogee):")
print("   dtau = dchi / (u^2 j sqrt(L (u3 - u))),  dpsi = dchi / sqrt(L (u3 - u)),")
print("   dphi = C^2 eps dchi / ((C^2 + j^2 u^2) sqrt(L (u3 - u))),  dT = eps dchi / ((1 - L u) u^2 j sqrt(L (u3 - u))).")
chi = sp.Symbol('chi', real=True)
uc = (u1 + u2)/2 + (u1 - u2)/2*sp.cos(chi)
lhs = L*j2*(uc - u1)*(uc - u2)*(u3 - uc)        # = -sdot^2 ... sign check below
check("e2 (u-u1)(u-u2) = -((u1-u2)/2)^2 sin^2 chi", sp.simplify((uc - u1)*(uc - u2) + ((u1 - u2)/2)**2*sp.sin(chi)**2))

print()
n_ok = sum(1 for _, ok in results if ok)
print(f"SUMMARY: {n_ok} of {len(results)} True")
