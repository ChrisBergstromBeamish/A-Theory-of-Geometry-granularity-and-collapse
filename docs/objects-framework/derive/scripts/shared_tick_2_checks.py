# DERIVE-SHARED-TICK-2: the checks of the derivation (exact arithmetic; one corroboration line in
# high precision, marked). Run: python -I -B -X utf8 shared_tick_2_checks.py
# Every line prints "<id> <what> True|False". The derivation cites each id.
import random
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

I = sp.I
out = []


def say(tag, what, ok):
    out.append(f"{tag} {what} {bool(ok)}")


# ---------------------------------------------------------------- K1
# Placement invariance: a wave placed at a has coefficients b_j = c_j exp(-i <k_j, a>).
# The pairing reads only the shares |b_j|^2 / Q, so it is the same for every placement a.
n = 3
r = sp.symbols('r1:4', positive=True)
al = sp.symbols('al1:4', real=True)
om = sp.symbols('om1:4', nonnegative=True)
k = [sp.symbols(f'k{j}_1:4', real=True) for j in range(1, n + 1)]
a = sp.symbols('a1:4', real=True)
x = sp.symbols('x1:4', real=True)
t = sp.symbols('t', real=True)


def dot(u, v):
    return sum(ui * vi for ui, vi in zip(u, v))


def pairing_from_coeffs(b, kk, ww, xx, tt):
    sq = [sp.simplify(bj * sp.conjugate(bj)) for bj in b]
    Q = sum(sq)
    return sum(sq[j] * sp.exp(I * (dot(kk[j], xx) - ww[j] * tt)) for j in range(len(b))) / Q


c = [r[j] * sp.exp(I * al[j]) for j in range(n)]
b_placed = [c[j] * sp.exp(-I * dot(k[j], a)) for j in range(n)]
p0 = pairing_from_coeffs(c, k, om, x, t)
pa = pairing_from_coeffs(b_placed, k, om, x, t)
say('K1', 'placement_keeps_every_share', all(sp.simplify(b_placed[j] * sp.conjugate(b_placed[j]) - r[j] ** 2) == 0 for j in range(n)))
say('K1', 'placement_keeps_pairing_every_x_t_a', sp.simplify(pa - p0) == 0)

# ---------------------------------------------------------------- K2, K3
# Joint pairings. th_j stands for <k_j, x> (any real), so the identities hold in every dimension.
sA = sp.symbols('sA1:3', positive=True)   # |b|^2 of A's modes
sB = sp.symbols('sB1:3', positive=True)
thA = sp.symbols('thA1:3', real=True)
thB = sp.symbols('thB1:3', real=True)
wA = sp.symbols('wA1:3', nonnegative=True)
wB = sp.symbols('wB1:3', nonnegative=True)
QA, QB = sum(sA), sum(sB)
pA = sum(sA[j] * sp.exp(I * (thA[j] - wA[j] * t)) for j in range(2)) / QA
pB = sum(sB[j] * sp.exp(I * (thB[j] - wB[j] * t)) for j in range(2)) / QB
# J+ : the two modal families side by side (one packet on the sum of the mode measures)
pplus = (sum(sA[j] * sp.exp(I * (thA[j] - wA[j] * t)) for j in range(2))
         + sum(sB[j] * sp.exp(I * (thB[j] - wB[j] * t)) for j in range(2))) / (QA + QB)
say('K2', 'Jplus_pairing_is_mean_with_action_shares', sp.simplify(pplus - (QA * pA + QB * pB) / (QA + QB)) == 0)
# J x : product modes (i, j), coefficient b_i b_j, wavenumber k_i + k_j, frequency w_i + w_j
ptimes = sum(sA[i] * sB[j] * sp.exp(I * ((thA[i] + thB[j]) - (wA[i] + wB[j]) * t))
             for i in range(2) for j in range(2)) / (QA * QB)
say('K3', 'Jtimes_pairing_is_product', sp.simplify(sp.expand(ptimes - pA * pB)) == 0)
E_plus = sum(wA[j] * sA[j] for j in range(2)) + sum(wB[j] * sB[j] for j in range(2))
say('K2', 'Jplus_mean_frequency_is_mean_of_members', sp.simplify(E_plus / (QA + QB) - (QA * (sum(wA[j] * sA[j] for j in range(2)) / QA) + QB * (sum(wB[j] * sB[j] for j in range(2)) / QB)) / (QA + QB)) == 0)
# entangled joint wave: any coefficients C_ij; joint mean frequency = sum of the marginal means
Cs = sp.symbols('C11 C12 C21 C22', positive=True)
C = [[Cs[0], Cs[1]], [Cs[2], Cs[3]]]
QJ = sum(C[i][j] for i in range(2) for j in range(2))
EJ = sum(C[i][j] * (wA[i] + wB[j]) for i in range(2) for j in range(2))
margA = sum(C[i][j] * wA[i] for i in range(2) for j in range(2)) / QJ
margB = sum(C[i][j] * wB[j] for i in range(2) for j in range(2)) / QJ
say('K3', 'entangled_joint_mean_frequency_is_sum_of_marginal_means', sp.simplify(EJ / QJ - margA - margB) == 0)

