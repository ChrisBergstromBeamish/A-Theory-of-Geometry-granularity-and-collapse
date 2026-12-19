import itertools
import numpy as np
rng = np.random.default_rng(7)

# M9.0 converse: a symmetric unitary V = W W^T (W unitary); C, S commute; one real orthogonal O diagonalises both
n = 5
Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
W, _ = np.linalg.qr(Z)
V = W @ W.T
print('V symmetric', np.allclose(V, V.T), 'unitary', np.allclose(V.conj().T @ V, np.eye(n)))
C, S = V.real, V.imag
print('CS = SC', np.allclose(C @ S, S @ C), 'C2+S2=1', np.allclose(C @ C + S @ S, np.eye(n)))
# diagonalise a generic combination C + 0.37 S (real symmetric) -> O
w, O = np.linalg.eigh(C + 0.37 * S)
Cd, Sd = O.T @ C @ O, O.T @ S @ O
print('O diagonalises C and S', np.allclose(Cd, np.diag(np.diag(Cd))), np.allclose(Sd, np.diag(np.diag(Sd))))
eps, hbar = 0.3, 1.0
theta = -np.angle(np.diag(Cd) + 1j * np.diag(Sd))  # c + i s = e^{-i theta}
H = (hbar / eps) * O @ np.diag(theta) @ O.T
ev, Q = np.linalg.eigh(H)
expm = Q @ np.diag(np.exp(-1j * ev * eps / hbar)) @ Q.T
print('H real symmetric', np.allclose(H, H.T), 'e^{-iH eps/hbar} = V', np.allclose(expm, V))
# S = -sin(H eps/hbar)
print('S = -sin(H eps/hbar)', np.allclose(S, -(Q @ np.diag(np.sin(ev * eps / hbar)) @ Q.T)))

# M6 addition: G_2^tau - U^2 = (tau - 1) * sum over turning middle points
pts = [0.0, 1.0, 2.5, 4.0]
m = len(pts)
U = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
tau = 0.4 - 0.7j
def sgn(x):
    return (x > 0) - (x < 0)
G2 = np.zeros((m, m), complex); turnsum = np.zeros((m, m), complex)
for a, mid, b in itertools.product(range(m), repeat=3):
    s1, s2 = sgn(pts[mid] - pts[a]), sgn(pts[b] - pts[mid])
    turn = 1 if (s1 != 0 and s2 != 0 and s1 != s2) else 0
    G2[b, a] += U[b, mid] * U[mid, a] * tau ** turn
    if turn:
        turnsum[b, a] += U[b, mid] * U[mid, a]
print('M6: G2 - U^2 = (tau-1) turnsum', np.allclose(G2 - U @ U, (tau - 1) * turnsum), 'max |turnsum|', np.abs(turnsum).max())

# M18 addition: kernel of C_A (x) C_B - 1 has dimension sum over mu nu = 1 of dim E_A(mu) dim E_B(nu)
CA = np.diag([1, -1, 1j, -1j])
CB = np.diag([1, -1, -1j, 1j, 1j])
K = np.kron(CA, CB) - np.eye(20)
dimker = 20 - np.linalg.matrix_rank(K)
pred = sum(1 for x in np.diag(CA) for y in np.diag(CB) if abs(x * y - 1) < 1e-12)
print('M18: dim ker', dimker, 'predicted', pred)

# M12b inverse direction: H real (not symmetric), invertible; psi(t) = exp(-iHt/hbar) psi0
Hr = rng.normal(size=(4, 4))
psi0 = rng.normal(size=4) + 1j * rng.normal(size=4)
lam, P = np.linalg.eig(Hr)
def psi(t):
    return P @ np.diag(np.exp(-1j * lam * t / hbar)) @ np.linalg.inv(P) @ psi0
t, h = 0.7, 1e-6
phi = lambda tt: psi(tt) + psi(tt).conj()
dphi = (phi(t + h) - phi(t - h)) / (2 * h)
rec = 0.5 * (phi(t) + 1j * hbar * np.linalg.solve(Hr, dphi))
print('M12b inverse: recovery gives psi(t)', np.allclose(rec, psi(t), atol=1e-6))
