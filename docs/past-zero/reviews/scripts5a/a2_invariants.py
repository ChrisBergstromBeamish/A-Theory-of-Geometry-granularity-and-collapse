# CHECK-PAST-ZERO-5A, script a2: are the members of Q relabelings of one another?
# Run: python -I -B -X utf8 a2_invariants.py
#
# The line element is the draft's own (properStep, line 2431):
#     C^2 dtau^2 = C^2 dT^2 - s(dx - v dT, dx - v dT),
# i.e. g = -C^2 dT^2 + s(dx - v dT)^2.  For a round member in d = 3 with ruler
# s = A(r)(dr^2 + r^2 dOmega^2), A = exp(2 phi), and radial velocity V(r):
#     g = -C^2 dT^2 + A (dr - V dT)^2 + A r^2 dOmega^2.
# Curvature here is the Riemann curvature of that metric on M3,1 (COMMON_RULES:
# "the mathematical definition of curvature on m3,1").  Scalars built from it
# (Ricci scalar R4, Kretschmann K) take the same value at corresponding events
# under every relabeling (every diffeomorphism), so two members with different
# scalar relations are not relabelings of one another.  No field equation is used.
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
T, r, th, ph = sp.symbols('T r theta phi_', real=True)
C = sp.symbols('C', positive=True)
Phi = sp.Function('Phi')(r)     # log ruler factor phi(r) = B(F(r))
Eta = sp.Function('Eta')(r)     # share of the member, h(F(r))
A = sp.exp(2 * Phi)
V = -C * sp.sqrt(1 - Eta) * sp.exp(-Phi)
x = [T, r, th, ph]
g = sp.zeros(4, 4)
# -C^2 dT^2 + A (dr - V dT)^2 + A r^2 (dth^2 + sin^2 th dph^2)
g[0, 0] = -C**2 + A * V**2
g[0, 1] = g[1, 0] = -A * V
g[1, 1] = A
g[2, 2] = A * r**2
g[3, 3] = A * r**2 * sp.sin(th)**2
g = g.applyfunc(sp.simplify)
ginv = g.inv().applyfunc(sp.simplify)

def christoffel(g, ginv):
    Gam = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for a_ in range(4):
        for b_ in range(4):
            for c_ in range(4):
                Gam[a_][b_][c_] = sp.simplify(sum(ginv[a_, d_] * (sp.diff(g[d_, b_], x[c_]) + sp.diff(g[d_, c_], x[b_]) - sp.diff(g[b_, c_], x[d_])) for d_ in range(4)) / 2)
    return Gam

Gam = christoffel(g, ginv)

def riemann(Gam):
    R = {}
    for a_ in range(4):
        for b_ in range(4):
            for c_ in range(4):
                for d_ in range(4):
                    expr = sp.diff(Gam[a_][b_][d_], x[c_]) - sp.diff(Gam[a_][b_][c_], x[d_])
                    expr += sum(Gam[a_][c_][e_] * Gam[e_][b_][d_] - Gam[a_][d_][e_] * Gam[e_][b_][c_] for e_ in range(4))
                    R[(a_, b_, c_, d_)] = expr
    return R

Rm = riemann(Gam)
Ric = sp.zeros(4, 4)
for b_ in range(4):
    for d_ in range(4):
        Ric[b_, d_] = sp.simplify(sum(Rm[(a_, b_, a_, d_)] for a_ in range(4)))
R4 = sp.simplify(sum(ginv[b_, d_] * Ric[b_, d_] for b_ in range(4) for d_ in range(4)))
# Kretschmann: R_{abcd} R^{abcd}
Rdown = {}
for a_ in range(4):
    for b_ in range(4):
        for c_ in range(4):
            for d_ in range(4):
                Rdown[(a_, b_, c_, d_)] = sum(g[a_, e_] * Rm[(e_, b_, c_, d_)] for e_ in range(4))
# use diagonal-plus-(T,r) structure of ginv to raise indices
Kexpr = 0
idx = range(4)
for a_ in idx:
    for b_ in idx:
        for c_ in idx:
            for d_ in idx:
                t1 = Rdown[(a_, b_, c_, d_)]
                if t1 == 0:
                    continue
                up = 0
                for e_ in idx:
                    if ginv[a_, e_] == 0:
                        continue
                    for f_ in idx:
                        if ginv[b_, f_] == 0:
                            continue
                        for g_ in idx:
                            if ginv[c_, g_] == 0:
                                continue
                            for h_ in idx:
                                if ginv[d_, h_] == 0:
                                    continue
                                up += ginv[a_, e_] * ginv[b_, f_] * ginv[c_, g_] * ginv[d_, h_] * Rdown[(e_, f_, g_, h_)]
                Kexpr += t1 * up
