"""rax3_shear.py -- DERIVE-RULERS-ACROSS, route (c): what A is, the roundness of the step's point amount, and the
worked example (sympy exact; mpmath at 50 digits for the worked example; an independent quadrature at 30 digits).

Run: python -I -B -X utf8 rax3_shear.py   (writes rax3_shear_output.txt beside itself)

The script carries nothing: each result is carried by its proof in DERIVE-RULERS-ACROSS.md, sections 3.3 and 3.5.

(c1) Labels adapted to the clock: u = f, and theta^1, theta^2 constant along each line of force. Then
     h = N^2 df^2 + gamma(f, theta), N = C^2/(f g) (the own step along the force per step of f), and
     gamma = w * gammahat with w = sqrt(det gamma) and det gammahat = 1. The second fundamental form of the
     surfaces of equal clock rate is II = (1/(2N)) d_f gamma; its trace (the mean curvature H) is (1/N) d_f ln w,
     free of gammahat; its trace-free part, the shear of the lines of force, is (w/(2N)) d_f gammahat.
     The family h_A is gammahat -> any unimodular symmetric form (A = gammahat^-1 gammahat_A): it keeps H and
     changes only the shear. Zero shear exactly when d_f gammahat = 0.
(c2) Hess_h f restricted to the surface of equal clock rate is |df|_h II (|df|_h = 1/N), so the across part of
     the gradient of the holding acceleration w = C^2 d ln f is g II: the across tidal reading, trace-free part
     g * shear.
(c3) One point amount on its own rods (h = ds^2/Y^2 + s^2 dOmega^2, f = Y): II = (Y/s) gamma, the shear is zero.
(c4) The theorem's algebra: every symmetric trace-free Q that is not zero has an eigen-direction v with
     Q v != 0 such that Q restricted to the plane across v is not a multiple of the identity there. With rods
     1 and f = f0 + x^T Q x/2 (the place p where the forces cancel, in labels where the rods there are 1), the
     shear at p + eps v is tf(Q across v)/(eps |Q v|): no bound as eps -> 0.
(c5) WORKED EXAMPLE (not load bearing): two equal point amounts at z = +D and z = -D, in the limit of vanishing
     amounts (every reading on file: flat rods). Psi = (z - D)/r1 + (z + D)/r2 labels the lines of force
     (grad Psi . grad phi = 0, phi = -1/r1 - 1/r2 per unit amount); grad phi = (1/rho) * (d_z Psi, -d_rho Psi).
     The departure of the rods across from the round-across reading (zero shear, carried from infinite distance):
     lambda = 2 sin(Theta)^2/(rho^2 |grad phi|), cos(Theta) = Psi/2; on the midplane lambda = (r/p)^3, also from
     integrating the shear (exact). Values at 50 digits at two places; an independent quadrature of the shear
     along the line of force at 30 digits at the place off the midplane.
"""
import os
import sympy as sp
import mpmath as mp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rax3_shear_output.txt")
lines, results = [], []


def check(label, ok):
    ok = bool(ok)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


# ---------------- (c1), (c2): adapted labels ----------------
fv = sp.Symbol("f", positive=True)
Nf = sp.Function("N")(fv)
w = sp.Function("w")(fv)
p = sp.Function("p")(fv)
q = sp.Function("q")(fv)
gh = sp.Matrix([[p, q], [q, (1 + q**2) / p]])
check("(c1a) det gammahat = 1", zero(gh.det() - 1))
gam = w * gh
II = gam.diff(fv) / (2 * Nf)
Hm = sp.simplify((gam.inv() * II).trace())
check("(c1b) H = tr(gamma^-1 II) = (1/N) d_f ln w, free of gammahat (p, q)", zero(Hm - sp.diff(sp.log(w), fv) / Nf))
shear = sp.simplify(II - Hm / 2 * gam)
check("(c1c) the trace-free part of II (the shear) is (w/(2N)) d_f gammahat",
      all(zero(x) for x in (shear - w / (2 * Nf) * gh.diff(fv))))
check("(c1d) the shear is zero exactly when d_f p = d_f q = 0 (gammahat carried unchanged along the line)",
      all(zero(x) for x in (w / (2 * Nf) * gh.diff(fv)).subs({sp.Derivative(p, fv): 0, sp.Derivative(q, fv): 0})))
