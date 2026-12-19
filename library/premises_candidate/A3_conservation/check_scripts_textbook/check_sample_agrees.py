# Second check of Codex's textbook comparison of conservation (A3), 18 December 2026.
# Exact spot checks (Python fractions) of the identities behind the sampled AGREES verdicts
# and the special cases. Run: python -I -B -X utf8 check_sample_agrees.py
from fractions import Fraction as Fr
import itertools
import random

random.seed(181226)

def rnd(a=-9, b=9):
    return Fr(random.randint(a, b), random.randint(1, 9))

def wedge(u, w):
    # entries (u ^ w)_ij = u_i w_j - u_j w_i, i < j
    d = len(u)
    return tuple(u[i]*w[j] - u[j]*w[i] for i in range(d) for j in range(i + 1, d))

def add(*vs):
    return tuple(sum(c) for c in zip(*vs))

def sc(s, u):
    return tuple(s*a for a in u)

def sub(u, w):
    return tuple(a - b for a, b in zip(u, w))

# ---- N12a (Codex: 1^T S^T v = (S1)^T v = 1^T v) ----
ok = True
for _ in range(100):
    ne, nt = random.randint(1, 5), random.randint(1, 5)
    S = []
    for e in range(ne):
        row = [rnd() for _ in range(nt - 1)]
        row.append(1 - sum(row))     # shares of entry e add to one (signed allowed)
        S.append(row)
    v = [rnd() for _ in range(ne)]
    pieces = [sum(S[e][j]*v[e] for e in range(ne)) for j in range(nt)]
    ok &= sum(pieces) == sum(v)
print("N12a: total over pieces equals the total, 100 random signed share tables:", ok)

# ---- N22b, N22c (two bodies, product odds, diagonal removed) ----
ok_b = ok_c = True
for _ in range(60):
    n = random.randint(2, 4)
    xs = [(rnd(), rnd(), rnd()) for _ in range(n)]
    pa = [Fr(random.randint(1, 9)) for _ in range(n)]; sa = sum(pa); pa = [p/sa for p in pa]
    pb = [Fr(random.randint(1, 9)) for _ in range(n)]; sb = sum(pb); pb = [p/sb for p in pb]
    rho = sum(pa[i]*pb[i] for i in range(n))
    if not (0 < rho < 1):
        continue
    k = rho/(1 - rho)
    xov = sc(1/rho, add(*[sc(pa[i]*pb[i], xs[i]) for i in range(n)]))
    xA = add(*[sc(pa[i], xs[i]) for i in range(n)]); xB = add(*[sc(pb[j], xs[j]) for j in range(n)])
    Z = 1 - rho
    xA1 = sc(1/Z, add(*[sc(pa[i]*pb[j], xs[i]) for i in range(n) for j in range(n) if i != j]))
    xB1 = sc(1/Z, add(*[sc(pa[i]*pb[j], xs[j]) for i in range(n) for j in range(n) if i != j]))
    ok_b &= xA1 == sub(xA, sc(k, sub(xov, xA))) and xB1 == sub(xB, sc(k, sub(xov, xB)))
    EA, EB = Fr(random.randint(1, 9)), Fr(random.randint(1, 9))
    X0 = sc(1/(EA + EB), add(sc(EA, xA), sc(EB, xB)))
    X1 = sc(1/(EA + EB), add(sc(EA, xA1), sc(EB, xB1)))
    ok_c &= sub(X1, X0) == sc(-k, sub(xov, X0))
    O = (rnd(), rnd(), rnd())
    M = add(wedge(sc(EA, sub(xA, O)), sub(xA1, xA)), wedge(sc(EB, sub(xB, O)), sub(xB1, xB)))
    ok_c &= M == sc(-k*(EA + EB), wedge(sub(X0, O), sub(xov, O)))
print("N22b shifts, 60 random cases:", ok_b)
print("N22c centre and moment formulas, 60 random cases:", ok_c)

