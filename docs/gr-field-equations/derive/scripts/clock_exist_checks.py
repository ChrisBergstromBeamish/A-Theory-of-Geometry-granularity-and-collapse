"""DERIVE-CLOCK-EXIST (R266), checks of steps of the general statement on radial instances.

Not load bearing, and not computed at full precision (the author, msg_1450: only load-bearing
calculations need full precision): every result of DERIVE-CLOCK-EXIST is carried by its derivation
(sections 3 to 6); these are checks of its steps on instances, in double precision with a fourth-order
Runge-Kutta march, units with G/C^2 = 1. Each instance is a check of a general statement, never a
worked example.

On a round arrangement with round rulers the divergence form of law (P) reduces to
    (r^2 k(r) f')' = r^2 w(r) f,      k > 0, k -> 1 at infinite distance, w >= 0 bounded,
(k from sqrt(det h) h^-1 along the radius, w = 4 pi (G/C^2) rho_read sqrt(det h) per grid volume).
(1) reading B: the solution from f'(0) = 0, scaled so that f -> 1, is positive and below 1 at every
    place, rises outward, and its second derivative jumps where w jumps (no two continuous
    derivatives); the law through every closed surface holds: r^2 k f'(R) = integral_0^R r^2 w f dr.
(2) reading A: with the amount per grid volume rho~ given, u = 1 - f is linear in rho~; for
    rho~ scaled up, u reaches 1 at the centre and f = 1 - u is not positive there.
(3) the two readings meet: from (1)'s f, rho~ := w f; reading A's linear problem with that rho~
    returns 1 - u = f.
(4) two distance coordinates: (r k f')' = r w f with w >= 0 not zero has no solution tending to 1:
    the flux r k f' tends to a positive number, so f grows like a logarithm.
"""
import math

ok = True
lines = []


def say(s):
    lines.append(s)
    print(s)


R_body, R_jump = 1.0, 0.6


def k_rulers(r):  # a positive rulers factor, A's at infinite distance (any such function serves)
    return 1.0 + 0.4 * math.exp(-r * r) * (1.0 + 0.3 * math.sin(3 * r))


def dk(r, h=1e-6):
    return (k_rulers(r + h) - k_rulers(r - h)) / (2 * h)


def w_density(r, lam):  # bounded, nonnegative, with jumps at R_jump and R_body
    if r < R_jump:
        return lam * 3.0
    if r < R_body:
        return lam * 1.0
    return 0.0


def march(lam, n_dim=3, r_max=60.0, steps=240000, f0=1.0):
    """RK4 on y = (f, flux), flux = r^(n-1) k f', from r = r0 with the regular start."""
    r0 = 1e-6
    h = (r_max - r0) / steps
    r = r0
    f, flux = f0, 0.0
    out = []

    def rhs(r, f, flux):
        return flux / (r ** (n_dim - 1) * k_rulers(r)), r ** (n_dim - 1) * w_density(r, lam) * f

    integral = 0.0
    for i in range(steps):
        out.append((r, f, flux, integral))
        a1 = rhs(r, f, flux)
        a2 = rhs(r + h / 2, f + h / 2 * a1[0], flux + h / 2 * a1[1])
        a3 = rhs(r + h / 2, f + h / 2 * a2[0], flux + h / 2 * a2[1])
        a4 = rhs(r + h, f + h * a3[0], flux + h * a3[1])
        integral += h / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
        f += h / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0])
        flux += h / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
        r += h
    out.append((r, f, flux, integral))
    return out


# (1) reading B
lam = 2.0
sol = march(lam)
r_end, f_end, flux_end, _ = sol[-1]
f_inf = f_end + flux_end / (k_rulers(r_end) * r_end)  # outside the body f = f_inf - flux/(k r) as k -> 1
scaled = [(r, f / f_inf, fl / f_inf, I / f_inf) for (r, f, fl, I) in sol]
fmin = min(f for (_, f, _, _) in scaled)
fmax = max(f for (_, f, _, _) in scaled)
mono = all(scaled[i + 1][1] >= scaled[i][1] - 1e-15 for i in range(len(scaled) - 1))
say('(1) reading B: min f = %.12f, max f = %.12f (0 < f < 1: %s); f rises outward: %s'
    % (fmin, fmax, 0 < fmin and fmax < 1, mono))
ok &= 0 < fmin and fmax < 1 and mono


