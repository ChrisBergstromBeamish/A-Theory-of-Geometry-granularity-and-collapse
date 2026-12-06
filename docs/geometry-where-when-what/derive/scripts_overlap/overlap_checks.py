"""DERIVE-OVERLAP: exact checks (geometry-where-when-what, blocker 1 of the open proofs).

Run:  python -I -B -X utf8 overlap_checks.py
Every check is exact (sympy rationals and symbols, or Python Fractions). No floating point is used.
Members are drawn at random with a fixed seed; each family covers several dimensions and sizes.
A check that is marked HYPOTHESIS shows that a named hypothesis of a statement is needed; it is
not load bearing for any statement.

Labels used below (section numbers are those of DERIVE-OVERLAP.md):
  S1  OV-4 (i)   joint volume = internal volume x horizontal volume (Schur), every cross block
  S2  OV-4 (ii)  the external block and the horizontal metric differ by X gI^-1 X^T, even in X;
                 they agree exactly when X = 0 (gI definite)
  S3  OV-3 (ii)  Q(v) - Q(Rv) = 4 B(v+, v-) for every quadratic form and every involution R;
                 Q o R = Q exactly when the cross block between R's eigenspaces is zero
  S4  OV-5 (iii) the jet energy of a wave with internal momenta on a joint domain: the part odd in
                 one momentum is exactly the cross-block part
  S5  OV-5 (iii) the value-plane connection: the part of |D u|^2 odd under the mirror is
                 -2 X eps(u, du) (the circulation density times the connection)
  S6  OV-1 (ii)  N waves: Q(sum) = sum Q + sum over pairs of the polar form
  S7  OV-5 (ii)  a symmetric response pairing: the readings of N wholes hold each pair twice
  S8  OV-2       the offset is a ratio of two pairings (F-2 (i)); the total shift with a filter
  S9  OV-2       F-6 as an instance: E_p[f] = 1 - O(p, u)/sum p for f = 1 - u
  S10 OV-3 (v)   an odd part comonotone with n.x gives offsets of opposite signs
  S11 OV-3 (iv)  the mirror keeps every norm (F5's marginal) and the K_Q Form's energy, reverses J
  S12 OV-3 (iii) a linear Hamiltonian flow commutes with a symplectic involution exactly when the
                 Hamiltonian is invariant (its generator commutes)
  S13 OV-5 (iii) F6b for a receiver standing still on M3,1: the cross energy density is linear in
                 its internal momentum and sits at its own places
  S14 OV-5 (i)   F1's overlap energy in A's units: sum f e = sum e - sum_j O(e, u_j) for f = 1 - sum u_j
  S15 OV-1 (vi)  a positive kernel and nonnegative amounts, not all zero: the F1 overlap is > 0
"""
import json
import random
from fractions import Fraction as Fr
from itertools import combinations
from pathlib import Path

import sympy as sp

random.seed(20261206)
RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append({"check": name, "pass": bool(cond), "detail": detail})


def rq(lo=-6, hi=6):
    return sp.Rational(random.randint(lo, hi), random.randint(1, 5))


def rmat(n, m):
    return sp.Matrix(n, m, lambda i, j: rq())


def rsym(n):
    a = rmat(n, n)
    return (a + a.T) / 2


def rposdef(n):
    a = rmat(n, n)
    return a * a.T + sp.eye(n)


def rinvertible_sym(n):
    while True:
        s = rsym(n)
        if s.det() != 0:
            return s


# ---------------------------------------------------------------- S1, S2
s1 = 0
s2 = 0
for ne in (1, 2, 3, 4, 5):
    for ni in (1, 2, 3):
        for _ in range(6):
            gE = rsym(ne)  # any signature
            X = rmat(ne, ni)
            gI = rinvertible_sym(ni)  # any signature, invertible
            full = sp.Matrix(sp.BlockMatrix([[gE, X], [X.T, gI]]))
            hor = gE - X * gI.inv() * X.T
            ok = sp.simplify(full.det() - gI.det() * hor.det()) == 0
            fullneg = sp.Matrix(sp.BlockMatrix([[gE, -X], [-X.T, gI]]))
            horneg = gE - (-X) * gI.inv() * (-X).T
            ok = ok and (hor - horneg) == sp.zeros(ne, ne) and fullneg.det() == full.det()
            check(f"S1 Schur ne={ne} ni={ni}", ok)
            s1 += 1
            # S2: external block minus horizontal = X gI^-1 X^T, even in X; zero iff X = 0 for definite gI
            gIp = rposdef(ni)
            diff = X * gIp.inv() * X.T
            nonzeroX = X != sp.zeros(ne, ni)
            check(f"S2 readings differ iff X != 0 (definite) ne={ne} ni={ni}",
                  (diff != sp.zeros(ne, ne)) == nonzeroX)
            s2 += 1
