# CHECK-TH-AND-SMALL: an independent recomputation of DERIVE-TH-AND-SMALL.
# Written by the checker; none of the deriver's functions is imported or copied.
# Exact with sympy and Fractions; constants with mpmath at 80 digits (50 compared).
# Run: python -I -B -X utf8 check_th_small.py
from fractions import Fraction
import sympy as sp
import mpmath as mp

mp.mp.dps = 80
OUT = []


def chk(tag, ok, note=""):
    OUT.append((tag, bool(ok)))
    print(f"{tag}: {'PASS' if ok else 'FAIL'}  {note}")


I = sp.I
# ---------------------------------------------------------------- TS-1
# K1. |A|^2 = sum_ij p_i p_j exp(i(theta_i - theta_j)); each theta_i - theta_j depends only on
# K_i - K_j, which a common shift K0 leaves alone. Checked for N = 4 modes in 3+1 dimensions.
N = 4
p = sp.symbols("p1:5", positive=True)
w = sp.symbols("w1:5", nonnegative=True)
kv = [sp.symbols(f"k{j}x k{j}y k{j}z", real=True) for j in range(1, N + 1)]
X = sp.symbols("x y z", real=True)
t = sp.symbols("t", real=True)
K0 = sp.symbols("q_x q_y q_z", real=True)
Om = sp.symbols("Omega", real=True)


def phase(k, om):
    return sum(k[i] * X[i] for i in range(3)) - om * t


th = [phase(kv[j], w[j]) for j in range(N)]
th_s = [phase([kv[j][i] + K0[i] for i in range(3)], w[j] + Om) for j in range(N)]
th0 = phase(K0, Om)
diffs_same = all(sp.expand(th_s[i] - th_s[j] - (th[i] - th[j])) == 0 for i in range(N) for j in range(N))
chk("K1a every phase difference is kept by the shift (so |A|^2 = sum p_i p_j e^{i(th_i-th_j)} is kept)", diffs_same)
A = sum(p[j] * sp.exp(I * th[j]) for j in range(N))
As = sum(p[j] * sp.exp(I * th_s[j]) for j in range(N))
chk("K1b A_shifted = exp(i theta0) * A (3+1 dimensions, N = 4)", sp.simplify(sp.expand(As - sp.exp(I * th0) * A)) == 0)

# K2. The integrated cross term (registry 2.7, v0.11): a wave on a ring of length 2*pi with
# integer wave numbers, two modes sharing one wave number but not one frequency (so the
# cross terms survive the integral). Overlap O(x0,t0) = (1/2pi) Int conj(psi(x,t)) psi(x+x0,t+t0) dx.
xx, x0, t0, tt = sp.symbols("xx x0 t0 tt", real=True)
b = [sp.Rational(1, 2), sp.Rational(1, 3) * (1 + I), sp.Rational(1, 4) - I / 5]
kk = [2, 2, -1]
ww = [sp.Integer(3), sp.Integer(5), sp.Rational(7, 2)]
k0i, Om2 = 3, sp.Rational(11, 3)


def psi(xv, tv, ks, ws):
    return sum(b[j] * sp.exp(I * (ks[j] * xv - ws[j] * tv)) for j in range(3))


def overlap(ks, ws):
    integrand = sp.expand(sp.conjugate(psi(xx, tt, ks, ws)) * psi(xx + x0, tt + t0, ks, ws))
    return sp.simplify(sp.integrate(integrand, (xx, 0, 2 * sp.pi)) / (2 * sp.pi))


O1 = overlap(kk, ww)
O2 = overlap([k + k0i for k in kk], [om + Om2 for om in ww])
chk("K2 integrated cross term: O_shifted = exp(i(k0 x0 - Omega t0)) * O, cross terms of equal wave numbers kept",
    sp.simplify(sp.expand(O2 - sp.exp(I * (k0i * x0 - Om2 * t0)) * O1)) == 0)

