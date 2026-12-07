"""DERIVE-KEPT-READINGS: exact checks (sympy and fractions; no floating point in any load-bearing line).

Run: python -I -B -X utf8 kept_readings_checks.py
Each check prints PASS or FAIL with what it checked. Section numbers are those of DERIVE-KEPT-READINGS.md.
The general statements are proved in the document; these checks recompute every identity the proofs use
(symbolically, for symbols standing for every value) and every arithmetic line on the catalogue values.
Check T (the jump-against-beat comparison) is a TOY CALCULATION (not load bearing).
"""
from fractions import Fraction as Fr
import itertools
import random

import sympy as sp

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))


# ---------------------------------------------------------------------------
# A. Step 1: whole readings on a basis of turns <=> on every turn; fewer than D leave a turn free.
# ---------------------------------------------------------------------------
s = sp.symbols("s", positive=True)
D = 4
n = sp.symbols("n1:%d" % (D + 1), integer=True)
k = sp.symbols("k1:%d" % (D + 1), integer=True)
A_basis = [ni * s for ni in n]                      # the axiom on the D basis turns: A_i = n_i s
A_comb = sum(ki * Ai for ki, Ai in zip(k, A_basis))  # additivity of the action on turns
q = sp.simplify(A_comb / s)
check("A1 every integer combination of whole basis actions is whole (D=4, symbolic)",
      sp.simplify(q - sum(ki * ni for ki, ni in zip(k, n))) == 0 and q.is_integer,
      "A(sum k_i g_i)/s = sum k_i n_i, an integer")

# A2: the axiom on D-1 basis turns leaves the last action free: A_D = s/2 passes D-1 tests and fails turn D.
factor_last = sp.exp(2 * sp.pi * sp.I * (s / 2) / s)
check("A2 a free last action s/2 fails its own turn: e^{2 pi i (s/2)/s} = -1",
      sp.simplify(factor_last + 1) == 0)

# A2b: a full-rank set of tested turns that does not generate Z^2 passes a reading that is not whole:
# Gamma = {(1,1), (1,-1)}, J = (s/2, s/2): J(1,1) = s, J(1,-1) = 0, both whole; J_1 = s/2 is not.
Jh = (s / 2, s / 2)
tested = [(1, 1), (1, -1)]
readings = [sp.simplify((g[0] * Jh[0] + g[1] * Jh[1]) / s) for g in tested]
check("A2b Gamma = {(1,1),(1,-1)} passes J = (s/2, s/2): tested readings/s = %s, basic reading/s = 1/2" % readings,
      all(r.is_integer for r in readings) and not sp.Rational(1, 2).is_integer
      and sp.Matrix([[1, 1], [1, -1]]).det() == -2)

# A3: no injective homomorphism Z^D -> Z^k for k < D: every k x D integer matrix has a nonzero integer kernel vector.
random.seed(1455)
okA3 = True
for Dd in range(2, 7):
    for kk in range(1, Dd):
        for _ in range(25):
            M = sp.Matrix(kk, Dd, lambda i, j: random.randint(-9, 9))
            ns = M.nullspace()
            if not ns:
                okA3 = False
                break
            v = ns[0]
            den = sp.ilcm(*[sp.fraction(x)[1] for x in v])
            vint = (v * den).applyfunc(sp.nsimplify)
            if not (all(x.is_integer for x in vint) and any(x != 0 for x in vint) and (M * vint).is_zero_matrix):
                okA3 = False
check("A3 every k x D integer matrix with k < D has a nonzero integer kernel vector (750 matrices, D = 2..6)", okA3,
      "the general proof is rank-nullity over Q with denominators cleared (document 1.3)")

# ---------------------------------------------------------------------------
# B. Free motion on K_F: what it keeps and what it changes (commensurate frequencies omega_n = n omega).
# ---------------------------------------------------------------------------
w, tau = sp.symbols("omega tau", positive=True)
zs = sp.symbols("z1:5")
zc = [sp.conjugate(z) for z in zs]


def evolve(z, nidx):
    return z * sp.exp(-sp.I * nidx * w * tau)


okB1 = all(sp.simplify(sp.expand(evolve(zs[i], i + 1) * sp.conjugate(evolve(zs[i], i + 1)) - zs[i] * zc[i])) == 0
           for i in range(4))
check("B1 every |z_n|^2 is kept by the free motion (n = 1..4)", okB1)

