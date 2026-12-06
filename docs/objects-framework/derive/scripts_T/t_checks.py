"""DERIVE-T checks (objects-framework D4; COL-10, TM-3). Exact, symbolic (sympy); no measured value.

Run:  python -I -B -X utf8 t_checks.py   (from this folder; writes nothing; prints one line per check)

Every check is algebra on symbols. None is a worked example; no number of bodies, no chosen clock,
no chosen place enters. Each line names the section of DERIVE-T.md that it checks.
"""
import sympy as sp

C, f, e, u, g, lam, k_grad, xdot = sp.symbols('C f e u gamma lambda k_grad xdot', positive=True)
dTp, dl = sp.symbols('dT_p dl', real=True)
results = []


def check(name, cond):
    ok = bool(cond)
    results.append(ok)
    print(f"{name}: {ok}")


# (1) Section 4, F-2: a family moving at speed u relative to the observers on platforms, with
# energy factor gamma (gamma**2 (1 - u**2/C**2) = 1), clock rate f/gamma in A's time T_p on a platform
# clock dtau_p = f dT_p (moving_observer_reads), local "same moment" dtau_p = u dl / C**2 (the split).
# Write its time as dT_fam = lam (dT_p - u dl/(C**2 f)). Along a member, dl = u dtau_p = u f dT_p.
gam = 1 / sp.sqrt(1 - u**2 / C**2)
dT_fam_member = lam * (1 - u * (u * f) / (C**2 * f))          # per unit dT_p along a member
member_clock = f / gam                                          # dtau per unit dT_p along a member
rate = sp.simplify(member_clock / dT_fam_member)               # dtau / dT_fam along a member
check("(1a) a member's clock reads the family's time at the rate f*gamma/lambda",
      sp.simplify(rate - f * gam / lam) == 0)
check("(1b) the members' clocks read the family's time exactly iff lambda = gamma*f (B3's e)",
      sp.simplify(rate.subs(lam, f * gam) - 1) == 0)
# at a fixed place (dl = 0): dT_fam = lam dT_p, so with lambda = e the family's time runs at e of A's
check("(1c) at a fixed place the family's time runs at e of A's time",
      sp.simplify((lam * (1 - 0)).subs(lam, e) - e) == 0)

# (2) Section 4, F-3: the family from rest at infinite distance: e = gamma f = 1 (B3), and
# gamma**2 F = 1 with F = 1 - u**2/C**2 (moving_observer_reads), so F = f**2 and u**2 = C**2 (1 - f**2).
F = 1 - u**2 / C**2
usol = sp.solve(sp.Eq(gam * f, 1), u)
usol = [s for s in usol if s.is_positive is not False]
check("(2a) gamma f = 1 gives u**2 = C**2 (1 - f**2)",
      any(sp.simplify(s**2 - C**2 * (1 - f**2)) == 0 for s in usol))
Ff = sp.simplify(F.subs(u, sp.sqrt(C**2 * (1 - f**2))))
check("(2b) then F = f**2", sp.simplify(Ff - f**2) == 0)
# B2's last conjunct: |grad w|**2 = (1 - F)/(C**2 F**2); with F = f**2:
gw2 = (1 - f**2) / (C**2 * f**4)
check("(2c) |grad w|**2 = (1 - f**2)/(C**2 f**4)", sp.simplify((1 - Ff) / (C**2 * Ff**2) - gw2) == 0)
fs = sp.symbols('f_s', positive=True)
check("(2d) |grad w|**2 = 0 exactly when f = 1 (for f > 0)",
      sp.solve(sp.Eq((1 - fs**2) / (C**2 * fs**4), 0), fs) == [1])
W = sp.symbols('W', real=True)
gwW = sp.simplify(gw2.subs(f, sp.exp(-W / C**2)))
check("(2e) in the f.dr integral from infinite distance W: |grad w|**2 = exp(4W/C**2)(1 - exp(-2W/C**2))/C**2",
      sp.simplify(gwW - sp.exp(4 * W / C**2) * (1 - sp.exp(-2 * W / C**2)) / C**2) == 0)
check("(2f) and it is zero exactly when W = 0",
      sp.solve(sp.Eq(sp.exp(4 * W / C**2) * (1 - sp.exp(-2 * W / C**2)), 0), W) == [0])

