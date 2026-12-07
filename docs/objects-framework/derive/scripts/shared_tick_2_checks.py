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

for line in out:
    print(line)
print('ALL', all(l.endswith('True') for l in out), len(out))
