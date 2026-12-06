"""DERIVE-INERTIA-A1: exact checks (sympy) of the substitution and the readings at rate f.

Run: python -I -B -X utf8 -u a1_checks.py
Every identity is checked symbolically with general symbols: a general symmetric positive-definite
rulers matrix h (entries free symbols) in n = 2, 3 and 4 distance coordinates, general f > 0, C > 0,
E0 of any sign, a general velocity V. Numbers appear only in test lines, each marked TEST.
"""
import sympy as sp

results = []


def check(name, cond):
    ok = bool(cond)
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name)


f, C = sp.symbols('f C', positive=True)
E0 = sp.symbols('E0', real=True)


def sym_h(n):
    h = sp.zeros(n, n)
    for i in range(n):
        for j in range(i, n):
            s = sp.Symbol(f'h{i}{j}', real=True)
            h[i, j] = s
            h[j, i] = s
    return h


for n in (2, 3, 4):
    h = sym_h(n)
    V = sp.Matrix(sp.symbols(' '.join(f'V{i}' for i in range(n)), real=True))
    hVV = (V.T * h * V)[0, 0]
    # GEO-I-3's clock
    k = sp.sqrt(f**2 - hVV / C**2)
    # the platform's reading of the velocity: u = V / f on the rods h; |u|^2 = h(V,V)/f^2
    u = V / f
    uu = sp.simplify((u.T * h * u)[0, 0])
    check(f'S1 n={n}: |u|^2 = h(V,V)/f^2', sp.simplify(uu - hVV / f**2) == 0)
    gam = 1 / sp.sqrt(1 - uu / C**2)
    # S2: M-4's f/gamma(u) squared equals k^2 (both positive below C)
    check(f'S2 n={n}: (f/gamma(u))^2 = k^2', sp.simplify((f / gam)**2 - k**2) == 0)
    # the action route: K(V) = E0 k(V), P_i = -dK/dV^i, H_A = K - P.V
    P = sp.Matrix([-sp.diff(E0 * k, Vi) for Vi in V])
    check(f'R0 n={n}: P_i = E0 h_ij V^j / (C^2 k)',
          sp.simplify(P - E0 * (h * V) / (C**2 * k)) == sp.zeros(n, 1))
    HA = sp.simplify(E0 * k + (P.T * V)[0, 0])
    # GEO-I-3: H_A = P_i V^i + k E0 (the sign of P as GEO-I-3 writes it: P = -dL, L = -E0 k)
    check(f'R1 n={n}: H_A = E0 f^2 / k', sp.simplify(HA - E0 * f**2 / k) == 0)
    # H_A = f * gamma * E0, with k = f/gamma: check via squares times positivity of k
    check(f'R2 n={n}: H_A^2 = (f gamma E0)^2', sp.simplify(HA**2 - (f * gam * E0)**2) == 0)
    # GEO.centre's form f sqrt(E0^2 + C^2 h^{ij} P_i P_j)
    hinv = h.inv()
    hPP = sp.simplify((P.T * hinv * P)[0, 0])
    check(f'R3 n={n}: H_A^2 = f^2 (E0^2 + C^2 h^ij P_i P_j)',
          sp.simplify(HA**2 - f**2 * (E0**2 + C**2 * hPP)) == 0)
    # the momentum as the platform reads it: p = gamma E0 u / C^2; P_i = h_ij p^j
    p = gam * E0 * u / C**2
    diffP = sp.simplify((P - h * p).applyfunc(lambda z: sp.simplify(z * k)))
    # compare P and h p with k written as f/gamma: square-free form via substitution k -> f/gam
    Pk = E0 * (h * V) / (C**2 * (f / gam))
    check(f'R4 n={n}: P_i = h_ij p^j with k = f/gamma(u)', sp.simplify(Pk - h * p) == sp.zeros(n, 1))
    # the coefficient at rest: dP_i/dV^j at V = 0 is E0 h_ij / (C^2 f) in A's coordinate velocity
    J = P.jacobian(V).subs({Vi: 0 for Vi in V})
    check(f'R5 n={n}: dP/dV at V=0 = E0 h/(C^2 f)', sp.simplify(J - E0 * h / (C**2 * f)) == sp.zeros(n, n))
    # ... and E0 h / C^2 in the platform's velocity reading u = V/f (dV = f du)
    check(f'R6 n={n}: dP/du at u=0 = E0 h/C^2', sp.simplify(J * f - E0 * h / C**2) == sp.zeros(n, n))
    # OWN-1's path rate on the block diag(f^2, -h/C^2) (the clock metric of the still class divided by
    # -C^2) with the tangent (1, V): clockSquare = f^2 - h(V,V)/C^2 = k^2
    G = sp.zeros(n + 1, n + 1)
    G[0, 0] = f**2
    for i in range(n):
        for j in range(n):
            G[i + 1, j + 1] = -h[i, j] / C**2
    T = sp.Matrix([1] + list(V))
    cs = sp.expand((T.T * G * T)[0, 0])
    check(f'B1 n={n}: clockSquare(diag(f^2,-h/C^2),(1,V)) = k^2', sp.simplify(cs - k**2) == 0)
    # A line element with a term joining the time and a place (CIRC_I_GENERAL Part J), b_i = g_ti:
    # -C^2 dtau^2 = -C^2 f^2 dt^2 + 2 b.V dt^2 + h(V,V) dt^2  =>  (dtau/dt)^2 = f^2 - 2 b.V/C^2 - h(V,V)/C^2
    b = sp.Matrix(sp.symbols(' '.join(f'b{i}' for i in range(n)), real=True))
    bV = (b.T * V)[0, 0]
    kJ2 = f**2 - 2 * bV / C**2 - hVV / C**2
    check(f'J1 n={n}: k^2 - (clock with joining term)^2 = 2 b.V/C^2 (zero exactly when b.V = 0)',
          sp.simplify(k**2 - kJ2 - 2 * bV / C**2) == 0)

