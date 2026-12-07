# DERIVE-GYRO-TURN, script 2: an independent numerical check (NOT load bearing).
# Run: python -I -B -X utf8 gyro_turn_numeric_check.py > gyro_turn_numeric_check_output.txt
#
# It integrates, with no use of the rest pair (la, lb) or of the plane formulas of script 1,
#   the straightest-path equations  x'' = -Gamma(x', x')  and the Levi-Civita carriage  S' = -Gamma(x', S)
# of  g = -C^2 F(s) dT^2 + G(s) ds^2 + s^2 (dtheta^2 + sin^2 theta dpsi^2),  F = 1 - L/s, G = 1/F
# (Document 9's clock rate and rulers outside the content), in units L = 1, C = 1, in a strong
# field so that the turn is large, and compares the spin's turn over one radial period with the
# quadratures of section 4 (chi integrals of script 1 (e)), evaluated with mpmath at 30 digits.
# Classical Runge-Kutta in double precision: an illustration of the formulas, not a value used.
import math
import mpmath as mp

mp.mp.dps = 30
Lc, Cc = 1.0, 1.0

def chris(x):
    T, s, th, ps = x
    F = 1 - Lc/s; Fp = Lc/s**2
    G = 1/F; Gp = -Fp/F**2
    st, ct = math.sin(th), math.cos(th)
    Gm = [[[0.0]*4 for _ in range(4)] for _ in range(4)]
    Gm[0][0][1] = Gm[0][1][0] = Fp/(2*F)
    Gm[1][0][0] = Cc**2*Fp/(2*G)
    Gm[1][1][1] = Gp/(2*G)
    Gm[1][2][2] = -s/G
    Gm[1][3][3] = -s*st**2/G
    Gm[2][1][2] = Gm[2][2][1] = 1/s
    Gm[2][3][3] = -st*ct
    Gm[3][1][3] = Gm[3][3][1] = 1/s
    Gm[3][2][3] = Gm[3][3][2] = ct/st
    return Gm

def rhs(y):
    x, v, S = y[0:4], y[4:8], y[8:12]
    Gm = chris(x)
    a = [-sum(Gm[k][b][c]*v[b]*v[c] for b in range(4) for c in range(4)) for k in range(4)]
    dS = [-sum(Gm[k][b][c]*v[b]*S[c] for b in range(4) for c in range(4)) for k in range(4)]
    return v + a + dS

def rk4(y, h, n):
    for _ in range(n):
        k1 = rhs(y)
        k2 = rhs([y[i] + h/2*k1[i] for i in range(12)])
        k3 = rhs([y[i] + h/2*k2[i] for i in range(12)])
        k4 = rhs([y[i] + h*k3[i] for i in range(12)])
        y = [y[i] + h/6*(k1[i] + 2*k2[i] + 2*k3[i] + k4[i]) for i in range(12)]
    return y

def metric(x):
    s, th = x[1], x[2]
    F = 1 - Lc/s
    return [-Cc**2*F, 1/F, s**2, s**2*math.sin(th)**2]

def dot(x, A, B):
    g = metric(x)
    return sum(g[i]*A[i]*B[i] for i in range(4))

def quad(s1, s2):
    L = mp.mpf(1); C = mp.mpf(1)
    u1, u2 = 1/mp.mpf(s1), 1/mp.mpf(s2)
    F1, F2 = 1 - L*u1, 1 - L*u2
    if s1 == s2:
        u = u1
        Om = mp.sqrt(L/(2*(1/u)**3))       # C = 1
        Tdot = C/mp.sqrt(C**2*F1 - (1/u)**2*Om**2)
        eps = F1*Tdot
        j = (1/u)**2*Om*Tdot
        u3 = 1/L - 2*u1
        dpsi = 2*mp.pi/mp.sqrt(L*(u3 - u))
        k = 2*mp.pi/mp.sqrt(L*(u3 - u))    # chi runs over a full radial period: 2 * pi
        dtau = k/(u**2*j)
        dphi = k*C**2*eps/(C**2 + j**2*u**2)
        dT = k*eps/((1 - L*u)*u**2*j)
        return eps, j, dpsi, dphi, dtau, dT
    j2 = C**2*(F2 - F1)/(F1*u1**2 - F2*u2**2)
    j = mp.sqrt(j2)
    eps = mp.sqrt(F1*(1 + j2*u1**2/C**2))
    u3 = 1/L - u1 - u2
    uc = lambda x: (u1 + u2)/2 + (u1 - u2)/2*mp.cos(x)
    rt = lambda x: mp.sqrt(L*(u3 - uc(x)))
    dpsi = 2*mp.quad(lambda x: 1/rt(x), [0, mp.pi])
    dphi = 2*mp.quad(lambda x: C**2*eps/((C**2 + j2*uc(x)**2)*rt(x)), [0, mp.pi])
    dtau = 2*mp.quad(lambda x: 1/(uc(x)**2*j*rt(x)), [0, mp.pi])
    dT = 2*mp.quad(lambda x: eps/((1 - L*uc(x))*uc(x)**2*j*rt(x)), [0, mp.pi])
    return eps, j, dpsi, dphi, dtau, dT

