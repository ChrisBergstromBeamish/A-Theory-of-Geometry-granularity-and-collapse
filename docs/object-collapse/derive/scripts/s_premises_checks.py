# DERIVE-S-PREMISES: checks of the derivation (exact where possible).
# Run: python -I -B -X utf8 s_premises_checks.py
# EXACT lines use sympy with exact rationals and symbols; COR lines are corroboration at 50 digits
# (mpmath), not load bearing. Each line prints PASS or FAIL.

import sympy as sp
import mpmath as mp

results = []


def report(tag, kind, ok, note):
    ok = bool(ok)
    results.append(ok)
    print(f"{tag} [{kind}] {'PASS' if ok else 'FAIL'}: {note}")


t, tau, T = sp.symbols('t tau T', real=True)
I = sp.I


def inner(u, v):
    # conjugate-linear in the first argument, as Mathlib's inner product
    return sum(sp.conjugate(a) * b for a, b in zip(u, v))


def psi(parts, freqs, time):
    m = len(parts[0])
    return [sum(sp.exp(-I * w * time) * p[i] for p, w in zip(parts, freqs)) for i in range(m)]


def one_moment_overlap(parts, freqs):
    return sp.expand(inner(psi(parts, freqs, t), psi(parts, freqs, t - tau)))


def freq_pairing(parts, freqs):
    return sp.expand(sum(sp.exp(I * w * tau) * inner(p, p) for p, w in zip(parts, freqs)))


# V1 (E2, one direction): parts of distinct frequency with pairing zero at one moment:
# the one-moment pure-time overlap is the frequency pairing, the same at every moment.
w1, w2, w3 = sp.Rational(1), sp.Rational(5, 2), sp.Rational(-7, 3)
a = [sp.Rational(1), sp.Rational(2) * I, sp.Rational(0)]
b = [sp.Rational(2) * I, sp.Rational(1), sp.Rational(0)]  # <a,b> = 0
c = [sp.Rational(0), sp.Rational(0), sp.Rational(3, 2) + I]
assert sp.simplify(inner(a, b)) == 0
O = one_moment_overlap([a, b, c], [w1, w2, w3])
P = freq_pairing([a, b, c], [w1, w2, w3])
report("V1", "EXACT", sp.simplify(sp.expand(O - P).rewrite(sp.cos)) == 0,
       "orthogonal parts: one-moment overlap equals the frequency pairing, no dependence on t")

# V2 (E2, other direction): one nonzero pairing between parts of distinct frequency:
# the one-moment overlap depends on the moment t.
a2 = [sp.Rational(1), sp.Rational(1)]
b2 = [sp.Rational(1), sp.Rational(0)]  # <a2,b2> = 1
O2 = one_moment_overlap([a2, b2], [w1, w2])
dO2 = sp.diff(O2, t)
val = sp.N(dO2.subs({t: sp.Rational(1, 3), tau: sp.Rational(1, 2)}), 30)
report("V2", "EXACT", sp.simplify(dO2) != 0 and abs(val) > 0,
       f"a nonzero pairing of parts of distinct frequency: d/dt of the one-moment overlap is not zero (at t=1/3, tau=1/2: |value| = {sp.N(abs(val), 12)}, shown to 12 digits)")

# V3 (E3): a spectrum with pairwise distinct differences (0, 1, 3): the action at one moment,
# |psi_t|^2, has one pairing per nonzero difference; so "the same at every moment" forces each
# pairing of distinct parts to zero (linear independence of exp(i Delta t), Delta distinct).
g01, g02, g12 = sp.symbols('g01 g02 g12')
freqs = [0, 1, 3]
diffs = {}
for j in range(3):
    for k in range(3):
        if j != k:
            d = freqs[j] - freqs[k]
            diffs.setdefault(d, []).append((j, k))
ok3 = all(len(v) == 1 for v in diffs.values())
report("V3", "EXACT", ok3,
       f"spectrum (0, 1, 3): each nonzero difference is carried by exactly one ordered pair: {sorted(diffs.items())}")

