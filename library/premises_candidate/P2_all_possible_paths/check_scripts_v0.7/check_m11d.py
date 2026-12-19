# Checks Codex's stronger result on M11c (version 0.7 reply), added to version 0.8 as M11d.
# T_N(j; x) = sum over sign sequences s in {+1,-1}^N with sum j of x^(number of sign changes).
# F_l(x) = T_N(N - 2l; x). Claims: F_1 = 2x + (N-2)x^2; for N >= 4, F_2 - F_1 = (N-3)/2 (4x^3 + (N-4)x^4);
# for N >= 6, F_3 - F_2 = (N-5)/2 (4x^3 + (N-4)x^4) + (N-4)(N-5)/6 (6x^5 + (N-6)x^6);
# the divided difference at s = -2/(N-2), q = N/(N-2)^2 is -16N(N-1)/(N-2)^5;
# distinct x, y with F_l(x) = F_l(y) for all l exist only for N = 3 (y = -2 - x) and N = 4, 5 ((-1 +- i sqrt(N-1))/(N-2)).
import sympy as sp

x, y, Ns = sp.symbols('x y N')

def T_all(N):
    # dynamic programme over (sum, last sign) -> polynomial in x
    if N == 0:
        return {0: sp.Integer(1)}
    st = {(1, 1): sp.Integer(1), (-1, -1): sp.Integer(1)}
    for _ in range(N - 1):
        nx = {}
        for (j, last), p in st.items():
            for s in (1, -1):
                key = (j + s, s)
                nx[key] = sp.expand(nx.get(key, 0) + p * (x if s != last else 1))
        st = nx
    out = {}
    for (j, last), p in st.items():
        out[j] = sp.expand(out.get(j, 0) + p)
    return out

ok = True
for N in range(0, 31):
    T = T_all(N)
    F = lambda l: T.get(N - 2 * l, 0)
    if N >= 2 and sp.expand(F(1) - (2 * x + (N - 2) * x**2)) != 0:
        ok = False; print('F1 wrong', N)
    if N >= 4 and sp.expand(F(2) - F(1) - sp.Rational(N - 3, 2) * (4 * x**3 + (N - 4) * x**4)) != 0:
        ok = False; print('F2-F1 wrong', N)
    if N >= 6 and sp.expand(F(3) - F(2) - sp.Rational(N - 5, 2) * (4 * x**3 + (N - 4) * x**4)
                            - sp.Rational((N - 4) * (N - 5), 6) * (6 * x**5 + (N - 6) * x**6)) != 0:
        ok = False; print('F3-F2 wrong', N)
print('run-length formulas for F_1, F_2 - F_1, F_3 - F_2 hold for N = 0..30:', ok)

s, q = sp.symbols('s q')
dd = 6 * (s**4 - 3 * s**2 * q + q**2) + (Ns - 6) * (s**5 - 4 * s**3 * q + 3 * s * q**2)
val = sp.simplify(dd.subs({s: -2 / (Ns - 2), q: Ns / (Ns - 2)**2}))
print('divided difference at the pair:', sp.factor(val), ' equals -16N(N-1)/(N-2)^5:',
      sp.simplify(val + 16 * Ns * (Ns - 1) / (Ns - 2)**5) == 0)
# divided-difference identities
print('x^2+xy+y^2 = s^2-q etc.:',
      sp.expand((x**3 - y**3) / (x - y) - ((x + y)**2 - x * y)) == 0 or sp.simplify(sp.cancel((x**3 - y**3) / (x - y)) - ((x + y)**2 - x * y)) == 0,
      sp.simplify(sp.cancel((x**5 - y**5) / (x - y)) - ((x + y)**4 - 3 * (x + y)**2 * x * y + (x * y)**2)) == 0,
      sp.simplify(sp.cancel((x**6 - y**6) / (x - y)) - ((x + y)**5 - 4 * (x + y)**3 * x * y + 3 * (x + y) * (x * y)**2)) == 0)

# direct search: all pairs x != y with F_l(x) = F_l(y) for every l, by Groebner basis, N = 0..12
for N in range(0, 13):
    T = T_all(N)
    polys = [sp.cancel((T[j].subs(x, x) - T[j].subs(x, y)) / (x - y)) for j in T if T[j].has(x)]
    if not polys:
        print(N, ': the wave does not depend on tau')
        continue
    G = sp.groebner(polys, x, y, order='lex')
    if list(G) == [1]:
        print(N, ': no pair x != y; the wave fixes tau for every complex tau')
    else:
        sols = sp.solve(list(G), [x, y], dict=True)
        print(N, ': pairs', G.exprs if len(G.exprs) < 3 else G.exprs[:3], '| solutions:', sols)