# HYPOTHESIS: without definiteness, a nonzero X can give X gI^-1 X^T = 0
gI_ind = sp.diag(1, -1)
X_ind = sp.Matrix([[1, 1]])
check("S2b HYPOTHESIS definiteness needed", X_ind * gI_ind.inv() * X_ind.T == sp.zeros(1, 1))

# ---------------------------------------------------------------- S3
s3 = 0
for n in (2, 3, 4, 5, 6):
    for _ in range(8):
        A = rsym(n)
        while True:
            P = rmat(n, n)
            if P.det() != 0:
                break
        signs = [random.choice((1, -1)) for _ in range(n)]
        if all(s == 1 for s in signs) or all(s == -1 for s in signs):
            signs[0] = -signs[0]
        Rm = P * sp.diag(*signs) * P.inv()
        assert Rm * Rm == sp.eye(n)
        Q = lambda v, M=A: (v.T * M * v)[0, 0]
        B = lambda a, b, M=A: (a.T * M * b)[0, 0]
        ok = True
        for _ in range(4):
            v = rmat(n, 1)
            vp = (v + Rm * v) / 2
            vm = (v - Rm * v) / 2
            ok = ok and (Q(v) - Q(Rm * v) == 4 * B(vp, vm))
        # remove the cross block between eigenspaces: invariant
        Mb = P.T * A * P
        for i in range(n):
            for j in range(n):
                if signs[i] != signs[j]:
                    Mb[i, j] = 0
        A0 = P.inv().T * Mb * P.inv()
        inv_ok = all(Q(Rm * v, A0) == Q(v, A0) for v in [rmat(n, 1) for _ in range(4)])
        # with a nonzero cross block, some v is not kept
        Mc = P.T * A * P
        i_p = signs.index(1)
        i_m = signs.index(-1)
        Mc[i_p, i_m] = Mc[i_p, i_m] + 1
        Mc[i_m, i_p] = Mc[i_m, i_p] + 1
        A1 = P.inv().T * Mc * P.inv()
        e_p = P * sp.Matrix([1 if k == i_p else 0 for k in range(n)])
        e_m = P * sp.Matrix([1 if k == i_m else 0 for k in range(n)])
        v = e_p + e_m
        not_inv = (Q(Rm * v, A1) != Q(v, A1)) or (B(e_p, e_m, A1) == 0)
        check(f"S3 odd part = cross pairing, n={n}", ok and inv_ok and not_inv)
        s3 += 1

# ---------------------------------------------------------------- S4 (symbolic)
# base directions mu = 0, 1, 2 ; circle directions alpha = a, b ; psi complex at a point
nb = 3
psi_r, psi_i = sp.symbols("psi_r psi_i", real=True)
dpr = sp.symbols("dpr0:%d" % nb, real=True)
dpi = sp.symbols("dpi0:%d" % nb, real=True)
ka, kb = sp.symbols("k_a k_b", real=True)
idx = list(range(nb)) + ["a", "b"]
G = {}
for i, p in enumerate(idx):
    for q in idx[i:]:
        s = sp.Symbol(f"g_{p}{q}", real=True)
        G[(p, q)] = s
        G[(q, p)] = s
psi = psi_r + sp.I * psi_i
d = {mu: dpr[mu] + sp.I * dpi[mu] for mu in range(nb)}
d["a"] = sp.I * ka * psi
d["b"] = sp.I * kb * psi


def jet_energy(Gm, kav):
    dd = dict(d)
    dd["a"] = sp.I * kav * psi
    tot = 0
    for p in idx:
        for q in idx:
            tot += Gm[(p, q)] * sp.conjugate(dd[p]) * dd[q]
    return sp.expand(sp.re(sp.expand(tot)))


T_plus = jet_energy(G, ka)
T_minus = jet_energy(G, -ka)
odd = sp.expand((T_plus - T_minus) / 2)
j = {mu: sp.im(sp.expand(sp.conjugate(psi) * d[mu])) for mu in range(nb)}
expected = sp.expand(2 * ka * (sum(G[(mu, "a")] * j[mu] for mu in range(nb))
                                + G[("a", "b")] * kb * (psi_r ** 2 + psi_i ** 2)))
