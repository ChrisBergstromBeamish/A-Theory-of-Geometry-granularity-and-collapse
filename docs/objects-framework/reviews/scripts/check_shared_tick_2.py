# CHECK-SHARED-TICK-2: the independent checker's own recomputation of DERIVE-SHARED-TICK-2.
# Run: python -I -B -X utf8 check_shared_tick_2.py
# Every line prints "<id> <what> True|False". Exact (sympy, Fractions) unless the id ends in "-COR"
# (corroboration in mpmath at 50 digits: not load bearing, rule 11's scope as the author set it).
# Written by the checker; the deriver's script is used only to compare outputs.
import itertools
import random
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

I = sp.I
out = []


def say(tag, what, ok):
    out.append(f"{tag} {what} {bool(ok)}")


def z(expr):
    """True when a symbolic expression is identically zero."""
    e = sp.simplify(sp.expand_complex(sp.expand(expr)))
    return e == 0


# ============================================================== V1  SE-2 in its general form
# A packet's pairing reads only |b_j|^2. Every unit phase per mode (any real phases phi_j), of which
# a placement (phi_j = -<k_j, a>) and a member's own time offset (phi_j = -omega_j s) are instances,
# keeps every share, Q, E and the pairing at every (x, t).
n = 3
r = sp.symbols('r1:4', positive=True)
al = sp.symbols('al1:4', real=True)
ph = sp.symbols('ph1:4', real=True)
om = sp.symbols('om1:4', nonnegative=True)
kv = [sp.symbols(f'k{j}_1:4', real=True) for j in range(1, n + 1)]
xv = sp.symbols('x1:4', real=True)
av = sp.symbols('a1:4', real=True)
t, s = sp.symbols('t s', real=True)


def dot(u, v):
    return sum(ui * vi for ui, vi in zip(u, v))


def pairing(b, kk, ww, xx, tt):
    sq = [sp.expand(sp.expand_complex(bj * sp.conjugate(bj))) for bj in b]
    Q = sum(sq)
    return sum(sq[j] * sp.exp(I * (dot(kk[j], xx) - ww[j] * tt)) for j in range(len(b))) / Q, Q, sum(ww[j] * sq[j] for j in range(len(b)))


c0 = [r[j] * sp.exp(I * al[j]) for j in range(n)]
p0, Q0, E0 = pairing(c0, kv, om, xv, t)
for name, phis in [('any_phases', ph), ('placement', [-dot(kv[j], av) for j in range(n)]), ('own_time_offset', [-om[j] * s for j in range(n)])]:
    b1 = [c0[j] * sp.exp(I * phis[j]) for j in range(n)]
    p1, Q1, E1 = pairing(b1, kv, om, xv, t)
    say('V1', f'unit_phase_per_mode_keeps_Q_E_pairing[{name}]', z(Q1 - Q0) and z(E1 - E0) and z(p1 - p0))

# ============================================================== V2  what x is in the definitions
# canonical_pairing's A3 hypothesis: next_j = b_j * phasor(<k_j, x> - omega_j t): every mode of the
# configuration gets the phase of ONE translation (x, t). A collapse that moves member B's centre by
# x_B and leaves member A gives A's modes no spatial phase; the translate by x = b - a (ST-1a's
# reading) gives A's modes the phase <k_A, b - a>. Exact member: k_A = 1 (one component), b - a = 1.
kA = sp.Integer(1)
say('V2', 'translate_by_site_distance_moves_A_too (phase exp(i k_A (b-a)) != 1)', z(sp.Abs(sp.exp(I * kA * 1) - 1) ** 2 - 4 * sp.sin(sp.Rational(1, 2)) ** 2) and sp.sin(sp.Rational(1, 2)).is_positive)
# The joint J+ pairing after a per-member move is the share-weighted mean of each member's own
# pairing at its own (x_l, tau_l); it equals the pairing of one translate (x, t) only where every
# member moves by the same x (checked below on two one-mode members: equal for x_A = x_B only).
kB, wA, wB, xA, xB, tau = sp.symbols('kB wA wB xA xB tau', real=True)
pp = (sp.exp(I * (kA * xA - wA * tau)) + sp.exp(I * (kB * xB - wB * tau))) / 2
pt = (sp.exp(I * (kA * xA - wA * tau)) + sp.exp(I * (kB * xA - wB * tau))) / 2
say('V2', 'per_member_move_is_one_translate_only_when_moves_equal', z((pp - pt).subs(xB, xA)) and not z(pp - pt))