# ---------------------------------------------------------------- K4
aa, bb, cc = sp.symbols('aa bb cc')
say('K4', 'one_minus_product_telescopes', sp.expand((1 - aa * bb) - ((1 - aa) + aa * (1 - bb))) == 0)
say('K4', 'one_minus_product_three', sp.expand((1 - aa * bb * cc) - ((1 - aa) + aa * (1 - bb) + aa * bb * (1 - cc))) == 0)
w1, w2 = sp.symbols('w1 w2')
w3 = 1 - w1 - w2
say('K4', 'one_minus_mean_is_mean_of_defects', sp.expand((1 - (w1 * aa + w2 * bb + w3 * cc)) - (w1 * (1 - aa) + w2 * (1 - bb) + w3 * (1 - cc))) == 0)

# ---------------------------------------------------------------- K5 (CORROBORATION, 50 digits; not load bearing)
mp.mp.dps = 50
random.seed(20261206)
ok5 = True
n_pass_plus = n_pass_times = n_pass_disp = 0
for trial in range(3000):
    L = random.randint(2, 4)
    members = []
    for l in range(L):
        m = random.randint(1, 3)
        sh = [mp.mpf(random.randint(1, 9)) for _ in range(m)]
        fr = [mp.mpf(random.randint(0, 12)) / 4 for _ in range(m)]
        Q = sum(sh)
        members.append((sh, fr, Q, sum(s_ * f_ for s_, f_ in zip(sh, fr)) / Q))
    tau = [mp.mpf(random.randint(0, 400)) / 100 for _ in range(L)]
    eta = mp.mpf(random.randint(0, 9)) / 10
    pl = [sum(s_ * mp.exp(-1j * f_ * tau[l]) for s_, f_ in zip(members[l][0], members[l][1])) / members[l][2] for l in range(L)]
    Qs = [members[l][2] for l in range(L)]
    QU = sum(Qs)
    wl = [q / QU for q in Qs]
    p_plus = sum(wl[l] * pl[l] for l in range(L))
    if abs(p_plus) <= eta:
        n_pass_plus += 1
        ok5 &= (1 - eta) <= sum(wl[l] * members[l][3] * abs(tau[l]) for l in range(L)) + mp.mpf(10) ** -40
    p_times = mp.mpf(1)
    for l in range(L):
        p_times *= pl[l]
    if abs(p_times) <= eta:
        n_pass_times += 1
        ok5 &= (1 - eta) <= sum(members[l][3] * abs(tau[l]) for l in range(L)) + mp.mpf(10) ** -40
    # displaced members: member 0 displaced by an arbitrary phase map (any unit-modulus factors)
    disp = [mp.exp(1j * mp.mpf(random.randint(0, 628)) / 100) for _ in members[0][0]]
    p0d = sum(s_ * d_ * mp.exp(-1j * f_ * tau[0]) for s_, d_, f_ in zip(members[0][0], disp, members[0][1])) / members[0][2]
    p_plus_d = wl[0] * p0d + sum(wl[l] * pl[l] for l in range(1, L))
    if abs(p_plus_d) <= eta:
        n_pass_disp += 1
        ok5 &= (1 - eta) <= 2 * wl[0] + sum(wl[l] * members[l][3] * abs(tau[l]) for l in range(1, L)) + mp.mpf(10) ** -40
say('K5', f'CORROBORATION_joint_floors_hold_on_every_passing_member (passing: Jplus {n_pass_plus}, Jtimes {n_pass_times}, displaced {n_pass_disp}; 3000 trials, 50 digits)', ok5 and n_pass_plus > 0 and n_pass_times > 0 and n_pass_disp > 0)

# ---------------------------------------------------------------- K6
# One mode space, coefficients added (J-union): the share of a mode holds a cross term in the
# separation a - b; it is the overlap of the two waves, not a length of the step.
cA, cB, kk, aA, aB = sp.symbols('cA cB kk aA aB', real=True)
bj = cA * sp.exp(-I * kk * aA) + cB * sp.exp(-I * kk * aB)
sq = sp.simplify(sp.expand(bj * sp.conjugate(bj)))
target = cA ** 2 + cB ** 2 + 2 * cA * cB * sp.cos(kk * (aA - aB))
say('K6', 'Junion_share_cross_term_is_overlap_in_separation', sp.simplify(sp.expand_complex(sq - target)) == 0)
say('K6', 'Junion_cross_term_depends_on_the_places_only_through_their_difference',sp.simplify(sp.diff(target, aA) + sp.diff(target, aB)) == 0)

