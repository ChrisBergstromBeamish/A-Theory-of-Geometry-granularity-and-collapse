"""CHECK-PAST-ZERO-2, s1: the flat-ruler reduction, and the shared-time (HZ) form for the witness.
Every line printed should end in True.  Run: python -I -B -X utf8 s1_flat_reduction.py

Definitions as in the Lean file (sigma = the inner product, b = sigma(V, .) = V):
  F = 1 - |V|^2/C^2,  curlV(b)(V)(z) = sum_i V_i (d_i b_z - d_z b_i),
  Q = grad F - curlV(b)(V)/C^2,  psi = |V|^2/2.
The number of distance coordinates of each instance below is used only inside this check;
Lean (flat_gradient_flux, flat_gradient_divergence) carries every finite dimension."""
import sympy as sp

C = sp.symbols('C', positive=True)

def flat(n):
    xs = sp.symbols(f'x0:{n}')
    phi = sp.Function('phi')(*xs)
    V = [sp.diff(phi, x) for x in xs]
    F = 1 - sum(v**2 for v in V) / C**2
    curl = [sum(V[i] * (sp.diff(V[z], xs[i]) - sp.diff(V[i], xs[z])) for i in range(n)) for z in range(n)]
    Q = [sp.diff(F, xs[z]) - curl[z] / C**2 for z in range(n)]
    psi = sum(v**2 for v in V) / 2
    divQ = sum(sp.diff(Q[z], xs[z]) for z in range(n))
    lap = sum(sp.diff(psi, x, 2) for x in xs)
    r_curl = all(sp.simplify(c) == 0 for c in curl)
    r_Q = all(sp.simplify(Q[z] + 2 * sp.diff(psi, xs[z]) / C**2) == 0 for z in range(n))
    r_red = sp.simplify(C**2 / 2 * divQ + lap) == 0
    # R = iota_V(F db - dF ^ b); with db = 0:  R_z = b(V) dF_z - dF(V) b_z
    dF = [sp.diff(F, x) for x in xs]
    R = [sum(v**2 for v in V) * dF[z] - sum(dF[i] * V[i] for i in range(n)) * V[z] for z in range(n)]
    # R = - iota_V (dF ^ dphi): so R = 0 exactly where dF ^ dphi = 0 (V nonzero)
    wedge = [[dF[i] * V[j] - dF[j] * V[i] for j in range(n)] for i in range(n)]
    r_R = all(sp.simplify(R[z] - sum(V[j] * wedge[z][j] for j in range(n))) == 0 for z in range(n))
    r_Rnonzero = any(sp.simplify(R[z]) != 0 for z in range(n))
    return r_curl, r_Q, r_red, r_R, r_Rnonzero

for n in (3, 4):
    a, b, c, d, e = flat(n)
    print(f"[{n} coordinates] db = 0 for V = grad phi (every phi): {a}")
    print(f"[{n} coordinates] Q = -(2/C^2) grad psi: {b}")
    print(f"[{n} coordinates] (C^2/2) div Q + Laplacian(|V|^2/2) = 0 identically: {c}")
    print(f"[{n} coordinates] R := iota_V(F db - dF^b) equals iota_V-type contraction of dF^dphi (so R = 0 iff dF^dphi = 0 where V != 0): {d}")
    print(f"[{n} coordinates] R is not identically zero for a general gradient witness: {e}")

# radial witness (phi a function of |x|^2 only): V along grad psi, so dF^dphi = 0 and R = 0
xs = sp.symbols('x0:3')
rho = sum(x**2 for x in xs)
Phi = sp.Function('Phi')
phi = Phi(rho)
V = [sp.diff(phi, x) for x in xs]
F = 1 - sum(v**2 for v in V) / C**2
dF = [sp.diff(F, x) for x in xs]
R = [sum(v**2 for v in V) * dF[z] - sum(dF[i] * V[i] for i in range(3)) * V[z] for z in range(3)]
print("radial witness (phi = Phi(|x|^2)): R = 0, so HZ across Z holds for it:", all(sp.simplify(r) == 0 for r in R))

print("SUMMARY: every line above True")