# ============================================================== V3  SE-3: the joint floor
# (a) identities, general N (N = 4 symbolic; the induction step is the two-factor identity)
z1, z2, z3, z4 = sp.symbols('z1:5')
c1, c2, c3 = sp.symbols('c1:4')
c4 = 1 - c1 - c2 - c3
say('V3', 'Jplus_defect_is_mean_of_defects_N4', sp.expand((1 - (c1 * z1 + c2 * z2 + c3 * z3 + c4 * z4)) - (c1 * (1 - z1) + c2 * (1 - z2) + c3 * (1 - z3) + c4 * (1 - z4))) == 0)
say('V3', 'Jtimes_defect_telescopes_N4', sp.expand((1 - z1 * z2 * z3 * z4) - ((1 - z1) + z1 * (1 - z2) + z1 * z2 * (1 - z3) + z1 * z2 * z3 * (1 - z4))) == 0)
# (b) the entangled joint wave (coefficients C_ij not a product): its pairing is not the product of
# the marginal pairings, yet its pure-time defect obeys the same bound with the marginal means:
# |1 - p_U| <= wbarA_marg |tauA| + wbarB_marg |tauB| (per mode |1 - e^{i theta}| <= |theta| and
# |theta_ij| <= wA_i |tauA| + wB_j |tauB|; average with the shares). Exact member: shares 1,0,0,1
# (fully entangled), wA = (0,2), wB = (0,2), tauA = tauB = pi/2.
CC = [[1, 0], [0, 1]]
wAv, wBv = [0, 2], [0, 2]
tA = tB = sp.pi / 2
QJ = sum(CC[i][j] for i in range(2) for j in range(2))
pJ = sum(CC[i][j] * sp.exp(-I * (wAv[i] * tA + wBv[j] * tB)) for i in range(2) for j in range(2)) / QJ
mA = [sum(CC[i][j] for j in range(2)) for i in range(2)]
mB = [sum(CC[i][j] for i in range(2)) for j in range(2)]
pAm = sum(mA[i] * sp.exp(-I * wAv[i] * tA) for i in range(2)) / QJ
pBm = sum(mB[j] * sp.exp(-I * wBv[j] * tB) for j in range(2)) / QJ
say('V3', 'entangled_joint_pairing_is_not_product_of_marginals', sp.simplify(pJ - pAm * pBm) != 0)
mp.mp.dps = 50
random.seed(61206)
ok = True
npass = [0, 0, 0, 0]
for trial in range(4000):
    L = random.randint(2, 4)
    mem = []
    for l in range(L):
        m = random.randint(1, 3)
        sh = [mp.mpf(random.randint(1, 9)) for _ in range(m)]
        fr = [mp.mpf(random.randint(0, 16)) / 4 for _ in range(m)]
        ks = []
        for f_ in fr:  # wavenumbers in 3 components, read inside or on the boundary: |k| <= omega/C, C = 1
            v = [mp.mpf(random.randint(-9, 9)) for _ in range(3)]
            nv = mp.sqrt(sum(vi * vi for vi in v))
            scale = (f_ * mp.mpf(random.randint(0, 10)) / 10) / nv if nv > 0 else mp.mpf(0)
            ks.append([vi * scale for vi in v])
        Q = sum(sh)
        mem.append((sh, fr, ks, Q, sum(a * b for a, b in zip(sh, fr)) / Q))
    tau_ = [mp.mpf(random.randint(0, 300)) / 100 for _ in range(L)]
    disp = [random.random() < 0.4 for _ in range(L)]
    xs = [[mp.mpf(random.randint(-200, 200)) / 100 for _ in range(3)] if disp[l] else [mp.mpf(0)] * 3 for l in range(L)]
    eta = mp.mpf(random.randint(0, 9)) / 10
    pl = []
    for l in range(L):
        sh, fr, ks, Q, wb = mem[l]
        pl.append(sum(a * mp.expj(sum(kk * xx for kk, xx in zip(k_, xs[l])) - f_ * tau_[l]) for a, f_, k_ in zip(sh, fr, ks)) / Q)
    QU = sum(mm[3] for mm in mem)
    cl = [mm[3] / QU for mm in mem]
    delta = [min(mp.mpf(2), mem[l][4] * (mp.sqrt(sum(xx * xx for xx in xs[l])) + abs(tau_[l]))) if disp[l] else mem[l][4] * abs(tau_[l]) for l in range(L)]
    pplus = sum(cl[l] * pl[l] for l in range(L))
    ptimes = mp.mpf(1)
    for l in range(L):
        ptimes *= pl[l]
    if abs(pplus) <= eta:
        npass[0] += 1
        ok &= (1 - eta) <= sum(cl[l] * delta[l] for l in range(L)) + mp.mpf(10) ** -40
        if any(disp):
            npass[2] += 1
            WM = sum(cl[l] for l in range(L) if disp[l])
            ok &= (1 - eta - 2 * WM) <= sum(cl[l] * delta[l] for l in range(L) if not disp[l]) + mp.mpf(10) ** -40
    if abs(ptimes) <= eta:
        npass[1] += 1
        ok &= (1 - eta) <= sum(delta) + mp.mpf(10) ** -40
    # entangled two-member joint wave with random C_ij, pure time
    CCr = [[mp.mpf(random.randint(0, 9)) for _ in range(2)] for _ in range(2)]
    if sum(map(sum, CCr)) > 0:
        wa = [mp.mpf(random.randint(0, 16)) / 4 for _ in range(2)]
        wb_ = [mp.mpf(random.randint(0, 16)) / 4 for _ in range(2)]
        QJr = sum(map(sum, CCr))
        pJr = sum(CCr[i][j] * mp.expj(-(wa[i] * tau_[0] + wb_[j] * tau_[1])) for i in range(2) for j in range(2)) / QJr
        mAr = sum(CCr[i][j] * wa[i] for i in range(2) for j in range(2)) / QJr
        mBr = sum(CCr[i][j] * wb_[j] for i in range(2) for j in range(2)) / QJr
        if abs(pJr) <= eta:
            npass[3] += 1
            ok &= (1 - eta) <= mAr * abs(tau_[0]) + mBr * abs(tau_[1]) + mp.mpf(10) ** -40