# The 3-dimensional scalar curvature of the family's own T cut (metric A(dr^2 + r^2 dOmega^2)):
# conformally flat, A = e^{2 Phi}: R3 = -e^{-2Phi}(4 Lap Phi + 2 |grad Phi|^2), Lap = Phi'' + 2 Phi'/r.
R3 = -sp.exp(-2 * Phi) * (4 * (sp.diff(Phi, r, 2) + 2 * sp.diff(Phi, r) / r) + 2 * sp.diff(Phi, r)**2)

# --- replace Phi, Eta and their derivatives by plain symbols for evaluation
p0, p1, p2, e0, e1, e2 = sp.symbols('p0 p1 p2 e0 e1 e2', real=True)
def plain(expr):
    expr = expr.subs({sp.diff(Phi, r, 2): p2, sp.diff(Eta, r, 2): e2})
    expr = expr.subs({sp.diff(Phi, r): p1, sp.diff(Eta, r): e1})
    expr = expr.subs({Phi: p0, Eta: e0})
    return expr
R4p = sp.simplify(plain(R4))
Kp = sp.simplify(plain(sp.simplify(Kexpr)))
R3p = sp.simplify(plain(R3))
print("R4 (in p0,p1,p2 = phi,phi',phi''; e0,e1,e2 = eta,eta',eta''):")
print("   ", R4p)

ok_all = []
def check(name, cond):
    ok_all.append(bool(cond)); print(f"{name}: {bool(cond)}")

L, kk, z, rr = sp.symbols('L k z rr', positive=True)
# ---- seed of Example II: phi = 0, eta = 1 - L/r
seedII = {p0: 0, p1: 0, p2: 0, e0: 1 - L / r, e1: L / r**2, e2: -2 * L / r**3}
R4_II = sp.simplify(R4p.subs(seedII))
K_II = sp.simplify(Kp.subs(seedII))
check("(e1) Example II seed: R4 = 0 at every r > 0 (computed)", R4_II == 0)
check("(e2) Example II seed: K = 12 L^2 / r^6 at every r > 0 (computed)", sp.simplify(K_II - 12 * L**2 / r**6) == 0)
# ---- seed of the positive family: phi = 0, eta = k(r^2 - z)
seedP = {p0: 0, p1: 0, p2: 0, e0: kk * (r**2 - z), e1: 2 * kk * r, e2: 2 * kk}
R4_P = sp.simplify(R4p.subs(seedP))
K_P = sp.simplify(Kp.subs(seedP))
print("positive seed: R4(r) =", R4_P, " ; K(r) =", K_P)

# ---- members: B(u) = lam * exp(-1/(b - u)) for u < b, 0 otherwise; h(u) = int_0^u exp((2-d)B), d = 3.
def B(u, lam, b):
    return lam * mp.e**(-1 / (b - u)) if u < b else mp.mpf(0)
def dB(u, lam, b):
    return B(u, lam, b) * (-1 / (b - u)**2) if u < b else mp.mpf(0)
def d2B(u, lam, b):
    if u >= b:
        return mp.mpf(0)
    w = b - u
    # d/du [ -lam e^{-1/w} / w^2 ], with dw/du = -1
    return lam * mp.e**(-1 / w) * (1 / w**4 - 2 / w**3)
def H(u, lam, b):
    return mp.quad(lambda s_: mp.e**(-B(s_, lam, b)), [0, b, u]) if u < b else u
def member_values(Fv, dFv, d2Fv, lam, b):
    phi0 = B(Fv, lam, b); phi1 = dB(Fv, lam, b) * dFv; phi2 = d2B(Fv, lam, b) * dFv**2 + dB(Fv, lam, b) * d2Fv
    eta0 = H(Fv, lam, b); eta1 = mp.e**(-B(Fv, lam, b)) * dFv
    eta2 = -dB(Fv, lam, b) * mp.e**(-B(Fv, lam, b)) * dFv**2 + mp.e**(-B(Fv, lam, b)) * d2Fv
    return phi0, phi1, phi2, eta0, eta1, eta2
fR4 = sp.lambdify((C, r, p0, p1, p2, e0, e1, e2), R4p, 'mpmath')
fK = sp.lambdify((C, r, p0, p1, p2, e0, e1, e2), Kp, 'mpmath')
fR3 = sp.lambdify((r, p0, p1, p2), R3p, 'mpmath')