# V4 (E4, the general counterexample class, its exact member): frequencies in arithmetic
# progression w, w + d, w + 2d; parts with <phi_2, phi_1> = g, <phi_3, phi_2> = -g, <phi_3, phi_1> = 0.
# The action at one moment is the same at every moment (A1 read at every moment holds), the parts
# of distinct frequency do not pair to zero, and the one-moment pure-time overlap depends on t.
w, d, s = sp.symbols('w d s', positive=True)
p1 = [sp.Integer(1), sp.Integer(0)]
p2 = [s, -s]
p3 = [sp.Integer(0), sp.Integer(1)]
fr = [w, w + d, w + 2 * d]
print_g = (sp.simplify(inner(p2, p1)), sp.simplify(inner(p3, p2)), sp.simplify(inner(p3, p1)))
norm_t = sp.simplify(sp.expand(inner(psi([p1, p2, p3], fr, t), psi([p1, p2, p3], fr, t))))
O4 = one_moment_overlap([p1, p2, p3], fr)
dO4 = sp.simplify(sp.diff(O4, t))
inst = {w: sp.Rational(2), d: sp.Rational(1), s: sp.Rational(1, 4), t: sp.Rational(1, 5), tau: sp.Rational(1)}
ok4 = (sp.diff(norm_t, t) == 0) and print_g[0] != 0 and print_g[2] == 0 \
    and sp.simplify(print_g[0] + print_g[1]) == 0 and abs(sp.N(dO4.subs(inst), 30)) > 0
report("V4", "EXACT", ok4,
       f"progression class: <phi2,phi1> = {print_g[0]}, <phi3,phi2> = {print_g[1]}, <phi3,phi1> = {print_g[2]}; |psi_t|^2 = {norm_t} (no t); one-moment overlap depends on t")

# V5 (E1/S2 by hand): the mean of exp(i Delta t) over [-T, T] is sin(Delta T)/(Delta T), and tends
# to 0 as T grows, for every Delta != 0; it is 1 for Delta = 0.
Dl = sp.symbols('Delta', positive=True)
Tp = sp.symbols('Tp', positive=True)
mean = sp.integrate(sp.exp(I * Dl * t), (t, -Tp, Tp)) / (2 * Tp)
mean_is_sinc = sp.simplify((mean - sp.sin(Dl * Tp) / (Dl * Tp)).rewrite(sp.cos)) == 0
lim = sp.limit(sp.sin(Dl * Tp) / (Dl * Tp), Tp, sp.oo)
mean0 = sp.simplify(sp.integrate(sp.Integer(1), (t, -Tp, Tp)) / (2 * Tp))
report("V5", "EXACT", mean_is_sinc and lim == 0 and mean0 == 1,
       f"mean of exp(i Delta t) over [-T,T] = sin(Delta T)/(Delta T) (Delta > 0; Delta < 0 by conjugation); limit {lim}; for Delta = 0 the mean is {mean0}")

# V6 (S2 exactly on the V2/V4 families): the mean over time of the one-moment overlap equals the
# frequency pairing, with no pairing condition. Exact: the overlap is a trigonometric polynomial in t;
# by V5 its time mean tends to the sum of its terms with no t (each term exp(i Delta t), Delta != 0,
# has mean tending to 0).
def time_mean_limit(expr):
    e = sp.expand(sp.powsimp(sp.expand(expr), combine='exp'))
    keep = sp.Integer(0)
    for term in sp.Add.make_args(e):
        coeff, tpart = term.as_independent(t, as_Add=False)
        if tpart == 1:
            keep += coeff
            continue
        tpart = sp.powsimp(tpart, combine='exp')
        assert tpart.func == sp.exp, tpart
        arg = sp.expand(tpart.args[0])
        rate = sp.simplify(sp.diff(arg, t))
        assert sp.diff(arg, t, 2) == 0 and rate != 0, (arg, rate)
        # a term exp(i Delta t) with Delta != 0: its mean tends to 0 (V5)
    return sp.simplify(keep)

lim2 = time_mean_limit(O2.subs(tau, sp.Rational(1, 2)))
pair2 = sp.simplify(freq_pairing([a2, b2], [w1, w2]).subs(tau, sp.Rational(1, 2)))
O4i = O4.subs({w: sp.Rational(2), d: sp.Rational(1), s: sp.Rational(1, 4), tau: sp.Rational(1)})
lim4 = time_mean_limit(O4i)
pair4 = sp.simplify(freq_pairing([p1, p2, p3], fr).subs({w: sp.Rational(2), d: sp.Rational(1), s: sp.Rational(1, 4), tau: sp.Rational(1)}))
report("V6", "EXACT", sp.simplify(lim2 - pair2) == 0 and sp.simplify(lim4 - pair4) == 0,
       "time mean of the one-moment overlap = frequency pairing on both non-orthogonal families (V2, V4)")