# (c2) the Hessian of f across: in labels (f, th1, th2) with h = diag(N^2, gamma), Hess f(d_a, d_b) = -Gamma^f_ab
th1, th2 = sp.symbols("theta1 theta2")
Nx = sp.Function("N")(fv, th1, th2)
wx = sp.Function("w")(fv, th1, th2)
px = sp.Function("p")(fv, th1, th2)
qx = sp.Function("q")(fv, th1, th2)
ghx = sp.Matrix([[px, qx], [qx, (1 + qx**2) / px]])
gx = wx * ghx
H3 = sp.diag(Nx**2, gx)
H3inv = sp.diag(1 / Nx**2, gx.inv())
co = (fv, th1, th2)
Gam_f = lambda a, b: sum(H3inv[0, l] * (sp.diff(H3[l, a], co[b]) + sp.diff(H3[l, b], co[a]) - sp.diff(H3[a, b], co[l])) / 2 for l in range(3))
Hess_ab = sp.Matrix(2, 2, lambda i, j: -Gam_f(i + 1, j + 1))   # Hess f = d_a d_b f - Gamma^k_ab d_k f, with d_k f = delta_k^f
IIx = gx.diff(fv) / (2 * Nx)
check("(c2a) Hess_h f across = (1/N) II = |df|_h II, for every N, w, gammahat (functions of the place)",
      all(zero(x) for x in (Hess_ab - IIx / Nx)))
check("(c2b) |df|_h^2 = h^ff = 1/N^2 in these labels, so |df|_h = 1/N for N > 0", zero(H3inv[0, 0] - 1 / Nx**2))

# ---------------- (c3) one point amount ----------------
s = sp.Symbol("s", positive=True)
Ys = sp.Function("Y")(s)
gam_pt = s**2 * sp.eye(2)          # the round sphere in angle labels, up to the angular factor (sin^2 in the second entry)
II_pt = gam_pt.diff(s) / (2 * (1 / Ys))   # unit normal: |d_s|_h = 1/Y
check("(c3) one point amount: II = (Y/s) gamma (umbilic), its shear is zero", all(zero(x) for x in (II_pt - Ys / s * gam_pt)))

# ---------------- (c4) the theorem's algebra ----------------
l1, l2 = sp.symbols("lambda1 lambda2", real=True)
l3 = -l1 - l2
ev = (l1, l2, l3)
tf_parts = [(ev[(i + 1) % 3] - ev[(i + 2) % 3]) / 2 for i in range(3)]   # trace-free part of Q across e_i
sol = sp.solve(tf_parts, (l1, l2), dict=True)
check("(c4a) all three trace-free parts across the eigen-directions vanish only for Q = 0 (trace zero)",
      sol == [{l1: 0, l2: 0}])
check("(c4b) at least one eigenvalue of a nonzero trace-free Q is nonzero along an eigen-direction whose across part "
      "is not a multiple of 1: if lambda1 != 0 and the part across e1 vanishes (lambda2 = lambda3 = -lambda1/2), the part across e3 "
      "is (lambda1 - lambda2)/2 = 3 lambda1/4 != 0 with lambda3 = -lambda1/2 != 0",
      zero(tf_parts[2].subs(l2, -l1 / 2) - sp.Rational(3, 4) * l1) and zero(l3.subs(l2, -l1 / 2) + l1 / 2))
epsv = sp.Symbol("epsilon", positive=True)
lam_abs = sp.Symbol("abs_lambda_i", positive=True)
tfp = sp.Symbol("abs_tau", positive=True)
# rods 1, f = f0 + x^T Q x / 2 with Q = diag(l1, l2, l3): at x = eps e_i, grad f = eps l_i e_i, the plane across is e_i-perp,
# Hess f there is Q, so II = Q|across / (eps |l_i|) and its trace-free part has size |tau|/(eps |l_i|)
Qd = sp.diag(l1, l2, l3)
gradf = Qd * sp.Matrix([epsv, 0, 0])
check("(c4c) at p + eps e1: grad f = eps lambda1 e1 (the force line along e1), the plane across is spanned by e2, e3",
      all(zero(x) for x in (gradf - sp.Matrix([epsv * l1, 0, 0]))))
check("(c4d) the size of the shear there, |tau|/(eps |lambda_i|), has no bound as eps -> 0 (tau != 0)",
      sp.limit(tfp / (epsv * lam_abs), epsv, 0, "+") == sp.oo)