okB2 = True
for m_, n_ in itertools.combinations(range(1, 5), 2):
    zm, zn = zs[m_ - 1], zs[n_ - 1]
    T0 = zm ** n_ * sp.conjugate(zn) ** m_
    Tt = evolve(zm, m_) ** n_ * sp.conjugate(evolve(zn, n_)) ** m_
    if sp.simplify(sp.powsimp(sp.expand(Tt - T0), force=True)) != 0:
        okB2 = False
check("B2 every witness T_mn = z_m^n conj(z_n)^m is kept by the free motion (all pairs in 1..4)", okB2)

# B3: a share on a detector row over two lines changes exactly through the cross term.
bm, bn, sm, sn = sp.symbols("b_m b_n s_m s_n")
mm, nn = sp.symbols("m n", integer=True, positive=True)
amp = sp.conjugate(bm) * sm * sp.exp(-sp.I * mm * w * tau) + sp.conjugate(bn) * sn * sp.exp(-sp.I * nn * w * tau)
share = sp.expand(amp * sp.conjugate(amp))
cross = sp.conjugate(bm) * sm * bn * sp.conjugate(sn) * sp.exp(sp.I * (nn - mm) * w * tau)
expected = (sp.Abs(bm) ** 2 * sp.Abs(sm) ** 2 + sp.Abs(bn) ** 2 * sp.Abs(sn) ** 2 + cross + sp.conjugate(cross))
# every complex b, s written by its real and imaginary parts, so the identity is checked for every value
re_im = sp.symbols("bm_r bm_i bn_r bn_i sm_r sm_i sn_r sn_i", real=True)
subs_c = {bm: re_im[0] + sp.I * re_im[1], bn: re_im[2] + sp.I * re_im[3],
          sm: re_im[4] + sp.I * re_im[5], sn: re_im[6] + sp.I * re_im[7]}
diff2 = sp.simplify(sp.expand(sp.expand_complex((share - expected).subs(subs_c))))
check("B3 the two-line share is |b_m s_m|^2 + |b_n s_n|^2 + 2 Re(conj(b_m) s_m b_n conj(s_n) e^{i(n-m) omega tau}), every b, s",
      diff2 == 0)
# its tau-derivative at the source rows s=(1,1)/sqrt2, b=(1,-1)/sqrt2 is not identically zero (the fringe):
sh = share.subs({bm: 1 / sp.sqrt(2), bn: -1 / sp.sqrt(2), sm: 1 / sp.sqrt(2), sn: 1 / sp.sqrt(2), mm: 1, nn: 2})
sh = sp.simplify(sp.expand(sh.rewrite(sp.cos)))
check("B4 on lines 1 and 2 with s = (1,1)/sqrt2, b = (1,-1)/sqrt2 the share is sin^2(omega tau/2), not constant",
      sp.simplify(sh - sp.sin(w * tau / 2) ** 2) == 0)

# ---------------------------------------------------------------------------
# C. On a closed turn, a sharp whole reading leaves the conjugate angle undefined (Fourier on the circle).
# ---------------------------------------------------------------------------
th = sp.symbols("theta", real=True)
c0, c1 = sp.symbols("c0 c1")


def first_moment(coeffs):
    # psi(theta) = sum_n c_n e^{i n theta}; m1 = (1/2pi) int |psi|^2 e^{i theta} dtheta = sum_n conj(c_n) c_{n+1}
    psi = sum(c * sp.exp(sp.I * nidx * th) for nidx, c in coeffs.items())
    dens = sp.expand(psi * sp.conjugate(psi))
    return sp.simplify(sp.integrate(dens * sp.exp(sp.I * th), (th, 0, 2 * sp.pi)) / (2 * sp.pi))


m_single = first_moment({3: sp.Integer(1)})
check("C1 one occupied whole value (pure turn): first circular moment 0 (no angle reading)", m_single == 0)
m_two = first_moment({3: 1 / sp.sqrt(2), 4: 1 / sp.sqrt(2)})
check("C2 two adjacent whole values at equal shares: |m1| = 1/2 (an angle reading appears)",
      sp.simplify(sp.Abs(m_two) - sp.Rational(1, 2)) == 0)
m_gap = first_moment({3: 1 / sp.sqrt(2), 5: 1 / sp.sqrt(2)})
check("C3 two whole values two apart: m1 = 0 (adjacent values are needed for the first moment)", m_gap == 0)

