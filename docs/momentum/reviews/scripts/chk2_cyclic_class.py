# CHECK-MOM, script 2: the general counterexample class of 3.4 (4) (card M-4b), recomputed
# independently with sympy, every place coordinate and alpha a free symbol, by enumerating every
# option; the toy in exact fractions; what the balance of the amounts allows for N = 3; and whether
# the class survives odds that are positive on every option (C2: every wave nonzero everywhere).
#
# Run: python -I -B -X utf8 chk2_cyclic_class.py

from itertools import product
import sympy as sp
from fractions import Fraction as F

FAIL = []
LOG = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def wedge(u, w):
    d = len(u)
    return [sp.expand(u[i] * w[j] - u[j] * w[i]) for i in range(d) for j in range(i + 1, d)]


def vadd(u, w):
    return [a + b for a, b in zip(u, w)]


def vsub(u, w):
    return [a - b for a, b in zip(u, w)]


def vsc(c, u):
    return [c * a for a in u]


def run_cyclic(N, d, amounts):
    al = sp.Symbol("alpha", positive=True)
    p = [[sp.Symbol(f"p{a}_{i}") for i in range(d)] for a in range(N)]
    O = [sp.Symbol(f"O_{i}") for i in range(d)]
    opts = list(product([0, 1], repeat=N))
    place = {o: [p[(a + o[a]) % N] for a in range(N)] for o in opts}
    P0 = {o: sp.Mul(*[(1 - al) if o[a] else al for a in range(N)]) for o in opts}

    # which options keep every body at its own place: decided on the indices, as places are distinct
    def injective(o):
        idx = [(a + o[a]) % N for a in range(N)]
        return len(set(idx)) == N
    kept = [o for o in opts if injective(o)]
    check(sorted(kept) == [tuple([0] * N), tuple([1] * N)], f"N={N}: kept options are not the two constant ones")
    removed = [o for o in opts if not injective(o)]
    rho = sp.simplify(sum(P0[o] for o in removed))
    check(sp.simplify(rho - (1 - al**N - (1 - al)**N)) == 0, f"N={N}: rho")
    k = rho / (1 - rho)
    Z1 = sum(P0[o] for o in kept)
    P1 = {o: (P0[o] / Z1 if o in kept else 0) for o in opts}
    beta = al**N / (al**N + (1 - al)**N)
    check(sp.simplify(P1[tuple([0] * N)] - beta) == 0, f"N={N}: beta")
    xbar = [[sp.expand(sum(P0[o] * place[o][a][i] for o in opts)) for i in range(d)] for a in range(N)]
    x1 = [[sp.simplify(sum(P1[o] * place[o][a][i] for o in opts)) for i in range(d)] for a in range(N)]
    m = [[sp.simplify(sum(P0[o] * place[o][a][i] for o in removed) / rho) for i in range(d)] for a in range(N)]
    E = amounts
    SE = sum(E)
    for a in range(N):
        Da = vsub(x1[a], xbar[a])
        check(all(sp.simplify(Da[i] - (beta - al) * (p[a][i] - p[(a + 1) % N][i])) == 0 for i in range(d)),
              f"N={N}: shift of body {a}")
        check(all(sp.simplify(Da[i] + k * (m[a][i] - xbar[a][i])) == 0 for i in range(d)),
              f"N={N}: M-2 form for body {a}")
    b = [sum(E[a] * (p[(a + 1) % N][i] - p[a][i]) for a in range(N)) for i in range(d)]
    X0 = [sum(E[a] * xbar[a][i] for a in range(N)) / SE for i in range(d)]
    X1 = [sum(E[a] * x1[a][i] for a in range(N)) / SE for i in range(d)]
    XR = [sum(E[a] * m[a][i] for a in range(N)) / SE for i in range(d)]
    # without the balance: (sum E)(X1 - X0) = -(beta - alpha) b
    check(all(sp.simplify(SE * (X1[i] - X0[i]) + (beta - al) * b[i]) == 0 for i in range(d)),
          f"N={N}: centre identity without balance")
    M = None
    for a in range(N):
        t = [E[a] * c for c in wedge(vsub(xbar[a], O), vsub(x1[a], xbar[a]))]
        M = t if M is None else vadd(M, t)
    poly = None
    for a in range(N):
        t = [E[a] * c for c in wedge(p[a], p[(a + 1) % N])]
        poly = t if poly is None else vadd(poly, t)
    bO = wedge(b, O)
    check(all(sp.simplify(M[j] + (beta - al) * (poly[j] + bO[j])) == 0 for j in range(len(M))),
          f"N={N}, d={d}: moment identity without balance")
    # the identity of 3.4 (1) on this class
    S = None
    for a in range(N):
        t = [E[a] * c for c in wedge(vsub(xbar[a], X0), vsub(m[a], X0))]
        S = t if S is None else vadd(S, t)
    rhs = vadd(S, [SE * c for c in wedge(vsub(X0, O), vsub(XR, X0))])
    check(all(sp.simplify(M[j] + k * rhs[j]) == 0 for j in range(len(M))), f"N={N}, d={d}: 3.4 (1) on the class")
    # beta - alpha formula and its zero
    ba = sp.simplify(beta - al - al * (1 - al) * (al**(N - 1) - (1 - al)**(N - 1)) / (al**N + (1 - al)**N))
    check(ba == 0, f"N={N}: beta - alpha formula")
    sols = sp.solve(sp.Eq(al**(N - 1), (1 - al)**(N - 1)), al)
    real01 = [s for s in sols if s.is_real and 0 < s < 1]
    check(real01 == [sp.Rational(1, 2)], f"N={N}: beta = alpha only at 1/2, got {real01}")
    return dict(al=al, p=p, O=O, X0=X0, X1=X1, XR=XR, M=M, poly=poly, b=b, S=S, k=k, beta=beta)


