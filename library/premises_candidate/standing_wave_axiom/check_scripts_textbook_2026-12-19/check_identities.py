# Second check of Codex's textbook comparison, standing-wave axiom v0.5.
# The identities behind the items, the special cases and Codex's lists A to D.
# Exact (sympy) where it can be; otherwise numpy in double precision with the
# size of every residual printed.
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261219)

def rand_unitary_with(eigs):
    n = len(eigs)
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, _ = np.linalg.qr(z)
    return q @ np.diag(eigs) @ q.conj().T, q

# ---------- N2 ----------
# (sum_{r<R} C^r psi = R psi for every R) iff C psi = psi; R = 2 suffices,
# and unitarity is not used (Codex's remark). Instance: C = 2*I is not
# unitary, C psi != psi, and R = 2 already fails.
C = 2 * np.eye(3); psi = np.array([1.0, 2.0, 3.0])
print("N2: non-unitary C = 2I, R = 2 residual:", np.linalg.norm(psi + C @ psi - 2 * psi))

# ---------- N3a ----------
d, R = sp.symbols('delta R', real=True)
mu = sp.exp(sp.I * d)
lhs = (1 - mu**R) / (1 - mu)
rhs = sp.exp(sp.I * (R - 1) * d / 2) * sp.sin(R * d / 2) / sp.sin(d / 2)
worst = 0.0
for _ in range(200):
    dv = float(rng.uniform(0.01, 2 * np.pi - 0.01)); Rv = int(rng.integers(1, 400))
    a = complex(lhs.subs({d: dv, R: Rv}).evalf(30)); b = complex(rhs.subs({d: dv, R: Rv}).evalf(30))
    worst = max(worst, abs(a - b))
    # bound |S_R| <= 2/|1-mu|
    assert abs(a) <= 2 / abs(1 - np.exp(1j * dv)) + 1e-12
print("N3a: closed form with sines, worst residual over 200 cases:", worst)
print("N3a: bound |S_R(mu)| <= 2/|1 - mu| held in all 200 cases")
# zero exactly when mu^R = 1, mu = exp(2 pi i k/m), exact
zeros_ok = True
for m in range(2, 9):
    for k in range(1, m):
        w = sp.exp(2 * sp.pi * sp.I * sp.Rational(k, m))
        for Rv in range(1, 3 * m + 1):
            S = sp.nsimplify(sp.simplify(sum(w**r for r in range(Rv))))
            is_zero = sp.simplify(sp.expand_complex(S)) == 0
            should = (k * Rv) % m == 0
            if is_zero != should:
                zeros_ok = False
print("N3a: S_R(mu) = 0 exactly when mu^R = 1 (roots of unity of order 2 to 8, exact):", zeros_ok)

# ---------- N3b ----------
eigs = np.array([1, 1, np.exp(0.3j), np.exp(2.1j), -1])
U, Q = rand_unitary_with(eigs)
P = Q[:, :2] @ Q[:, :2].conj().T
psi = rng.normal(size=5) + 1j * rng.normal(size=5)
for Rv in (10, 1000, 100000):
    acc = np.zeros(5, complex); v = psi.copy()
    # sum via eigen-decomposition to avoid 1e5 matrix products
    c = Q.conj().T @ psi
    S = np.array([Rv if abs(l - 1) < 1e-12 else (1 - l**Rv) / (1 - l) for l in eigs])
    avg = Q @ (S * c) / Rv
    bound = sum(2 * np.linalg.norm(Q[:, j] * c[j]) / (Rv * abs(1 - eigs[j])) for j in range(2, 5))
    print(f"N3b: R = {Rv}: |average - P psi| = {np.linalg.norm(avg - P @ psi):.3e}, document's bound {bound:.3e}")
# Codex's added identity: (1/R) sum ||U^r psi||^2 = ||psi||^2
v = psi.copy(); tot = 0.0
for r in range(50):
    tot += np.linalg.norm(v)**2; v = U @ v
print("N3b note: (1/50) sum ||U^r psi||^2 - ||psi||^2 =", tot / 50 - np.linalg.norm(psi)**2)

# ---------- N4a ----------
x = sp.symbols('x', real=True)
print("N4a: |exp(i x)|^2 simplifies to", sp.simplify(sp.exp(sp.I * x) * sp.conjugate(sp.exp(sp.I * x))))

