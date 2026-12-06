# lf_checks.py -- exact checks for DERIVE-LOCAL-FACTOR (force-electrostatic-overlap a5).
# Run: python -I -B -X utf8 lf_checks.py
# Every check is exact symbolic algebra (sympy); nothing is rounded, nothing is fitted.
# Not load bearing: the Lean scratch (derive_local_factor\DeriveLocalFactor.lean) carries the statements.

import sympy as sp

results = []

def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(f"{name}: {ok}")

# ---------------------------------------------------------------------------
# (K) Lemma K: one mode of K_Q, state (A, B) at t = 0, X(t) = A cos wt + (B/w) sin wt,
#     V(t) = B cos wt - w A sin wt; J = mu*eps(X, V); E = mu/2 (|V|^2 + w^2 |X|^2).
# ---------------------------------------------------------------------------
A1, A2, B1, B2 = sp.symbols('A1 A2 B1 B2', real=True)
mu, w = sp.symbols('mu omega', positive=True)
a, b, phi, t = sp.symbols('a b phi t', real=True)

def evolve(A, B, tt):
    X = (A[0]*sp.cos(w*tt) + B[0]/w*sp.sin(w*tt), A[1]*sp.cos(w*tt) + B[1]/w*sp.sin(w*tt))
    V = (B[0]*sp.cos(w*tt) - w*A[0]*sp.sin(w*tt), B[1]*sp.cos(w*tt) - w*A[1]*sp.sin(w*tt))
    return X, V

def eps(x, y):
    return x[0]*y[1] - x[1]*y[0]

def J(X, V):
    return mu*eps(X, V)

def E(X, V):
    return mu/2*(V[0]**2 + V[1]**2 + w**2*(X[0]**2 + X[1]**2))

def shift(A, B, ph):
    # the state of the same mode a phase ph later: S_ph
    return ((A[0]*sp.cos(ph) + B[0]/w*sp.sin(ph), A[1]*sp.cos(ph) + B[1]/w*sp.sin(ph)),
            (B[0]*sp.cos(ph) - w*A[0]*sp.sin(ph), B[1]*sp.cos(ph) - w*A[1]*sp.sin(ph)))

def mirror(A, B):
    return ((A[0], -A[1]), (B[0], -B[1]))

def add(s1, s2, c1, c2):
    (P, Q), (R, S) = s1, s2
    return ((c1*P[0] + c2*R[0], c1*P[1] + c2*R[1]), (c1*Q[0] + c2*S[0], c1*Q[1] + c2*S[1]))

m = ((A1, A2), (B1, B2))
J0 = J(*m)
E0 = E(*m)
K = w*A1*A2 + B1*B2/w
Q = B1**2 - B2**2 + w**2*(A1**2 - A2**2)

def at_time(state, tt):
    (A, B) = state
    return evolve(A, B, tt)

# like: a*m + b*S_phi(m), read at every time t
like = add(m, shift(*m, phi), a, b)
Xl, Vl = at_time(like, t)
check("K1 like, J = (a^2+b^2+2ab cos phi) J(m) at every t",
      sp.simplify(sp.expand_trig(J(Xl, Vl) - (a**2 + b**2 + 2*a*b*sp.cos(phi))*J0)) == 0)
check("K1 like, E = (a^2+b^2+2ab cos phi) E(m) at every t",
      sp.simplify(sp.expand_trig(E(Xl, Vl) - (a**2 + b**2 + 2*a*b*sp.cos(phi))*E0)) == 0)

# opposite: a*m + b*M(S_phi(m)), read at every time t
opp = add(m, mirror(*shift(*m, phi)), a, b)
Xo, Vo = at_time(opp, t)
check("K2 mirror, J = (a^2-b^2) J(m) + 2ab mu K(m) sin phi at every t",
      sp.simplify(sp.expand_trig(J(Xo, Vo) - ((a**2 - b**2)*J0 + 2*a*b*mu*K*sp.sin(phi)))) == 0)
check("K2 mirror, E = (a^2+b^2) E(m) + ab mu Q(m) cos phi at every t",
      sp.simplify(sp.expand_trig(E(Xo, Vo) - ((a**2 + b**2)*E0 + a*b*mu*Q*sp.cos(phi)))) == 0)

# the mirror reverses J and keeps E; the phase shift keeps both
Mm = mirror(*m)
check("K0 mirror: J(Mm) = -J(m), E(Mm) = E(m)",
      sp.simplify(J(*Mm) + J0) == 0 and sp.simplify(E(*Mm) - E0) == 0)
Sm = shift(*m, phi)
check("K0 shift: J(S m) = J(m), E(S m) = E(m)",
      sp.simplify(sp.expand_trig(J(*Sm) - J0)) == 0 and sp.simplify(sp.expand_trig(E(*Sm) - E0)) == 0)