# ---- N27b, N27c, N28a (N bodies, any joint odds, 0/1 filter), d = 3 ----
ok27b = ok27c = True
for _ in range(60):
    N = random.randint(1, 4); nopt = random.randint(2, 5)
    P0 = [Fr(random.randint(1, 9)) for _ in range(nopt)]; s = sum(P0); P0 = [p/s for p in P0]
    R = set(random.sample(range(nopt), random.randint(1, nopt - 1)))
    rho = sum(P0[o] for o in R); k = rho/(1 - rho)
    xo = [[(rnd(), rnd(), rnd()) for _ in range(N)] for _ in range(nopt)]
    E = [Fr(random.randint(1, 9)) for _ in range(N)]; W = sum(E)
    xbar = [add(*[sc(P0[o], xo[o][a]) for o in range(nopt)]) for a in range(N)]
    m = [sc(1/rho, add(*[sc(P0[o], xo[o][a]) for o in R])) for a in range(N)]
    P1 = [(P0[o]/(1 - rho) if o not in R else Fr(0)) for o in range(nopt)]
    Dl = [sub(add(*[sc(P1[o], xo[o][a]) for o in range(nopt)]), xbar[a]) for a in range(N)]
    ok27b &= all(Dl[a] == sc(-k, sub(m[a], xbar[a])) for a in range(N))
    X0 = sc(1/W, add(*[sc(E[a], xbar[a]) for a in range(N)]))
    XR = sc(1/W, add(*[sc(E[a], m[a]) for a in range(N)]))
    X1 = sc(1/W, add(*[sc(E[a], add(xbar[a], Dl[a])) for a in range(N)]))
    S = add(*[sc(E[a], wedge(sub(xbar[a], X0), sub(m[a], X0))) for a in range(N)])
    O = (rnd(), rnd(), rnd())
    M = add(*[sc(E[a], wedge(sub(xbar[a], O), Dl[a])) for a in range(N)])
    ok27c &= sub(X1, X0) == sc(-k, sub(XR, X0))
    ok27c &= M == sc(-k, add(S, sc(W, wedge(sub(X0, O), sub(XR, X0)))))
print("N27b, 60 random cases:", ok27b)
print("N27c centre and moment, 60 random cases:", ok27c)

# ---- N28b: the cycle, N = 3 and N = 4, alpha = 1/3, polygon in the plane ----
for N, pts in ((3, [(Fr(0), Fr(0)), (Fr(4), Fr(0)), (Fr(1), Fr(3))]),
               (4, [(Fr(0), Fr(0)), (Fr(2), Fr(0)), (Fr(3), Fr(2)), (Fr(0), Fr(1))])):
    alpha = Fr(1, 3)
    E = [Fr(1)]*N
    opts = list(itertools.product((0, 1), repeat=N))
    def place(o, a):
        return pts[(a + o[a]) % N]
    P0 = {}
    for o in opts:
        pr = Fr(1)
        for a in range(N):
            pr *= alpha if o[a] == 0 else 1 - alpha
        P0[o] = pr
    kept = [o for o in opts if len({place(o, a) for a in range(N)}) == N]
    Zk = sum(P0[o] for o in kept)
    xbar = [add(*[sc(P0[o], place(o, a)) for o in opts]) for a in range(N)]
    after = [add(*[sc(P0[o]/Zk, place(o, a)) for o in kept]) for a in range(N)]
    Dl = [sub(after[a], xbar[a]) for a in range(N)]
    beta = alpha**N/(alpha**N + (1 - alpha)**N)
    centre_kept = add(*[sc(E[a], Dl[a]) for a in range(N)]) == (Fr(0), Fr(0))
    O = (Fr(5, 7), Fr(-2, 3))
    M = add(*[sc(E[a], wedge(sub(xbar[a], O), Dl[a])) for a in range(N)])
    wsum = add(*[sc(E[a], wedge(pts[a], pts[(a + 1) % N])) for a in range(N)])
    area2 = sum(pts[a][0]*pts[(a + 1) % N][1] - pts[(a + 1) % N][0]*pts[a][1] for a in range(N))
    print("N28b N =", N, ": kept options", kept, "; centre kept:", centre_kept,
          "; M(O) == -(beta - alpha) sum E p_a ^ p_a+1:", M == sc(-(beta - alpha), wsum),
          "; M(O) =", [str(x) for x in M], "; twice the signed area =", area2)

# ---- N14b: chain rule form and the interval product, constant rates ----
f, wu, dT = Fr(7, 9), Fr(5, 2), Fr(3, 4)
wT = f*wu; du = f*dT
print("N14b: omega_T dT == omega_u du for constant f:", wT*dT == wu*du)
hbar = Fr(1)   # any common constant
print("N14b: E_T/omega_T == E_u/omega_u when E = hbar omega in both:", (hbar*wT)/wT == (hbar*wu)/wu)

# ---- N30d, N30f, N30h on diagonal readings ----
q = [Fr(2), Fr(-1), Fr(1, 3)]
def wtotal(q, b):
    return sum(qj*(bj.real**2 + bj.imag**2) for qj, bj in zip(q, b))
b = [complex(0, 1), complex(0, 0), complex(0, 0)]
print("N30f: whole input on face 0 gives wtotal = q_0:", wtotal(q, b) == float(q[0]))
print("N30h: wtotal(2 e_j) = 4 wtotal(e_j):", wtotal(q, [2, 0, 0]) == 4*wtotal(q, [1, 0, 0]))