# ---------------------------------------------------------------- K7
# One time part for the whole configuration: each mode's phase must agree, so
# w (dtau - f t) is a whole number of turns for every occupied frequency w of the member.
# Two frequencies with an irrational ratio leave only dtau = f t.
# (frequencies 1 and sqrt 2: delta = 2 pi n = 2 pi m / sqrt 2 needs sqrt 2 = m / n, rational, unless n = m = 0)
say('K7', 'irrational_ratio_leaves_no_common_period', sp.sqrt(2).is_rational is False)
fi, fj, tt0 = sp.symbols('f_i f_j t0', positive=True)
say('K7', 'one_time_part_gives_clock_rate_ratio_tick_by_tick', sp.simplify((fi * tt0) / (fj * tt0) - fi / fj) == 0)

# ---------------------------------------------------------------- K8
# Pairwise reading on a chain A-B-C (A and C do not overlap): every pair floor met, A and C 1/10 apart.
m = Fr(1)
B_ev, A_ev, C_ev = [Fr(0), Fr(10)], [Fr(5)], [Fr(51, 10)]


def gaps_ok(evs, floor):
    s_ = sorted(evs)
    return all(s_[i + 1] - s_[i] >= floor for i in range(len(s_) - 1))


say('K8', 'pairwise_chain_member_meets_both_pair_floors', gaps_ok(B_ev + A_ev, m) and gaps_ok(B_ev + C_ev, m))
say('K8', 'pairwise_chain_member_puts_A_and_C_below_the_floor', abs(A_ev[0] - C_ev[0]) == Fr(1, 10) and Fr(1, 10) < m)
say('K8', 'direct_overlap_A_C_excludes_it', not gaps_ok(A_ev + C_ev, m))

# ---------------------------------------------------------------- K9
# Forcing with the joint floor m (interval reading): another member's collapse fits strictly inside
# an own gap g, both parts at least m, exactly when g >= 2m. Exhaustive on a grid.
okk = True
for gi in range(1, 33):
    g = Fr(gi, 8)
    room = any(Fr(si, 16) >= m and g - Fr(si, 16) >= m for si in range(1, int(g * 16)))
    okk &= (room == (g >= 2 * m))
say('K9', 'room_exactly_when_gap_at_least_twice_joint_floor (32 gaps, sites on 1/16)', okk)
A_alt = [Fr(2 * i) for i in range(6)]
B_alt = [Fr(2 * i + 1) for i in range(6)]
say('K9', 'alternation_member_all_joint_steps_at_floor_own_gaps_2m', gaps_ok(A_alt + B_alt, m) and all(A_alt[i + 1] - A_alt[i] == 2 * m for i in range(5)))
g_author = Fr(1)  # own gap at the least step, equal to the joint floor
say('K9', 'author_case_gap_below_2m_is_forced', not any(Fr(si, 16) >= m and g_author - Fr(si, 16) >= m for si in range(1, 16)))

# ---------------------------------------------------------------- K10
# N equal members (one mean frequency wbar, equal action): J+ sums (1/N) wbar over N members,
# J x sums wbar over N members.
N, wbar, eta_s = sp.symbols('N wbar eta', positive=True)
ii = sp.symbols('ii', integer=True, positive=True)
sum_plus = sp.summation(wbar / N, (ii, 1, N))
sum_times = sp.summation(wbar, (ii, 1, N))
say('K10', 'Jplus_floor_independent_of_N', sp.simplify((1 - eta_s) / sum_plus - (1 - eta_s) / wbar) == 0)
say('K10', 'Jtimes_floor_is_one_Nth', sp.simplify((1 - eta_s) / sum_times - (1 - eta_s) / (N * wbar)) == 0)

# ---------------------------------------------------------------- K11
# Under RS, the stretch of A's clock that no light joins to B's collapse has length f_A (D_AB + D_BA);
# with D_AB = D_BA = r/C it exceeds the floor (read on A's clock, f_A mu) exactly when r > C mu / 2.
fA, rr, Cc, mu = sp.symbols('f_A r C mu', positive=True)
stretch = fA * (rr / Cc + rr / Cc)
say('K11', 'RS_stretch_grows_with_separation', sp.simplify(sp.diff(stretch, rr) - 2 * fA / Cc) == 0)
say('K11', 'RS_stretch_exceeds_floor_iff_r_gt_C_mu_over_2', sp.simplify((stretch - fA * mu) - 2 * fA / Cc * (rr - Cc * mu / 2)) == 0)