say('V3-COR', f'joint_floors_a_b_c_with_CB_INSIDE_delta_and_entangled_Jtimes (passing: Jplus {npass[0]}, Jtimes {npass[1]}, Jplus displaced {npass[2]}, entangled {npass[3]}; 4000 trials, 50 digits)', ok and min(npass) > 0)

# (d) J-union: the joint action Q_U can vanish at a separation (two equal one-mode members, opposite
# phases): pure_time's hypothesis 0 < Q fails there, so the J-union bound needs Q_U > 0 stated.
cA, kk0, d0 = sp.Integer(1), sp.Integer(1), sp.pi
bU = cA * sp.exp(-I * kk0 * 0) + cA * sp.exp(-I * kk0 * d0)
say('V3', 'Junion_joint_action_vanishes_at_separation_pi_over_k', sp.simplify(bU * sp.conjugate(bU)) == 0)

# ============================================================== V4  SE-4: one time part
# Exact matching (every coefficient equal): w_j (dtau - f t) in 2 pi Z for every occupied w_j.
# Frequencies 1 and sqrt 2: delta = 2 pi n = 2 pi m / sqrt 2 needs sqrt 2 = m/n: only delta = 0.
say('V4', 'exact_matching_two_frequencies_irrational_ratio_only_zero', sp.sqrt(2).is_rational is False)
# Matching up to one common unit factor (which no share, no pairing modulus and no passing set reads,
# V1): the condition is on the DIFFERENCES of the occupied frequencies. Frequencies 1 and sqrt 2 then
# have the period 2 pi/(sqrt 2 - 1): both coefficients get the same factor at delta = that period.
dl = 2 * sp.pi / (sp.sqrt(2) - 1)
say('V4', 'up_to_common_phase_two_frequencies_have_period_2pi_over_difference', sp.simplify((sp.sqrt(2) - 1) * dl) == 2 * sp.pi and sp.exp(-I * 2 * sp.pi) == 1 and sp.simplify(dl) != 0)
# Three frequencies 0, 1, sqrt 2: differences 1, sqrt 2, sqrt 2 - 1 have no common period, so even up to
# a common phase only delta = 0 (delta in 2 pi Z and in 2 pi Z / sqrt 2).
say('V4', 'up_to_common_phase_three_frequencies_0_1_sqrt2_only_zero', sp.sqrt(2).is_rational is False)
# The converse: Delta tau_l = (f_l/f_O) t for every member gives the one-time translate exactly.
fl, fO, tt, wj = sp.symbols('f_l f_O tt w_j', positive=True)
say('V4', 'converse_ratio_readings_give_one_time_translate', z(sp.exp(-I * wj * (fl / fO) * tt) - sp.exp(-I * ((fl / fO) * wj) * tt)))