# ---------------- (c5) WORKED EXAMPLE: two equal point amounts, vanishing amounts ----------------
rho, z, Dd = sp.symbols("rho z D", positive=True)
zz = sp.Symbol("z", real=True)
r1 = sp.sqrt(rho**2 + (zz - Dd)**2)
r2 = sp.sqrt(rho**2 + (zz + Dd)**2)
phi = -1 / r1 - 1 / r2
Psi = (zz - Dd) / r1 + (zz + Dd) / r2
gphi = sp.Matrix([sp.diff(phi, rho), sp.diff(phi, zz)])
gPsi = sp.Matrix([sp.diff(Psi, rho), sp.diff(Psi, zz)])
check("(c5a) grad Psi . grad phi = 0: Psi is constant along every line of force", zero(gphi.dot(gPsi)))
check("(c5b) grad phi = (1/rho)(d_z Psi, -d_rho Psi): the flux between the lines Psi and Psi + dPsi, per azimuth, is |dPsi|",
      zero(gphi[0] - gPsi[1] / rho) and zero(gphi[1] + gPsi[0] / rho))
absg = sp.sqrt(gphi.dot(gphi))
Theta_cos = Psi / 2
lam = 2 * (1 - Theta_cos**2) / (rho**2 * absg)
pm = sp.Symbol("p", positive=True)
lam_mid = sp.simplify(lam.subs(zz, 0).subs(rho, pm))
check("(c5c) on the midplane (z = 0, rho = p): lambda = (r/p)^3, r = sqrt(p^2 + D^2)",
      zero(lam_mid - ((pm**2 + Dd**2) / pm**2)**sp.Rational(3, 2)))
# the same from integrating the shear along the midplane line of force (straight, by symmetry)
Hphi = sp.Matrix([[sp.diff(phi, rho, 2), sp.diff(phi, rho, zz)], [sp.diff(phi, rho, zz), sp.diff(phi, zz, 2)]])
k_m = (sp.diff(phi, zz, 2) / sp.diff(phi, rho)).subs(zz, 0)          # across in the meridional direction (e_z on the midplane)
k_az = (sp.diff(phi, rho) / rho / sp.diff(phi, rho)).subs(zz, 0)     # across in the azimuthal direction: (d_rho phi / rho)/|grad phi|
dk = sp.simplify((k_m - k_az).subs(rho, pm))
check("(c5d) on the midplane kappa_m - kappa_az = -3 D^2/(r^2 p)", zero(dk + 3 * Dd**2 / ((pm**2 + Dd**2) * pm)))
pp_ = sp.Symbol("pp", positive=True)
lnlam_int = -sp.integrate(dk.subs(pm, pp_), (pp_, pm, sp.oo))
check("(c5e) ln lambda = -int_p^oo (kappa_m - kappa_az) dp' = (3/2) ln((p^2 + D^2)/p^2): the shear integrated gives (c5c)",
      zero(sp.simplify(lnlam_int - sp.Rational(3, 2) * sp.log((pm**2 + Dd**2) / pm**2))))
check("(c5f) approaching the place where the forces cancel along the midplane (p -> 0): lambda has no bound",
      sp.limit(lam_mid, pm, 0, "+") == sp.oo)
# far away along any line, lambda -> 1
check("(c5g) far away on the midplane lambda -> 1 (the round class of infinite distance)", sp.limit(lam_mid, pm, sp.oo) == 1)

# numbers at 50 digits (units of D: D = 1)
mp.mp.dps = 60
places = {"midplane, rho = D, z = 0": (sp.Integer(1), sp.Integer(0)),
          "off the midplane, rho = D, z = D/2": (sp.Integer(1), sp.Rational(1, 2))}
vals = {}
for name, (rv, zv) in places.items():
    L = sp.nsimplify(sp.simplify(lam.subs({Dd: 1, rho: rv, zz: zv})))
    # the half difference of the principal curvatures (the shear's eigenvalue), units 1/D
    gr = gphi.subs({Dd: 1, rho: rv, zz: zv})
    Hx = Hphi.subs({Dd: 1, rho: rv, zz: zv})
    ag = sp.sqrt(gr.dot(gr))
    tvec = sp.Matrix([-gr[1], gr[0]]) / ag           # meridional across direction
    kmv = (tvec.T * Hx * tvec)[0] / ag
    kaz = gr[0] / (rv * ag)
    half = sp.simplify((kmv - kaz) / 2)
    vals[name] = (L, half)
    lines.append(f"      {name}: lambda (exact) = {sp.simplify(L)}")
    lines.append(f"          lambda          = {sp.N(L, 55)}  (shown to 50 significant digits: {mp.nstr(mp.mpf(str(sp.N(L, 60))), 50)})")
    lines.append(f"          1/sqrt(lambda)  = {mp.nstr(1 / mp.sqrt(mp.mpf(str(sp.N(L, 60)))), 50)}  (the round-across reading's factor on the meridional own length)")
    lines.append(f"          (kappa_m - kappa_az)/2 = {mp.nstr(mp.mpf(str(sp.N(half, 60))), 50)} per D  (half the difference of the principal curvatures)")