def run(s1, s2, nsteps):
    eps, j, dpsi, dphi, dtau, dT = quad(s1, s2)
    eps, j = float(eps), float(j)
    F1 = 1 - Lc/s1
    x0 = [0.0, float(s1), math.pi/2, 0.0]
    v0 = [eps/F1, 0.0, 0.0, j/s1**2]
    # spin: the outward unit vector of the rest space at perigee (sdot = 0 there) plus a part along the normal
    lb = [0.0, math.sqrt(F1), 0.0, 0.0]              # unit radial: g_ss lb^s^2 = 1
    n = [0.0, 0.0, 1/s1, 0.0]
    a0 = 0.3
    S0 = [math.cos(a0)*lb[i] + math.sin(a0)*n[i] for i in range(4)]
    y = x0 + v0 + S0
    h = float(dtau)/nsteps
    y = rk4(y, h, nsteps)
    x, v, S = y[0:4], y[4:8], y[8:12]
    # at the end: back at perigee after one radial period; build la, lb there
    s = x[1]; F = 1 - Lc/s
    Na = math.sqrt(s**2 + j**2/Cc**2)
    U = v
    la = [(j/Cc**2)*U[0]/Na, (j/Cc**2)*U[1]/Na, 0.0, (1 + (j/Cc**2)*U[3])/Na]
    lam_s = math.sqrt(1/(1/F)) * eps*s/(math.sqrt(F)*Na)   # Y eps s/(f Na) with Y = f
    lbE = [U[1]*lam_s/(F*Cc**2*eps), lam_s, 0.0, 0.0]
    nE = [0.0, 0.0, 1/s, 0.0]
    ca, cb, cn = dot(x, S, la), dot(x, S, lbE), dot(x, S, nE)
    ang = math.atan2(cb, ca)             # angle of the in-plane part from la towards lb
    # at the start the spin's in-plane part was along lb: angle pi/2 from la
    phi_num = ang - math.pi/2            # dphi/dtau = +w: from la towards lb
    phi_num = (phi_num + math.pi) % (2*math.pi) - math.pi
    phi_q = float(dphi) % (2*math.pi)
    phi_q = (phi_q + math.pi) % (2*math.pi) - math.pi
    print(f"  path s from {s1} to {s2} (units L = 1, C = 1), {nsteps} steps of own time")
    print(f"  quadrature: Delta psi = {mp.nstr(dpsi, 15)}, Delta phi = {mp.nstr(dphi, 15)}, Delta tau = {mp.nstr(dtau, 15)}, Delta T_A = {mp.nstr(dT, 15)}")
    print(f"  integration: s back to {s:.12f}, sdot {v[1]:.3e}, psi = {x[3]:.12f}, T = {x[0]:.10f}")
    print(f"  psi:  integration - quadrature = {x[3] - float(dpsi):.3e}")
    print(f"  T_A:  integration - quadrature = {x[0] - float(dT):.3e}")
    print(f"  in-plane spin angle change (mod 2 pi): integration {phi_num:.12f}, quadrature {phi_q:.12f}, difference {phi_num - phi_q:.3e}")
    print(f"  normal part: start {math.sin(a0):.15f}, end {cn:.15f}, difference {cn - math.sin(a0):.3e}")
    print(f"  size of S: g(S,S) - 1 = {dot(x, S, S) - 1:.3e}; g(S,U) = {dot(x, S, U):.3e}")
    turn = dpsi - dphi
    print(f"  turn relative to directions at infinite distance per radial period, Delta psi - Delta phi = {mp.nstr(turn, 15)} rad")
    print(f"  secular rate in A's time = {mp.nstr(turn/dT, 15)} (units C/L)")
    ok = abs(phi_num - phi_q) < 1e-8 and abs(x[3] - float(dpsi)) < 1e-8 and abs(cn - math.sin(a0)) < 1e-10
    return ok, turn, dT

print("== circular path at s = 10 (units L = 1): closed form 2 pi (1 - sqrt(1 - 3/(2 s))) per revolution")
ok1, turn1, dT1 = run(10.0, 10.0, 40000)
s = mp.mpf(10)
Om = mp.sqrt(1/(2*s**3))
closed_rate = Om*(1 - mp.sqrt(1 - 3/(2*s)))
print(f"  closed-form rate Omega_A (1 - sqrt(1 - 3L/(2s))) = {mp.nstr(closed_rate, 20)}; quadrature rate = {mp.nstr(turn1/dT1, 20)}; difference {mp.nstr(turn1/dT1 - closed_rate, 5)}")
ok1b = abs(turn1/dT1 - closed_rate) < mp.mpf('1e-25')
print("== eccentric path between s = 8 and s = 14 (units L = 1)")
ok2, turn2, dT2 = run(8.0, 14.0, 60000)
print()
print(f"SUMMARY: circular integration {ok1}, circular closed form {ok1b}, eccentric integration {ok2}")