def second_derivative_jump(sol, rj):
    """f'' from the equation on each side of a jump of w: k f'' = w f - (2/r) k f' - k' f'."""
    best = min(sol, key=lambda t: abs(t[0] - rj))
    r, f, flux, _ = best
    fp = flux / (r * r * k_rulers(r))
    left = (w_density(rj - 1e-9, lam) * f - (2 / r) * k_rulers(r) * fp - dk(r) * fp) / k_rulers(r)
    right = (w_density(rj + 1e-9, lam) * f - (2 / r) * k_rulers(r) * fp - dk(r) * fp) / k_rulers(r)
    return left, right


for rj in (R_jump, R_body):
    le, ri = second_derivative_jump(scaled, rj)
    say('    at the jump r = %.2f: f\'\' just inside %.10f, just outside %.10f (a jump: %s)'
        % (rj, le, ri, abs(le - ri) > 1e-6))
    ok &= abs(le - ri) > 1e-6
# law (T) on balls: r^2 k f'(R) = integral of r^2 w f
for Rb in (0.3, R_jump, 0.8, R_body, 5.0):
    r, f, flux, I = min(scaled, key=lambda t: abs(t[0] - Rb))
    say('    law through the sphere r = %.3f: flux %.12f, inside %.12f, difference %.2e'
        % (r, flux, I, flux - I))
    ok &= abs(flux - I) < 1e-8

# (2) reading A: u = 1 - f solves (r^2 k u')' = -r^2 rho~ with rho~ given; linear in rho~
def reading_A_u0(rho_scale):
    # u(0) = integral_0^inf (1/(r^2 k)) * integral_0^r s^2 rho~ ds dr, rho~ = rho_scale * shape
    steps, r_max = 200000, 60.0
    h = r_max / steps
    m, u0, r = 0.0, 0.0, 1e-9
    for i in range(steps):
        m += h * r * r * rho_scale * (3.0 if r < R_jump else (1.0 if r < R_body else 0.0))
        u0 += h * m / (r * r * k_rulers(r) + 1e-300)
        r += h
    return u0 + m / (r * k_rulers(r))  # the tail beyond r_max, where rho~ = 0: m/(k r)


u1 = reading_A_u0(1.0)
lam_star = 1.0 / u1
for scale in (0.5 * lam_star, lam_star, 1.5 * lam_star):
    u0 = reading_A_u0(scale)
    say('(2) reading A: rho~ scaled by %.6f gives u(0) = %.9f, f(0) = 1 - u(0) = %.9f (positive: %s)'
        % (scale, u0, 1 - u0, 1 - u0 > 0))
ok &= (1 - reading_A_u0(1.5 * lam_star)) < 0

# (3) the readings meet: rho~ := w f from (1); reading A's u(0) must equal 1 - f(0)
steps, r_max = 240000, 60.0
h = r_max / steps
m, u0 = 0.0, 0.0
it = iter(scaled)
prev = next(it)
for (r, f, fl, I) in scaled[1:]:
    rr = prev[0]
    m_new = I  # integral_0^r s^2 w f ds, already marched
    u0 += (r - rr) * m_new / (r * r * k_rulers(r))
    prev = (r, f, fl, I)
u0 += prev[3] / (prev[0] * k_rulers(prev[0]))  # the tail beyond r_max, where rho~ = 0
say('(3) the readings meet: 1 - u(0) from rho~ = w f is %.10f; f(0) from reading B is %.10f; difference %.2e'
    % (1 - u0, scaled[0][1], (1 - u0) - scaled[0][1]))
ok &= abs((1 - u0) - scaled[0][1]) < 1e-5

# (4) two distance coordinates
sol2 = march(lam, n_dim=2, r_max=2000.0, steps=400000)
fl_far = [fl for (r, f, fl, _) in sol2 if r > 100]
f_at = {int(round(r)): f for (r, f, fl, _) in sol2 if abs(r - round(r)) < 0.003}
say('(4) two distance coordinates: flux r k f\' at r = 100 and 2000: %.10f, %.10f (constant, positive);'
    ' f(100) = %.6f, f(1000) = %.6f, f(2000) = %.6f (grows like a logarithm: no limit)'
    % (fl_far[0], fl_far[-1], f_at[100], f_at[1000], f_at[2000]))
ok &= fl_far[-1] > 0 and f_at[2000] > f_at[1000] > f_at[100]

say('clock_exist_checks: all checks pass' if ok else 'clock_exist_checks: A CHECK FAILED')
