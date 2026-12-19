# Second check of Codex's textbook comparison of conservation (A3), 18 December 2026.
# Exact checks for the contradictions of Codex's list C and the related items.
# Run: python -I -B -X utf8 check_c1_c2_c3.py
from fractions import Fraction as Fr
import random
import sympy as sp

random.seed(20261218)

def cross(u, w):
    return (u[1]*w[2] - u[2]*w[1], u[2]*w[0] - u[0]*w[2], u[0]*w[1] - u[1]*w[0])

def dot(u, w):
    return sum(a*b for a, b in zip(u, w))

def sub(u, w):
    return tuple(a - b for a, b in zip(u, w))

def scale(s, u):
    return tuple(s*a for a in u)

print("== C1: the magnetic part of the force on a moving charge, B and -B ==")
e = Fr("1.602176634e-19")          # elementary charge, exact by definition (SI 2019), C
v = (Fr(1), Fr(0), Fr(0))          # m/s
B = (Fr(0), Fr(0), Fr(1))          # T
Fplus = scale(e, cross(v, B))      # electric part taken zero at the charge
Fminus = scale(e, cross(v, scale(-1, B)))
print("F(+B) =", [str(x) for x in Fplus], "N")
print("F(-B) =", [str(x) for x in Fminus], "N")
diff = sub(Fplus, Fminus)
print("F(+B) - F(-B) =", [str(x) for x in diff], "N ; equals 2 e v x B:", diff == scale(2*e, cross(v, B)))
print("|B|^2 = |-B|^2 :", dot(B, B) == dot(scale(-1, B), scale(-1, B)))
# random rational instances: u(E,B) = u(E,-B) and the force difference is 2 q v x B
ok = True
for _ in range(200):
    q = Fr(random.randint(-9, 9), random.randint(1, 9))
    vv = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
    EE = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
    BB = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
    eps0 = Fr(random.randint(1, 9), random.randint(1, 9)); mu0 = Fr(random.randint(1, 9), random.randint(1, 9))
    u_plus = eps0/2*dot(EE, EE) + dot(BB, BB)/(2*mu0)
    mB = scale(-1, BB)
    u_minus = eps0/2*dot(EE, EE) + dot(mB, mB)/(2*mu0)
    Fp = tuple(q*(a + b) for a, b in zip(EE, cross(vv, BB)))
    Fm = tuple(q*(a + b) for a, b in zip(EE, cross(vv, mB)))
    ok &= (u_plus == u_minus) and (sub(Fp, Fm) == scale(2*q, cross(vv, BB)))
print("200 random rational cases, equal energy density and difference 2 q v x B:", ok)