# K and Q are conserved along the free motion
Xt, Vt = evolve((A1, A2), (B1, B2), t)
Kt = w*Xt[0]*Xt[1] + Vt[0]*Vt[1]/w
Qt = Vt[0]**2 - Vt[1]**2 + w**2*(Xt[0]**2 - Xt[1]**2)
check("K4 K(m) conserved", sp.simplify(sp.expand_trig(Kt - K)) == 0)
check("K4 Q(m) conserved", sp.simplify(sp.expand_trig(Qt - Q)) == 0)

# K3: K = 0 and Q = 0 exactly on the circular states B = s*w*R90 A, s = +1 or -1
# complex form: z = w(A1 + i A2), v = B1 + i B2; Q + 2i w K = z^2 + v^2
z = w*(A1 + sp.I*A2)
v = B1 + sp.I*B2
check("K3 identity Q + 2i omega K = z^2 + v^2",
      sp.simplify(sp.expand(Q + 2*sp.I*w*K - (z**2 + v**2))) == 0)
for s in (1, -1):
    Bc = (-s*w*A2, s*w*A1)
    check(f"K3 circular (sense {s}) gives K = 0 and Q = 0",
          sp.simplify(K.subs({B1: Bc[0], B2: Bc[1]})) == 0 and sp.simplify(Q.subs({B1: Bc[0], B2: Bc[1]})) == 0)
    # and on the circular states omega|J| = E (the floor of space-charge 3.6)
    Jc = J0.subs({B1: Bc[0], B2: Bc[1]})
    Ec = E0.subs({B1: Bc[0], B2: Bc[1]})
    check(f"K3 circular (sense {s}): omega*J = s*E", sp.simplify(w*Jc - s*Ec) == 0)
# converse: z^2 + v^2 = 0 means (v - i z)(v + i z) = 0, so v = i z or v = -i z
check("K3 converse factorization z^2 + v^2 = (v - i z)(v + i z)",
      sp.simplify(sp.expand((v - sp.I*z)*(v + sp.I*z) - (z**2 + v**2))) == 0)
check("K3 v = i z is B = (-w A2, w A1)",
      sp.simplify(sp.expand(sp.I*z - (-w*A2 + sp.I*w*A1))) == 0)

# K5: two circular states of opposite sense, any amplitudes, any phases: no cross term at all
r1, r2, th1, th2 = sp.symbols('r1 r2 theta1 theta2', real=True)
cp = ((r1*sp.cos(th1), r1*sp.sin(th1)), (-w*r1*sp.sin(th1), w*r1*sp.cos(th1)))   # sense +
cm = ((r2*sp.cos(th2), -r2*sp.sin(th2)), (-w*r2*sp.sin(th2), -w*r2*sp.cos(th2)))  # sense -
check("K5 cm has J = -mu w r2^2", sp.simplify(J(*cm) + mu*w*r2**2) == 0)
tot = add(cp, cm, 1, 1)
Xs, Vs = at_time(tot, t)
check("K5 opposite circular: J(sum) = J(+) + J(-) at every t",
      sp.simplify(sp.expand_trig(J(Xs, Vs) - J(*cp) - J(*cm))) == 0)
check("K5 opposite circular: E(sum) = E(+) + E(-) at every t",
      sp.simplify(sp.expand_trig(E(Xs, Vs) - E(*cp) - E(*cm))) == 0)
cp2 = ((r2*sp.cos(th2), r2*sp.sin(th2)), (-w*r2*sp.sin(th2), w*r2*sp.cos(th2)))   # sense +, second
tot2 = add(cp, cp2, 1, 1)
Xs2, Vs2 = at_time(tot2, t)
check("K5 like circular: cross J = 2 mu w r1 r2 cos(theta1 - theta2)",
      sp.simplify(sp.expand_trig(J(Xs2, Vs2) - J(*cp) - J(*cp2) - 2*mu*w*r1*r2*sp.cos(th1 - th2))) == 0)

# K6: the joint's charge as a function of the relative phase (general, every amplitude):
# like circular states, J_a = n_a s, J_b = n_b s (n_a, n_b > 0): the joint charge is
# s (n_a + n_b + 2 sqrt(n_a n_b) cos phi), which is M-1's form |a + b e^{i phi}|^2 s, not constant in phi;
# opposite circular states: the joint charge does not depend on phi at all (K5).
na, nb, s_ = sp.symbols('n_a n_b s', positive=True)
Jlike = s_*(na + nb + 2*sp.sqrt(na*nb)*sp.cos(phi))
aa, bb = sp.sqrt(na), sp.sqrt(nb)
check("K6 like joint charge is M-1's |a + b e^{i phi}|^2 s",
      sp.simplify(sp.expand_complex(sp.Abs(aa + bb*sp.exp(sp.I*phi))**2*s_) - Jlike) == 0)
check("K6 like joint charge is not constant in phi: derivative -2 s sqrt(na nb) sin phi",
      sp.simplify(sp.diff(Jlike, phi) + 2*s_*sp.sqrt(na*nb)*sp.sin(phi)) == 0)