# K3. K0 = lambda*Kbar keeps the centre velocity C^2 kbar/wbar (3D) and multiplies the own energy by (1+lambda).
C, lam, Q = sp.symbols("C lambda Q", positive=True)
kb = sp.Matrix(sp.symbols("a1 a2 a3", real=True))
wb = sp.symbols("wbar", positive=True)
v_old = C ** 2 * kb / wb
v_new = C ** 2 * (kb * (1 + lam)) / (wb * (1 + lam))
E0_old = Q * sp.sqrt(wb ** 2 - C ** 2 * (kb.T * kb)[0])
E0_new = Q * sp.sqrt(((1 + lam) * wb) ** 2 - C ** 2 * (1 + lam) ** 2 * (kb.T * kb)[0])
chk("K3a K0 = lambda*Kbar keeps the own frame (centre velocity)", sp.simplify(v_new - v_old) == sp.zeros(3, 1))
chk("K3b own energy becomes (1+lambda)*E0", sp.simplify(E0_new - (1 + lam) * E0_old) == 0)

# K4. The energy rises by the factor (1+lambda) in EVERY frame (boost along x, any beta): so TS-1
# denies a cap in each of the four frames FRAME-AUDIT U1 lists (own, sender's, O's, A's via one factor).
beta = sp.symbols("beta", real=True)
g = 1 / sp.sqrt(1 - beta ** 2)
wF = g * (wb - beta * C * kb[0])          # the mean four-wavevector's frequency in the boosted frame
wF_shift = g * ((1 + lam) * wb - beta * C * (1 + lam) * kb[0])
chk("K4 mean frequency (so energy Q*wbar) in a frame moving at beta*C: (1+lambda) times, every beta",
    sp.simplify(wF_shift - (1 + lam) * wF) == 0)

# K5. A general K0 changes the own frame, and then NEAREST's least d+ read in the new own frame
# changes. Exact example, 1+1 dimensions, C = 1, duo with half the action at K1 = (k 0, w 2) and K2 = (k 1, w 4).
# Zero set: dk*x - dw*t = pi(2m+1). On the line a*x - b*t = pi the least |x|+|t| is pi/max(|a|,|b|) (Holder).
def least_dplus_in_frame(dk, dw, u):
    gg = 1 / sp.sqrt(1 - u ** 2)
    a = gg * (dk - u * dw)
    bb = gg * (dw - u * dk)
    return sp.pi / sp.Max(sp.Abs(a), sp.Abs(bb))


K1 = (sp.Integer(0), sp.Integer(2))
K2 = (sp.Integer(1), sp.Integer(4))
dk, dw = K2[0] - K1[0], K2[1] - K1[1]
kbar = (K1[0] + K2[0]) / 2
wbar = (K1[1] + K2[1]) / 2
u_own = kbar / wbar
d_own = sp.nsimplify(least_dplus_in_frame(dk, dw, u_own))
lam1 = sp.Rational(5, 2)
u_lam = (kbar * (1 + lam1)) / (wbar * (1 + lam1))
d_lam = sp.nsimplify(least_dplus_in_frame(dk, dw, u_lam))
Om_pure = sp.Integer(9)                    # K0 = (0, 9): a pure frequency shift in O's frame
u_pure = kbar / (wbar + Om_pure)
d_pure = sp.nsimplify(least_dplus_in_frame(dk, dw, u_pure))
chk("K5a K0 = lambda*Kbar: same own frame, same least d+ in it", u_lam == u_own and sp.simplify(d_lam - d_own) == 0,
    f"u_own={u_own}, d_own={d_own}")
chk("K5b K0 = (0, 9) in O's frame: own frame moves (u 1/6 -> 1/24) and the least d+ in the own frame changes",
    u_pure != u_own and sp.simplify(d_pure - d_own) != 0, f"u_new={u_pure}, d_new={sp.N(d_pure, 20)} vs {sp.N(d_own, 20)}")
# the zero set itself is unchanged in both cases (K1b); only the frame in which d+ is read moved.