print("== The textbook's static pair forces as functions of places and pair energies ==")
# For U_ij = k/r (k = k_C q_i q_j or -G m_i m_j): F_i = -grad_i U_ij = U_ij (x_i - x_j)/|x_i - x_j|^2
x1, y1, z1, x2, y2, z2, k = sp.symbols("x1 y1 z1 x2 y2 z2 k", real=True)
r = sp.sqrt((x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2)
U = k/r
F = [-sp.diff(U, s) for s in (x1, y1, z1)]
G = [U*(a - b)/r**2 for a, b in ((x1, x2), (y1, y2), (z1, z2))]
print("F_i = U_ij (x_i - x_j)/r^2 for U = k/r:", all(sp.simplify(f - g) == 0 for f, g in zip(F, G)))

print("== N42a: retarded Coulomb part, two histories with the same places at T ==")
c = Fr(299792458)                  # m/s, exact by definition
xi = (Fr(10), Fr(0), Fr(0)); xj = (Fr(0), Fr(0), Fr(0)); xjold = (Fr(1), Fr(0), Fr(0))
R1sq = dot(sub(xi, xj), sub(xi, xj)); R2sq = dot(sub(xi, xjold), sub(xi, xjold))
print("|x_i - x_j|^2 =", R1sq, "; |x_i - x_j_old|^2 =", R2sq)
print("ratio of the Coulomb magnitudes at x_i, history 2 over history 1 =", R1sq/R2sq)
print("light time from x_j_old to x_i =", Fr(9)/c, "s ; from x_j =", Fr(10)/c, "s")

print("== C2: momentum of a plane-wave pulse of energy 1 J, E/c ==")
p = Fr(1)/c
print("E/c = 1/299792458 kg m/s =", p)
print("decimal, 33 significant digits:", sp.N(sp.Rational(1, 299792458), 33))
# Absorber of rest energy Mc^2 at rest takes in the pulse completely: final momentum E/c,
# final energy Mc^2 + E, final rest energy sqrt(M^2c^4 + 2 M c^2 E).
Mc2, Ep = sp.symbols("Mc2 Ep", positive=True)
rest_after_sq = (Mc2 + Ep)**2 - Ep**2
print("(final rest energy)^2 =", sp.expand(rest_after_sq))

print("== C2 note: pointwise c|g| <= u for any E, B (exact, random rationals) ==")
# u = eps0/2 (|E|^2 + c^2 |B|^2), g = eps0 E x B; claim u^2 - c^2 |g|^2 >= eps0^2/4 (|E|^2 - c^2|B|^2)^2 >= 0
ok = True
for _ in range(300):
    EE = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
    BB = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
    eps0 = Fr(random.randint(1, 9), random.randint(1, 9)); cc = Fr(random.randint(1, 9), random.randint(1, 9))
    u = eps0/2*(dot(EE, EE) + cc**2*dot(BB, BB))
    g = scale(eps0, cross(EE, BB))
    lhs = u**2 - cc**2*dot(g, g)
    bound = eps0**2/4*(dot(EE, EE) - cc**2*dot(BB, BB))**2
    ok &= (lhs >= bound >= 0)
print("300 random rational cases, u^2 - c^2|g|^2 >= (eps0^2/4)(|E|^2 - c^2|B|^2)^2 >= 0:", ok)
# equality case: E perpendicular to B and |E| = c|B|
EE = (Fr(3), Fr(0), Fr(0)); BB = (Fr(0), Fr(1), Fr(0)); cc = Fr(3); eps0 = Fr(1)
u = eps0/2*(dot(EE, EE) + cc**2*dot(BB, BB)); g = scale(eps0, cross(EE, BB))
print("plane-wave-like point: u^2 - c^2|g|^2 =", u**2 - cc**2*dot(g, g))

print("== C2 textbook form: sum of forces = - d/dt (eps0 int E x B) ==")
# identities used: eps0 E x B = S/c^2 with S = E x B/mu0 and eps0 mu0 c^2 = 1
eps0s, c_s = sp.symbols("eps0 c", positive=True)
mu0s = 1/(eps0s*c_s**2)
print("eps0 - 1/(mu0 c^2) =", sp.simplify(eps0s - 1/(mu0s*c_s**2)))

print("== N21c (textbook form): d/dt (gamma m v) = m gamma a + m gamma^3 (v.a) v / c^2 ==")
t = sp.symbols("t", real=True)
m, cs = sp.symbols("m c", positive=True)
vx, vy, vz = [sp.Function(n)(t) for n in ("vx", "vy", "vz")]
vvec = sp.Matrix([vx, vy, vz])
gam = 1/sp.sqrt(1 - (vx**2 + vy**2 + vz**2)/cs**2)
pvec = m*gam*vvec
avec = vvec.diff(t)
rhs = m*gam*avec + m*gam**3*(vvec.dot(avec))/cs**2*vvec
print("difference simplifies to zero:", all(sp.simplify(a - b) == 0 for a, b in zip(pvec.diff(t), rhs)))

print("== B16 sign: (1/(i hbar))[Q,H] = (i/hbar)[H,Q] ==")
hb = sp.symbols("hbar", positive=True)
Qm = sp.Matrix(2, 2, sp.symbols("q0:4")); Hm = sp.Matrix(2, 2, sp.symbols("h0:4"))
lhs = (Qm*Hm - Hm*Qm)/(sp.I*hb); rhs = sp.I/hb*(Hm*Qm - Qm*Hm)
print("equal:", sp.simplify(lhs - rhs) == sp.zeros(2, 2))

print("== C3: Delta B = 3 nu, Delta L = 3 nu, Delta(B - L) = 0 for nu in -3..3 ==")
print([(nu, 3*nu, 3*nu, 3*nu - 3*nu) for nu in range(-3, 4)])