# ============================================================== V5  SE-6 (a): one moment needs one time part
# Member: modes (w=0, k=0) and (w=W, k = kappa along z), equal shares; |p| = |cos(theta/2)|,
# theta = kappa x_z - W t. Passing at eta: |theta| >= 2a, a = arccos(eta) (first window).
# On the boundary of CB-INSIDE (kappa = W/C), the least combined length d = |x| + C|t| = 2aC/W is
# reached at time parts filling [0, 2a/W] (x antiparallel to k): two least steps, two moments.
W, C, a_ = sp.symbols('W C a', positive=True)
th = lambda xz, tt_: (W / C) * xz - W * tt_
tpart = sp.symbols('tpart', nonnegative=True)
xz = -(2 * a_ * C / W - C * tpart)  # antiparallel, with |x| + C t = 2 a C / W
say('V5', 'boundary_mode_least_d_ties_over_all_time_parts', z(sp.Abs(th(xz, tpart)).subs(tpart, a_ / W) - 2 * a_) and z((-th(xz, tpart)) - 2 * a_))

# ============================================================== V6  NEAREST on J_U and on own waves together
# K14's J x class (N identical members, modes 0 and 2, eta = 1/2, one clock rate): own least step
# pi/3, joint least step mu_N = arccos(2^(-1/N)). With NEAREST on J_U every joint step is mu_N; with
# NEAREST on own waves every own gap is pi/3; both need pi/3 = k mu_N, k whole.
say('V6', 'N2_ratio_is_4_over_3_exact', sp.acos(2 ** sp.Rational(-1, 2)) == sp.pi / 4 and sp.Rational(4, 3).q != 1)
# N = 3, 4: pi/6 < mu_N < pi/3 exactly (K14's inequality and 2^(-1/N) > 1/2), so 1 < ratio < 2.
say('V6', 'N3_N4_ratio_strictly_between_1_and_2', all(Fr(3, 4) ** Nn > Fr(1, 4) for Nn in (3, 4)))
# N = 5 .. 11: pi/9 < mu_N <= pi/6, so 2 <= ratio < 3, and ratio = 2 only if mu_N = pi/6, excluded by
# (3/4)^N != 1/4. pi/9 < mu_N iff cos(pi/9)^N > 1/2; cos(pi/9) > 1 - (pi/9)^2/2 > 1 - (22/63)^2/2.
lb = 1 - Fr(22, 63) ** 2 / 2
say('V6', 'N5_to_11_ratio_strictly_between_2_and_3', all(lb ** Nn > Fr(1, 2) and Fr(3, 4) ** Nn != Fr(1, 4) for Nn in range(5, 12)))
mp.mp.dps = 50
near = [Nn for Nn in range(2, 2001) if abs((mp.pi / 3) / mp.acos(mp.mpf(2) ** (-mp.mpf(1) / Nn)) - mp.nint((mp.pi / 3) / mp.acos(mp.mpf(2) ** (-mp.mpf(1) / Nn)))) < mp.mpf(10) ** -12]
say('V6-COR', f'ratio_never_whole_for_N_2_to_2000 (N within 1e-12 of whole: {near})', near == [])