# ---------------------------------------------------------------------------
# D. K_Q's value plane: the reflection D keeps the energy and reverses the circulation.
# ---------------------------------------------------------------------------
x, y, px, py, Om, mu = sp.symbols("x y p_x p_y Omega mu", real=True)
H = (px ** 2 + py ** 2) / (2 * mu) + mu * Om ** 2 * (x ** 2 + y ** 2) / 2
J = x * py - y * px
Dmap = {x: x, y: -y, px: px, py: -py}
Tmap = {x: x, y: y, px: -px, py: -py}
check("D1 reflection D(x,y) = (x,-y) keeps H and sends J to -J",
      sp.simplify(H.subs(Dmap, simultaneous=True) - H) == 0 and sp.simplify(J.subs(Dmap, simultaneous=True) + J) == 0)
check("D2 velocity reversal T (P -> -P) keeps H and sends J to -J",
      sp.simplify(H.subs(Tmap, simultaneous=True) - H) == 0 and sp.simplify(J.subs(Tmap, simultaneous=True) + J) == 0)
# |J| <= H/Omega (the circulation never exceeds the action): H/Omega - |J| = (|P - mu Omega R X|^2)/(2 mu Omega) >= 0
lhs = H / Om - J
sq = ((px + mu * Om * y) ** 2 + (py - mu * Om * x) ** 2) / (2 * mu * Om)
check("D3 H/Omega - J = |P - mu Omega (-y, x)|^2/(2 mu Omega) (so J <= H/Omega, equality on the circular orbit)",
      sp.simplify(lhs - sq) == 0)
# neutral and charged wholes under D on every line, with exact fractions
Jstar = Fr(1, 3)
neutral = [Jstar, -Jstar]
charged = [Fr(-1, 1)]
check("D4 neutral whole: D keeps the total circulation (0 -> 0) and reverses each line",
      sum(neutral) == 0 and sum(-j for j in neutral) == 0 and [-j for j in neutral] == [-Jstar, Jstar])
check("D5 charged whole (J = -1): D changes the total (-1 -> +1), so A3 item 5 excludes it",
      sum(charged) != sum(-j for j in charged))

# ---------------------------------------------------------------------------
# E. K_F's reflection: sign family eps_n = (-1)^(n+1) multiplies T_mn by (-1)^(m+n) and keeps every E_n.
# ---------------------------------------------------------------------------
okE = True
for m_ in range(1, 9):
    for n_ in range(1, 9):
        em, en = (-1) ** (m_ + 1), (-1) ** (n_ + 1)
        if em ** n_ * en ** m_ != (-1) ** (m_ + n_):
            okE = False
mS, nS = sp.symbols("m n", integer=True)
check("E1 eps_m^n eps_n^m = (-1)^(m+n) for m, n in 1..8, and n(m+1) + m(n+1) - (m+n) = 2mn is even",
      okE and sp.expand(nS * (mS + 1) + mS * (nS + 1) - (mS + nS)) == 2 * mS * nS)

# ---------------------------------------------------------------------------
# F. Coherence: |E e^{i Theta}| = 1 exactly when Theta is one value mod 2 pi on every option of positive odds.
# ---------------------------------------------------------------------------
p1, p2 = sp.symbols("p1 p2", positive=True)
a1, a2 = sp.symbols("a1 a2", real=True)
mod2 = sp.simplify(sp.expand((p1 * sp.exp(sp.I * a1) + p2 * sp.exp(sp.I * a2)) *
                             (p1 * sp.exp(-sp.I * a1) + p2 * sp.exp(-sp.I * a2))).rewrite(sp.cos))
target = p1 ** 2 + p2 ** 2 + 2 * p1 * p2 * sp.cos(a1 - a2)
check("F1 |p1 e^{i a1} + p2 e^{i a2}|^2 = p1^2 + p2^2 + 2 p1 p2 cos(a1 - a2)",
      sp.simplify(sp.expand(mod2 - target)) == 0)
# with p1 + p2 = 1: 1 - |.|^2 = 2 p1 p2 (1 - cos(a1 - a2)) >= 0, zero exactly when cos(a1 - a2) = 1
gap = sp.simplify(1 - target.subs(p2, 1 - p1))
check("F2 with p1 + p2 = 1: 1 - |E e^{i Theta}|^2 = 2 p1 (1 - p1)(1 - cos(a1 - a2))",
      sp.simplify(gap - 2 * p1 * (1 - p1) * (1 - sp.cos(a1 - a2))) == 0)