# Example II member at r0 = L/2 (F = -1 < b = -1/2), with C = L = 1, several lam
Cv, Lv, bII = mp.mpf(1), mp.mpf(1), mp.mpf(-1) / 2
r0 = Lv / 2
Fv, dFv, d2Fv = 1 - Lv / r0, Lv / r0**2, -2 * Lv / r0**3
for lam in (mp.mpf(1), mp.mpf(-1), mp.mpf(1) / 10):
    vals = member_values(Fv, dFv, d2Fv, lam, bII)
    R4v = fR4(Cv, r0, *vals); Kv = fK(Cv, r0, *vals); R3v = fR3(r0, *vals[:3])
    rho = mp.e**vals[0] * r0           # circumference radius of the orbit sphere
    print(f"  Example II member lam={mp.nstr(lam,3)} at r=L/2: R4 = {mp.nstr(R4v, 20)}, K = {mp.nstr(Kv, 20)}, "
          f"12L^2/rho^6 = {mp.nstr(12*Lv**2/rho**6, 20)}, slice R3 = {mp.nstr(R3v, 20)}")
    check(f"(e3) Example II member lam={mp.nstr(lam,3)}: R4 != 0 at r = L/2 (seed has R4 = 0 everywhere)", abs(R4v) > mp.mpf(10)**-30)
# lam = 0 reproduces the seed
vals0 = member_values(Fv, dFv, d2Fv, mp.mpf(0), bII)
check("(e4) lam = 0 member at r = L/2: R4 = 0 and K = 12 L^2/r^6", abs(fR4(Cv, r0, *vals0)) < mp.mpf(10)**-40 and abs(fK(Cv, r0, *vals0) - 12 / r0**6) < mp.mpf(10)**-35)
# R4 along the deformed region for lam = 1: sample every place r in (0.05, 2/3)
nz = 0
for i in range(1, 60):
    rv = mp.mpf(i) / 90                 # r from 1/90 to 59/90 < 2/3
    Fv_ = 1 - Lv / rv
    if not Fv_ < bII:
        continue
    vals = member_values(Fv_, Lv / rv**2, -2 * Lv / rv**3, mp.mpf(1), bII)
    if abs(fR4(Cv, rv, *vals)) > mp.mpf(10)**-30:
        nz += 1
print("  Example II member lam=1: sampled places r in (0, 2L/3) with R4 != 0:", nz)

# Positive family member, C = k = z = 1, b = -kz/2, mark r0 = sqrt(z)/2 (F = -3/4)
kv, zv = mp.mpf(1), mp.mpf(1)
bP = -kv * zv / 2
r0 = mp.sqrt(zv) / 2
FvP, dFP, d2FP = kv * (r0**2 - zv), 2 * kv * r0, 2 * kv
fR4P = sp.lambdify(r, R4_P.subs({C: 1, kk: 1, z: 1}), 'mpmath')
fKP = sp.lambdify(r, K_P.subs({C: 1, kk: 1, z: 1}), 'mpmath')
for lam in (mp.mpf(1), mp.mpf(-1)):
    vals = member_values(FvP, dFP, d2FP, lam, bP)
    R4v = fR4(Cv, r0, *vals); Kv = fK(Cv, r0, *vals)
    print(f"  positive member lam={mp.nstr(lam,3)} at r=sqrt(z)/2: R4 = {mp.nstr(R4v, 20)}, K = {mp.nstr(Kv, 20)}; "
          f"seed there: R4 = {mp.nstr(fR4P(r0), 20)}, K = {mp.nstr(fKP(r0), 20)}")
    # is the member's pair (R4, K) on the seed's curve {(R4_P(r), K_P(r)) : 0 < r^2 < z + 1/k}?
    rmax = mp.sqrt(zv + 1 / kv)
    best = None
    N = 4000
    for i in range(1, N):
        rv = rmax * i / N
        dist = abs(fR4P(rv) - R4v) + abs(fKP(rv) - Kv)
        if best is None or dist < best[0]:
            best = (dist, rv)
    print(f"     nearest seed pair on a grid of {N} radii: distance {mp.nstr(best[0], 10)} at r = {mp.nstr(best[1], 10)}")
    check(f"(e5) positive member lam={mp.nstr(lam,3)}: its (R4, K) at the mark is not on the seed's (R4, K) curve (grid distance > 1e-3)", best[0] > mp.mpf(10)**-3)

print("ALL a2 checks True:", all(ok_all))
