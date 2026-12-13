"""aar2_curvature.py -- DERIVE-ACTION-AT-ONCE-RULERS, section 3: what the curvature on M3,1 says of the action of
section 2 (sympy, exact; every symbol general).

Run: python -I -B -X utf8 aar2_curvature.py   (writes aar2_curvature_output.txt beside itself)

The script carries nothing: each statement is carried by its proof in DERIVE-ACTION-AT-ONCE-RULERS.md.

(B1) The time-time Ricci component of g = eta + eps*hh, from the definitions (Christoffel symbols, Ricci), at the order
     of eps, with hh_tt = -2F, hh_ti = beta_i, hh_ij = k_ij (t = C T): R_tt = Lap F + d_t div beta - (1/2) d_t^2 tr k.
     Static: R_tt = Lap F (the clock curvature's sum, Lap f / f, at that order).
(B2) The field of a moving point amount at the order of its amount (section 2): F = -m Phi(n, v)/r,
     Phi = 1 + (1-c)|v|^2 + c (n.v)^2, k = (m/r) 2[(1-c) 1 + c n n], beta = (m/r)(b v + b'(n.v) n + b'' v x n),
     carried with the part (d_t = -v.grad). Away from the part:
       Lap F = 2 c m (3 (n.v)^2 - |v|^2)/r^3,
       R_tt  = (4c - 3 - (b - b')) m (3 (n.v)^2 - |v|^2)/r^3.
(B3) The total over a ball round the part (a flux through its sphere, every radius):
       clock curvature alone: 4 pi m [1 + |v|^2 (1 - 2c/3)];
       R_tt: 4 pi m [1 + |v|^2 (6 - 4c + b - b')/3]; with R_tt = 0 away from the part: 4 pi m (1 + |v|^2) for every c.
(B4) The values: the clock curvature free away from the part: c = 0; its total equal to 4 pi m: c = 3/2;
     R_tt free away from the part with no tilt (b = b' = 0): c = 3/4; S (c = 0, no tilt) gives R_tt != 0 away from it.
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aar2_curvature_output.txt")
lines, results = [], []


def check(label, ok):
    ok = bool(ok)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


t = sp.Symbol("t", real=True)
X = sp.symbols("x1:4", real=True)
co = (t,) + X
Ff = sp.Function("F")(*co)
bet = [sp.Function(f"beta{i+1}")(*co) for i in range(3)]
kk = [[sp.Function(f"k{min(i,j)+1}{max(i,j)+1}")(*co) for j in range(3)] for i in range(3)]
eta = sp.diag(-1, 1, 1, 1)
hh = sp.zeros(4, 4)
hh[0, 0] = -2 * Ff
for i in range(3):
    hh[0, i + 1] = hh[i + 1, 0] = bet[i]
    for j in range(3):
        hh[i + 1, j + 1] = kk[i][j]
etai = eta.inv()


def Gam1(a, b_, c_):   # first-order Christoffel symbols
    return sp.Rational(1, 2) * sum(etai[a, d] * (sp.diff(hh[d, c_], co[b_]) + sp.diff(hh[d, b_], co[c_]) - sp.diff(hh[b_, c_], co[d]))
                                   for d in range(4))


def Ric1(b_, d_):      # first-order Ricci: d_a Gam^a_bd - d_d Gam^a_ab
    return sp.expand(sum(sp.diff(Gam1(a, b_, d_), co[a]) - sp.diff(Gam1(a, a, b_), co[d_]) for a in range(4)))


Rtt = Ric1(0, 0)
lapF = sum(sp.diff(Ff, X[i], 2) for i in range(3))
divb = sum(sp.diff(bet[i], X[i]) for i in range(3))
trk = sum(kk[i][i] for i in range(3))
check("(B1) R_tt at the order of the fields = Lap F + d_t div beta - (1/2) d_t^2 tr k",
      zero(Rtt - (lapF + sp.diff(divb, t) - sp.Rational(1, 2) * sp.diff(trk, t, 2))))
check("(B1) with nothing changing in time and no tilt: R_tt = Lap F (the clock curvature at that order)",
      zero(Rtt.subs({b_: 0 for b_ in bet}).doit().replace(lambda e: isinstance(e, sp.Derivative) and t in e.variables, lambda e: 0) - lapF))

# (B2) the moving point amount
m, c, b, bp, bpp = sp.symbols("m c b bprime bsecond", real=True)
v = sp.Matrix(sp.symbols("v1:4", real=True))
xv = sp.Matrix(X)
zz = xv - v * t                     # place relative to the part, which moves with v (t = C T, v = xdot/C)
r = sp.sqrt((zz.T * zz)[0])
n = zz / r
nv = (n.T * v)[0]
vv = (v.T * v)[0]
Phi = 1 + (1 - c) * vv + c * nv**2
Fm = -m * Phi / r
km = (m / r) * 2 * ((1 - c) * sp.eye(3) + c * n * n.T)
vxn = v.cross(n)
bm = (m / r) * (b * v + bp * nv * n + bpp * vxn)
subsd = {Ff: Fm}
for i in range(3):
    subsd[bet[i]] = bm[i]
    for j in range(3):
        subsd[kk[i][j]] = km[i, j]
lapFm = sum(sp.diff(Fm, X[i], 2) for i in range(3))
divbm = sum(sp.diff(bm[i], X[i]) for i in range(3))
trkm = km.trace()
Rtt_m = lapFm + sp.diff(divbm, t) - sp.Rational(1, 2) * sp.diff(trkm, t, 2)
quadr = m * (3 * nv**2 - vv) / r**3
at0 = {t: 0}
check("(B2) Lap F = 2 c m (3 (n.v)^2 - |v|^2)/r^3 away from the part", zero((lapFm - 2 * c * quadr).subs(at0)))
check("(B2) R_tt = (4c - 3 - (b - b')) m (3 (n.v)^2 - |v|^2)/r^3 away from the part (b'' drops out)",
      zero((Rtt_m - (4 * c - 3 - (b - bp)) * quadr).subs(at0)))

# (B3) totals: flux through a sphere of radius R about the part, at t = 0; v along the third axis (a turn of labels)
R_, th, ph, V = sp.symbols("R theta phi_az V", positive=True)
sub_v = {v[0]: 0, v[1]: 0, v[2]: V}
nsph = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
pt = {X[0]: R_ * nsph[0], X[1]: R_ * nsph[1], X[2]: R_ * nsph[2], t: 0}


def flux(vec):
    integrand = sp.simplify(((vec.T * nsph)[0]).subs(sub_v).subs(pt) * R_**2 * sp.sin(th))
    return sp.simplify(sp.integrate(sp.integrate(integrand, (ph, 0, 2 * sp.pi)), (th, 0, sp.pi)))


gradF = sp.Matrix([sp.diff(Fm, X[i]) for i in range(3)])
vgrad = lambda e: sum(v[i] * sp.diff(e, X[i]) for i in range(3))
# R_tt = div[grad F - v div beta - (1/2) v (v.grad) tr k]  (d_t = -v.grad for fields carried with the part)
J_clock = gradF
J_full = gradF - v * divbm - sp.Rational(1, 2) * v * vgrad(trkm)
fc = flux(J_clock)
ff = flux(J_full)
check("(B3) total of the clock curvature = 4 pi m [1 + |v|^2 (1 - 2c/3)] (every radius)",
      zero(fc - 4 * sp.pi * m * (1 + V**2 * (1 - 2 * c / 3))))
check("(B3) total of R_tt = 4 pi m [1 + |v|^2 (6 - 4c + b - b')/3] (every radius)",
      zero(ff - 4 * sp.pi * m * (1 + V**2 * (6 - 4 * c + b - bp) / 3)))
ff_vac = ff.subs(b, 4 * c - 3 + bp)
check("(B3) with R_tt = 0 away from the part (b - b' = 4c - 3): total = 4 pi m (1 + |v|^2), for every c",
      zero(ff_vac - 4 * sp.pi * m * (1 + V**2)))
# divergence form used above
check("(B3) R_tt (carried fields) = div[grad F - v div beta - (1/2) v (v.grad) tr k]",
      zero((Rtt_m - sum(sp.diff(J_full[i], X[i]) for i in range(3))).subs(at0)))

# (B4) the values
check("(B4) clock curvature free away from the part: exactly c = 0", sp.solve(sp.Eq(2 * c, 0), c) == [0])
check("(B4) clock-curvature total equal to 4 pi m (v != 0): exactly c = 3/2", sp.solve(sp.Eq(1 - 2 * c / 3, 0), c) == [sp.Rational(3, 2)])
check("(B4) R_tt free away from the part with no tilt: exactly c = 3/4", sp.solve(sp.Eq(4 * c - 3, 0), c) == [sp.Rational(3, 4)])
check("(B4) S (c = 0 and no tilt) leaves R_tt = -3 m (3 (n.v)^2 - |v|^2)/r^3 away from the part, not zero",
      zero((Rtt_m.subs({c: 0, b: 0, bp: 0, bpp: 0}) + 3 * quadr.subs({c: 0})).subs(at0)))

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