# ---------- N6 / B3 / B7: rings, boxes and the oscillator, exact ----------
n, hbar, m, L, w, E = sp.symbols('n hbar m L omega E', positive=True)
# ring: p = 2 pi n hbar / L, closed-path integral p L
print("ring: oint p dq =", sp.simplify((2 * sp.pi * n * hbar / L) * L), "= n h with h = 2 pi hbar")
# box with two hard walls: p_n = n pi hbar / L, round trip 2 L p_n
print("box: oint p dq =", sp.simplify(2 * L * n * sp.pi * hbar / L))
# oscillator: area of the ellipse p^2/(2m) + m w^2 q^2/2 = E
area = sp.pi * sp.sqrt(2 * m * E) * sp.sqrt(2 * E / (m * w**2))
print("oscillator: oint p dq =", sp.simplify(area), "; I(E) =", sp.simplify(area / (2 * sp.pi)))
In = sp.simplify((hbar * w * (n + sp.Rational(1, 2))) / w)
print("oscillator: I(E_n) =", In)
for nv in range(0, 6):
    print("  n =", nv, ": exp(2 pi i I(E_n)/hbar) =", sp.simplify(sp.exp(2 * sp.pi * sp.I * In.subs(n, nv) / hbar)))
# EBK: exp(i oint/hbar - i pi nu/2) = 1 with nu = 2 (two smooth turning points)
A = sp.symbols('A', real=True)
sol = sp.solve(sp.Eq(A / hbar - sp.pi * 2 / 2, 2 * sp.pi * n), A)
print("EBK, nu = 2: oint p dq =", sp.factor(sol[0]))
# two hard walls, each reflection a factor -1: total factor (-1)^2 = 1
print("box: factor of two hard-wall reflections:", (-1)**2)
# the N4 reading A = oint p dq: factor exp(i A/hbar) on the oscillator's level n
for nv in range(0, 3):
    Av = 2 * sp.pi * hbar * (nv + sp.Rational(1, 2))
    print("  N4 reading on oscillator level", nv, ": exp(i A/hbar) =", sp.simplify(sp.exp(sp.I * Av / hbar)),
          "; textbook whole return factor exp(i A/hbar - i pi) =", sp.simplify(sp.exp(sp.I * Av / hbar - sp.I * sp.pi)))

# isotope shift of the 0-0 band origin, harmonic model on both sides
Te, w1, w2, rho = sp.symbols('T_e omega1 omega2 rho', positive=True)
tb = lambda W1, W2: Te + W1 / 2 - W2 / 2          # textbook: levels (v + 1/2) omega
doc = lambda W1, W2: Te                            # reading: levels v omega from the bottom
print("isotope shift of nu_00, textbook:", sp.factor(sp.simplify(tb(rho * w1, rho * w2) - tb(w1, w2))))
print("isotope shift of nu_00, reading A = oint p dq:", sp.simplify(doc(rho * w1, rho * w2) - doc(w1, w2)))

# ---------- spin one half ----------
sz = sp.Matrix([[1, 0], [0, -1]])
th = sp.symbols('theta', real=True)
Rz = sp.diag(sp.exp(-sp.I * th / 2), sp.exp(sp.I * th / 2))   # exp(-i theta sigma_z / 2)
print("spin 1/2: rotation by 2 pi =", Rz.subs(th, 2 * sp.pi), "; by 4 pi =", Rz.subs(th, 4 * sp.pi))
J = hbar / 2
print("spin 1/2: exp(2 pi i J/hbar) with J = hbar/2:", sp.simplify(sp.exp(2 * sp.pi * sp.I * J / hbar)),
      "; J/s =", sp.simplify(J / hbar))

# ---------- conical intersection: a real eigenvector round a loop ----------
def h_of(t):
    return np.array([[np.cos(t), np.sin(t)], [np.sin(t), -np.cos(t)]])
ts = np.linspace(0, 2 * np.pi, 4001)
_, vecs = np.linalg.eigh(h_of(ts[0])); v0 = vecs[:, 1]; v = v0.copy()
for t in ts[1:]:
    _, vecs = np.linalg.eigh(h_of(t)); u = vecs[:, 1]
    if u @ v < 0: u = -u
    v = u
print("conical intersection: overlap of the followed real eigenvector after one loop with the start:", v @ v0)

# ---------- section 2: N7b, N8, N9, B13 ----------
Ca, Qa = rand_unitary_with(np.array([-1, np.exp(0.7j), np.exp(1.9j)]))
Cb, Qb = rand_unitary_with(np.array([-1, np.exp(-0.7j)]))
Ta = np.kron(Ca, np.eye(2)); Tb = np.kron(np.eye(3), Cb)
print("section 2: |TaTb - TbTa| =", np.linalg.norm(Ta @ Tb - Tb @ Ta))
for (i, j, name) in [(0, 0, "u_a = u_b = -1"), (1, 1, "u_a = e^{0.7i}, u_b = e^{-0.7i}"), (2, 0, "u_a = e^{1.9i}, u_b = -1")]:
    p = np.kron(Qa[:, i], Qb[:, j])
    print(f"N8 ({name}): |TaTb p - p| = {np.linalg.norm(Ta @ Tb @ p - p):.3e}; |Ta p - p| = {np.linalg.norm(Ta @ p - p):.3e}")