# ---------------------------------------------------------------- TS-2
# K6. The pure-time floor wbar*t >= pi/2 at every zero (every w_j >= 0) from
# f(u) = cos u + (2/pi)(u + sin u) - 1 >= 0 for u >= 0 (Re A = 0 and Im A = 0 at a zero).
f = lambda u: mp.cos(u) + (2 / mp.pi) * (u + mp.sin(u)) - 1
fp = lambda u: -mp.sin(u) + (2 / mp.pi) * (1 + mp.cos(u))
# (a) tail: for u >= u1 with (2/pi)u1 >= 1 + sqrt(1 + 4/pi^2), f > 0 since cos + (2/pi) sin >= -sqrt(1+4/pi^2)
u1 = (1 + mp.sqrt(1 + 4 / mp.pi ** 2)) * mp.pi / 2
# (b) near pi: f(pi) = 0, f'(pi) = 0, f'' = -cos u - (2/pi) sin u >= cos(0.4) - (2/pi) sin(0.4) > 0 on [pi-0.4, pi+0.4]
fpp_min = mp.cos(mp.mpf("0.4")) - (2 / mp.pi) * mp.sin(mp.mpf("0.4"))
# (c) the rest, [0, pi-0.4] and [pi+0.4, u1]: a grid with the Lipschitz bound |f'| <= 1 + 4/pi.
Lf = 1 + 4 / mp.pi
ok = True
h_grid = mp.mpf(1) / 20000
u = mp.mpf(0)
while u <= u1:
    if not (mp.pi - mp.mpf("0.4") < u < mp.pi + mp.mpf("0.4")):
        val = f(u)
        if u > mp.mpf("0.001"):
            if val - Lf * h_grid < 0:
                ok = False
                break
        else:
            # near 0: f(u) >= (4/pi)u - u^2/2 - u^3/6... f(0) = 0 and f'(0) = 4/pi > 0; f' > 0 on [0, 0.001]
            if fp(u) <= 0:
                ok = False
                break
    u += h_grid
chk("K6a f(u) = cos u + (2/pi)(u + sin u) - 1 >= 0 on u >= 0 (grid+Lipschitz, convexity at pi, tail)",
    ok and fpp_min > 0 and mp.almosteq(f(mp.pi), 0, 1e-70) and mp.almosteq(fp(mp.pi), 0, 1e-70), f"u1={mp.nstr(u1, 8)}")
hb, Ecap, T = sp.symbols("hbar E_cap T", positive=True)
hh = 2 * sp.pi * hb
Dl = 2 * Ecap / hb
chk("K6b duo(hbar; 0, 2E_cap/hbar): energy E_cap, first zero pi/Delta = h/(4 E_cap)",
    sp.simplify(hb * Dl / 2 - Ecap) == 0 and sp.simplify(sp.pi / Dl - hh / (4 * Ecap)) == 0)
chk("K6c one inequality, two caps: E_cap/(h/(4T)) = T/(h/(4E_cap))", sp.simplify(Ecap / (hh / (4 * T)) - T / (hh / (4 * Ecap))) == 0)

# ---------------------------------------------------------------- TS-3
bt = sp.symbols("b", real=True)
kD = sp.sqrt((1 + bt) / (1 - bt))
Kt = sp.symbols("K", positive=True)
sol = sp.solve(sp.Eq(kD, Kt), bt)
chk("K7 for every K > 0 there is beta in (-1,1) with gamma(1+beta) = K: beta = (K^2-1)/(K^2+1)",
    len(sol) == 1 and sp.simplify(sol[0] - (Kt ** 2 - 1) / (Kt ** 2 + 1)) == 0)
# single-direction light has own energy zero: a cap on a packet's own energy does not cap it
ws = sp.symbols("s1:4", positive=True)
ps = sp.symbols("r1:4", positive=True)
E_l = sum(ps[j] * ws[j] for j in range(3))
P_l = sum(ps[j] * ws[j] / C for j in range(3))   # every mode along one direction, |k| = w/C
chk("K8 light along one direction: E^2 - C^2 P^2 = 0 (no own frame, own energy 0)", sp.simplify(E_l ** 2 - C ** 2 * P_l ** 2) == 0)

