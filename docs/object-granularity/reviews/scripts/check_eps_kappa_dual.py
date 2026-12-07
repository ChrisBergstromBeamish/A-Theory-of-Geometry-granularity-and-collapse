# CHECK-EPSILON-FLOOR, part E2 (NOT LOAD BEARING; an exploration, at 50 digits with mpmath).
# Question: is kappa(eta) for 0 < eta < 1 the least E|t|/Q over TWO-mode packets (a mode at 0 and one at x/T)?
# Method: take the two-mode minimiser x*, p* (share p at x*), A* = (1-p) + p e^{-i x*} (|A*| = eta).
# Weak duality: for every packet with |A(0,t)| <= eta and every complex lambda,
#   E|t|/Q = sum p_j x_j >= sum p_j h(x_j) - |lambda| eta >= inf_{x>=0} h(x) - |lambda| eta,
#   h(x) = x + Re(conj(lambda) e^{-ix}),  x_j = w_j |t|.
# Choose lambda = r A*/eta (parallel to A*), with r from h'(x*) = 0. If h(x) >= h(0) = h(x*) for every x >= 0
# (checked on a fine grid plus the critical points), then the dual value h(0) - r eta equals p* x*, and
# kappa(eta) = p* x* exactly (to the digits shown), i.e. two-mode packets are optimal.
# Run:  python -I -B -X utf8 check_eps_kappa_dual.py
import mpmath as mp

mp.mp.dps = 50


def p_of(x, eta):
    u = 2 * (1 - eta ** 2) / (1 - mp.cos(x))
    return (1 - mp.sqrt(1 - u)) / 2


def obj(x, eta):
    return p_of(x, eta) * x


for es in ['0.1', '0.25', '0.5', '0.75', '0.9', '0.99']:
    eta = mp.mpf(es)
    lo = 2 * mp.acos(eta)
    # interior stationary point of p(x) x on (2 arccos eta, pi]
    xs = mp.findroot(lambda xx: mp.diff(lambda y: obj(y, eta), xx), (lo + mp.pi) / 2 + mp.mpf('0.3') if es != '0.1' else mp.mpf('3.03'))
    xs = mp.re(xs)
    ps = p_of(xs, eta)
    kap_up = ps * xs
    Astar = (1 - ps) + ps * mp.exp(-1j * xs)
    lam_dir = Astar / abs(Astar)
    # h(x) = x + r Re(conj(lam_dir) e^{-ix});  h'(x) = 1 + r Re(-i conj(lam_dir) e^{-ix})
    g1 = lambda xx: mp.re(-1j * mp.conj(lam_dir) * mp.exp(-1j * xx))
    r = -1 / g1(xs)
    h = lambda xx: xx + r * mp.re(mp.conj(lam_dir) * mp.exp(-1j * xx))
    # global check of h >= h(0) on [0, 2r + 1] (beyond, h(x) >= x - r > h(0) since h(0) <= r)
    xmax = 2 * r + 1
    worst = mp.inf
    K = 20000
    for k in range(K + 1):
        xx = xmax * k / K
        worst = min(worst, h(xx) - h(0))
    # grid error bound: |h'| <= 1 + r, so min over [0, xmax] >= grid min - (1 + r) xmax/(2K)
    slack = (1 + r) * xmax / (2 * K)
    dual = h(0) - r * eta
    print("eta=%s  x*=%s  p*=%s  kappa<= %s  dual>= %s  |dual-primal|=%s  r=%s  h(x*)-h(0)=%s  min_grid(h-h(0))=%s (grid slack %s)  ratio kappa/(1-eta)=%s" % (
        es, mp.nstr(xs, 20), mp.nstr(ps, 20), mp.nstr(kap_up, 25), mp.nstr(dual, 25), mp.nstr(abs(dual - kap_up), 3),
        mp.nstr(r, 12), mp.nstr(h(xs) - h(0), 3), mp.nstr(worst, 3), mp.nstr(slack, 3), mp.nstr(kap_up / (1 - eta), 15)))