Jopp_circ = sp.simplify(sp.expand_trig(J(Xs, Vs)))
check("K6 opposite circular joint charge does not depend on the relative phase",
      sp.simplify(sp.diff(Jopp_circ, th2)) == 0 and sp.simplify(sp.diff(Jopp_circ, th1)) == 0)

# ---------------------------------------------------------------------------
# (S) LF-2: the two-point offset and the shell statement
# ---------------------------------------------------------------------------
wx, wy = sp.symbols('w_x w_y', positive=True)
x, y = sp.symbols('x y', real=True)
p1, p2 = sp.symbols('p1 p2', positive=True)
centre = (p1*wx*x + p2*wy*y)/(p1*wx + p2*wy)
own = (p1*x + p2*y)/(p1 + p2)
off = sp.simplify(centre - own)
check("S1 two-place offset = p1 p2 (w_x - w_y)(x - y)/((p1+p2)(p1 w_x + p2 w_y))",
      sp.simplify(off - p1*p2*(wx - wy)*(x - y)/((p1 + p2)*(p1*wx + p2*wy))) == 0)
check("S2 offset with w_x = w_y is zero", sp.simplify(off.subs(wy, wx)) == 0)

# F-2 (i) as covariance over expectation, symbolic on three places
p = sp.symbols('q1:4', positive=True)
xs = sp.symbols('x1:4', real=True)
ws = sp.symbols('v1:4', positive=True)
P = sum(p)
Ew = sum(pi*wi for pi, wi in zip(p, ws))/P
Ex = sum(pi*xi for pi, xi in zip(p, xs))/P
Exw = sum(pi*xi*wi for pi, xi, wi in zip(p, xs, ws))/P
cen3 = sum(pi*wi*xi for pi, wi, xi in zip(p, ws, xs))/sum(pi*wi for pi, wi in zip(p, ws))
check("S3 F-2 (i): centre - own centre = Cov(x, w)/E[w] (three places)",
      sp.simplify(cen3 - Ex - (Exw - Ex*Ew)/Ew) == 0)
# a common factor c leaves the offset (R3 (i) of DERIVE-C2; P-ODD's first half)
c = sp.symbols('c', positive=True)
cen3c = sum(pi*c*wi*xi for pi, wi, xi in zip(p, ws, xs))/sum(pi*c*wi for pi, wi in zip(p, ws))
check("S4 a common factor leaves the centre of the odds", sp.simplify(cen3c - cen3) == 0)

# ---------------------------------------------------------------------------
# (A) route (a) without ONE-RATE: the make's own clock step (DERIVE-UNITS-A2 item 3)
#     f_k = f * rho_k; C^2 grad f_k = f_k w_k  =>  w_k = w + C^2 grad ln rho_k  (one coordinate shown,
#     the identity is the same in each coordinate)
# ---------------------------------------------------------------------------
X = sp.symbols('X', real=True)
C = sp.symbols('C', positive=True)
f = sp.Function('f')(X)
rho = sp.Function('rho')(X)
wref = C**2*sp.diff(f, X)/f
wk = C**2*sp.diff(f*rho, X)/(f*rho)
check("A1 w_k - w = C^2 d ln(rho_k)/dX", sp.simplify(wk - wref - C**2*sp.diff(sp.log(rho), X)) == 0)
# with a rest amount mu_a(X) = mu0 + th*U(X)/C^2 read in the own units (a placement premise, d1):
mu0, th = sp.symbols('mu0 theta', positive=True)
U = sp.Function('U')(X)
rho_a = (mu0 + th*U/C**2)/mu0
hold = C**2*sp.diff(sp.log(rho_a), X)
check("A2 holding force per unit rest amount added = th U'/(mu0 + th U/C^2), exact",
      sp.simplify(hold - th*sp.diff(U, X)/(mu0 + th*U/C**2)) == 0)

# route (a) in f . dr form: w(x)/w(c) = f(c)/f(x) = exp(W(c->x)/C^2) by the bridge; offset invariant
W1, W2, W3 = sp.symbols('W1:4', real=True)
wsW = [sp.exp(Wi/C**2) for Wi in (W1, W2, W3)]
cenW = sum(pi*wi*xi for pi, wi, xi in zip(p, wsW, xs))/sum(pi*wi for pi, wi in zip(p, wsW))
w0 = sp.symbols('w0', positive=True)
cenW0 = sum(pi*w0*wi*xi for pi, wi, xi in zip(p, wsW, xs))/sum(pi*w0*wi for pi, wi in zip(p, wsW))
check("A3 the offset reads only exp(W/C^2), the reference factor w(c) cancels", sp.simplify(cenW - cenW0) == 0)

print()
print(f"{sum(ok for _, ok in results)} of {len(results)} checks True")
print("ALL CHECKS PASS" if all(ok for _, ok in results) else "SOME CHECK FAILED")