# ---------------------------------------------------------------- TH-1
half_pi = mp.pi / 2
vals = {
    "pi/2": ("1.5707963267948966192313216916397514420985846996876", mp.pi / 2),
    "2/pi": ("0.63661977236758134307553505349005744813783858296183", 2 / mp.pi),
    "pi/4": ("0.78539816339744830961566084581987572104929234984378", mp.pi / 4),
    "4/pi": ("1.2732395447351626861510701069801148962756771659237", 4 / mp.pi),
}
for name, (s, v) in vals.items():
    chk(f"K9 {name} as printed (50 significant digits) equals the value rounded at 50", mp.nstr(v, 50) == s, s)
yy = mp.findroot(lambda y: mp.tan(y) - 2 * y, mp.mpf("1.1655"))
ustar = 2 * yy
kc = (1 - mp.cos(ustar)) / ustar
# independent: maximise (1-cos u)/u directly
kc2 = max((1 - mp.cos(mp.mpf(i) / 1000)) / (mp.mpf(i) / 1000) for i in range(2300, 2360))
chk("K10 kappa_c = max (1-cos u)/u from tan y = 2y, 50 digits as printed",
    mp.nstr(kc, 50) == "0.72461135377670847573899045352563178434786510183839" and abs(kc - kc2) < 1e-6, mp.nstr(kc, 50))
chk("K11 h/4 = 1.6565175375e-34 J s exactly from h = 6.62607015e-34 J s (SI defining value)",
    Fraction(662607015, 10 ** 42) / 4 == Fraction(16565175375, 10 ** 44))
TH = sp.symbols("T_H", positive=True)
chk("K12 hbar/T_H = h/(4T) iff T_H = (2/pi)T; REG-IN: T_H = (4/pi)T",
    sp.solve(sp.Eq(hb / TH, hh / (4 * T)), TH) == [2 * T / sp.pi] and sp.solve(sp.Eq(hb / TH, hh / (8 * T)), TH) == [4 * T / sp.pi])

# ---------------------------------------------------------------- TH-2
E0, sig, cP, phi, tau, kap = sp.symbols("E_0 sigma c_P phi tau_A kappa", positive=True)
s_share = sig * cP / phi
chk("K13 E_q*W_q = (E0*s)*(phi*tau_A) = E0*sigma*c_P*tau_A: phi cancels", sp.simplify(E0 * s_share * phi * tau - E0 * sig * cP * tau) == 0)
# the edge: E_cap sigma c tau = kappa hbar; T_O = phi*tau_O; T_H = T_O/kappa with kappa = pi/2 -> (2/pi) T_O
a_, b_ = sp.symbols("a b", positive=True)    # sigma*c_P at the kappa-edge and at the edge of EDGE-CLOCK's P-ID (kappa = 1)
tau_k = kap * hb / (Ecap * a_)
tau_1 = hb / (Ecap * b_)
TH_k = phi * tau_k / kap
chk("K14 T_H = T_O/kappa equals the depth of EDGE-CLOCK's hbar-edge exactly when sigma*c_P is one number at the two edges",
    sp.solve(sp.Eq(TH_k, phi * tau_1), b_) == [a_])
eps_O = kap * hb / (phi * tau_k)
chk("K15a mixed frames: E_cap (sender's own units)/eps_O (O's units) = phi/(sigma c_P) = 1/s at the edge",
    sp.simplify(Ecap / eps_O - phi / a_) == 0)
chk("K15b converted into O's units: (E_cap * s)/eps_O = 1 at the edge (D9)", sp.simplify(Ecap * (a_ / phi) / eps_O - 1) == 0)
p1, p2, t1, t2 = sp.symbols("phi1 phi2 tau1 tau2", positive=True)
e1, e2 = kap * hb / (p1 * t1), kap * hb / (p2 * t2)
chk("K16 TH-3: phi_i eps_i = kappa hbar/tau_i (one floor in A's units iff tau equal); eps equal iff phi*tau equal",
    sp.simplify(p1 * e1 - kap * hb / t1) == 0 and sp.solve(sp.Eq(e1, e2), t2) == [p1 * t1 / p2])