# ---------------------------------------------------------------- K12
# A member with one frequency takes part in a pure-time passing joint step (J+):
# A: modes 0 and 2, equal shares; B: one mode 1; equal action; t = pi: the joint pairing is 0.
tp = sp.pi
pA12 = (sp.exp(-I * 0 * tp) + sp.exp(-I * 2 * tp)) / 2
pB12 = sp.exp(-I * 1 * tp)
say('K12', 'one_frequency_member_joint_pairing_zero_at_pi', sp.simplify((pA12 + pB12) / 2) == 0)
say('K12', 'one_frequency_member_alone_never_passes', sp.simplify(sp.Abs(sp.exp(-I * t))) == 1)

# ---------------------------------------------------------------- K13
# J+: a step that displaces members holding the share W of the joint action, at zero time:
# |1 - p_U| <= 2W, so it passes only if 2W >= 1 - eta.
W = sp.symbols('W', nonnegative=True)
pd = sp.symbols('pd')  # the displaced members' pairing (any complex number of size at most 1)
pU0 = (1 - W) * 1 + W * pd  # at zero time every member not displaced has pairing 1
say('K13', 'zero_time_defect_is_W_times_displaced_defect', sp.expand((1 - pU0) - W * (1 - pd)) == 0)
ok13 = True
for wi in range(0, 21):
    for ei in range(0, 20):
        Wv, ev = Fr(wi, 20), Fr(ei, 20)
        ok13 &= ((2 * Wv < 1 - ev) == (Wv < (1 - ev) / 2)) and ((2 * Wv < 1 - ev) <= (1 - 2 * Wv > ev))
say('K13', 'zero_time_step_cannot_pass_when_2W_below_one_minus_eta (grid 1/20)', ok13)

# ---------------------------------------------------------------- K14
# J x with N identical members, each with modes 0 and 2 (equal shares), one clock rate, eta = 1/2.
# Own pairing |p(t)| = |cos t|: own least pure-time step pi/3. Joint pairing |cos t|^N, decreasing on
# [0, pi/2]: a joint step s passes exactly when cos s <= 2^(-1/N). An own gap pi/3 has room for
# another member's collapse (two joint steps, each passing) exactly when pi/6 passes, that is
# (cos pi/6)^N = (sqrt 3 / 2)^N <= 1/2.
tt = sp.symbols('tt', real=True)
# (1 + e^{-2it})/2 = e^{-it} cos t, and |e^{-it}| = 1, so |p(t)| = |cos t|; |cos t| <= 1/2 first at pi/3.
say('K14', 'own_least_pure_time_step_is_pi_over_3', sp.cos(sp.pi / 3) == sp.Rational(1, 2) and sp.simplify(sp.expand_complex((1 + sp.exp(-2 * I * tt)) / 2 - sp.exp(-I * tt) * sp.cos(tt))) == 0 and sp.simplify(sp.Abs(sp.exp(-I * tt))) == 1)
half_N = {Nn: (sp.sqrt(3) / 2) ** Nn for Nn in range(1, 9)}
forced = [Nn for Nn in range(1, 9) if sp.nsimplify(half_N[Nn] ** 2) > sp.Rational(1, 4)]
room = [Nn for Nn in range(1, 9) if sp.nsimplify(half_N[Nn] ** 2) <= sp.Rational(1, 4)]
say('K14', f'Jtimes_S2_forced_for_N_in_{forced}_room_for_N_in_{room} (exact squares: (3/4)^N against 1/4)', forced == [1, 2, 3, 4] and room == [5, 6, 7, 8] and Fr(3, 4) ** 4 > Fr(1, 4) and Fr(3, 4) ** 5 <= Fr(1, 4))
say('K14', 'Jplus_identical_members_joint_pairing_equals_own (S2 forced: pi/3 < 2 pi/3)', sp.simplify((5 * ((1 + sp.exp(-2 * I * tt)) / 2)) / 5 - (1 + sp.exp(-2 * I * tt)) / 2) == 0)

# ================================================================ the fix round (CHECK-SHARED-TICK-2)
# Lines added by the fix round, each tagged with the correction it carries ([Fix Cn]). The 31 lines
# above are unchanged. Every line below is exact (sympy, Fractions). The check's corroborations at
# 50 digits (its V3-COR, V6-COR, V7-COR, V12-COR) are cited by the derivation and not repeated here.