check("S4 odd part in k_a = 2 k_a (g^{mu a} j_mu + g^{ab} k_b |psi|^2)", sp.simplify(odd - expected) == 0)
Gz = dict(G)
for mu in range(nb):
    Gz[(mu, "a")] = 0
    Gz[("a", mu)] = 0
Gz[("a", "b")] = 0
Gz[("b", "a")] = 0
oddz = sp.expand((jet_energy(Gz, ka) - jet_energy(Gz, -ka)) / 2)
check("S4b zero cross blocks: no part odd in k_a", sp.simplify(oddz) == 0)

# ---------------------------------------------------------------- S5 value-plane connection
u1, u2 = sp.symbols("u1 u2", real=True)
nmu = 3
du = [(sp.Symbol(f"d{m}u1", real=True), sp.Symbol(f"d{m}u2", real=True)) for m in range(nmu)]
Xc = sp.symbols("X0:%d" % nmu, real=True)
sg = sp.symbols("s0:%d" % nmu, real=True)  # any metric weights, any signs
Rr = sp.Matrix([[0, -1], [1, 0]])
Mm = sp.diag(1, -1)


def conn_energy(uvec, duvecs):
    tot = 0
    for m in range(nmu):
        Dm = duvecs[m] - Xc[m] * Rr * uvec
        tot += sg[m] * (Dm.T * Dm)[0, 0]
    return sp.expand(tot)


U = sp.Matrix([u1, u2])
DU = [sp.Matrix(list(du[m])) for m in range(nmu)]
E0 = conn_energy(U, DU)
E1 = conn_energy(Mm * U, [Mm * x for x in DU])
oddc = sp.expand((E0 - E1) / 2)
eps = lambda a, b: a[0] * b[1] - a[1] * b[0]
expc = sp.expand(sum(-2 * sg[m] * Xc[m] * eps(U, DU[m]) for m in range(nmu)))
check("S5 mirror-odd part of |Du|^2 = -2 sum s X eps(u, du)", sp.simplify(oddc - expc) == 0)
check("S5b M R M = -R", Mm * Rr * Mm == -Rr)

# ---------------------------------------------------------------- S6 N waves
s6 = 0
for n in (1, 2, 3, 4):
    for N in (2, 3, 4, 5, 6, 7):
        A = rsym(n)
        vs = [rmat(n, 1) for _ in range(N)]
        Q = lambda v: (v.T * A * v)[0, 0]
        tot = sum(vs, sp.zeros(n, 1))
        rhs = sum(Q(v) for v in vs) + sum(2 * (vs[a].T * A * vs[b])[0, 0] for a, b in combinations(range(N), 2))
        check(f"S6 polarization n={n} N={N}", Q(tot) == rhs)
        s6 += 1

# ---------------------------------------------------------------- S7 symmetric response
s7 = 0
for N in (2, 3, 4, 5, 6, 7, 8):
    for _ in range(5):
        K = [[None] * N for _ in range(N)]
        for a in range(N):
            for b in range(a, N):
                K[a][b] = K[b][a] = Fr(random.randint(-9, 9), random.randint(1, 7))
        m = [Fr(random.randint(-9, 9), random.randint(1, 7)) for _ in range(N)]
        lhs = sum(m[a] * sum(K[a][b] * m[b] for b in range(N) if b != a) for a in range(N))
        rhs = 2 * sum(m[a] * K[a][b] * m[b] for a, b in combinations(range(N), 2))
        # F1's symmetry on places: rho_A . (K rho_B) = rho_B . (K rho_A)
        P = N
        rA = [Fr(random.randint(0, 9), random.randint(1, 5)) for _ in range(P)]
        rB = [Fr(random.randint(0, 9), random.randint(1, 5)) for _ in range(P)]
        o1 = sum(rA[i] * sum(K[i][k] * rB[k] for k in range(P)) for i in range(P))
        o2 = sum(rB[i] * sum(K[i][k] * rA[k] for k in range(P)) for i in range(P))
        check(f"S7 readings hold each pair twice, N={N}", lhs == rhs and o1 == o2)
        s7 += 1


# ---------------------------------------------------------------- S8, S9
def centre(p, w, xs, dim):
    tot = sum(pi * wi for pi, wi in zip(p, w))
    return [sum(pi * wi * x[k] for pi, wi, x in zip(p, w, xs)) / tot for k in range(dim)]