# equal amounts: the balance holds (the edges telescope)
for N, d in [(3, 2), (4, 2), (5, 2), (6, 2), (3, 3), (4, 3)]:
    r = run_cyclic(N, d, [sp.Integer(1)] * N)
    check(all(sp.simplify(c) == 0 for c in r["b"]), f"N={N}: equal amounts do not balance")
    check(all(sp.simplify(r["X1"][i] - r["X0"][i]) == 0 for i in range(d)), f"N={N}, d={d}: centre moves")
    check(all(sp.simplify(r["XR"][i] - r["X0"][i]) == 0 for i in range(d)), f"N={N}, d={d}: X_R != X0")
    check(all(sp.simplify(r["M"][j] + (r["beta"] - r["al"]) * r["poly"][j]) == 0 for j in range(len(r["M"]))),
          f"N={N}, d={d}: moment not -(beta-alpha) * polygon sum")
    LOG.append(f"cyclic class, equal amounts, N={N}, d={d}: kept = 2 constant options; X1 = X_R = X0; "
               f"M(O) = -(beta - alpha) sum p_a ^ p_(a+1) for every O (all symbols free)")

# free amounts for N = 3, 4 in d = 2 (the two identities without the balance)
for N in (3, 4):
    Es = [sp.Symbol(f"E{a}", positive=True) for a in range(N)]
    run_cyclic(N, 2, Es)
    LOG.append(f"cyclic class, free amounts, N={N}, d=2: both identities without the balance hold")

# what the balance allows for N = 3 in a plane, three places not on one line: only equal amounts
E0, E1, E2 = sp.symbols("E0 E1 E2", positive=True)
p0 = sp.Matrix([0, 0])
u1, u2, v1, v2 = sp.symbols("u1 u2 v1 v2")
p1 = sp.Matrix([u1, u2])
p2 = sp.Matrix([v1, v2])
bal = E0 * (p1 - p0) + E1 * (p2 - p1) + E2 * (p0 - p2)
sol = sp.solve([bal[0], bal[1]], [E1, E2], dict=True)
det = sp.simplify(u1 * v2 - u2 * v1)
ok_equal = len(sol) == 1 and sp.simplify(sol[0][E1] - E0) == 0 and sp.simplify(sol[0][E2] - E0) == 0
check(ok_equal, "N = 3: the balance does not force equal amounts for places in general position")
LOG.append(f"N = 3, d = 2, places not on one line (det {det} != 0): the balance gives E1 = E2 = E0 only: {sol}")