# ---------------------------------------------------------------- FLIGHT, tested directly
L = sp.symbols("L", positive=True)
nmod = 5
wl = sp.symbols("v1:6", positive=True)
pl = sp.symbols("m1:6", positive=True)
# light along one direction n (take n = x): k_j = w_j/C; the flight from sending to registration is (L, L/C)
A_path = sum(pl[j] * sp.exp(I * ((wl[j] / C) * L - wl[j] * (L / C))) for j in range(nmod)) / sum(pl)
chk("K17 light along one direction: A at its own flight (L n, L/C) = 1 for every L (no zero on its path, any eta < 1)",
    sp.simplify(A_path - 1) == 0)
A_zero = sum(pl) / sum(pl)
chk("K18 the identity step X = 0 has |A| = 1: at eta = 0 no act of NEAREST keeps the configuration", sp.simplify(A_zero - 1) == 0)
# its least d+ read in a frame moving along n at beta*C: zeros at |n.x/C - t| = s0 (frame-free phase), d+ = C*s0/k(beta)
s0, bb2 = sp.symbols("s_0 beta2", positive=True)
kfac = sp.sqrt((1 - bb2) / (1 + bb2))
d_beta = C * s0 / kfac
ee = sp.symbols("e", positive=True)   # beta = 1 - e, e -> 0+ (sympy's one-sided limit in beta mis-signs here)
chk("K19 light: the least d+ in a frame moving with it at beta*C is C*s0*sqrt((1+b)/(1-b)): no bound as beta -> 1",
    sp.limit(d_beta.subs(bb2, 1 - ee), ee, 0, "+") == sp.oo
    and sp.simplify(d_beta.subs(bb2, sp.Rational(3, 5)) - 2 * C * s0) == 0)
# light with two directions: path along mode 1, mode 2 at angle alpha, equal frequency w: zero at L = pi C/(w(1 - cos alpha))
wq, al = sp.symbols("w alpha", positive=True)
A2 = (1 + sp.exp(I * (wq / C) * L * (sp.cos(al) - 1))) / 2
Lz = sp.pi * C / (wq * (1 - sp.cos(al)))
chk("K20 light with two directions: a zero on the path of mode 1 at L = pi C/(w(1 - cos alpha))",
    sp.simplify(sp.expand_complex(A2.subs(L, Lz))) == 0)
# a quantum with an own frame: along its own path x = v t the pairing is its own-frame pure-time pairing
kq1, kq2, wq1, wq2, tp = sp.symbols("kq1 kq2 wq1 wq2 tp", real=True)
vq = C ** 2 * (kq1 + kq2) / (wq1 + wq2)
Apath = (sp.exp(I * (kq1 * vq * tp - wq1 * tp)) + sp.exp(I * (kq2 * vq * tp - wq2 * tp))) / 2
# own-frame frequencies of the two modes: w_j' = gamma (w_j - v k_j); the path time tp is gamma * own time
gq = 1 / sp.sqrt(1 - vq ** 2 / C ** 2)
tau_own = tp / gq
Aown = (sp.exp(-I * gq * (wq1 - vq * kq1) * tau_own) + sp.exp(-I * gq * (wq2 - vq * kq2) * tau_own)) / 2
chk("K21 a quantum with an own frame: its pairing along its own path = its own-frame pure-time pairing (zeros at its own least zero)",
    sp.simplify(sp.expand(Apath - Aown)) == 0)

# ---------------------------------------------------------------- GRB 080916C, as read at source
Eh = Fraction(1322, 100)
up, dn = Fraction(70, 100), Fraction(154, 100)
chk("K22 E_h = 13.22 (+0.70, -1.54) GeV in the LAT's frame: interval [11.68, 13.92] GeV exactly",
    (Eh - dn, Eh + up) == (Fraction(1168, 100), Fraction(1392, 100)))

n_pass = sum(1 for _, o in OUT if o)
print(f"TOTAL {n_pass} of {len(OUT)} PASS")