# ---------------------------------------------------------------- K1 [Fix C2]
# Every unit phase per mode theta_j (any real phases) keeps Q, E, every share and the pairing at every
# (x, t). A placement (theta_j = -<k_j, a>) and a member's own time offset (theta_j = -omega_j s) are
# instances by substitution.
ph = sp.symbols('ph1:4', real=True)
s_off = sp.symbols('s_off', real=True)


def q_e_shares(b, ww):
    sq_ = [sp.simplify(bj * sp.conjugate(bj)) for bj in b]
    return sq_, sum(sq_), sum(ww[j] * sq_[j] for j in range(len(b)))


sq0, Q0, E0 = q_e_shares(c, om)
for name, phis in [('any_phases', ph), ('placement', [-dot(k[j], a) for j in range(n)]), ('own_time_offset', [-om[j] * s_off for j in range(n)])]:
    b1 = [c[j] * sp.exp(I * phis[j]) for j in range(n)]
    sq1, Q1, E1 = q_e_shares(b1, om)
    p1 = pairing_from_coeffs(b1, k, om, x, t)
    say('K1', f'[Fix C2] unit_phase_per_mode_keeps_Q_E_shares_pairing[{name}]',
        all(sp.simplify(sq1[j] - sq0[j]) == 0 for j in range(n)) and sp.simplify(Q1 - Q0) == 0
        and sp.simplify(E1 - E0) == 0 and sp.simplify(p1 - p0) == 0)

# ---------------------------------------------------------------- K3 [Fix C16]
# An entangled joint wave: its pairing is not the product of the members' (marginal) pairings. Class:
# coefficients C_11 = u > 0, C_22 = v > 0, C_12 = C_21 = 0; frequencies 0 and w for each member, any
# w > 0; readings pi/w each. Joint pairing 1; product of the marginal pairings ((u - v)/(u + v))^2 < 1.
u_, v_, wq3 = sp.symbols('u_ v_ wq3', positive=True)
pJ3 = (u_ * 1 + v_ * sp.exp(-I * (wq3 * (sp.pi / wq3) + wq3 * (sp.pi / wq3)))) / (u_ + v_)
pAm3 = (u_ * 1 + v_ * sp.exp(-I * wq3 * (sp.pi / wq3))) / (u_ + v_)
say('K3', '[Fix C16] entangled_joint_pairing_is_not_the_product_of_the_marginal_pairings (every u, v > 0, every w > 0: joint 1, product of marginals 1 - 4uv/(u+v)^2)',
    sp.simplify(pJ3 - 1) == 0 and sp.simplify(pAm3 * pAm3 - (1 - 4 * u_ * v_ / (u_ + v_) ** 2)) == 0)
# SE-3 (b) for an entangled joint wave: per mode |1 - e^{-i theta_ij}| <= |theta_ij| <= wA_i|tauA| + wB_j|tauB|;
# averaged with the joint shares C_ij/Q this is the sum of each member's marginal mean frequency times its reading.
tauA3, tauB3 = sp.symbols('tauA3 tauB3', nonnegative=True)
avg3 = sum(C[i][j] * (wA[i] * tauA3 + wB[j] * tauB3) for i in range(2) for j in range(2)) / QJ
say('K3', '[Fix C16] entangled_pure_time_bound_averages_to_marginal_means_times_readings', sp.simplify(avg3 - (margA * tauA3 + margB * tauB3)) == 0)

# ---------------------------------------------------------------- K6 [Fix C13]
# J-union: the joint action Q_U is zero at a separation: two members with equal coefficients on one
# common mode k > 0, placed pi/k apart.
kp6, cA6, aA6 = sp.symbols('kp6 cA6 aA6', positive=True)
share6 = cA6 ** 2 + cA6 ** 2 + 2 * cA6 * cA6 * sp.cos(kp6 * (aA6 - (aA6 + sp.pi / kp6)))
say('K6', '[Fix C13] Junion_joint_action_is_zero_at_a_separation (equal coefficients, one common mode k, separation pi/k)', sp.simplify(share6) == 0)

# ---------------------------------------------------------------- K7 [Fix C8]
# Read up to one common unit factor, the condition is on the differences of the occupied frequencies:
# two frequencies w1 > w2 >= 0 have the period 2 pi/(w1 - w2) (the ratio of the two factors is 1 there).
w1s, w2d, dlt = sp.symbols('w1s w2d dlt', positive=True)
w2s = w1s - w2d                      # w2 = w1 - (w1 - w2)
per = 2 * sp.pi / w2d
say('K7', '[Fix C8] up_to_one_common_unit_factor_two_frequencies_have_period_2pi_over_their_difference',
    sp.simplify(sp.exp(-I * w1s * per) / sp.exp(-I * w2s * per) - 1) == 0)