# B13: fixed space of TaTb, dimension = number of eigenvalue pairs with product 1
sv = np.linalg.svd(Ta @ Tb - np.eye(6), compute_uv=False)
print("B13: dimension of the fixed space of TaTb:", int(np.sum(sv < 1e-10)), "(pairs with product 1: 2)")
ent = np.kron(Qa[:, 0], Qb[:, 0]) + np.kron(Qa[:, 1], Qb[:, 1])
M = (np.kron(Qa.conj().T, Qb.conj().T) @ ent).reshape(3, 2)
print("B13: a fixed wave that is not a product: |TaTb e - e| =", f"{np.linalg.norm(Ta @ Tb @ ent - ent):.3e}",
      "; rank of its coefficient matrix =", np.linalg.matrix_rank(M, tol=1e-10))
# N9 with negative entries: prod u^p = 1 implies prod u^-p = 1 (|u| = 1)
ua, ub = np.exp(0.7j), np.exp(-0.7j)
print("N9: u_a u_b =", ua * ub, "; u_a^-1 u_b^-1 =", ua**-1 * ub**-1)

# ---------- B2 ----------
xx = sp.symbols('x', real=True)
phi = sp.exp(2 * sp.pi * sp.I * n * xx / L) / sp.sqrt(L)
j = sp.simplify(hbar / m * sp.im(sp.expand_complex(sp.conjugate(phi) * sp.diff(phi, xx))))
print("B2: current of exp(2 pi i n x/L)/sqrt(L):", j)
k_, t_, B_ = sp.symbols('k t B', real=True)
print("B2: B cos(kx - wt) + B cos(kx + wt) - 2B cos kx cos wt =",
      sp.simplify(sp.expand_trig(B_ * sp.cos(k_ * xx - w * t_) + B_ * sp.cos(k_ * xx + w * t_) - 2 * B_ * sp.cos(k_ * xx) * sp.cos(w * t_))))

# ---------- B5 ----------
al = sp.symbols('alpha', real=True)
kk = (2 * sp.pi * n + al) / L
print("B5: exp(i k L) / exp(i alpha) =", sp.simplify(sp.exp(sp.I * kk * L) / sp.exp(sp.I * al)).subs(n, 3))

# ---------- B8 ----------
import mpmath as mp
mp.mp.dps = 50
zq = mp.mpf(1) / 2 * mp.exp(1j)
partial = mp.fsum(zq**q for q in range(400))
print("B8: driven sum to 400 terms minus 1/(1 - rho e^{i theta}) at rho = 1/2, theta = 1:",
      mp.nstr(abs(partial - 1 / (1 - zq)), 5))

# ---------- B10 ----------
C3, _ = rand_unitary_with(np.exp(1j * rng.uniform(0, 2 * np.pi, 3)))
lhs = np.linalg.matrix_power(C3, 3)
rhs = np.zeros((3, 3), complex)
for x3 in range(3):
    for x0 in range(3):
        rhs[x3, x0] = sum(C3[x3, x2] * C3[x2, x1] * C3[x1, x0] for x1 in range(3) for x2 in range(3))
print("B10: |C^3 - path sum| =", np.linalg.norm(lhs - rhs))

# ---------- B11 ----------
v_, c_ = sp.symbols('v c', positive=True)
gam = 1 / sp.sqrt(1 - v_**2 / c_**2)
print("B11: limit (E - mc^2)/(m v^2/2) as v -> 0:", sp.limit((m * c_**2 * (gam - 1)) / (m * v_**2 / 2), v_, 0))
print("B11: E^2 - c^2 p^2 - m^2 c^4 =", sp.simplify((m * c_**2 * gam)**2 - c_**2 * (m * v_ * gam)**2 - m**2 * c_**4))

# ---------- B12 ----------
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]]); s3 = sz
Z2 = sp.zeros(2); I2 = sp.eye(2)
def blk(a, b, c, d): return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
al1, al2, al3 = blk(Z2, s1, s1, Z2), blk(Z2, s2, s2, Z2), blk(Z2, s3, s3, Z2)
beta = blk(I2, Z2, Z2, -I2)
p1, p2, p3 = sp.symbols('p1 p2 p3', real=True)
HD = c_ * (al1 * p1 + al2 * p2 + al3 * p3) + beta * m * c_**2
print("B12: H_D^2 - (c^2 p^2 + m^2 c^4) I =", sp.simplify(HD * HD - (c_**2 * (p1**2 + p2**2 + p3**2) + m**2 * c_**4) * sp.eye(4)))
