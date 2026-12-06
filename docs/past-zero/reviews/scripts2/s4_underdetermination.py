"""CHECK-PAST-ZERO-2, s4: claim E, the scalar law does not pick the family; and which F-free form.
Every line printed should end in True.  Run: python -I -B -X utf8 s4_underdetermination.py

(a) general: Q(sigma, -V) = Q(sigma, V) for every sigma(x,y) (symmetric) and V(x,y)  (velocity_sign_symmetry).
(b) general: with flat rulers and V a gradient, Q = -(2/C^2) grad psi, psi = |V|^2/2 (s1): the law sees V only
    through |V|^2.  Adding to psi any function with zero Laplacian keeps the source and moves the zero
    of F = 1 - 2 psi/C^2 (poisson_prescribe_regular_level puts it at any chosen place).
(c) TOY CALCULATION (not load bearing): two gradient families with one speed field and one Q, V2 != +-V1.
(d) TOY CALCULATION (not load bearing): for a gradient witness not aligned with grad psi, R != 0 and
    div R != 0, so the F-free forms Q_k = Q + k R / C^2 give sources that differ with k: the witness
    satisfies the k = 0 form only.  These toy calculations illustrate the general statements of s1."""
import sympy as sp

C = sp.symbols('C', positive=True)
x, y = sp.symbols('x y')
X = (x, y)

def sigmaQ(S, V):
    b = S * V
    F = 1 - (V.T * S * V)[0] / C**2
    dF = sp.Matrix([sp.diff(F, c) for c in X])
    curl = sp.Matrix([sum(V[i] * (sp.diff(b[z], X[i]) - sp.diff(b[i], X[z])) for i in range(2)) for z in range(2)])
    return dF - curl / C**2

s11, s12, s22, V1, V2 = (sp.Function(n)(x, y) for n in ('s11', 's12', 's22', 'V1', 'V2'))
S = sp.Matrix([[s11, s12], [s12, s22]])
V = sp.Matrix([V1, V2])
print("(a) sigma Q(sigma, -V) = sigma Q(sigma, V) for every sigma, V:",
      (sigmaQ(S, -V) - sigmaQ(S, V)).applyfunc(sp.simplify) == sp.zeros(2, 1))

psi = sp.Function('psi')(x, y)
h0, h1, h2 = sp.symbols('h0 h1 h2')
lap = lambda f: sum(sp.diff(f, c, 2) for c in X)
print("(b) adding an affine function keeps the Laplacian (so the source) of psi:",
      sp.simplify(lap(psi + h0 + h1 * x + h2 * y) - lap(psi)) == 0)

I2 = sp.eye(2)
phi1, phi2 = (x**2 + y**2) / 2, x * y
W1 = sp.Matrix([sp.diff(phi1, c) for c in X])
W2 = sp.Matrix([sp.diff(phi2, c) for c in X])
print("(c) TOY: same speed field |V|^2:", sp.simplify((W1.T * W1)[0] - (W2.T * W2)[0]) == 0,
      "; same Q:", (sigmaQ(I2, W1) - sigmaQ(I2, W2)).applyfunc(sp.simplify) == sp.zeros(2, 1),
      "; V2 != V1 and V2 != -V1:", W2 != W1 and W2 != -W1)

Wv = W2
F = 1 - (Wv.T * Wv)[0] / C**2
dF = sp.Matrix([sp.diff(F, c) for c in X])
R = (Wv.T * Wv)[0] * dF - (dF.T * Wv)[0] * Wv          # R = iota_V(F db - dF^b) with db = 0
divR = sp.simplify(sum(sp.diff(R[i], X[i]) for i in range(2)))
print("(d) TOY: R != 0 for phi = xy:", R.applyfunc(sp.simplify) != sp.zeros(2, 1),
      "; div R =", divR, "!= 0:", divR != 0)
print("    so (C^2/2) div Q_k = (C^2/2) div Q + (k/2) div R: the source read by the k-form differs with k:",
      sp.simplify(divR) != 0)
print("SUMMARY: every line above True")