# Three frequencies 0, 1, sqrt 2: the differences 1 and sqrt 2 need delta in 2 pi Z and in 2 pi Z / sqrt 2,
# so delta = 0 unless sqrt 2 is rational.
say('K7', '[Fix C8] frequencies_0_1_sqrt2_differences_have_no_common_period', sp.sqrt(2).is_rational is False)
# The converse: Delta tau_l = (f_l/f_O) t for every member gives each mode the phase of one time t in O's units.
fl7, fO7, tt7, wj7 = sp.symbols('f_l7 f_O7 tt7 w_j7', positive=True)
say('K7', '[Fix C8] converse_ratio_readings_give_the_one_time_translate',
    sp.simplify(sp.exp(-I * wj7 * ((fl7 / fO7) * tt7)) - sp.exp(-I * ((fl7 / fO7) * wj7) * tt7)) == 0)

# ---------------------------------------------------------------- K8 [Fix C14]
# The class: every three pair floors m_AB, m_BC, m_AC > 0 and every eps in (0, m_AC); M = max(m_AB, m_BC);
# B at b0 and b0 + 2M + eps, A at b0 + M, C at b0 + M + eps. Both cases of the max (dd >= 0 the excess).
mAB8, mBC8, b08, eps8 = sp.symbols('mAB8 mBC8 b08 eps8', positive=True)
dd8 = sp.symbols('dd8', nonnegative=True)
ok8c = True
for fAB, fBC in [(mBC8 + dd8, mBC8), (mAB8, mAB8 + dd8)]:
    M8 = fAB if fAB - fBC == dd8 else fBC
    B8 = [b08, b08 + 2 * M8 + eps8]
    A8, C8 = b08 + M8, b08 + M8 + eps8
    gaps_AB = [A8 - B8[0], B8[1] - A8]
    gaps_BC = [C8 - B8[0], B8[1] - C8]
    ok8c &= all(sp.simplify(g_ - fAB).is_nonnegative for g_ in gaps_AB)
    ok8c &= all(sp.simplify(g_ - fBC).is_nonnegative for g_ in gaps_BC)
    ok8c &= sp.simplify(C8 - A8 - eps8) == 0
say('K8', '[Fix C14] pairwise_chain_member_for_every_three_pair_floors_and_every_eps_below_mAC (A and C eps apart)', ok8c)

# ---------------------------------------------------------------- K9 [Fix C14]
# For every floor m: A on even and B on odd events, every joint step m, every own gap 2m.
m9 = sp.symbols('m9', positive=True)
ev9 = [(i * m9, 'A' if i % 2 == 0 else 'B') for i in range(12)]
jg9 = [ev9[i + 1][0] - ev9[i][0] for i in range(11)]
A9 = [e_ for e_, who in ev9 if who == 'A']
B9 = [e_ for e_, who in ev9 if who == 'B']
say('K9', '[Fix C14] alternation_member_for_every_floor_m (joint steps m, own gaps 2m)',
    all(sp.simplify(g_ - m9) == 0 for g_ in jg9)
    and all(sp.simplify(A9[i + 1] - A9[i] - 2 * m9) == 0 for i in range(len(A9) - 1))
    and all(sp.simplify(B9[i + 1] - B9[i] - 2 * m9) == 0 for i in range(len(B9) - 1)))
# For every floor m: a site s inside a gap g with both parts at least m exists exactly when g >= 2m
# (the two excesses add to g - 2m; s = m leaves the excesses 0 and g - 2m).
g9, s9 = sp.symbols('g9 s9', positive=True)
say('K9', '[Fix C14] room_exactly_when_gap_at_least_twice_the_floor_for_every_m',
    sp.expand((s9 - m9) + (g9 - s9 - m9) - (g9 - 2 * m9)) == 0 and sp.expand((g9 - s9 - m9).subs(s9, m9) - (g9 - 2 * m9)) == 0)

# ---------------------------------------------------------------- K11 [Fix C10]
# A at x = 0 and B at x = r on one still platform; D = t_B - tau_A the offset in the platform's own moments.
# A family of velocity v (|v| < C) reads the offset D - v r/C^2.
vv11, DD11 = sp.symbols('vv11 DD11', real=True)
r11, C11, mu11, m11 = sp.symbols('r11 C11 mu11 m11', positive=True)
off11 = DD11 - vv11 * r11 / C11 ** 2
v011 = C11 ** 2 * DD11 / r11
say('K11', '[Fix C10] at_every_separation_some_family_reads_offset_zero (v0 = C^2 D/r; |v0| < C exactly when |D| < r/C) and nonzero offsets below every m next to it',
    sp.simplify(off11.subs(vv11, v011)) == 0 and sp.simplify(v011 / C11 - DD11 / (r11 / C11)) == 0
    and sp.simplify(off11.subs(vv11, v011 - m11 * C11 ** 2 / (2 * r11)) - m11 / 2) == 0)