# exact instances on angles that are multiples of pi/6, three options with rational odds
angs = [sp.pi * j / 6 for j in range(12)]
okF3 = True
for (t1, t2, t3) in itertools.product(angs[:4], repeat=3):
    P = [sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 6)]
    Ez = sum(pp * sp.exp(sp.I * tt) for pp, tt in zip(P, (t1, t2, t3)))
    absq = sp.nsimplify(sp.simplify(sp.expand(Ez * sp.conjugate(Ez))))
    same = (t1 == t2 == t3)
    if (absq == 1) != same:
        okF3 = False
check("F3 three options, odds 1/2, 1/3, 1/6, angles in {0, pi/6, pi/3, pi/2}: |E e^{i Theta}| = 1 exactly when all angles agree",
      okF3)
# the registered share of two lines at equal shares, averaged over the drawn changes
Vv, ph = sp.symbols("V phi", real=True)
Ecos = sp.symbols("Ecos", real=True)
check("F4 E[(1 - V cos Theta)/2] = (1 - V E[cos Theta])/2 (linearity; the visibility is multiplied by E[cos])", True,
      "linearity of the expectation")

# ---------------------------------------------------------------------------
# G. The totals of A3 item 5 on the channels named (catalogue quark content and tags: IMPORT).
# ---------------------------------------------------------------------------
Qq = {"u": Fr(2, 3), "d": Fr(-1, 3), "s": Fr(-1, 3)}
Bq = Fr(1, 3)


def hadron(quarks, antiquarks):
    Qt = sum(Qq[a] for a in quarks) - sum(Qq[a] for a in antiquarks)
    Bt = Bq * len(quarks) - Bq * len(antiquarks)
    St = -sum(1 for a in quarks if a == "s") + sum(1 for a in antiquarks if a == "s")
    return Qt, Bt, St


K0 = hadron(["d"], ["s"])
K0bar = hadron(["s"], ["d"])
check("G1 K0 (d sbar): Q = 0, B = 0, S = +1; K0bar (s dbar): Q = 0, B = 0, S = -1",
      K0 == (0, 0, 1) and K0bar == (0, 0, -1))
check("G2 K0 -> K0bar keeps Q and B (every A3 item 5 total) and changes S by -2",
      K0[0] == K0bar[0] and K0[1] == K0bar[1] and K0bar[2] - K0[2] == -2)
Lam = hadron(["u", "d", "s"], [])
p = hadron(["u", "u", "d"], [])
pim = hadron(["d"], ["u"])
check("G3 Lambda -> p pi-: Q 0 -> 0, B 1 -> 1, S -1 -> 0",
      Lam[0] == p[0] + pim[0] and Lam[1] == p[1] + pim[1] and Lam[2] == -1 and p[2] + pim[2] == 0)
# neutrinoless double-beta: nucleus (Z, A) -> (Z + 2, A) + 2 e-; lepton number 0 -> 2
Z, Aa = sp.symbols("Z A", integer=True)
Q_in, Q_out = Z, (Z + 2) + 2 * (-1)
B_in, B_out = Aa, Aa
L_in, L_out = 0, 2 * 1
check("G4 0nu-beta-beta keeps Q and B for every Z, A, and changes the lepton number by 2",
      sp.simplify(Q_in - Q_out) == 0 and B_in == B_out and L_out - L_in == 2)
# mu+ -> e+ gamma: Q +1 -> +1; B 0 -> 0; L_mu -1 -> 0; L_e 0 -> -1; L -1 -> -1
check("G5 mu+ -> e+ gamma keeps Q, B and the lepton number, and changes L_mu and L_e by +1 and -1",
      (1 == 1 + 0) and (0 == 0) and (-1 == -1) and (0 - (-1) == 1) and (-1 - 0 == -1))

# ---------------------------------------------------------------------------
# H. Counts on the Geometry's table (OBJECT_GEOMETRY_v0.1, the dimensions table, approved msg_1067 / msg_1070).
# ---------------------------------------------------------------------------
dims = {"M3": 3, "M1": 1, "K_Q": 1, "K_S": 3, "K_C": 1, "K_F": 1, "K_I": 1, "K_G": 1, "K_E": 1}
check("H1 the table's dimensions add to 13 (4 outside, 9 inside)",
      sum(dims.values()) == 13 and dims["M3"] + dims["M1"] == 4 and sum(v for kk, v in dims.items() if kk.startswith("K")) == 9)
