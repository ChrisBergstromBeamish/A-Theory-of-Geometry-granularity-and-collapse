"""DERIVE-RECEIVER-ROWS: exact checks for R526 (HOLD-DERIVE-P, 6 December 2026).

Exact symbolic arithmetic (sympy); no floating point.
Run: python -I -B -X utf8 receiver_rows.py
Checks:
  1. the log-derivative matrix of the five forward readings (D, omega_n, H_E, Delta z, |F_0|)
     against the constants (R_E, c_E, kappa_E, g, eta) equals ecDesign; det 1; rank 5;
  2. the inverses (ii) on nonzero inputs;
  3. the display equation: z solves kappa (z'' + w^2 z) = -J dOmega/dz with Omega(z, lam) = Om(eta z, lam)
     exactly when x = eta z solves (kappa/eta^2)(x'' + w^2 x) = -J dOm/dx (every C^2 Om);
     EQP4's member: (kappa/eta^2)(x'' + w^2 x) = -g q q_s lam C cos x;
  4. every display reading is unchanged by the two changes of standards
     (R, c) -> (d1 R, d1 c) and (kappa, eta) -> (kappa/d2^2, eta/d2) with z -> d2 z;
  5. the map pi = (c/R, kappa/eta^2, g): log-Jacobian rank 3, kernel spanned by the two changes;
     fibres of pi on positive tuples = orbits of the two changes (with d1 = R'/R, d2 = eta/eta');
  6. which forward readings need a standard: D (the ruler), H_E at amplitude A, Delta z, F_0 on z
     (the amplitude channel); omega_n needs neither;
  7. the source and envelope changes (q_s, g) -> (d_s q_s, g/d_s), (lam, g) -> (d_l lam, g/d_l) keep the drive.
"""
import sympy as sp

ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

R, c, k, g, eta = sp.symbols('R_E c_E kappa_E g eta', positive=True)
n, A, q, qs, lam, C, Jq, kQ = sp.symbols('n A q q_s lambda C J_Q kappa_Q', positive=True)
consts = [R, c, k, g, eta]
w = n * c / R

# 1. forward readings and the log-derivative matrix
D = 2 * sp.pi * R
om = w
HE = k * om**2 * A**2 / 2
Dz = 2 * sp.pi / eta
F0 = g * q * qs * lam * C * eta          # |F_0|, on the branch where every control is positive
readings = [D, om, HE, Dz, F0]
M = sp.Matrix([[sp.simplify(sp.diff(sp.log(F), cj) * cj) for cj in consts] for F in readings])
ecDesign = sp.Matrix([[1, 0, 0, 0, 0], [-1, 1, 0, 0, 0], [-2, 2, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 1]])
check(M == ecDesign, "1: log-derivative matrix equals ecDesign")
check(M.det() == 1 and M.rank() == 5, "1: det 1, rank 5")
print("1. M = ecDesign:", M == ecDesign, "; det =", M.det(), "; rank =", M.rank())

# 2. inverses
Dv, omv, Hv, Dzv, F0v = sp.symbols('D omega_n H_E Delta_z F_0')
inv = {R: Dv / (2 * sp.pi), c: (Dv / (2 * sp.pi)) * omv / n, k: 2 * Hv / (omv**2 * A**2),
       eta: 2 * sp.pi / Dzv, g: F0v / (q * qs * lam * C * (2 * sp.pi / Dzv))}
back = [sp.simplify(F.subs(inv)) for F in readings]
check(back == [Dv, omv, Hv, Dzv, F0v], "2: the inverses return the readings")
print("2. inverses: R_E = D/(2 pi), c_E = R_E omega_n/n, kappa_E = 2H_E/(omega_n^2 A^2), eta = 2 pi/Delta z, g = |F_0|/(q q_s lam C eta): OK" if back == [Dv, omv, Hv, Dzv, F0v] else "2. FAIL")

# 3. the display equation, every C^2 interaction written in the display
t = sp.symbols('t', real=True)
z = sp.Function('z')(t)
Om = sp.Function('Omt')                    # Om(x, lam): any function of the display and the setting
lamt = sp.Function('lam')(t)
x = eta * z
Omega_z = Om(eta * z, lamt)
lhs_z = k * (sp.diff(z, t, 2) + w**2 * z) + Jq * sp.diff(Omega_z, z)
X = sp.Function('x')(t)
lhs_x = (k / eta**2) * (sp.diff(X, t, 2) + w**2 * X) + Jq * sp.diff(Om(X, lamt), X)
# substitute x = eta z into the display equation; it equals (1/eta) times the z equation
diffr = sp.simplify(lhs_x.subs(X, eta * z).doit() - lhs_z / eta)
check(diffr == 0, "3: x = eta z solves the display equation iff z solves the z equation")
# EQP4's member: J_Q Om(x) = g q q_s lam C sin x  (q = kappa_Q J_Q)
xs = sp.symbols('x')
UQ = g * q * qs * lam * C * sp.sin(xs)
Fx = -sp.diff(UQ, xs)
check(sp.simplify(Fx + g * q * qs * lam * C * sp.cos(xs)) == 0, "3: EQP4 display force -g q q_s lam C cos x")
print("3. display equation (kappa_E/eta^2)(x'' + omega_n^2 x) = -J_Q dOm/dx for every Om: OK" if diffr == 0 else "3. FAIL")