def pair(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


s8 = 0
for dim in (1, 2, 3, 4):
    for nopt in (2, 3, 5, 8):
        for _ in range(4):
            xs = [[Fr(random.randint(-9, 9), random.randint(1, 4)) for _ in range(dim)] for _ in range(nopt)]
            p = [Fr(random.randint(0, 9), random.randint(1, 4)) for _ in range(nopt)]
            if sum(p) == 0:
                p[0] = Fr(1)
            w = [Fr(random.randint(1, 20), random.randint(1, 6)) for _ in range(nopt)]
            pt = [Fr(random.randint(0, 9), random.randint(1, 4)) for _ in range(nopt)]  # a filtered share
            if sum(pt) == 0:
                pt[0] = Fr(1)
            ones = [Fr(1)] * nopt
            c = centre(p, ones, xs, dim)
            ct = centre(pt, ones, xs, dim)
            cw = centre(p, w, xs, dim)
            cwt = centre(pt, w, xs, dim)
            ok = True
            for k in range(dim):
                num = pair(p, [(x[k] - c[k]) * wi for x, wi in zip(xs, w)])
                den = pair(p, w)
                Ep = lambda f: sum(pi * fi for pi, fi in zip(p, f)) / sum(p)
                cov = Ep([x[k] * wi for x, wi in zip(xs, w)]) - Ep([x[k] for x in xs]) * Ep(w)
                ok = ok and (cw[k] - c[k] == num / den) and (num / den == cov / Ep(w))
                numt = pair(pt, [(x[k] - ct[k]) * wi for x, wi in zip(xs, w)])
                ok = ok and (cwt[k] - c[k] == (ct[k] - c[k]) + numt / pair(pt, w))
            # S9: f = 1 - u
            u = [Fr(random.randint(0, 9), random.randint(10, 30)) for _ in range(nopt)]
            f = [1 - ui for ui in u]
            ok = ok and (sum(pi * fi for pi, fi in zip(p, f)) / sum(p) == 1 - pair(p, u) / sum(p))
            check(f"S8/S9 dim={dim} options={nopt}", ok)
            s8 += 1

# ---------------------------------------------------------------- S10
s10 = 0
hyp_needed = False
for nopt in (2, 3, 4, 6, 9):
    for _ in range(30):
        t = [Fr(random.randint(-20, 20), random.randint(1, 4)) for _ in range(nopt)]
        p = [Fr(random.randint(0, 6), random.randint(1, 3)) for _ in range(nopt)]
        occ = [i for i in range(nopt) if p[i] > 0]
        if len({t[i] for i in occ}) < 2:
            continue
        # h > 0 strictly increasing in t (comonotone odd part), W_e one value: g+ = c h, g- = c / h
        order = sorted(set(t))
        vals = {}
        acc = Fr(random.randint(1, 5), random.randint(1, 5))
        for tv in order:
            acc += Fr(random.randint(1, 5), random.randint(1, 5))
            vals[tv] = acc
        h = [vals[ti] for ti in t]
        cst = Fr(random.randint(1, 9), random.randint(1, 9))
        gp = [cst * hi for hi in h]
        gm = [cst / hi for hi in h]

        def cov(gv):
            S = sum(p)
            Et = sum(pi * ti for pi, ti in zip(p, t)) / S
            Eg = sum(pi * gi for pi, gi in zip(p, gv)) / S
            return sum(pi * ti * gi for pi, ti, gi in zip(p, t, gv)) / S - Et * Eg

        check(f"S10 opposite signs, options={nopt}", cov(gp) > 0 > cov(gm))
        s10 += 1
        # HYPOTHESIS: an even part that is not one value can give both the same sign
        ge = [vals[ti] ** 2 for ti in t]  # an even part rising faster than the odd part falls
        if cov([a * b for a, b in zip(ge, gp)]) > 0 and cov([a * b for a, b in zip(ge, gm)]) > 0:
            hyp_needed = True
check("S10b HYPOTHESIS: an even part that is not one value can remove the reversal", hyp_needed)

# ---------------------------------------------------------------- S11
A1_, A2_, B1_, B2_, mu, om = sp.symbols("A1 A2 B1 B2 mu omega", real=True)
Xv = sp.Matrix([A1_, A2_])
Vv = sp.Matrix([B1_, B2_])
Jf = lambda X, V: mu * (X[0] * V[1] - X[1] * V[0])
Ef = lambda X, V: mu / 2 * ((V.T * V)[0, 0] + om ** 2 * (X.T * X)[0, 0])
check("S11 mirror keeps the K_Q energy and every norm", sp.simplify(Ef(Mm * Xv, Mm * Vv) - Ef(Xv, Vv)) == 0
      and sp.simplify((Mm * Xv).T * (Mm * Xv) - Xv.T * Xv) == sp.zeros(1, 1))
check("S11b mirror reverses J", sp.simplify(Jf(Mm * Xv, Mm * Vv) + Jf(Xv, Vv)) == 0)

# ---------------------------------------------------------------- S12
s12 = 0
for n in (1, 2, 3, 4):
    Jm = sp.Matrix(sp.BlockMatrix([[sp.zeros(n), sp.eye(n)], [-sp.eye(n), sp.zeros(n)]]))
    for _ in range(5):
        signs = [random.choice((1, -1)) for _ in range(n)]
        Mn = sp.diag(*signs)
        Rl = sp.diag(Mn, Mn)  # the lift of a point involution: symplectic
        A = rsym(2 * n)
        Ainv = (A + Rl.T * A * Rl) / 2
        ok = (Rl.T * Jm * Rl == Jm) and (Rl * (Jm * Ainv) == (Jm * Ainv) * Rl)
        if any(s == -1 for s in signs):
            # HYPOTHESIS: a Hamiltonian with a term joining a kept and a reversed coordinate is not kept,
            # and its generator does not commute with the involution
            i = signs.index(-1)
            Abad2 = Ainv.copy()
            jj = signs.index(1) if 1 in signs else None
            if jj is not None:
                Abad2[i, jj] += 1
                Abad2[jj, i] += 1
                ok = ok and (Rl * (Jm * Abad2) != (Jm * Abad2) * Rl)
        check(f"S12 flow generator commutes with the involution, n={n}", ok)
        s12 += 1

# ---------------------------------------------------------------- S13
phi, omg, k, g0a = sp.symbols("phi omega k g0a", real=True)
t_ = sp.Symbol("t", real=True)
psi_t = phi * sp.exp(-sp.I * omg * t_)
j0 = sp.simplify(sp.im(sp.expand(sp.conjugate(psi_t) * sp.diff(psi_t, t_))))
cross = sp.simplify(2 * k * g0a * j0)
check("S13 still receiver: cross energy density = -2 k omega g^{0a} phi^2", sp.simplify(cross + 2 * k * omg * g0a * phi ** 2) == 0)

# ---------------------------------------------------------------- S14
s14 = 0
for nopt in (2, 4, 7):
    for nb_ in (1, 2, 3, 5):
        e = [Fr(random.randint(0, 9), random.randint(1, 5)) for _ in range(nopt)]
        us = [[Fr(random.randint(0, 9), random.randint(10, 40)) for _ in range(nopt)] for _ in range(nb_)]
        f = [1 - sum(us[jb][i] for jb in range(nb_)) for i in range(nopt)]
        lhs = sum(fi * ei for fi, ei in zip(f, e))
        rhs = sum(e) - sum(pair(e, us[jb]) for jb in range(nb_))
        check(f"S14 F1 overlap energy, options={nopt} bodies={nb_}", lhs == rhs)
        s14 += 1

# ---------------------------------------------------------------- S15
s15 = 0
for P in (1, 2, 4, 7):
    for _ in range(6):
        K = [[Fr(random.randint(1, 9), random.randint(1, 9)) for _ in range(P)] for _ in range(P)]
        rB = [Fr(random.randint(0, 4), random.randint(1, 3)) for _ in range(P)]
        pA = [Fr(random.randint(0, 4), random.randint(1, 3)) for _ in range(P)]
        if sum(rB) == 0:
            rB[0] = Fr(1)
        if sum(pA) == 0:
            pA[-1] = Fr(1)
        uB = [sum(K[i][k_] * rB[k_] for k_ in range(P)) for i in range(P)]
        check(f"S15 F1 overlap > 0, places={P}", pair(pA, uB) > 0)
        s15 += 1

# ---------------------------------------------------------------- report
here = Path(__file__).resolve().parent
npass = sum(r["pass"] for r in RESULTS)
nfail = len(RESULTS) - npass
summary = {"checks": len(RESULTS), "pass": npass, "fail": nfail}
(here / "overlap_checks_rows.json").write_text(json.dumps({"summary": summary, "rows": RESULTS}, indent=1),
                                               encoding="utf-8")
lines = [f"{r['check']}: {'PASS' if r['pass'] else 'FAIL'}" for r in RESULTS]
lines.append(f"TOTAL {len(RESULTS)} checks, {npass} pass, {nfail} fail")
lines.append("ALL CHECKS PASS" if nfail == 0 else "SOME CHECKS FAIL")
(here / "overlap_checks_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines[-2:]))
for r in RESULTS:
    if not r["pass"]:
        print("FAIL:", r["check"])