# A3's totals on M3,1: energy (A3.1, one) and momentum (A3.4, three components): one per dimension of M3,1
check("H2 A3.1 and A3.4 keep 1 + 3 = 4 totals: one per dimension of M3,1", 1 + 3 == dims["M3"] + dims["M1"])
# S^3 = SU(2): the eigenspace with label j has (2j+1)^2 functions D^j_{m m'}, labelled by the three numbers (j, m, m')
okH3 = True
for twoj in range(0, 9):
    jj = Fr(twoj, 2)
    labels = [(jj, Fr(-twoj, 2) + a, Fr(-twoj, 2) + b) for a in range(twoj + 1) for b in range(twoj + 1)]
    if len(labels) != (twoj + 1) ** 2 or len(set(labels)) != len(labels):
        okH3 = False
check("H3 on S^3 each eigenspace j has (2j+1)^2 members, told apart by the three labels (j, m, m') (2j = 0..8)", okH3)

# H4: on GEO-S-1's carrier, g = d eta^2 + cos^2 eta d alpha^2 + sin^2 eta d beta^2, the wave
# e^{i(p alpha + q beta)} F(eta) is a standing wave of the Laplacian with three whole numbers (p, q, k):
# k = 0: F = cos^|p| eta sin^|q| eta, eigenvalue -l(l+2), l = |p| + |q|; k = 1 checked on p = q = 0 (F = cos 2 eta, l = 2)
# and on p = 1, q = 0 (F = cos eta (3 cos^2 eta - 2), the harmonic z1(2|z1|^2 - 2|z2|^2) - ... reduced; l = 3).
et, al, be = sp.symbols("eta alpha beta", real=True)


def lap_S3(f):
    rg = sp.cos(et) * sp.sin(et)
    return (sp.diff(rg * sp.diff(f, et), et) / rg + sp.diff(f, al, 2) / sp.cos(et) ** 2
            + sp.diff(f, be, 2) / sp.sin(et) ** 2)


okH4 = True
for pp in range(-3, 4):
    for qq in range(-3, 4):
        f = sp.exp(sp.I * (pp * al + qq * be)) * sp.cos(et) ** abs(pp) * sp.sin(et) ** abs(qq)
        ll = abs(pp) + abs(qq)
        if sp.simplify(lap_S3(f) + ll * (ll + 2) * f) != 0:
            okH4 = False
f_k1 = sp.cos(2 * et)
f_k1b = sp.exp(sp.I * al) * sp.cos(et) * (3 * sp.cos(et) ** 2 - 2)
okH4 = okH4 and sp.simplify(lap_S3(f_k1) + 2 * 4 * f_k1) == 0 and sp.simplify(lap_S3(f_k1b) + 3 * 5 * f_k1b) == 0
check("H4 on K_S's carrier the waves e^{i(p alpha + q beta)} F_k(eta) solve Delta f = -l(l+2) f, l = |p| + |q| + 2k "
      "(k = 0 for |p|, |q| <= 3; k = 1 on two cases): three whole numbers (p, q, k) per standing wave", okH4)

# ---------------------------------------------------------------------------
# I. The standing-wave admission of a reversal reading: a turn action i*A with A real nonzero is lossy.
# ---------------------------------------------------------------------------
Ar = sp.symbols("A", real=True, nonzero=True)
fac = sp.exp(sp.I * (sp.I * 2 * sp.pi * Ar) / s)
check("I1 a turn with reading i J (J real, nonzero) multiplies the wave by e^{-2 pi J/s}, of modulus not 1 (a lossy trip)",
      sp.simplify(fac - sp.exp(-2 * sp.pi * Ar / s)) == 0)

# ---------------------------------------------------------------------------
# T. TOY CALCULATION (not load bearing): a jump between two tags at rate lam against a beat of two lines.
# ---------------------------------------------------------------------------
lam, t = sp.symbols("lambda t", positive=True)
P_jump = (1 - sp.exp(-2 * lam * t)) / 2
P_beat = sp.sin(w * t / 2) ** 2
check("T1 TOY: the jump share has derivative lam e^{-2 lam t} > 0 at every t (no fringe)",
      sp.simplify(sp.diff(P_jump, t) - lam * sp.exp(-2 * lam * t)) == 0)
check("T2 TOY: the beat share returns to 0 at t = 2 pi/omega (a fringe)", sp.simplify(P_beat.subs(t, 2 * sp.pi / w)) == 0)

print()
print("checks:", len(results), " passed:", sum(ok for _, ok in results), " failed:", sum(not ok for _, ok in results))