# 4. display readings invariant under the two changes of standards
d1, d2 = sp.symbols('d1 d2', positive=True)
xv, xd = sp.symbols('x xdot', real=True)
lamv, lamd = sp.symbols('lam lamdot', real=True)
def display_readings(R_, c_, k_, g_, eta_):
    w_ = n * c_ / R_
    HE_ = (k_ / eta_**2) * (xd**2 + w_**2 * xv**2) / 2      # H_E in the display (z = x/eta)
    U_ = g_ * q * qs * lamv * C * sp.sin(xv)                 # interaction energy (EQP4)
    Phidot_ = g_ * kQ * qs * lamv * C * sp.sin(xv)           # reciprocal phase rate
    Wdot_ = g_ * q * qs * C * sp.sin(xv) * lamd              # controller power (work rate)
    Fx_ = -g_ * q * qs * lamv * C * sp.cos(xv)               # force on the display
    ratio_ = sp.cos(xv)                                      # F_z(z)/F_z(0) read on the display
    return [w_, HE_, U_, Phidot_, Wdot_, Fx_, ratio_]
base = display_readings(R, c, k, g, eta)
moved = display_readings(d1 * R, d1 * c, k / d2**2, g, eta / d2)
inv4 = all(sp.simplify(a - b) == 0 for a, b in zip(base, moved))
check(inv4, "4: display readings unchanged by the two changes of standards")
# the same readings in z: H_E = kappa (zdot^2 + w^2 z^2)/2 with z -> d2 z, kappa -> kappa/d2^2 (ec_regraduation)
zv, zd = sp.symbols('z zdot', real=True)
HEz = k * (zd**2 + w**2 * zv**2) / 2
check(sp.simplify(HEz.subs({k: k / d2**2, zv: d2 * zv, zd: d2 * zd}, simultaneous=True) - HEz) == 0, "4: H_E in z under (kappa, z) -> (kappa/d2^2, d2 z)")
print("4. display readings (omega_n, H_E, U, Phidot, controller power, display force, force ratio) invariant: ", inv4)

# 5. pi = (c/R, kappa/eta^2, g): log-Jacobian, rank, kernel, fibres
pi = [c / R, k / eta**2, g]
J = sp.Matrix([[sp.simplify(sp.diff(sp.log(f), cj) * cj) for cj in consts] for f in pi])
check(J == sp.Matrix([[-1, 1, 0, 0, 0], [0, 0, 1, 0, -2], [0, 0, 0, 1, 0]]), "5: log-Jacobian rows")
check(J.rank() == 3, "5: rank 3")
ker = J.nullspace()
span_ok = sp.Matrix.hstack(*ker).rank() == 2 and \
    sp.Matrix.hstack(*ker, sp.Matrix([1, 1, 0, 0, 0]), sp.Matrix([0, 0, 2, 0, 1])).rank() == 2
check(span_ok, "5: kernel spanned by (1,1,0,0,0) and (0,0,2,0,1)")
# fibres: pi(p) = pi(p') with all positive  <=>  p' = (d1 R, d1 c, d2^2 k, g, d2 eta) for unique d1, d2 > 0
R2, c2, k2, eta2 = sp.symbols("R2 c2 kappa2 eta2", positive=True)
d1v = R2 / R
d2v = eta2 / eta
eqs_ok = sp.simplify((c2 / R2 - c / R).subs(c2, d1v * c)) == 0 and \
    sp.simplify((k2 / eta2**2 - k / eta**2).subs(k2, d2v**2 * k)) == 0
check(eqs_ok, "5: fibre point reached by d1 = R'/R, d2 = eta'/eta")
# conversely, from pi(p) = pi(p'): c' = (R'/R) c and kappa' = (eta'/eta)^2 kappa
solc = sp.solve(sp.Eq(c2 / R2, c / R), c2)[0]
solk = sp.solve(sp.Eq(k2 / eta2**2, k / eta**2), k2)[0]
check(sp.simplify(solc - d1v * c) == 0 and sp.simplify(solk - d2v**2 * k) == 0, "5: the fibre is exactly the orbit")
print("5. pi = (c_E/R_E, kappa_E/eta^2, g): rank", J.rank(), "; kernel", [list(v) for v in ker], "; fibres = orbits:", eqs_ok)

# 6. which forward readings need a standard (log-gradient outside the span of pi's rows)
span3 = J
for name, row in zip(["D", "omega_n", "H_E(A)", "Delta z", "F_0"], ecDesign.tolist()):
    inside = sp.Matrix.vstack(span3, sp.Matrix([row])).rank() == 3
    print(f"6. {name}: row {row} {'inside' if inside else 'outside'} the span of pi's rows")
check(sp.Matrix.vstack(span3, sp.Matrix([[-1, 1, 0, 0, 0]])).rank() == 3, "6: omega_n inside")
for row in ([1, 0, 0, 0, 0], [-2, 2, 1, 0, 0], [0, 0, 0, 0, -1], [0, 0, 0, 1, 1]):
    check(sp.Matrix.vstack(span3, sp.Matrix([row])).rank() == 4, f"6: {row} outside")

# 7. source and envelope normalizations
ds, dl = sp.symbols('d_s d_l', positive=True)
drive = g * q * qs * lam * C
check(sp.simplify(drive.subs({qs: ds * qs, g: g / ds}, simultaneous=True) - drive) == 0, "7: (q_s, g) -> (d_s q_s, g/d_s)")
check(sp.simplify(drive.subs({lam: dl * lam, g: g / dl}, simultaneous=True) - drive) == 0, "7: (lam, g) -> (d_l lam, g/d_l)")
print("7. the drive g q q_s lam C is kept by (q_s, g) -> (d_s q_s, g/d_s) and (lam, g) -> (d_l lam, g/d_l)")

print("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED")
