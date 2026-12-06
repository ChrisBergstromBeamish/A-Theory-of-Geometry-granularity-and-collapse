"""CHECK-PAST-ZERO-1, script c3: the two readings of the amount (two_readings, reading_limits,
native_clock) and which time each uses.

(a) two_readings: gamma = 1/sqrt(1 - u^2/C^2), e = gamma f, F = 1 - u^2/C^2, N = M/e:
    f/gamma = e F; f/gamma * m = M  <=>  m = N/F; conjunct 3 (1*m = N <=> m = N) is true for every
    m and N whatever F, gamma, f are (it uses none of them); conjunct 4: dT + u.(dT u)/(C^2 F) = dT/F.
(b) Along a member of the family (dx = V dT): the platforms' time of the split advances
    dt_s = dT + sigma(V,dx)/(C^2 F) = dT/F, and A's time dt_A = dt_s/e_C (BEYOND T4.1), so
    d tau/dt_A = e_C F with d tau = dT; and at a fixed place dT = dt_s = e_C dt_A.
(c) native_clock: properStep on the member's tangent (dx = t V, dT = t) is t: the line element
    -C^2 dT^2 + sigma(dx - V dT, dx - V dT) gives d tau = dT for every sigma and V.
(d) reading_limits: N/F -> +oo as F -> 0+ (N > 0); N/F < 0 for F < 0; gamma^2 F = 1 has no real
    gamma for F <= 0; 0*m = N has no solution for N > 0.
Run: python -I -B -X utf8 c3_readings.py
"""
import sympy as sp

results = []


def rec(name, ok):
    results.append((name, bool(ok)))
    print(f"{name}: {bool(ok)}")


C, f, M, uu = sp.symbols("C f M u", positive=True)
m, N_ = sp.symbols("m N")
gam = 1 / sp.sqrt(1 - uu**2 / C**2)
e = gam * f
F = 1 - uu**2 / C**2
N = M / e
rec("(a1) f/gamma = e F (u < C)", sp.simplify((f / gam - e * F).subs(uu, C * sp.Rational(3, 7))) == 0 and
    sp.simplify(sp.expand(sp.simplify(f / gam - e * F))) == 0)
sol = sp.solve(sp.Eq(f / gam * m, M), m)[0]
rec("(a2) f/gamma * m = M  <=>  m = N/F", sp.simplify(sol - N / F) == 0)
rec("(a3) conjunct 3, 1*m = N <=> m = N, contains no gamma, f, F, u or C: a tautology",
    sp.Eq(1 * m, N_).free_symbols == {m, N_})
dT = sp.symbols("dT")
rec("(a4) dT + u.(dT u)/(C^2 F) = dT/F", sp.simplify(dT + uu * (dT * uu) / (C**2 * F) - dT / F) == 0)

# (b) the member's clock against the platforms' time and A's time, general sigma and V (3 labels)
s11, s12, s13, s22, s23, s33 = sp.symbols("s11 s12 s13 s22 s23 s33")
S = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
V = sp.Matrix(sp.symbols("V1:4"))
eC = sp.symbols("e_C", positive=True)
Fg = 1 - (V.T * S * V)[0] / C**2
dx = V * dT
dts = dT + (V.T * S * dx)[0] / (C**2 * Fg)
rec("(b1) along a member dt_s = dT/F (every sigma, V)", sp.simplify(dts - dT / Fg) == 0)
dtA = dts / eC
rec("(b2) along a member d tau/dt_A = e_C F (d tau = dT)", sp.simplify(dT / dtA - eC * Fg) == 0)
# at a fixed place dx = 0: dt_s = dT (the split's formula with dx = 0), and dt_A = dt_s/e_C
dx0 = sp.zeros(3, 1)
dts0 = dT + (V.T * S * dx0)[0] / (C**2 * Fg)
rec("(b3) at a fixed place dT = dt_s = e_C dt_A (T runs at e_C times A's time there)",
    sp.simplify(dts0 - dT) == 0 and sp.simplify(dT / (dts0 / eC) - eC) == 0)

# (c) native_clock
tt = sp.symbols("t", nonnegative=True)
dxm = tt * V
step2 = (C**2 * tt**2 - ((dxm - tt * V).T * S * (dxm - tt * V))[0]) / C**2
rec("(c) properStep on the member's tangent: sqrt(...) = t (every sigma, V, t >= 0)",
    sp.simplify(sp.sqrt(step2) - tt) == 0)

# (d) limits
Fv = sp.symbols("F", real=True)
Np = sp.symbols("Np", positive=True)
rec("(d1) N/F -> +oo as F -> 0+", sp.limit(Np / Fv, Fv, 0, dir="+") == sp.oo)
rec("(d2) N/F < 0 for F < 0", sp.ask(sp.Q.negative(Np / Fv), sp.Q.negative(Fv)) is True)
g = sp.symbols("g", real=True)
rec("(d3) gamma^2 F = 1 has no real gamma for F = -1/4 and F = 0", sp.solve(sp.Eq(g**2 * sp.Rational(-1, 4), 1), g, domain=sp.S.Reals) == []
    and sp.solve(sp.Eq(g**2 * 0, 1), g) == [])
print("SUMMARY all True:", all(r for _, r in results))
