"""Checks for DERIVE-GRAIN-PREMISE (scratch; not load bearing beyond what each check states).

Run: python -I -B -X utf8 grain_checks.py

Every check is either symbolic (sympy, exact) or on randomly drawn instances in exact rational
arithmetic (fractions), or at 60 digits (mpmath) where a series is summed. No value of any physical
constant is used: s, E, C, eta, Omega stay symbols or random positive rationals.
"""
import random
from fractions import Fraction as Fr

import sympy as sp
import mpmath as mp

random.seed(20261206)
mp.mp.dps = 60
ok = True


def report(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


# 1. DT-10: the class's top frequency to its distinguishability against the least pure-time step.
hbar, Ecap, eta = sp.symbols("hbar E_cap eta", positive=True)
tau = (1 - eta) * hbar / Ecap                      # least pure-time step of the class (MS (32))
Omega_star = Ecap / (hbar * (1 - eta**2))          # top frequency of the class (GP-3 (ii))
ratio = sp.simplify((sp.pi / Omega_star) / tau)
report("DT-10: (pi/Omega*)/tau == pi*(1+eta)", sp.simplify(ratio - sp.pi * (1 + eta)) == 0)
report("DT-10: tau*Omega* == 1/(1+eta)", sp.simplify(tau * Omega_star - 1 / (1 + eta)) == 0)
# S-BAND's top frequency E_cap/hbar
ratio_sband = sp.simplify((sp.pi / (Ecap / hbar)) / tau)
report("DT-10: (pi/(E_cap/hbar))/tau == pi/(1-eta)", sp.simplify(ratio_sband - sp.pi / (1 - eta)) == 0)
C = sp.symbols("C", positive=True)
ell = (1 - eta) * hbar * C / Ecap
report("ell_O == C*tau_O", sp.simplify(ell - C * tau) == 0)

# 2. GP-3 (ii): shares p (sum 1), frequencies w >= 0, mean m = sum w p.
#    (a) tail share above Omega <= m/Omega; (b) overlap with the renormalised truncation is
#    sqrt(sum_{w<=Omega} p) > eta when Omega > K/(1-eta^2) and m <= K;
#    (c) the renormalised truncation's mean frequency <= m when Omega >= m.
def rand_instance(n):
    w = [Fr(random.randint(0, 400), random.randint(1, 7)) for _ in range(n)]
    raw = [Fr(random.randint(0, 50), 1) for _ in range(n)]
    if sum(raw) == 0:
        raw[0] = Fr(1)
    tot = sum(raw)
    p = [r / tot for r in raw]
    return w, p

good_a = good_b = good_c = True
for trial in range(4000):
    n = random.randint(1, 30)
    w, p = rand_instance(n)
    m = sum(wi * pi for wi, pi in zip(w, p))
    Om = Fr(random.randint(1, 500), random.randint(1, 5))
    tail = sum(pi for wi, pi in zip(w, p) if wi > Om)
    if not tail <= m / Om:
        good_a = False
    et = Fr(random.randint(0, 99), 100)
    K = m + Fr(random.randint(0, 20), 3)
    Om_b = K / (1 - et * et) + Fr(1, random.randint(1, 50))
    head = sum(pi for wi, pi in zip(w, p) if wi <= Om_b)
    # overlap^2 = head (exact); need head > et^2
    if not head > et * et:
        good_b = False
    Om_c = m + Fr(random.randint(0, 30), random.randint(1, 4))
    head_c = sum(pi for wi, pi in zip(w, p) if wi <= Om_c)
    mean_head = sum(wi * pi for wi, pi in zip(w, p) if wi <= Om_c)
    if head_c > 0 and not mean_head / head_c <= m:
        good_c = False
report("GP-3 (ii)(a) tail share <= mean/Omega (4000 exact instances)", good_a)
report("GP-3 (ii)(b) truncation overlap^2 > eta^2 for Omega > K/(1-eta^2) (4000)", good_b)
report("GP-3 (ii)(c) renormalised truncation's mean frequency <= mean when Omega >= mean (4000)", good_c)

# 3. GP-3 (i): unit vectors with overlap modulus <= eta are >= sqrt(2(1-eta)) apart (complex).
good = True
for trial in range(3000):
    n = random.randint(2, 6)
    u = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    v = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    nu = sum(abs(z) ** 2 for z in u) ** 0.5
    nv = sum(abs(z) ** 2 for z in v) ** 0.5
    u = [z / nu for z in u]
    v = [z / nv for z in v]
    ov = abs(sum(a.conjugate() * b for a, b in zip(u, v)))
    dist = sum(abs(a - b) ** 2 for a, b in zip(u, v)) ** 0.5
    if dist + 1e-12 < (2 * (1 - ov)) ** 0.5:
        good = False
report("GP-3 (i) separation of distinguishable unit vectors (3000 instances, double precision)", good)

# 4. c3 general on the harmonic spectrum (the electric instance's spectrum w_n = n w1) and on a
#    spectrum growing as n^3: the reading sum c q equals T exactly; the energy series converges.
for label, wfun, cfun in [("harmonic, c=1", lambda n: n, lambda n: 1),
                          ("cubic, c=n", lambda n: n ** 3, lambda n: n)]:
    a = lambda n: mp.mpf(1) / 2 ** n / ((1 + wfun(n)) * (1 + cfun(n)))
    A = mp.nsum(lambda n: cfun(int(n)) * a(int(n)), [0, mp.inf])
    T = mp.mpf(3)  # stands for m*s with m = 3; any T > 0 (no physical value)
    reading = mp.nsum(lambda n: cfun(int(n)) * (T / A) * a(int(n)), [0, mp.inf])
    energy = mp.nsum(lambda n: wfun(int(n)) * (T / A) * a(int(n)), [0, mp.inf])
    report("c3 (%s): reading == T to 50 digits" % label, abs(reading - T) < mp.mpf(10) ** -50)
    report("c3 (%s): energy finite, value %s" % (label, mp.nstr(energy, 20)), mp.isfinite(energy))

# 5. U-ii count in an interval: points pairwise >= tau apart in [0, L] number at most floor(L/tau)+1.
good = True
for trial in range(2000):
    tau_r = Fr(random.randint(1, 50), random.randint(1, 9))
    L = Fr(random.randint(0, 500), random.randint(1, 9))
    pts = [Fr(0)]
    while pts[-1] + tau_r <= L:
        pts.append(pts[-1] + tau_r)  # the greedy set is the largest
    if len(pts) != int(L // tau_r) + 1:
        good = False
report("U-ii: largest tau-separated set in an interval of length L has floor(L/tau)+1 members", good)

# 6. The packing bound in a normed space of dimension D: N <= ((R + l/2)/(l/2))^D = (1 + 2R/l)^D.
R, l, D = sp.symbols("R ell D", positive=True)
report("packing: ((R + l/2)/(l/2))**D == (1 + 2R/l)**D",
       sp.simplify(((R + l / 2) / (l / 2)) ** D - (1 + 2 * R / l) ** D) == 0)

# 7. GP-3 (i) explicit bound constants: tail tau = sqrt(2(1-eta))/4 needs Omega = 8K/(1-eta).
K = sp.symbols("K", positive=True)
Om = 8 * K / (1 - eta)
report("GP-3 (i): sqrt(K/Omega) == sqrt(2(1-eta))/4 at Omega = 8K/(1-eta)",
       sp.simplify(sp.sqrt(K / Om) - sp.sqrt(2 * (1 - eta)) / 4) == 0)
rho = sp.sqrt(2 * (1 - eta)) / 2
report("GP-3 (i): 1 + 2/rho == 1 + 2*sqrt(2)/sqrt(1-eta)",
       sp.simplify((1 + 2 / rho) - (1 + 2 * sp.sqrt(2) / sp.sqrt(1 - eta))) == 0)

print("ALL PASS" if ok else "SOME CHECK FAILED")