# ============================================================== V7  K14 as a general class (PROOF_GATE 5a)
# N identical members, modes 0 and W (any W > 0), equal shares, k = 0, one clock rate, any eta in (0,1).
# |p(t)| = |cos(W t/2)|; own least step mu = 2 arccos(eta)/W; J x joint floor mu_N = 2 arccos(eta^(1/N))/W.
# Room for another member's collapse inside an own gap mu exactly when mu >= 2 mu_N, that is
# eta >= ((1 + eta)/2)^(N/2), that is N >= N0(eta) = 2 ln(eta)/ln((1 + eta)/2).
e_ = sp.symbols('eta', positive=True)
tt2 = sp.symbols('tt2', real=True)
say('V7', 'two_mode_pairing_modulus_is_cos_half_angle', z((1 + sp.exp(-I * W * tt2)) / 2 - sp.exp(-I * W * tt2 / 2) * sp.cos(W * tt2 / 2)))
say('V7', 'half_angle_cos_squared_is_one_plus_eta_over_two', sp.simplify(sp.cos(sp.acos(e_) / 2) ** 2 - (1 + e_) / 2) == 0)
N0 = lambda ev: 2 * mp.log(ev) / mp.log((1 + ev) / 2)
okc = True
for ev in [mp.mpf(1) / 10, mp.mpf(1) / 4, mp.mpf(1) / 2, mp.mpf(3) / 4, mp.mpf(9) / 10]:
    n0 = int(mp.ceil(N0(ev)))
    roomf = lambda Nn: mp.cos(mp.acos(ev) / 2) ** Nn <= ev  # room iff cos(arccos(eta)/2)^N <= eta
    okc &= roomf(n0) and (n0 == 1 or not roomf(n0 - 1))
say('V7-COR', 'threshold_N0_separates_forced_from_room_at_five_eta (50 digits)', okc)
say('V7', 'eta_half_threshold_is_5_exact ((3/4)^4 > 1/4 >= (3/4)^5)', Fr(3, 4) ** 4 > Fr(1, 4) >= Fr(3, 4) ** 5)

# ============================================================== V8  K8 as a general class
# Pair floors mAB, mBC, mAC > 0 (any), M = max(mAB, mBC), any eps in (0, mAC): B at b0 and b0 + 2M + eps,
# A at b0 + M, C at b0 + M + eps. Both pair floors met; A and C eps < mAC apart.
mAB, mBC, mAC, b0 = sp.symbols('mAB mBC mAC b0', positive=True)
eps = sp.symbols('eps', positive=True)
okk = True
for M_ in (mAB, mBC):  # the two cases of the max
    other = mBC if M_ is mAB else mAB
    cond = sp.Q.ge(M_, other)
    Bs = [b0, b0 + 2 * M_ + eps]
    Aev, Cev = b0 + M_, b0 + M_ + eps
    gapsAB = [Aev - Bs[0], Bs[1] - Aev]
    gapsBC = [Cev - Bs[0], Bs[1] - Cev]
    # A-B gaps: M and M + eps, both >= M >= mAB; B-C gaps: M + eps and M, both >= M >= mBC
    okk &= sp.simplify(gapsAB[0] - M_) == 0 and sp.simplify(gapsAB[1] - (M_ + eps)) == 0
    okk &= sp.simplify(gapsBC[0] - (M_ + eps)) == 0 and sp.simplify(gapsBC[1] - M_) == 0
    okk &= sp.simplify(Cev - Aev - eps) == 0
say('V8', 'pairwise_chain_counterexample_for_every_floors_and_every_eps_below_mAC', okk)

# ============================================================== V9  K12 as a general class (existence)
w = sp.symbols('w', positive=True)
pA = (1 + sp.exp(-I * 2 * w * (sp.pi / w))) / 2
pB = sp.exp(-I * w * (sp.pi / w))
say('V9', 'one_frequency_member_joint_pairing_zero_for_every_w', z((pA + pB) / 2))
say('V9', 'at_that_step_A_alone_has_pairing_one (no own step of A passes there)', z(pA - 1))