# A pair at once in the platform's own moments (D = 0): the family v = -C^2 mu/r reads it exactly mu apart,
# and |v| < C exactly when r > C mu; every family's |offset| = |v| r/C^2 stays below r/C.
say('K11', '[Fix C10] at_once_pair_is_read_at_least_mu_apart_by_some_family_exactly_when_r_gt_C_mu',
    sp.simplify(off11.subs({DD11: 0, vv11: -C11 ** 2 * mu11 / r11}) - mu11) == 0
    and sp.simplify((C11 ** 2 * mu11 / r11) / C11 - (C11 * mu11) / r11) == 0
    and sp.simplify(off11.subs({DD11: 0, vv11: -C11}) - r11 / C11) == 0)

# ---------------------------------------------------------------- K12 [Fix C14] [Fix C19]
wq12 = sp.symbols('wq12', positive=True)
pA_w = (1 + sp.exp(-I * 2 * wq12 * (sp.pi / wq12))) / 2
pB_w = sp.exp(-I * wq12 * (sp.pi / wq12))
say('K12', '[Fix C14] for_every_w: A (0 and 2w), B (w), equal action, J+, t = pi/w: joint pairing 0, A alone pairing 1, B alone |p| = 1 at every t',
    sp.simplify((pA_w + pB_w) / 2) == 0 and sp.simplify(pA_w - 1) == 0 and sp.simplify(sp.Abs(sp.exp(-I * wq12 * t))) == 1)
# ONE-SEQ does not give OE-2: an unmet member of one frequency (|p_E| = 1 at every reading) with share c_E,
# every met member's own step passing (|p_l| <= eta): |p_U| >= c_E - (1 - c_E) eta, above eta exactly when
# c_E > 2 eta/(1 + eta).
cE12, et12 = sp.symbols('c_E12 eta12', positive=True)
say('K12', '[Fix C19] unmet_one_frequency_member_blocks_the_Jplus_joint_step_exactly_when_c_E_above_2eta_over_1_plus_eta',
    sp.simplify((cE12 - (1 - cE12) * et12 - et12) - (1 + et12) * (cE12 - 2 * et12 / (1 + et12))) == 0)

# ---------------------------------------------------------------- K14 [Fix C14] [Fix C6]
# The class: N identical members, modes 0 and W (any W > 0), equal shares, k = 0, one clock rate, any eta in
# (0, 1). |p(t)| = |cos(W t/2)|, decreasing on [0, pi/W]. Own least step 2 arccos(eta)/W; J x floor
# 2 arccos(eta^(1/N))/W. Room for another member's collapse in an own gap exactly when the half gap passes:
# cos(arccos(eta)/2)^N <= eta, i.e. ((1 + eta)/2)^(N/2) <= eta, i.e. N >= N0 = 2 ln(eta)/ln((1 + eta)/2)
# (ln((1 + eta)/2) < 0 for eta < 1).
Wc, tc = sp.symbols('Wc tc', positive=True)
ec = sp.symbols('eta_c', positive=True)
Nc = sp.symbols('N_c', positive=True, integer=True)
own14 = 2 * sp.acos(ec) / Wc
jnt14 = 2 * sp.acos(ec ** (1 / Nc)) / Wc
say('K14', '[Fix C14] class_modulus_cos_half_angle_own_least_step_and_Jtimes_floor',
    sp.simplify(sp.expand_complex((1 + sp.exp(-I * Wc * tc)) / 2 - sp.exp(-I * Wc * tc / 2) * sp.cos(Wc * tc / 2))) == 0
    and sp.simplify(sp.cos(Wc * own14 / 2) - ec) == 0 and sp.simplify(sp.cos(Wc * jnt14 / 2) ** Nc - ec) == 0)
L1 = sp.log((1 + ec) / 2)
N0 = 2 * sp.log(ec) / L1
say('K14', '[Fix C14] class_room_exactly_when_N_at_least_N0 (cos^2(arccos(eta)/2) = (1 + eta)/2; (N/2) ln((1+eta)/2) - ln eta = (ln((1+eta)/2)/2)(N - N0))',
    sp.simplify(sp.cos(sp.acos(ec) / 2) ** 2 - (1 + ec) / 2) == 0
    and sp.simplify((Nc / 2) * L1 - sp.log(ec) - (L1 / 2) * (Nc - N0)) == 0
    and sp.simplify((1 + ec) / 2 - 1 - (ec - 1) / 2) == 0)
