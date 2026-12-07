"""DERIVE-STEP-TIME (R282), checks of steps on instances.

Not load bearing, and not computed at full precision (the author, msg_1450): every result of
DERIVE-STEP-TIME is carried by its derivation and by the scratch Lean
`LEAN\\patterns_codex2\\hold_derive_g\\StepTime.lean` (compiled, standard axioms only).
These are checks on random members of the classes, in double precision, C = 1, hbar = 1.

(a) one common frequency: |A(x, t)| = |A(x, 0)| at random steps (the identity of section 3); a grid
    search for the least combined length over the passing set finds its time part zero.
(b) two modes +-kappa e0 with frequencies Omega and Omega + delta (not one frequency): the least
    passing step is the pure-space one exactly when 2 C kappa > delta, the pure-time one when
    2 C kappa < delta (section 3.3).
(c) every passing step of random packets on CB-INSIDE meets |t| > (1 - eta)Q/E - |x|/C (section 3.1).
"""
import cmath
import math
import random

random.seed(282)
C = 1.0
ok = True


def pairing(modes, x, t):
    """modes: list of (share, k (3-vector), omega); A(x, t) = sum share e^{i(k.x - omega t)}."""
    return sum(p * cmath.exp(1j * (k[0] * x[0] + k[1] * x[1] + k[2] * x[2] - w * t)) for p, k, w in modes)


def rand_unit():
    v = [random.gauss(0, 1) for _ in range(3)]
    n = math.sqrt(sum(c * c for c in v))
    return [c / n for c in v]


# (a) common frequency
worst = 0.0
for trial in range(200):
    Om = random.uniform(0.5, 3.0)
    m = random.randint(1, 4)
    modes = []
    for _ in range(m):
        kap = random.uniform(0.1, Om / C)
        u = rand_unit()
        p = random.uniform(0.1, 1.0)
        modes += [(p, [kap * c for c in u], Om), (p, [-kap * c for c in u], Om)]  # mean wave vector 0
    tot = sum(p for p, _, _ in modes)
    modes = [(p / tot, k, w) for p, k, w in modes]
    x = [random.uniform(-5, 5) for _ in range(3)]
    t = random.uniform(-5, 5)
    worst = max(worst, abs(abs(pairing(modes, x, t)) - abs(pairing(modes, x, 0.0))))
print('(a) one common frequency, 200 random packets: max | |A(x,t)| - |A(x,0)| | = %.3e' % worst)
ok &= worst < 1e-12

# a grid search on one member: two modes +-kappa e0, frequency Omega, eta = 0.05
Om, kap, eta = 2.0, 1.3, 0.05
modes = [(0.5, [kap, 0, 0], Om), (0.5, [-kap, 0, 0], Om)]
best = None
for i in range(1, 801):
    x0 = i * 0.005
    for j in range(-200, 201):
        t = j * 0.005
        if abs(pairing(modes, [x0, 0, 0], t)) <= eta:
            dd = x0 + C * abs(t)
            if best is None or dd < best[0]:
                best = (dd, x0, t)
print('    grid search (kappa = %.2f, Omega = %.2f, eta = %.2f): least passing step x = %.4f, t = %.4f;'
      ' arccos(eta)/kappa = %.4f' % (kap, Om, eta, best[1], best[2], math.acos(eta) / kap))
ok &= best[2] == 0.0

# (b) two frequencies, wave vectors +-kappa e0: |A| = |cos(kappa x0 + delta t / 2)| at eta = 0
for kap, de in ((1.0, 1.0), (0.2, 1.0), (0.6, 1.0), (0.4, 1.0)):
    modes = [(0.5, [kap, 0, 0], 2.0), (0.5, [-kap, 0, 0], 2.0 + de)]
    # zeros: kappa x0 + delta t / 2 = pi/2 (nearest branch); minimise x0 + C|t| on it
    cands = []
    for j in range(0, 20001):
        t = j * (math.pi / de) / 20000
        x0 = (math.pi / 2 - de * t / 2) / kap
        if x0 >= 0:
            cands.append((abs(x0) + C * t, x0, t))
    dmin, x0m, tm = min(cands)
    pred = 'space' if 2 * C * kap > de else 'time'
    got = 'space' if tm < 1e-9 else ('time' if abs(x0m) < 1e-9 else 'mixed')
    print('(b) kappa = %.2f, delta = %.2f: least step x = %.5f, t = %.5f (%s); predicted %s'
          % (kap, de, x0m, tm, got, pred))
    ok &= got == pred

# (c) the bound on the time part, random packets on CB-INSIDE, passing steps found on rays
count, viol = 0, 0
for trial in range(300):
    m = random.randint(2, 5)
    modes = []
    for _ in range(m):
        w = random.uniform(0.2, 3.0)
        kap = random.uniform(0.0, w / C)
        modes.append((random.uniform(0.1, 1.0), [kap * c for c in rand_unit()], w))
    tot = sum(p for p, _, _ in modes)
    modes = [(p / tot, k, w) for p, k, w in modes]
    E_over_Q = sum(p * w for p, _, w in modes)  # E/Q = sum of share * omega
    eta = random.uniform(0.0, 0.6)
    dirx = rand_unit()
    tdir = random.uniform(-1, 1)
    for s_i in range(1, 4000):
        s = s_i * 0.005
        x = [s * c for c in dirx]
        t = s * tdir
        if abs(pairing(modes, x, t)) <= eta:
            count += 1
            lhs = (1 - eta) / E_over_Q - math.sqrt(sum(c * c for c in x)) / C
            if not (abs(t) > lhs):
                viol += 1
            break
print('(c) passing steps found on random rays of 300 random packets: %d; violations of |t| > (1-eta)Q/E - |x|/C: %d'
      % (count, viol))
ok &= viol == 0 and count > 50

print('step_time_checks: all checks pass' if ok else 'step_time_checks: A CHECK FAILED')