# ============================================================== V10  SE-8 under RS (comparison side, SR-P)
# A at x = 0 and B at x = r on one still platform (rate 1), B's collapse at (tB, r), A's at tauA.
# A family with velocity v puts at once with B's collapse the event of A's worldline at tauA' = tB - v r/C^2.
v, rr, Cc, tB, tauA, mu, m_ = sp.symbols('v r C t_B tau_A mu m', real=True)
tau_s = tB - v * rr / Cc ** 2
say('V10', 'family_site_on_A_is_tB_minus_v_r_over_C2', z(sp.diff(tau_s, v) + rr / Cc ** 2))
# Over |v| < C the family offset tau_s - tauA fills the open interval (D - r/C, D + r/C), D = tB - tauA.
# (i) at every separation r > 0 and every m > 0, for a pair joined by no light (|D| < r/C), some family
# reads offset 0 (v0 = C^2 D / r, |v0| < C) and some a nonzero offset below m (v near v0).
D = sp.symbols('D', real=True)
v0 = Cc ** 2 * D / rr
say('V10', 'offset_zero_at_v0', z((tB - v0 * rr / Cc ** 2 - tauA).subs(tB, tauA + D)))
say('V10', 'offset_changes_linearly_at_v0_rate_minus_r_over_C2_nonzero', z(sp.diff(tau_s - tauA, v) + rr / Cc ** 2))
# (ii) the stretch 2r/C exceeds mu exactly when r > C mu/2 (the deriver's K11, length statement);
# (iii) for a pair at once in the platform's own moments (D = 0), some family reads it at least mu apart
# exactly when r/C > mu: the offsets fill (-r/C, r/C).
rp, Cp, mup = sp.symbols('rp Cp mup', positive=True)
say('V10', 'stretch_exceeds_floor_iff_r_gt_C_mu_over_2', z((2 * rp / Cp - mup) - (2 / Cp) * (rp - Cp * mup / 2)))
say('V10', 'at_once_pair_read_floor_apart_iff_r_gt_C_mu (sup of |offset| is r/C)', z(sp.Max(sp.Abs(0 - rp / Cp), sp.Abs(0 + rp / Cp)) - rp / Cp))

