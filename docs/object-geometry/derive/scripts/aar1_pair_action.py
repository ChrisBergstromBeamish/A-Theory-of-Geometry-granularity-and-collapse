"""aar1_pair_action.py -- DERIVE-ACTION-AT-ONCE-RULERS, section 2: the action at once of a moving part,
at the coefficient of the product of two amounts in A3.4's total rate (sympy, exact; every symbol general).

Run: python -I -B -X utf8 aar1_pair_action.py   (writes aar1_pair_action_output.txt beside itself)

The script carries nothing: each statement is carried by its proof in DERIVE-ACTION-AT-ONCE-RULERS.md.

Setting (section 2.3 of the derivation). Two parts a and p of the arrangement, every other part's amount set to zero
(the coefficient of E_a E_p in the total rate is the sum of the pair's own terms). z = x_p - x_a, r = |z|, n = z/r.
v = xdot_a / C, w = xdot_p / C. m_a = G E_a / C^4, m_p = G E_p / C^4, kappa = E_a m_p = E_p m_a.
A still point amount's rods on the grid of the sum, at the order of its amount: (m/r) H0(n),
H0(n) = 2[(1 - c) 1 + c n n]  (R4 on a grid round about the part; c a pure number).
A moving point amount's clock, at the order of its amount: ln f = -(m/r) Phi(n, v)   (Phi unknown, scale free);
its rods: (m/r)(H0(n) + Dm(n, v)).
Rates (law (L) for a moving part in a still field; the clock step for a part still at the moment):
  rate_a = -E_a grad ln f(x_a) + (E_a/(2 C^2)) grad h(xdot_a, xdot_a)   at the order of m_p.
(A1) With p still: the sum of the two rates is kappa * grad_z[(Phi(n,v) - 1 - (1/2) H0(n)(v,v)) / r] (exactly, in z).
(A2) A function q(n)/r with zero gradient on the punctured space has q = 0: so A3.4 gives Phi = 1 + (1/2) H0(n)(v,v).
(A3) Phi = 1 + (1 - c)|v|^2 + c (n.v)^2; its mean over directions 1 + |v|^2 (1 - 2c/3).
(A4) S0 (Phi = 1: a moving part acts as a still part of the same amount) leaves a residual for every c and v != 0.
(A5) Direction: Phi(n,v) - Phi(n',v) = c[(n.v)^2 - (n'.v)^2]: free of the direction for every n exactly when c = 0.
(A6) Both moving: with Phi_a, Phi_p from (A2), the sum is kappa grad_z[((1/2)Dm(n,v)(w,w) - (1/2)Dm(-n,w)(v,v))/r]:
     zero for Dm = 0, for Dm = alpha|v|^2 1, for Dm = alpha v v; not zero for Dm = alpha (n.v)^2 1 (exchange fails).
(A7) The terms linear in v and in w that a term joining the time and a place adds (a tilt
     (m/(C r))(b v + b'(n.v) n + b'' v x n)) cancel in the pair's total rate for every b, b', b'' (the tilt's entry
     E_a omega(x_a).xdot_a in a part's action is one function of the pair).
(A8) The amount of energy at the pair coefficient (p still, a free): entered once through p's clock factor, its part of
     the order kappa is kappa (1 - Phi)/r, which changes as a moves; entered through a's own factor, it is the same.
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aar1_pair_action_output.txt")
lines, results = [], []


def check(label, ok):
    ok = bool(ok)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


z = sp.Matrix(sp.symbols("z1:4", real=True))
r = sp.sqrt((z.T * z)[0])
n = z / r
v = sp.Matrix(sp.symbols("v1:4", real=True))
w = sp.Matrix(sp.symbols("w1:4", real=True))
c, kap, al = sp.symbols("c kappa alpha", real=True)
I3 = sp.eye(3)


def H0(nn):
    return 2 * ((1 - c) * I3 + c * nn * nn.T)


def quad(M, a, b=None):
    b = a if b is None else b
    return (a.T * M * b)[0]


def grad(expr):
    return sp.Matrix([sp.diff(expr, z[i]) for i in range(3)])


# Phi from (A2): the candidate
def Phi(nn, vv):
    return 1 + sp.Rational(1, 2) * quad(H0(nn), vv)


# (A1) p still. In units of kappa: rate_p = -E_p grad_y ln f_a(y) with ln f_a = -m_a Phi(n,v)/r, y = x_a + z:
#   rate_p / kappa = + grad_z (Phi(n,v)/r)
# rate_a / kappa: -grad_x ln f_p(x_a) with ln f_p = -m_p / |x_a - y|: grad_x(1/|x - y|) = -grad_z(1/r) -> -grad_z(1/r)
#   plus (1/2) grad_x [ H0(-n)(v,v) / r ] = -(1/2) grad_z [H0(n)(v,v)/r]   (H0 even in n)
PhiU = sp.Function("PhiU")  # an unknown scale-free function: represent Phi(n,v) by a symbol-valued function of n
# general identity: residual = grad_z[(Phi - 1 - 1/2 H0(v,v))/r] for every Phi; test with an arbitrary polynomial Phi
q1, q2, q3 = sp.symbols("q1 q2 q3", real=True)
Phi_trial = 1 + q1 * quad(I3, v) + q2 * (n.T * v)[0]**2 + q3 * (n.T * v)[0]
rate_p = grad(Phi_trial / r)
rate_a = -grad(1 / r) - sp.Rational(1, 2) * grad(quad(H0(n), v) / r)
total = rate_p + rate_a
expected = grad((Phi_trial - 1 - sp.Rational(1, 2) * quad(H0(n), v)) / r)
check("(A1) p still: the pair's total rate / kappa = grad_z[(Phi - 1 - H0(n)(v,v)/2)/r], for a general trial Phi",
      all(zero(total[i] - expected[i]) for i in range(3)))

# (A2) a scale-free q(n)/r with zero gradient vanishes: its radial derivative is -q/r^2
qf = sp.Function("q")(*(n[i] for i in range(3)))
radial = sp.simplify((z.T * grad(qf / r))[0] / r)   # n . grad (q(n)/r) = -q/r^2 (q homogeneous of degree 0)
check("(A2) n . grad(q(n)/r) = -q(n)/r^2 for every q of the direction alone (so zero gradient gives q = 0)",
      zero(radial + qf / r**2))
tot_A2 = grad(Phi(n, v) / r) + rate_a
check("(A2) with Phi = 1 + H0(n)(v,v)/2 the pair's total rate is zero (A3.4 met, every c, every v, every z)",
      all(zero(tot_A2[i]) for i in range(3)))

# (A3) the explicit form and its mean over directions
nv = (n.T * v)[0]
vv = (v.T * v)[0]
check("(A3) Phi = 1 + (1 - c)|v|^2 + c (n.v)^2", zero(Phi(n, v) - (1 + (1 - c) * vv + c * nv**2)))
th, ph, V = sp.symbols("theta phi_az V", real=True)
nsph = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
Phi_sph = 1 + (1 - c) * V**2 + c * (V * sp.cos(th))**2        # v along the third axis (a turn of the labels)
mean = sp.integrate(sp.integrate(Phi_sph * sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2 * sp.pi)) / (4 * sp.pi)
check("(A3) mean of Phi over directions = 1 + |v|^2 (1 - 2c/3)", zero(mean - (1 + V**2 * (1 - 2 * c / 3))))

# (A4) S0: Phi = 1
res_S0 = grad(1 / r) + rate_a
res_S0_expected = -sp.Rational(1, 2) * grad(quad(H0(n), v) / r)
check("(A4) S0 (Phi = 1): the residual is -(1/2) grad_z[H0(n)(v,v)/r]", all(zero(res_S0[i] - res_S0_expected[i]) for i in range(3)))
# not zero: its radial component is +(1/2) H0(n)(v,v)/r^2, and H0(n)(v,v) = 2[(1-c)|v|^2 + c (n.v)^2] is not zero for
# every n when v != 0 (at n along v it is 2|v|^2 for every c)
H0vv_along = sp.simplify(quad(H0(sp.Matrix([0, 0, 1])), sp.Matrix([0, 0, V])))
check("(A4) at n along v, H0(n)(v,v) = 2|v|^2 for every c: S0 fails for every c and every v != 0",
      zero(H0vv_along - 2 * V**2))

# (A5) direction dependence
n1 = sp.Matrix([0, 0, 1]); n2 = sp.Matrix([1, 0, 0]); vz = sp.Matrix([0, 0, V])
diff_dir = sp.simplify(Phi(n1, vz) - Phi(n2, vz))
check("(A5) Phi(along v) - Phi(across v) = c |v|^2 (zero for every v exactly when c = 0)", zero(diff_dir - c * V**2))

# (A6) both moving: Phi_a = Phi(n_ap, v) seen at p, Phi_p = Phi(n_pa, w) seen at a; rods of a moving part H0 + Dm
def total_both(Dm):
    # rate_p / kappa = grad_z[Phi(n, v)/r] + (1/2) grad_z[(H0(n) + Dm(n, v))(w,w)/r]   (x_p = x_a + z)
    # rate_a / kappa = -grad_z[Phi(-n, w)/r] - (1/2) grad_z[(H0(-n) + Dm(-n, w))(v,v)/r]
    rp = grad(Phi(n, v) / r) + sp.Rational(1, 2) * grad(quad(H0(n) + Dm(n, v), w) / r)
    ra = -grad(Phi(-n, w) / r) - sp.Rational(1, 2) * grad(quad(H0(-n) + Dm(-n, w), v) / r)
    return rp + ra


D0 = lambda nn, uu: sp.zeros(3, 3)
D1 = lambda nn, uu: al * (uu.T * uu)[0] * I3
D2 = lambda nn, uu: al * uu * uu.T
D3 = lambda nn, uu: al * (nn.T * uu)[0]**2 * I3
check("(A6) both moving, Dm = 0: the pair's total rate is zero", all(zero(x) for x in total_both(D0)))
check("(A6) both moving, Dm = alpha |v|^2 1 (exchange symmetric): zero", all(zero(x) for x in total_both(D1)))
check("(A6) both moving, Dm = alpha v v (exchange symmetric): zero", all(zero(x) for x in total_both(D2)))
t3 = total_both(D3)
check("(A6) both moving, Dm = alpha (n.v)^2 1 (exchange fails): not zero", not all(zero(x) for x in t3))

# (A7) a tilt made by a moving part, linear in its velocity: omega = (m/(C r))(b v + b' (n.v) n); the Lagrangian of a part
# gains E omega(x).xdot; in units of kappa and with xdot = C v: entry (b (v.w) + b' (n.v)(n.w))/r, the same for both parts
b, bp, bpp = sp.symbols("b bprime bsecond", real=True)


def tilt(nn, uu):          # (C r / m) omega made by a part moving with uu, seen in the direction nn from it
    return b * uu + bp * (nn.T * uu)[0] * nn + bpp * uu.cross(nn)


# the entry of part a: E_a omega_p(x_a).xdot_a; omega_p is made by p (velocity C w), seen from p in the direction -n
entry_a = (tilt(-n, w).T * v)[0] / r          # in units of kappa (E_a m_p = kappa; xdot_a = C v)
entry_p = (tilt(n, v).T * w)[0] / r           # E_p omega_a(x_p).xdot_p; omega_a seen from a in the direction n
check("(A7) the two entries are one function of the pair: E_a omega_p(x_a).xdot_a = E_p omega_a(x_p).xdot_p",
      zero(entry_a - entry_p))
# rate_a gains grad_{x_a} entry_a = -grad_z(entry_a); rate_p gains grad_{x_p} entry_p = +grad_z(entry_p)
tilt_total = -grad(entry_a) + grad(entry_p)
check("(A7) the tilt's terms linear in v and in w cancel in the pair's total rate, for every b, b', b''",
      all(zero(x) for x in tilt_total))

# (A8) the amount of energy at the pair coefficient, p still, a moving freely through what p sets (E_a = f gamma E0 the
# same along its path, crax2 (M1c)). Entered once through a's own clock factor: E_a + E_p, the same at every moment.
# Entered once through p's factor instead: gamma E0_a + E_p f_a(x_p) = E_a/f_p(x_a) + E_p (1 - m_a Phi/r); its part of the
# order kappa is kappa (1 - Phi(n, v))/r, which changes as a moves wherever Phi depends on the direction or exceeds 1.
tt = sp.Symbol("t", real=True)
zt = z - v * tt                                 # p fixed, a moving with v (t = C T): the vector from a to p
rt = sp.sqrt((zt.T * zt)[0])
nt = zt / rt
amount_p = (1 - (1 + sp.Rational(1, 2) * quad(H0(nt), v))) / rt
rate_p_amount = sp.simplify(sp.diff(amount_p, tt).subs(tt, 0))
check("(A8) through p's factor the amount's part of the order kappa, (1 - Phi)/r, changes as a moves (v != 0): its rate is not zero",
      not zero(rate_p_amount))

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