# (3) Section 4, F-1: a platform clock in a time T + k with k a function of the place alone.
t = sp.symbols('t', real=True)
Tfun = sp.Function('T')
kconst = sp.symbols('k_x', real=True)
check("(3a) along a platform worldline d(T + k)/dt = dT/dt",
      sp.simplify(sp.diff(Tfun(t) + kconst, t) - sp.diff(Tfun(t), t)) == 0)
# an observer in motion: its rate in T is rho = f/gamma (per unit T); in T + k it is rho/(1 + grad k . xdot)
rho = f / gam
qk = sp.symbols('q_k', real=True)          # q_k = grad k . xdot, the rate of k along the path, any sign
rate_Tk = rho / (1 + qk)
check("(3b) the moving clock's rate in T + k equals its rate in T exactly when grad k . xdot = 0",
      sp.solve(sp.Eq(rate_Tk, rho), qk) == [0])

# (4) Section 5: readings of one jump d (in A's units) at place a and of its compensation at place b.
d, fa, fb, fR, ga, gb = sp.symbols('d f_a f_b f_R gamma_a gamma_b', positive=True)
read_a_platform = d / fa          # A3.3: the observer on a platform at a reads d/f_a
read_b_platform = -d / fb
check("(4a) converted to A's units by A3.2 the two readings balance",
      sp.simplify(fa * read_a_platform + fb * read_b_platform) == 0)
check("(4b) converted to the units of any observer R (factor f_i/f_R) they balance",
      sp.simplify((fa / fR) * read_a_platform + (fb / fR) * read_b_platform) == 0)
read_a_moving = ga * d / fa       # moving_observer_reads: gamma d / f
read_b_moving = -gb * d / fb
check("(4c) observers in motion read gamma d/f; with the factor f/gamma (A3.2 with moving_observer_reads) they balance",
      sp.simplify((fa / ga) * read_a_moving + (fb / gb) * read_b_moving) == 0)
check("(4d) the platform reading and the moving reading at one place differ unless gamma = 1",
      sp.solve(sp.Eq(read_a_moving, read_a_platform), ga) == [1])

# (5) Section 6, TC-4 (symbolic): lags, offsets, cycles, leads.
ai, aj, bi, bj, ki, kj, kl, ci, cj, cl, Lij, Lji = sp.symbols('a_ij a_ji b_ij b_ji k_i k_j k_l c_i c_j c_l L_ij L_ji', real=True)
# at once in T + k: b_ij + k_j = a_ij + k_i ; b_ji + k_i = a_ji + k_j
b_ij = ai + ki - kj
b_ji = aj + kj - ki
m_ij = (b_ij + cj) - (ai + ci)
m_ji = (b_ji + ci) - (aj + cj)
check("(5a) at once in one time: the swapped lags add to zero for every clock offset c and every k",
      sp.simplify(m_ij + m_ji) == 0)
check("(5b) the swapped lags differ by twice the offset of the time against the clocks",
      sp.simplify((m_ij - m_ji) - 2 * ((cj - kj) - (ci - ki))) == 0)
lead_ij = ai + Lij - b_ij
lead_ji = aj + Lji - b_ji
check("(5c) the one-clock lead at j is the light time read in T + k",
      sp.simplify(lead_ij - (Lij + kj - ki)) == 0)
check("(5d) the swapped leads add to the two light times, for every k",
      sp.simplify(lead_ij + lead_ji - (Lij + Lji)) == 0)
# a law whose onset waits exactly the light time: b = a + L; lags with offsets c
mr_ij = (ai + Lij + cj) - (ai + ci)
mr_ji = (aj + Lji + ci) - (aj + cj)
check("(5e) the onset that waits for the light: the swapped lags add to the two light times",
      sp.simplify(mr_ij + mr_ji - (Lij + Lji)) == 0)
check("(5f) and its one-clock leads are zero", sp.simplify((ai + Lij - (ai + Lij))) == 0)
# three sites: at once in one time gives m_ij + m_jl = m_il for every offsets
a1, a2, a3 = sp.symbols('a_1 a_2 a_3', real=True)
m = lambda ti, tj, cI, cJ, kI, kJ: (ti + kI - kJ + cJ) - (ti + cI)
check("(5g) at once in one time: m_ij + m_jl = m_il, every offsets",
      sp.simplify(m(a1, 0, ci, cj, ki, kj) + m(a2, 0, cj, cl, kj, kl) - m(a3, 0, ci, cl, ki, kl)) == 0)

print(f"SUMMARY: {sum(results)} of {len(results)} True")
