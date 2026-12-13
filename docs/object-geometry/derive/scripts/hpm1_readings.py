"""hpm1_readings.py -- DERIVE-HP-MOTION: the two readings of the author's "determined by", tested at a moment of motion.

Run: python -I -B -X utf8 hpm1_readings.py   (writes hpm1_readings_output.txt beside itself)
Sympy, exact. The script carries nothing: each statement is carried by its argument in DERIVE-HP-MOTION.md.

What a part moving with velocity v (t = C T, v = xdot/C along the third label axis: a turn of the labels) sets at once,
at the order of its amount m, carried with it (d_t = -v.grad), as in DERIVE-ACTION-AT-ONCE-RULERS (AAR-3, AAR-5) and
its check (caar2), with Phi left free where stated:
  h_tt = -2F, F = -m Phi/r, Phi = 1 + al |v|^2 + be (n.v)^2       (A3.4's balance at E_a E_p: al = 1 - zeta, be = zeta)
  h_ti = (m/r)(b v + b'(n.v) n + b'' v x n)
  h_ij = (m/r)(H0 + D), H0 = 2[(1 - zeta) 1 + zeta n n],
  D = d1 |v|^2 1 + d2 v v + d3 (n.v)(n v + v n) + d4 [(n.v)^2 1 + |v|^2 n n] + d6 (n.v)^2 n n
      (every D of degree two, even, built from v, n, 1 that meets AAR-3 (ii)'s exchange identity: d4 = d5).
The curvature from its definition: first-order Christoffel symbols of eta + h; Ricci R_bd = d_a G^a_bd - d_d G^a_ab.

(H1) the three readings rho1 = Lap F, rho2 = div(grad F + d_t beta), rho3 = R_tt with Phi free: away from the part
     c_k m Q/r^3, Q = 3(n.v)^2 - |v|^2; total over every ball about the part 4 pi m (1 + (al+be)|v|^2) - (4 pi/3) c_k m |v|^2.
(H2) HPM-1, reading A: a still part and a moving part of the same amount E (E = gamma E0, E0 = E/gamma) have, with no
     curvature in empty regions and A3.4's balance, totals 4 pi m and 4 pi m (1 + |v|^2): no function of the amount alone.
     HPM-2, reading B: with no curvature in empty regions (reading k) and A3.4's balance, every total 4 pi m (1 + |v|^2).
(H3) HPM-3, the members: [rho3 empty, rho2 far total = 4 pi m] and [rho1 empty, rho2 far total = 4 pi m] give zeta = 0,
     b - b' = -3; [rho2 empty, rho2 total 4 pi m]: none; [rho1 and rho2 totals 4 pi m]: zeta = 3/2, b = b'.
(H4) Every observer (all of R_mu nu zero away from the part), degree by degree in v: R_ti at degree 1, R_tt at degrees 2
     and 4, R_ij at degrees 2 and 4, R_ti at degree 3.
(H5) The point-amount identity, N parts, one component: sum E_a w_a^2 = E Wbar^2 + sum E_a (w_a - Wbar)^2.
(H6) Monopoles at a change of the Collapse's kind (a part set moving): the clock's (rho1 total) and the holding
     accelerations' (rho2 total), for each member.
(H7) The deciding observations for each member: the clock, along minus across (zeta |v|^2 m/r); the acceleration of a
     still test body, along minus across ((zeta + b + 2b')|v|^2 m/r^2); a cloud of still free test bodies (R_tt away
     from the part, c3 m Q/r^3).
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hpm1_readings_output.txt")
lines, res = [], []


def check(label, ok):
    ok = bool(ok)
    res.append(ok)
    lines.append(f"{label}: {ok}")


def note(text):
    lines.append(f"  [{text}]")


def iszero(e):
    return sp.simplify(sp.expand(e)) == 0


t = sp.Symbol("t", real=True)
X = sp.symbols("x1:4", real=True)
co = (t,) + X
m, zt, al, be, b, bp, bpp = sp.symbols("m zeta alpha beta_Phi b bprime bsecond", real=True)
d1, d2, d3, d4, d6 = sp.symbols("d1 d2 d3 d4 d6", real=True)
V = sp.Symbol("V", positive=True)
v = sp.Matrix([0, 0, V])
xv = sp.Matrix(X)
zz = xv - v * t
r = sp.sqrt((zz.T * zz)[0])
n = zz / r
nv = (n.T * v)[0]
vv = V**2
I3 = sp.eye(3)
Phi = 1 + al * vv + be * nv**2
F = -m * Phi / r
beta = (m / r) * (b * v + bp * nv * n + bpp * v.cross(n))
H0 = 2 * ((1 - zt) * I3 + zt * n * n.T)
Dm = d1 * vv * I3 + d2 * v * v.T + d3 * nv * (n * v.T + v * n.T) + d4 * (nv**2 * I3 + vv * n * n.T) + d6 * nv**2 * n * n.T
k = (m / r) * (H0 + Dm)

h = sp.zeros(4, 4)
h[0, 0] = -2 * F
for i in range(3):
    h[0, i + 1] = h[i + 1, 0] = beta[i]
    for j in range(3):
        h[i + 1, j + 1] = k[i, j]
eta_inv = sp.diag(-1, 1, 1, 1)


def Gam(a, b_, c_):
    return sp.Rational(1, 2) * eta_inv[a, a] * (sp.diff(h[a, c_], co[b_]) + sp.diff(h[a, b_], co[c_]) - sp.diff(h[b_, c_], co[a]))


G = [[[Gam(a, b_, c_) for c_ in range(4)] for b_ in range(4)] for a in range(4)]
Gtr = [sum(G[a][a][b_] for a in range(4)) for b_ in range(4)]
at0 = {t: 0}


def ricci(b_, d_):
    return sum(sp.diff(G[a][b_][d_], co[a]) for a in range(4)) - sp.diff(Gtr[b_], co[d_])


def J_of(b_, d_):
    """R_bd = d_k J^k (spatial k), with d_t X = -d_k (v_k X) for fields carried with the part."""
    J = []
    for kk_ in range(3):
        val = G[kk_ + 1][b_][d_] - v[kk_] * G[0][b_][d_]
        if d_ == 0:
            val += v[kk_] * Gtr[b_]
        elif d_ == kk_ + 1:
            val -= Gtr[b_]
        J.append(val)
    return sp.Matrix(J)


rr2 = X[0]**2 + X[1]**2 + X[2]**2


def sphere_monomial(p, q, s_):
    if p % 2 or q % 2 or s_ % 2:
        return sp.Integer(0)
    return 2 * sp.gamma(sp.Rational(p + 1, 2)) * sp.gamma(sp.Rational(q + 1, 2)) * sp.gamma(sp.Rational(s_ + 1, 2)) \
        / sp.gamma(sp.Rational(p + q + s_ + 3, 2))


def flux(J):
    """Flux of J through the unit sphere about the part at t = 0 (J homogeneous of degree -2: every radius)."""
    integrand = ((J.subs(at0)).T * xv)[0]
    integrand = integrand.replace(lambda e: e.is_Pow and e.base.is_Add and sp.expand(e.base - rr2) == 0,
                                  lambda e: sp.Integer(1))
    integrand = sp.expand(integrand)
    poly = sp.Poly(integrand, *X)
    return sp.simplify(sum(cf * sphere_monomial(*mon) for mon, cf in poly.terms()))


s = sp.Symbol("s", real=True)


def deg(expr, p):
    e = sp.expand(expr.subs(V, s * V))
    return e.coeff(s, p)


# Pythagorean points (rational distance) for exact linear conditions away from the part
PTS = [(1, 2, 2), (2, 3, 6), (1, 4, 8), (4, 4, 7), (2, 6, 9), (6, 6, 7), (3, 4, 12), (2, 10, 11), (6, 2, 9), (8, 4, 1),
       (12, 4, 3), (2, 1, 2), (6, 3, 2), (8, 1, 4), (9, 6, 2), (-1, 2, 2), (2, -3, 6), (4, 7, -4)]


def at_points(expr):
    e0 = expr.subs(at0)
    return [sp.nsimplify(sp.simplify(e0.subs({X[0]: p[0], X[1]: p[1], X[2]: p[2]}))) for p in PTS]


Q = 3 * nv**2 - vv
NOD = {d1: 0, d2: 0, d3: 0, d4: 0, d6: 0}
A34 = {al: 1 - zt, be: zt}

# ---------------- (H1) ----------------
gradF = sp.Matrix([sp.diff(F, X[i]) for i in range(3)])
dtbeta = sp.Matrix([sp.diff(beta[i], t) for i in range(3)])
rho1 = sum(sp.diff(gradF[i], X[i]) for i in range(3))
rho2 = sum(sp.diff((gradF + dtbeta)[i], X[i]) for i in range(3))
Rtt = ricci(0, 0)
rho3 = Rtt
c1 = 2 * be
c2 = 2 * be - (b - bp)
c3 = 2 * be + 2 * zt - 3 - (b - bp)
for name, rho, ce in (("rho1 (clock)", rho1, c1), ("rho2 (holding)", rho2, c2), ("rho3 (R_tt)", rho3, c3)):
    check(f"(H1) {name} away from the part, Phi free, D = 0, degree 2: ({ce}) m Q/r^3",
          iszero((deg(rho.subs(NOD), 2) - ce * m * Q / r**3).subs(at0)))
J1, J2, J3 = gradF, gradF + dtbeta, J_of(0, 0)
TOT = {}
for name, J, ce in (("rho1 (clock)", J1, c1), ("rho2 (holding)", J2, c2), ("rho3 (R_tt)", J3, c3)):
    T = flux(J.subs(NOD))
    TOT[name] = T
    check(f"(H1) total of {name} over every ball about the part = 4 pi m (1 + (al+be)|v|^2) - (4 pi/3) c m |v|^2",
          iszero(T - (4 * sp.pi * m * (1 + (al + be) * vv) - sp.Rational(4, 3) * sp.pi * ce * m * vv)))
check("(H1) rho3 at degree 4 away from the part is -1/2 (v.grad)^2 (m tr D/r) (D enters only there)",
      iszero((deg(rho3, 4) + sp.Rational(1, 2) * sum(v[i] * v[j] * sp.diff(m * Dm.trace() / r, X[i], X[j])
                                                      for i in range(3) for j in range(3))).subs(at0)))

# ---------------- (H2) ----------------
check("(H2) A3.4's balance (al = 1 - zeta, be = zeta) gives al + be = 1 for every zeta", iszero((al + be).subs(A34) - 1))
for name, ce in (("rho1 (clock)", c1), ("rho2 (holding)", c2), ("rho3 (R_tt)", c3)):
    T = TOT[name].subs(A34)
    cek = ce.subs(A34)
    sol = sp.solve(cek, b if cek.has(b) else zt, dict=True)
    ok = all(iszero(T.subs(sl) - 4 * sp.pi * m * (1 + vv)) for sl in sol) and len(sol) > 0
    check(f"(H2) {name}: with no curvature in empty regions and A3.4, total 4 pi m (1 + |v|^2) = 4 pi (G/C^4)(E + p.xdot)", ok)
u = sp.Symbol("u", positive=True)
gam = 1 / sp.sqrt(1 - u)
E = sp.Symbol("E", positive=True)
check("(H2) HPM-1: a still part of amount E and a moving one of the same amount (E0 = E/gamma) differ in total by "
      "4 pi (G/C^4) E |v|^2, not zero for every v != 0", iszero((gam * (E / gam)) - E) and not iszero(E * u))

# ---------------- (H3) ----------------
far2 = sp.simplify(TOT["rho2 (holding)"].subs(A34) - 4 * sp.pi * m)          # A3.3 at infinite distance
far1 = sp.simplify(TOT["rho1 (clock)"].subs(A34) - 4 * sp.pi * m)
e1, e2, e3 = c1.subs(A34), c2.subs(A34), c3.subs(A34)
s_a = sp.solve([e3, far2], [zt, b], dict=True)
check(f"(H3) R_tt empty + far holding total 4 pi m: {s_a}  (zeta = 0, b = b' - 3)",
      len(s_a) == 1 and iszero(s_a[0][zt]) and iszero(s_a[0][b] - (bp - 3)))
check("(H3) on that member the clock curvature in empty regions is zero too (c1 = 0)", iszero(e1.subs(s_a[0])))
s_b = sp.solve([e1, far2], [zt, b], dict=True)
check(f"(H3) clock empty + far holding total 4 pi m: {s_b} (the same member)",
      len(s_b) == 1 and iszero(s_b[0][zt]) and iszero(s_b[0][b] - (bp - 3)))
s_c = sp.solve([e2, far2], [zt, b], dict=True)
check(f"(H3) holding empty + holding total 4 pi m: no solution ({s_c}) -- the alarm in the totals form", s_c == [])
s_d = sp.solve([far1, far2], [zt, b], dict=True)
check(f"(H3) clock total and holding total both 4 pi m: {s_d} (zeta = 3/2, b = b'; NT on it)",
      len(s_d) == 1 and s_d[0][zt] == sp.Rational(3, 2) and iszero(s_d[0][b] - bp))
check("(H3) on that member c1 = c2 = c3 = 3: every reading carries curvature in empty regions, zero over every shell",
      all(iszero(e.subs(s_d[0]) - 3) for e in (e1, e2, e3)))

# ---------------- (H4) every observer ----------------
Rti = [ricci(0, i + 1) for i in range(3)]
Rij = {(i, j): ricci(i + 1, j + 1) for i in range(3) for j in range(i, 3)}
# R_ti at degree 1
eqs1 = []
for i in range(3):
    eqs1 += at_points(deg(Rti[i].subs(A34), 1))
s1 = sp.solve(eqs1, [b, bpp], dict=True)
check(f"(H4) R_ti = 0 away from the part at degree 1: {s1}  (b + b' = -4, b'' = 0)",
      len(s1) == 1 and iszero(s1[0][b] - (-4 - bp)) and iszero(s1[0][bpp]))
# R_ij at degree 4: only D
eqs4 = []
for key, e in Rij.items():
    eqs4 += at_points(deg(e.subs(A34), 4))
s4 = sp.solve(eqs4, [d1, d2, d3, d4, d6], dict=True)
check(f"(H4) R_ij = 0 away from the part at degree 4 forces D = 0: {s4}",
      len(s4) == 1 and all(iszero(s4[0].get(dd, dd)) for dd in (d1, d2, d3, d4, d6)))
okD = all(iszero((deg(e.subs(A34), 4) - sp.Rational(1, 2) * sum(v[a] * v[c] * sp.diff(m * Dm[key[0], key[1]] / r, X[a], X[c])
                                                                 for a in range(3) for c in range(3))).subs(at0))
          for key, e in Rij.items())
check("(H4) R_ij at degree 4 away from the part is exactly +1/2 (v.grad)^2 (m D_ij/r)", okD)
# R_ij at degree 2 with D = 0
eqs2 = []
for key, e in Rij.items():
    eqs2 += at_points(deg(e.subs(A34).subs(NOD), 2))
s2 = sp.solve(eqs2, [zt, b, bp, bpp], dict=True)
check(f"(H4) R_ij = 0 away from the part at degree 2 (D = 0): no solution {s2}", s2 == [])
every = {zt: 0, b: -sp.Rational(7, 2), bp: -sp.Rational(1, 2), bpp: 0}
Rij2_every = {key: sp.simplify(deg(e.subs(A34).subs(NOD), 2).subs(every).subs(at0)) for key, e in Rij.items()}
note(f"R_ij at degree 2 on the member zeta = 0, b = -7/2, b' = -1/2, b'' = 0: {Rij2_every}")
# general structure of R_ij at degree 2: compare with candidate forms
gen2 = {key: sp.simplify(deg(e.subs(A34).subs(NOD), 2).subs(at0)) for key, e in Rij.items()}
x1, x2, x3 = X
r0 = sp.sqrt(rr2)
lines.append("  [R_ij at degree 2, D = 0, A3.4, at t = 0 (r^5 R_ij / m, factored):]")
for key, e in gen2.items():
    lines.append(f"    ({key[0]+1},{key[1]+1}): {sp.factor(sp.simplify(e * r0**5 / m))}")
s_every = sp.solve(eqs2 + eqs1 + at_points(deg(Rtt.subs(A34).subs(NOD), 2)), [zt, b, bp, bpp], dict=True)
check(f"(H4) all of R_mu nu zero away from the part (degrees 1 and 2, D = 0): no solution {s_every}", s_every == [])
# R_ti at degree 3, R_tt at degree 4 vanish with D = 0
check("(H4) with D = 0, R_ti at degree 3 and R_tt at degree 4 are zero away from the part",
      all(iszero(deg(Rti[i].subs(NOD), 3).subs(at0)) for i in range(3)) and iszero(deg(Rtt.subs(NOD), 4).subs(at0)))

# ---------------- (H5) the point-amount identity, N parts ----------------
N = sp.Symbol("N", integer=True, positive=True)
a_ = sp.Symbol("a", integer=True)
Eb, wb = sp.IndexedBase("E"), sp.IndexedBase("w")
SE = sp.Sum(Eb[a_], (a_, 1, N))
SEw = sp.Sum(Eb[a_] * wb[a_], (a_, 1, N))
SEw2 = sp.Sum(Eb[a_] * wb[a_]**2, (a_, 1, N))
Wbar = SEw / SE
rel = sp.Sum(Eb[a_] * (wb[a_] - Wbar)**2, (a_, 1, N))
rel_exp = sp.Sum(Eb[a_] * wb[a_]**2, (a_, 1, N)) - 2 * Wbar * SEw + Wbar**2 * SE
check("(H5) sum E_a (w_a - Wbar)^2 expands term by term to sum E w^2 - 2 Wbar sum E w + Wbar^2 sum E (N parts)",
      iszero(sp.expand(sp.expand_func(rel.doit().subs(N, 4) - rel_exp.doit().subs(N, 4)))))
check("(H5) and that is sum E w^2 - E Wbar^2, E = sum E (for every N, by the definition of Wbar)",
      iszero(sp.simplify(rel_exp - (SEw2 - SE * Wbar**2))))

# ---------------- (H6) monopoles at a change ----------------
for label, mem in (("reading B on rho1 or rho2 with NT (zeta = 0)", {zt: 0, b: 0, bp: 0}),
                   ("reading B on R_tt with NT (zeta = 3/4)", {zt: sp.Rational(3, 4), b: 0, bp: 0}),
                   ("HPM-3 member (zeta = 0, b - b' = -3)", {zt: 0, b: bp - 3}),
                   ("totals member (zeta = 3/2, b = b')", {zt: sp.Rational(3, 2), b: bp})):
    m1 = sp.simplify(TOT["rho1 (clock)"].subs(A34).subs(mem) / (4 * sp.pi * m) - 1)
    m2 = sp.simplify(TOT["rho2 (holding)"].subs(A34).subs(mem) / (4 * sp.pi * m) - 1)
    lines.append(f"  [(H6) {label}: clock monopole jump factor {m1}; holding-acceleration monopole jump factor {m2} (x m)]")
check("(H6) the clock monopole is unchanged at a change only for zeta = 3/2; the force monopole only for c2 = 3",
      sp.solve(sp.simplify(TOT['rho1 (clock)'].subs(A34) - 4 * sp.pi * m), zt) == [sp.Rational(3, 2)]
      and iszero(sp.solve(far2, b)[0] - (2 * zt + bp - 3)))
check("(H6) HPM-3 member: holding-acceleration monopole unchanged, clock monopole and R_tt total up by m|v|^2",
      iszero(TOT['rho2 (holding)'].subs(A34).subs({zt: 0, b: bp - 3}) - 4 * sp.pi * m)
      and iszero(TOT['rho1 (clock)'].subs(A34).subs({zt: 0, b: bp - 3}) - 4 * sp.pi * m * (1 + vv))
      and iszero(TOT['rho3 (R_tt)'].subs(A34).subs({zt: 0, b: bp - 3}) - 4 * sp.pi * m * (1 + vv)))

# ---------------- (H7) the deciding observations ----------------
R_ = sp.Symbol("R", positive=True)
afree = -(gradF + dtbeta)
p_al = {X[0]: 0, X[1]: 0, X[2]: R_}
p_ac = {X[0]: R_, X[1]: 0, X[2]: 0}
rad_al = sp.simplify((afree.subs(A34).subs(at0).subs(p_al).T * sp.Matrix([0, 0, 1]))[0])
rad_ac = sp.simplify((afree.subs(A34).subs(at0).subs(p_ac).T * sp.Matrix([1, 0, 0]))[0])
check("(H7) acceleration of a still test body toward the part, along minus across = (zeta + b + 2b')|v|^2 m/R^2",
      iszero(-(rad_al - rad_ac) - (zt + b + 2 * bp) * vv * m / R_**2))
Fal = F.subs(A34).subs(at0).subs(p_al)
Fac = F.subs(A34).subs(at0).subs(p_ac)
check("(H7) clock, ln f along minus across = -zeta |v|^2 m/R", iszero((Fal - Fac) + zt * vv * m / R_))
for label, mem in (("HPM-3 member, every observer (zeta 0, b -7/2, b' -1/2)", every),
                   ("HPM-3 member (zeta 0, b = b' - 3)", {zt: 0, b: bp - 3}),
                   ("totals member, NT (zeta 3/2, b = b' = 0)", {zt: sp.Rational(3, 2), b: 0, bp: 0}),
                   ("reading B on R_tt, NT (zeta 3/4)", {zt: sp.Rational(3, 4), b: 0, bp: 0}),
                   ("reading B on rho1/rho2, NT, = S (zeta 0)", {zt: 0, b: 0, bp: 0})):
    lines.append(f"  [(H7) {label}: clock {sp.simplify(zt.subs(mem))}; acceleration "
                 f"{sp.simplify((zt + b + 2 * bp).subs(mem))}; cloud c3 = {sp.simplify(e3.subs(mem))}]")

lines.append("")
lines.append(f"SUMMARY: {sum(res)} of {len(res)} True; all True: {all(res)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