say('K14', '[Fix C14] class_instance_W2_eta_half: own step pi/3, J x floor arccos(2^(-1/N)), N0 between 4 and 5 ((3/4)^4 > 1/4 >= (3/4)^5)',
    sp.simplify(own14.subs({Wc: 2, ec: sp.Rational(1, 2)}) - sp.pi / 3) == 0
    and sp.simplify(jnt14.subs({Wc: 2, ec: sp.Rational(1, 2)}) - sp.acos(sp.Rational(1, 2) ** (1 / Nc))) == 0
    and Fr(3, 4) ** 4 > Fr(1, 4) >= Fr(3, 4) ** 5)
# [Fix C6] NEAREST on J_U and on own waves together: the own least step pi/3 is no whole multiple of the
# J x least joint step mu_N = arccos(2^(-1/N)) (W = 2, eta = 1/2).
say('K14', '[Fix C6] N2_ratio_pi_over_3_to_mu_2_is_4_over_3', sp.acos(1 / sp.sqrt(2)) == sp.pi / 4 and sp.simplify((sp.pi / 3) / (sp.pi / 4) - sp.Rational(4, 3)) == 0)
# pi/6 < mu_N exactly when (3/4)^N > 1/4; mu_N < pi/3 exactly when 2^(-1/N) > 1/2, i.e. (1/2)^N < 1/2.
say('K14', '[Fix C6] N3_N4_ratio_strictly_between_1_and_2', all(Fr(3, 4) ** Nn > Fr(1, 4) and Fr(1, 2) ** Nn < Fr(1, 2) for Nn in (3, 4)))
# mu_N < pi/6 exactly when (3/4)^N < 1/4 (never equal); mu_N > pi/9 exactly when cos(pi/9)^N > 1/2, and
# cos(pi/9) > 1 - (pi/9)^2/2 > 1 - (22/63)^2/2 (cos x > 1 - x^2/2 for x != 0; pi < 22/7).
lb14 = 1 - Fr(22, 63) ** 2 / 2
say('K14', '[Fix C6] N5_to_11_ratio_strictly_between_2_and_3', all(Fr(3, 4) ** Nn < Fr(1, 4) and lb14 ** Nn > Fr(1, 2) for Nn in range(5, 12)))

# ---------------------------------------------------------------- K15 [Fix C5]
# J x: a member with modes (0, k = 0) and (W, k = kappa along z), equal shares, any kappa > 0 and any W
# (read inside wherever W >= C kappa), has the pure-space passing step x_z = pi/kappa (pairing 0). With it
# displaced at the inside collapse, the joint product pairing is 0 at zero time whatever the other members
# read: mu_U(X') = 0, so the floor does not keep that collapse out of another member's own gap.
kz15, Wd15 = sp.symbols('kz15 Wd15', positive=True)
others15 = sp.symbols('others15')  # the product of the other members' pairings at that step (any complex number)
pB15 = (1 + sp.exp(I * (kz15 * (sp.pi / kz15) - Wd15 * 0))) / 2
say('K15', "[Fix C5] Jtimes_displacing_member_with_a_pure_space_passing_step_makes_mu_U_of_X_prime_zero",
    sp.simplify(pB15) == 0 and sp.simplify(others15 * pB15) == 0)

# ---------------------------------------------------------------- K16 [Fix C7]
# A packet with modes (0, k = 0) and (W, k = (W/C) z), equal shares (the second read on the boundary
# |k| = omega/C): |p| = |cos(theta/2)|, theta = (W/C) x_z - W t; a step passes at the first window when
# |theta| >= 2a, a = arccos(eta). Since |theta| <= (W/C)|x| + W|t| = (W/C) d, every passing step has
# d >= 2aC/W. With x antiparallel to k and |x| + C t = 2aC/W, every time part t in [0, 2a/W] gives
# |theta| = 2a: the least d is reached at every time part from zero to the pure-time floor 2a/W.
Wb, Cb, ab, tb = sp.symbols('Wb Cb ab tb', positive=True)
xzb = -(2 * ab * Cb / Wb - Cb * tb)
say('K16', '[Fix C7] boundary_mode_least_d_reached_at_every_time_part_from_zero_to_the_pure_time_floor',
    sp.simplify((Wb / Cb) * xzb - Wb * tb + 2 * ab) == 0 and sp.simplify(-xzb + Cb * tb - 2 * ab * Cb / Wb) == 0
    and sp.simplify(xzb.subs(tb, 2 * ab / Wb)) == 0)

for line in out:
    print(line)
print('ALL', all(l.endswith('True') for l in out), len(out))