# V7 (L1): the copy that keeps every local reading across a step with one clock factor Gamma at
# every covered place multiplies every frequency on one observer's clock by Gamma, the shares kept;
# the amount on that clock, sum omega_j |b_j|^2, is multiplied by Gamma. The chart's translate keeps it.
Gm = sp.symbols('Gamma', positive=True)
om = sp.symbols('omega1:4', positive=True)
bb = sp.symbols('B1:4', positive=True)  # |b_j|^2
E = sum(o * q for o, q in zip(om, bb))
E_loc = sum(Gm * o * q for o, q in zip(om, bb))
E_chart = sum(o * q for o, q in zip(om, bb))
report("V7", "EXACT", sp.simplify(E_loc - Gm * E) == 0 and sp.simplify(E_chart - E) == 0
       and sp.solve(sp.Eq(E_loc, E), Gm) == [1],
       "LOC's copy: amount -> Gamma * amount; kept exactly when Gamma = 1; the chart's translate keeps it")

# V8 (HW-1 as an instance): a wave whose part at the place z turns at omega0 f(z) (discrete places,
# any volume weights); its parts of distinct frequency sit on disjoint sets of places, so their
# pairing is zero, and its one-moment overlap is the same at every moment and equals the time mean.
w0 = sp.Rational(3)
fz = [sp.Rational(1), sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 3)]
az = [sp.Rational(1), sp.Rational(2) + I, sp.Rational(-1, 2), sp.Rational(1, 7) * I]
vol = [sp.Rational(1), sp.Rational(3), sp.Rational(2), sp.Rational(5)]
psi_hw = lambda time: [sp.sqrt(v) * aa * sp.exp(-I * w0 * f * time) for aa, f, v in zip(az, fz, vol)]
O8 = sp.expand(inner(psi_hw(t), psi_hw(t - tau)))
dO8 = sp.simplify(sp.diff(O8, t))
P8 = sp.expand(sum(v * sp.Abs(aa) ** 2 * sp.exp(I * w0 * f * tau) for aa, f, v in zip(az, fz, vol)))
report("V8", "EXACT", dO8 == 0 and sp.simplify(O8 - P8) == 0,
       "HW-1's wave: one-moment overlap has no t; it is the pairing of the law of omega0 f under the shares")

# V9 (COR, not load bearing): positive definiteness of the time-mean overlap, at 50 digits, for a
# random non-orthogonal family: the matrix O(tau_b - tau_a) is Hermitian with eigenvalues >= 0.
mp.mp.dps = 50
import random
random.seed(20261207)
N, m_dim = 4, 3
freqs_c = [mp.mpf(random.randint(-30, 30)) / 7 + mp.mpf(j) / 1000 for j in range(N)]
parts_c = [[mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(m_dim)] for _ in range(N)]
def ip(u, v):
    return mp.fsum(mp.conj(x) * y for x, y in zip(u, v))
def Ofun(tt):
    return mp.fsum(mp.e ** (1j * freqs_c[j] * tt) * ip(parts_c[j], parts_c[j]) for j in range(N))
taus = [mp.mpf(random.uniform(-5, 5)) for _ in range(6)]
M = mp.matrix(6, 6)
for i in range(6):
    for k in range(6):
        M[i, k] = Ofun(taus[k] - taus[i])
herm = max(abs(M[i, k] - mp.conj(M[k, i])) for i in range(6) for k in range(6))
ev = mp.eighe(M)[0] if hasattr(mp, 'eighe') else mp.eig(M)[0]
min_ev = min(mp.re(x) for x in ev)
report("V9", "COR", herm < mp.mpf(10) ** -40 and min_ev > -mp.mpf(10) ** -40,
       f"Hermitian to {mp.nstr(herm, 5)}; least eigenvalue {mp.nstr(min_ev, 12)} (12 digits shown)")

# V10 (E3, both directions by hand, checked on one member): spectrum (0, 1, 3) with a nonzero pairing
# between two of its parts has an action at one moment that changes with t.
q1 = [sp.Integer(1), sp.Integer(0)]
q2 = [sp.Rational(1, 3), sp.Integer(1)]
q3 = [sp.Integer(0), sp.Integer(2)]
n10 = sp.expand(inner(psi([q1, q2, q3], [0, 1, 3], t), psi([q1, q2, q3], [0, 1, 3], t)))
report("V10", "EXACT", sp.simplify(sp.diff(n10, t)) != 0,
       "spectrum (0,1,3) with nonzero pairings: the action at one moment changes with t (A1 at every moment fails)")

print(f"{sum(results)} PASS of {len(results)}")