check("(c5h) midplane rho = D: lambda = 2 sqrt(2) exactly", zero(vals["midplane, rho = D, z = 0"][0] - 2 * sp.sqrt(2)))

# independent quadrature at 30 digits off the midplane: ln lambda = -int (kappa_m - kappa_az) dl along the line of force
mp.mp.dps = 30
Dn = mp.mpf(1)


def fields(R_, Z_):
    a1 = mp.sqrt(R_**2 + (Z_ - Dn)**2)
    a2 = mp.sqrt(R_**2 + (Z_ + Dn)**2)
    gR = R_ / a1**3 + R_ / a2**3
    gZ = (Z_ - Dn) / a1**3 + (Z_ + Dn) / a2**3
    # second derivatives of phi = -1/a1 - 1/a2
    def hess(zc, a):
        return (1 / a**3 - 3 * R_**2 / a**5, -3 * R_ * (Z_ - zc) / a**5, 1 / a**3 - 3 * (Z_ - zc)**2 / a**5)
    h1, h2 = hess(Dn, a1), hess(-Dn, a2)
    return gR, gZ, h1[0] + h2[0], h1[1] + h2[1], h1[2] + h2[2], a1, a2


def psi(R_, Z_):
    a1 = mp.sqrt(R_**2 + (Z_ - Dn)**2)
    a2 = mp.sqrt(R_**2 + (Z_ + Dn)**2)
    return (Z_ - Dn) / a1 + (Z_ + Dn) / a2


R0, Z0 = mp.mpf(1), mp.mpf(1) / 2
c0 = psi(R0, Z0)
Th = mp.acos(c0 / 2)


def z_on_line(Rv):
    # the line of force through (R0, Z0): Psi(rho, Z) = c0. d_Z Psi = rho * d_rho phi > 0, so one root in Z for each rho;
    # rho grows monotonically along every line outward (d_rho phi > 0), so rho is the parameter (Z is not monotonic)
    zc = Rv * mp.cos(Th) / mp.sin(Th)
    wdt = 10 * Rv + 10
    return mp.findroot(lambda Zv: psi(Rv, Zv) - c0, (zc - wdt, zc + wdt), solver="anderson")


def integrand(Rv):
    Zv = z_on_line(Rv)
    gR, gZ, hRR, hRZ, hZZ, a1, a2 = fields(Rv, Zv)
    ag = mp.sqrt(gR**2 + gZ**2)
    tR, tZ = -gZ / ag, gR / ag
    km = (tR * tR * hRR + 2 * tR * tZ * hRZ + tZ * tZ * hZZ) / ag
    kaz = gR / (Rv * ag)
    # dl/d rho along the line: the unit tangent is (gR, gZ)/ag, so dl = d rho * ag/gR
    return (km - kaz) * ag / gR


chk = psi(R0, z_on_line(R0)) - c0
chk2 = z_on_line(R0) - Z0
lnlam_q = -mp.quad(integrand, [R0, R0 + 1, R0 + 10, mp.inf])
lam_q = mp.e**lnlam_q
lam_exact = mp.mpf(str(sp.N(vals["off the midplane, rho = D, z = D/2"][0], 40)))
lines.append(f"      quadrature (30 digits) off the midplane: lambda = {mp.nstr(lam_q, 25)}; closed form = {mp.nstr(lam_exact, 25)}")
check("(c5i) the shear integrated along the line of force (quadrature, 30 digits) gives the closed form to 20 digits",
      abs(lam_q - lam_exact) < mp.mpf(10)**(-20) * lam_exact and abs(chk) < mp.mpf(10)**(-25) and abs(chk2) < mp.mpf(10)**(-25))

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