# ============================================================== V11  point 4: the floor as a squared four-distance
# Member as in V5 with kappa < W/C strictly inside, in three distance components.
# Forms tested: LIN d = |x| + C|t| (registry 2.2), EUC s2 = |x|^2 + C^2 t^2,
# LOR+ s2 = C^2 t^2 - |x|^2, LOR- s2 = |x|^2 - C^2 t^2, and |LOR| = |C^2 t^2 - |x|^2|.
kap = sp.symbols('kappa', positive=True)
# LIN, strictly inside: |theta| <= kappa|x| + W|t| < (W/C)(|x| + C|t|) for x != 0, so the least d is the
# pure-time step 2a/W, unique.
dk = sp.symbols('dk', positive=True)  # kappa = W/C - dk, strictly inside
Xq = sp.symbols('Xq', positive=True)
say('V11', 'LIN_least_step_pure_time_unique_strictly_inside (bound gap (W/C - kappa)|x| > 0)', sp.simplify(((W / C) * Xq + W * tpart) - ((W / C - dk) * Xq + W * tpart) - dk * Xq) == 0 and (dk * Xq).is_positive)
# EUC: least of x_z^2 + C^2 t^2 on the line kappa x_z - W t = -2a: s2* = 4a^2/(kappa^2 + W^2/C^2), at
# x_z* = -2a kappa/(kappa^2 + W^2/C^2) != 0 and t* = 2a (W/C^2)/(kappa^2 + W^2/C^2) < 2a/W: a MIXED step.
xs_ = -2 * a_ * kap / (kap ** 2 + W ** 2 / C ** 2)
ts_ = 2 * a_ * (W / C ** 2) / (kap ** 2 + W ** 2 / C ** 2)
say('V11', 'EUC_least_step_on_the_line', z(kap * xs_ - W * ts_ + 2 * a_) and z(xs_ ** 2 + C ** 2 * ts_ ** 2 - 4 * a_ ** 2 / (kap ** 2 + W ** 2 / C ** 2)))
lag = sp.symbols('lag')
Lf = xs_ ** 2 + C ** 2 * ts_ ** 2
say('V11', 'EUC_least_step_is_mixed_and_its_time_part_below_pure_time_floor', z(sp.simplify(2 * a_ / W - ts_) - 2 * a_ * kap ** 2 * C ** 2 / (W * (C ** 2 * kap ** 2 + W ** 2))) and sp.simplify(xs_) != 0)
# EUC keeps the floor of packet_step up to a factor: (|x| + C|t|)^2 <= 2(|x|^2 + C^2 t^2).
X_, T_ = sp.symbols('X_ T_', nonnegative=True)
say('V11', 'EUC_floor_survives_with_factor_one_half', z(2 * (X_ ** 2 + T_ ** 2) - (X_ + T_) ** 2 - (X_ - T_) ** 2))
# LOR: x perpendicular to k (three distance components allow it) leaves theta = -W t; the step
# (x, t) with |x| = C t passes wherever the pure-time step t passes, and s2 = 0 there: null passing
# steps at every passing time part, which is unbounded (t + 2 pi n/W): |LOR| has least 0 at time parts
# without bound, so 'one moment' is lost; signed LOR+ (s2 = -|x|^2 along x perpendicular, any |x|) and
# signed LOR- (s2 = -C^2 t^2 along pure time, t + 2 pi n/W) have no least at all.
tpass = 2 * a_ / W
say('V11', 'LOR_null_step_perpendicular_passes_at_every_passing_time', z(th(0, tpass + 2 * sp.pi * sp.Symbol('nn', integer=True) / W) + 2 * a_ + 2 * sp.pi * sp.Symbol('nn', integer=True)))
Xp = sp.symbols('Xp', positive=True)
say('V11', 'LORplus_signed_unbounded_below_along_passing_steps', sp.limit(C ** 2 * tpass ** 2 - Xp ** 2, Xp, sp.oo) == -sp.oo)
nn = sp.symbols('nn', positive=True)
say('V11', 'LORminus_signed_unbounded_below_along_pure_time_passing_steps', sp.limit(-(C ** 2) * (tpass + 2 * sp.pi * nn / W) ** 2, nn, sp.oo) == -sp.oo)
# K14's member (k = 0): its pairing does not read x, so every (x, pi/3) passes: LIN and EUC least at x = 0
# (own least step pi/3 kept); |LOR| least 0 at (|x| = C pi/3, pi/3) and at every later passing time.
t3 = sp.pi / 3
say('V11', 'K14_member_x_free_pairing: LIN_and_EUC_least_at_x_zero (d - C pi/3 = |x|, s2 - C^2 pi^2/9 = |x|^2)', z((Xp + Cp * t3) - Cp * t3 - Xp) and z((Xp ** 2 + Cp ** 2 * t3 ** 2) - Cp ** 2 * t3 ** 2 - Xp ** 2))
say('V11', 'K14_member_x_free_pairing: LOR_null_passing_step_at_pi_over_3 (|x| = C pi/3)', z(Cp ** 2 * t3 ** 2 - (Cp * t3) ** 2))
# ST-1a's arithmetic: LIN d >= |x|, EUC s2 >= |x|^2 (stands); LOR: two sites r apart at t = r/C give s2 = 0.
say('V11', 'ST1a_arithmetic_LIN_EUC_stand_LOR_fails', z((Cp * (rp / Cp)) ** 2 - rp ** 2))

# ============================================================== V12  ONE-SEQ against OE-2, both directions
# (i) Where every event of U meets every member and each member's step passes for its own packet
# (ONE-SEQ with MEET at every member): J+ and J x joint steps pass, |sum c p| <= max|p| <= eta,
# |prod p| <= min|p| <= eta (the readings of the joint step are the members' own steps there).
mp.mp.dps = 50
ok12 = True
for trial in range(3000):
    L = random.randint(2, 5)
    eta = mp.mpf(random.randint(1, 9)) / 10
    ps = [mp.mpf(random.randint(0, 100)) / 100 * eta * mp.expj(random.random() * 6.3) for _ in range(L)]
    cs = [mp.mpf(random.randint(1, 9)) for _ in range(L)]
    cs = [c_ / sum(cs) for c_ in cs]
    prod = mp.mpf(1)
    for p_ in ps:
        prod *= p_
    ok12 &= abs(sum(c_ * p_ for c_, p_ in zip(cs, ps))) <= eta + mp.mpf(10) ** -40 and abs(prod) <= eta