# the toy, exact fractions (independent of sympy)
def toy():
    al = F(1, 3)
    p = [(F(0), F(0), F(0)), (F(1), F(0), F(0)), (F(0), F(1), F(0))]
    N = 3
    opts = list(product([0, 1], repeat=N))
    P0 = {}
    for o in opts:
        v = F(1)
        for a in range(N):
            v *= (1 - al) if o[a] else al
        P0[o] = v
    place = {o: [p[(a + o[a]) % N] for a in range(N)] for o in opts}
    kept = [o for o in opts if len({(a + o[a]) % N for a in range(N)}) == N]
    removed = [o for o in opts if o not in kept]
    rho = sum(P0[o] for o in removed)
    k = rho / (1 - rho)
    Z1 = sum(P0[o] for o in kept)
    P1 = {o: (P0[o] / Z1 if o in kept else F(0)) for o in opts}

    def mean(P, a, sel=None):
        sel = opts if sel is None else sel
        return tuple(sum(P[o] * place[o][a][i] for o in sel) for i in range(3))
    xbar = [mean(P0, a) for a in range(N)]
    x1 = [mean(P1, a) for a in range(N)]
    m = [tuple(c / rho for c in mean(P0, a, removed)) for a in range(N)]
    X0 = tuple(sum(xbar[a][i] for a in range(N)) / 3 for i in range(3))
    XR = tuple(sum(m[a][i] for a in range(N)) / 3 for i in range(3))
    X1 = tuple(sum(x1[a][i] for a in range(N)) / 3 for i in range(3))

    def cross(u, w):
        return (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
    S = [F(0)] * 3
    for a in range(N):
        c = cross(tuple(xbar[a][i] - X0[i] for i in range(3)), tuple(m[a][i] - X0[i] for i in range(3)))
        S = [S[i] + c[i] for i in range(3)]
    Ms = []
    for O in [(F(0), F(0), F(0)), X0, (F(5), F(-2), F(7)), (F(-1, 2), F(3), F(-4, 9)), (F(11, 3), F(1, 5), F(-8))]:
        M = [F(0)] * 3
        for a in range(N):
            c = cross(tuple(xbar[a][i] - O[i] for i in range(3)), tuple(x1[a][i] - xbar[a][i] for i in range(3)))
            M = [M[i] + c[i] for i in range(3)]
        Ms.append(tuple(M))
    return dict(kept=kept, rho=rho, k=k, beta=P1[(0, 0, 0)], xbar=xbar, x1=x1, X0=X0, XR=XR, X1=X1, S=tuple(S), Ms=Ms)


t = toy()
check(sorted(t["kept"]) == [(0, 0, 0), (1, 1, 1)], "toy: kept options")
check(t["rho"] == F(2, 3) and t["k"] == 2 and t["beta"] == F(1, 9), "toy: rho, k, beta")
check(t["xbar"] == [(F(2, 3), 0, 0), (F(1, 3), F(2, 3), 0), (0, F(1, 3), 0)], "toy: centres before")
check(t["x1"] == [(F(8, 9), 0, 0), (F(1, 9), F(8, 9), 0), (0, F(1, 9), 0)], "toy: centres after")
check(t["X0"] == t["XR"] == t["X1"] == (F(1, 3), F(1, 3), 0), "toy: centre of energy")
check(t["S"] == (0, 0, F(-1, 9)), "toy: S")
check(all(M == (0, 0, F(2, 9)) for M in t["Ms"]), "toy: moment (0, 0, 2/9) about every point checked")
LOG.append(f"toy: rho = {t['rho']}, k = {t['k']}, beta = {t['beta']}, X0 = X_R = X1 = (1/3, 1/3, 0), "
           f"S = (0, 0, -1/9), moment (0, 0, 2/9) at 5 points")


# ---------------------------------------------------------------- full support (C2)
# Mix the cyclic member (extended by zero to every placement of the N bodies on the N places) with
# the uniform odds U on all N^N placements: P_eps = (1 - eps) P_c + eps U, positive on EVERY option
# for 0 < eps < 1. Equal amounts. Claim: X_R = X0 for every eps, and
# S(eps) = (1 - eps)^2 rho_c / ((1 - eps) rho_c + eps rho_U) * S_c, so S(eps) != 0.
def full_support(N, d, alpha, eps, pts):
    opts = list(product(range(N), repeat=N))          # body a at place pts[o[a]]
    def P_c(o):
        v = F(1)
        for a in range(N):
            if o[a] == a:
                v *= alpha
            elif o[a] == (a + 1) % N:
                v *= 1 - alpha
            else:
                return F(0)
        return v
    U = F(1, N**N)
    P = {o: (1 - eps) * P_c(o) + eps * U for o in opts}
    check(all(P[o] > 0 for o in opts), "full support: some option has zero odds")
    check(sum(P.values()) == 1, "full support: odds do not sum to 1")
    removed = [o for o in opts if len(set(o)) < N]
    rho = sum(P[o] for o in removed)
    rho_c = sum(P_c(o) for o in removed)
    rho_U = F(len(removed), N**N)
    def mean_body(a, sel):
        return tuple(sum(P[o] * pts[o[a]][i] for o in sel) for i in range(d))
    xbar = [mean_body(a, opts) for a in range(N)]
    m = [tuple(c / rho for c in mean_body(a, removed)) for a in range(N)]
    X0 = tuple(sum(xbar[a][i] for a in range(N)) / N for i in range(d))
    XR = tuple(sum(m[a][i] for a in range(N)) / N for i in range(d))
    check(X0 == XR, f"full support N={N}: X_R != X0")
    def wedge2(u, w):
        return tuple(u[i] * w[j] - u[j] * w[i] for i in range(d) for j in range(i + 1, d))
    S = None
    for a in range(N):
        c = wedge2(tuple(xbar[a][i] - X0[i] for i in range(d)), tuple(m[a][i] - X0[i] for i in range(d)))
        S = c if S is None else tuple(x + y for x, y in zip(S, c))
    # the cyclic member's own S (eps = 0)
    Pc = {o: P_c(o) for o in opts}
    xbar_c = [tuple(sum(Pc[o] * pts[o[a]][i] for o in opts) for i in range(d)) for a in range(N)]
    m_c = [tuple(sum(Pc[o] * pts[o[a]][i] for o in removed) / rho_c for i in range(d)) for a in range(N)]
    X0c = tuple(sum(xbar_c[a][i] for a in range(N)) / N for i in range(d))
    Sc = None
    for a in range(N):
        c = wedge2(tuple(xbar_c[a][i] - X0c[i] for i in range(d)), tuple(m_c[a][i] - X0c[i] for i in range(d)))
        Sc = c if Sc is None else tuple(x + y for x, y in zip(Sc, c))
    factor = (1 - eps)**2 * rho_c / ((1 - eps) * rho_c + eps * rho_U)
    check(S == tuple(factor * c for c in Sc), f"full support N={N}: S(eps) formula")
    check(any(c != 0 for c in S), f"full support N={N}: S = 0")
    # the moment of the shifts about two points, from the filtered odds directly
    kept = [o for o in opts if o not in removed]
    Z1 = sum(P[o] for o in kept)
    x1 = [tuple(sum(P[o] * pts[o[a]][i] for o in kept) / Z1 for i in range(d)) for a in range(N)]
    X1 = tuple(sum(x1[a][i] for a in range(N)) / N for i in range(d))
    check(X1 == X0, f"full support N={N}: centre moves")
    for O in [tuple(F(0) for _ in range(d)), tuple(F(7, 3) * (i + 1) for i in range(d))]:
        M = None
        for a in range(N):
            c = wedge2(tuple(xbar[a][i] - O[i] for i in range(d)), tuple(x1[a][i] - xbar[a][i] for i in range(d)))
            M = c if M is None else tuple(x + y for x, y in zip(M, c))
        k = rho / (1 - rho)
        check(M == tuple(-k * c for c in S), f"full support N={N}: M != -k S")
        check(any(c != 0 for c in M), f"full support N={N}: moment zero")
    return S, rho


for N, pts in [(3, [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]),
               (4, [(F(0), F(0)), (F(2), F(0)), (F(3), F(2)), (F(-1), F(1))]),
               (5, [(F(0), F(0)), (F(2), F(0)), (F(3), F(2)), (F(1), F(3)), (F(-1), F(1))])]:
    for alpha, eps in [(F(1, 3), F(1, 10)), (F(1, 5), F(1, 2)), (F(3, 4), F(9, 10))]:
        S, rho = full_support(N, 2, alpha, eps, pts)
        LOG.append(f"full support (all {N}^{N} placements positive), N={N}, alpha={alpha}, eps={eps}: "
                   f"X1 = X_R = X0, S = {tuple(str(c) for c in S)}, moment = -k S != 0")

print("CHECK-MOM script 2: the counterexample class of 3.4 (4)")
for line in LOG:
    print("  " + line)
if FAIL:
    print("FAILURES:", len(FAIL))
    for f_ in FAIL[:30]:
        print("  ", f_)
else:
    print("ALL CHECKS PASS")