# T-1: the transport of every reading, for a general function K of the platform's velocity reading
n = 3
X = sp.Matrix(sp.symbols('X0 X1 X2', real=True))
Kf = sp.Function('K')
KA = f * Kf(*(X / f))
PA = sp.Matrix([sp.diff(KA, Xi) for Xi in X])
U = sp.symbols('U0 U1 U2', real=True)
Pplat = sp.Matrix([sp.diff(Kf(*U), Ui) for Ui in U])
Pplat_at = Pplat.subs({U[i]: X[i] / f for i in range(n)})
check('T1a: dK_A/dX at X = dK/du at u = X/f (momentum unchanged)', sp.simplify(PA - Pplat_at) == sp.zeros(n, 1))
HA_T = sp.simplify(KA - (PA.T * X)[0, 0])
Hplat = Kf(*U) - (Pplat.T * sp.Matrix(U))[0, 0]
Hplat_at = Hplat.subs({U[i]: X[i] / f for i in range(n)})
check('T1b: K_A - dK_A(X)(X) = f (K - dK(u)(u)) (energy times f)', sp.simplify(HA_T - f * Hplat_at) == 0)
# second derivatives: the inertia tensor in A's coordinate velocity is (1/f) times the platform's
# The second derivatives of an undefined function come out of sympy as two different Subs forms of
# one quantity (Derivative(K(_X0/f, _xi_2, X2/f), _xi_2, _X0/f) at _xi_2 = X1/f against
# Derivative(K(U0, U1, X2/f), U0, U1) at (X0/f, X1/f)), which simplify cannot match. So T1c is checked
# on a general cubic: the identities T1a to T1c at a point X involve only K, dK and d2K at u = X/f, and
# for every K of class C2 a quadratic with the same 2-jet at u exists; a cubic with every coefficient a
# free symbol therefore checks them for every K of class C2 (not a sample).
import itertools
mons = [m for d in range(4) for m in itertools.combinations_with_replacement(range(n), d)]
coef = sp.symbols(' '.join(f'a{i}' for i in range(len(mons))), real=True)


def cubic(vars_):
    return sum(c * sp.Mul(*[vars_[i] for i in m]) for c, m in zip(coef, mons))


Ku = cubic(U)
KAc = f * cubic(list(X / f))
PAc = sp.Matrix([sp.diff(KAc, Xi) for Xi in X])
Pu = sp.Matrix([sp.diff(Ku, Ui) for Ui in U]).subs({U[i]: X[i] / f for i in range(n)})
check('T1a(cubic): momentum unchanged', sp.simplify(PAc - Pu) == sp.zeros(n, 1))
HAc = sp.expand(KAc - (PAc.T * X)[0, 0])
Hu = (Ku - (sp.Matrix([sp.diff(Ku, Ui) for Ui in U]).T * sp.Matrix(U))[0, 0]).subs(
    {U[i]: X[i] / f for i in range(n)})
check('T1b(cubic): energy times f', sp.simplify(HAc - f * Hu) == 0)
HessAc = sp.Matrix([[sp.diff(KAc, Xi, Xj) for Xj in X] for Xi in X])
Hessu = sp.Matrix([[sp.diff(Ku, Ui, Uj) for Uj in U] for Ui in U]).subs({U[i]: X[i] / f for i in range(n)})
check('T1c(cubic): inertia tensor over f', sp.simplify(HessAc - Hessu / f) == sp.zeros(n, n))

# T-2: geoClock = f q(V/f) as expressions
Vs = sp.symbols('v', nonnegative=True)  # |V| on the rods
check('T2: sqrt(f^2 - v^2/C^2) = f sqrt(1 - (v/f)^2/C^2)',
      sp.simplify(sp.sqrt(f**2 - Vs**2 / C**2) - f * sp.sqrt(1 - (Vs / f)**2 / C**2)) == 0)

# A1-W TEST (the check of the frozen definitions, its C3): one place, a whole on the platform and
# a whole moving at 3C/5: gamma = 5/4 exactly, clocks f and 4f/5.
g35 = 1 / sp.sqrt(1 - sp.Rational(3, 5)**2)
check('TEST W: gamma(3C/5) = 5/4 exactly', sp.simplify(g35 - sp.Rational(5, 4)) == 0)
check('TEST W: clocks f and 4f/5 differ by f/5', sp.simplify(f - f / g35 - f / 5) == 0)

nf = sum(1 for _, ok in results if not ok)
print(f'{len(results)} checks, {len(results) - nf} PASS, {nf} FAIL')
print('ALL CHECKS PASS' if nf == 0 else 'SOME CHECKS FAIL')