say('V12-COR', 'ONE_SEQ_with_meet_at_every_member_gives_Jplus_Jtimes_joint_passing', ok12)
# (ii) A member the event does not meet (an exception member of one frequency, |p_E| = 1 at every
# reading) holding a share c_E > 2 eta/(1 + eta) blocks the J+ joint step while A's own step passes:
# |p_U| >= c_E - (1 - c_E) eta > eta. Exact member: eta = 1/2, c_E = 3/4, |p_A| <= 1/2.
cE, et = Fr(3, 4), Fr(1, 2)
say('V12', 'exception_member_blocks_Jplus_while_ONE_SEQ_holds (lower bound 5/8 > 1/2)', cE - (1 - cE) * et > et and cE > 2 * et / (1 + et))
cEs, ets = sp.symbols('c_E eta_s', positive=True)
say('V12', 'blocking_condition_general', z((cEs - (1 - cEs) * ets - ets) - ((1 + ets) * (cEs - 2 * ets / (1 + ets)))))

# ============================================================== V13  msg_1483's "quite literally", if it means eta = 0
# Two-mode class of V7 at eta = 0: the joint J x pairing |cos(W t/2)|^N is zero exactly where cos(W t/2)
# is zero, so mu_N = pi/W = mu for every N: an own gap mu never holds two joint steps (mu < 2 mu).
# And N0(eta) = 2 ln(eta)/ln((1+eta)/2) has no bound as eta -> 0+.
say('V13', 'eta_zero_joint_floor_equals_own_floor_for_every_N', sp.solve(sp.Eq(sp.cos(W * tt2 / 2), 0), tt2)[0] == sp.pi / W)
say('V13', 'threshold_N0_unbounded_as_eta_to_zero', sp.limit(2 * sp.log(e_) / sp.log((1 + e_) / 2), e_, 0, '+') == sp.oo)

# ============================================================== V14  7.2 (c)'s inequality g >= mu_U(0) + mu_U(X) in J x
# A: modes 0 and 2, equal shares, k = 0 (own least pure-time step pi/3 at eta = 1/2; own collapses at 0
# and pi/3). B: modes (0, k = 0) and (3, k = kappa along z, kappa <= 3/C: read inside), equal shares.
# One clock rate, eta = 1/2, J x. B collapses at s1 = 1/100, displacing B by x_z with kappa x_z - 3 s1 = pi.
s1 = sp.Rational(1, 100)
pA_t = lambda tt_: sp.Abs(sp.cos(tt_))                       # |p_A(0, t)| = |cos t|
pB_xt = lambda th_: sp.Abs(sp.cos(th_ / 2))                  # |p_B(x, t)| = |cos((kappa x - 3t)/2)|
step1 = pA_t(s1) * pB_xt(sp.pi)                               # first joint step: B displaced, theta = pi
step2 = pA_t(sp.pi / 3 - s1) * pB_xt(-3 * (sp.pi / 3 - s1))   # second joint step: nobody displaced
say('V14', 'first_joint_step_passes_exactly (product 0)', sp.simplify(step1) == 0)
# second step: |cos(pi/3 - s1)| <= 1 and |cos(3(pi/3 - s1)/2)| = sin(3 s1/2) <= 3 s1/2 = 3/200 < 1/2
say('V14', 'second_joint_step_passes (|cos(pi/2 - 3/200)| = sin(3/200) <= 3/200 < 1/2)', sp.simplify(sp.cos(3 * (sp.pi / 3 - s1) / 2) - sp.sin(3 * s1 / 2)) == 0 and Fr(3, 200) < Fr(1, 2))
# the derivation's bound: mu_U(0) > pi/6 (on [0, pi/6]: |cos t| >= sqrt3/2, |cos(3t/2)| >= sqrt2/2,
# product >= sqrt6/4, and (sqrt6/4)^2 = 3/8 > 1/4), so mu_U(0) + mu_U(0) > pi/3 = mu_A: the derivation
# calls the gap forced, yet B's displacing collapse sits strictly inside it.
say('V14', 'pure_time_joint_floor_above_pi_over_6 so 2 mu_U(0) > mu_A', (sp.sqrt(6) / 4) ** 2 == sp.Rational(3, 8) and sp.Rational(3, 8) > sp.Rational(1, 4))

for line in out:
    print(line)
print('ALL', all(l.endswith('True') for l in out), len(out))
