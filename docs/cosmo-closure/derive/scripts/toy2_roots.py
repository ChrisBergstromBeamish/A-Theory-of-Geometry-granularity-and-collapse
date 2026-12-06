"""TOY CALCULATION (not load bearing). COSMO-CLOSURE part B, task 4: the roots of s(T)*T = T_min.

The equation is the project manager's candidate (UNTRACED): E_cap*s(T)*T = hbar, written s(T)*T = T_min
with T_min := hbar/E_cap. s(T) is NOT on file as a function of depth; each s below is ASSUMED plainly,
for the toy only, and none is a claim about our universe.
  (i)   s = exp(-T/tau)       : the f.dr integral W growing in proportion to depth (assumed)
  (ii)  s = 1/(1 + T/tau)     : 1 + z growing in proportion to depth (assumed)
  (iii) s = 1/(1 + (T/tau)^2) : 1 + z growing with the square of depth (assumed)
Plain numbers, chosen: depths in units of tau (tau = 1); T_min/tau = 1e-3 and 0.3 (two cases).
Into the future the toy assumes s(-T) = s(T) (time symmetry, msg_1243, taken as an assumption here):
every root T has its mirror -T.
Continuum premises (msg_1399): T is a continuous real variable and s is smooth; a granular depth would
come only in steps, and the near root sits at the size of one such step.
Exact roots: (i) by the two real branches of the Lambert W function; (ii) and (iii) in closed form.
mpmath at 50 digits; shown to 15 significant digits.
Run: python -I -B -X utf8 toy2_roots.py
"""
import mpmath as mp
mp.mp.dps = 50
tau = mp.mpf(1)
D = 15

for tmin in [mp.mpf('1e-3'), mp.mpf('0.3')]:
    print(f"T_min/tau = {mp.nstr(tmin, D)}")
    # (i) T exp(-T/tau) = T_min  ->  T = -tau W(-T_min/tau), two real branches iff T_min/tau <= 1/e
    x = -tmin / tau
    if x >= -1 / mp.e:
        r0 = -tau * mp.lambertw(x, 0).real
        r1 = -tau * mp.lambertw(x, -1).real
        print(f"   (i)   s=exp(-T/tau): two roots T1 = {mp.nstr(r0, D)}, T2 = {mp.nstr(r1, D)}"
              f"  (check {mp.nstr(r0*mp.exp(-r0/tau)-tmin, 3)}, {mp.nstr(r1*mp.exp(-r1/tau)-tmin, 3)});"
              f" 1+z at T2 = 1/s = {mp.nstr(mp.exp(r1/tau), D)} = T2/T_min = {mp.nstr(r1/tmin, D)}")
    else:
        print(f"   (i)   s=exp(-T/tau): no root (T_min/tau > 1/e = {mp.nstr(1/mp.e, D)})")
    # (ii) T/(1+T/tau) = T_min -> T = T_min/(1 - T_min/tau), one root iff T_min < tau
    if tmin < tau:
        r = tmin / (1 - tmin / tau)
        print(f"   (ii)  s=1/(1+T/tau):  one root only, T1 = {mp.nstr(r, D)}; g(T) rises to tau and never falls back")
    # (iii) T/(1+(T/tau)^2) = T_min -> T_min T^2/tau^2 - T + T_min = 0
    disc = 1 - 4 * tmin**2 / tau**2
    if disc >= 0:
        a = tmin / tau**2
        ra = (1 - mp.sqrt(disc)) / (2 * a)
        rb = (1 + mp.sqrt(disc)) / (2 * a)
        print(f"   (iii) s=1/(1+(T/tau)^2): two roots T1 = {mp.nstr(ra, D)}, T2 = {mp.nstr(rb, D)};"
              f" T1*T2 = {mp.nstr(ra*rb, D)} (= tau^2);  1+z at T2 = {mp.nstr(1 + (rb/tau)**2, D)} = T2/T_min = {mp.nstr(rb/tmin, D)}")
    else:
        print("   (iii) no root (T_min/tau > 1/2)")
    print()
print("Into the future (assumed s(-T) = s(T)): each root T has its mirror -T.")
print("END toy2_roots.py")
