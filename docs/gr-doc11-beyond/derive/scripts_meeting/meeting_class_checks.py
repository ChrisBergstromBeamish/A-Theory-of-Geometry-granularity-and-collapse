"""DERIVE-MEETING-CLASS: checks of the general algebra and of the instance (Worked Example I).

Run: python -I -B -X utf8 meeting_class_checks.py  (writes meeting_class_checks_output.txt beside it)

Part A: the general algebra of MC-1 and MC-2, checked symbolically (sympy) for every value.
Part B: the instance, Worked Example I's empty part, in units of L = 2G*M/C^2 and of L/C for times
        (there is no difference between inside and outside L; L enters only as the unit), at 60
        digits (mpmath), with the own time and A's time checked against the quadrature of the
        general rates (d tau/dr from the free path; dt_A/d tau = e/f^2, Document 11, 3.2).
Part C: the toy calculation (not load bearing): the free path with e = 1 that approaches its own
        surface for all own time without meeting it.
Displayed values: 25 significant digits; every value is computed at 60.
"""
import os
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)


def show(name, v, digits=25):
    say(f"{name} = {mp.nstr(v, digits)}")


ok_all = True


def check(name, cond):
    global ok_all
    ok_all = ok_all and bool(cond)
    say(f"[{'True' if cond else 'FALSE'}] {name}")


# ---------------------------------------------------------------- Part A: general algebra
say("Part A. General algebra (sympy, every positive value)")
f, g, R, Min, G, C, e, u, k, abar = sp.symbols("f gamma R M_in G C e u k abar", positive=True)
uu = 2 * G * Min / C**2
fO = f / g                                   # moving_observer_reads: clock rate f/gamma
LamO = 2 * G * (g * Min / f) / C**2          # own length of the amount it reads, gamma*M_in/f
# MC-1: R <= LamO  <=>  f*R <= gamma*u   (both sides times f*C^2/(2G) > 0)
check("MC-1: LamO*f equals gamma*u", sp.simplify(LamO * f - g * uu) == 0)
# readings form with law (T): abar*R^2 = G*M_in/f  =>  2*abar*R/C^2 = u/(R*f)
abar_T = G * Min / (f * R**2)
check("law (T): 2*abar*R/C^2 equals u/(R*f)", sp.simplify(2 * abar_T * R / C**2 - uu / (R * f)) == 0)
# so R <= LamO <=> 1/gamma <= 2 abar R / C^2  (F10.3): R*f <= gamma*u  <=>  1/gamma <= u/(R f)
check("F10.3 form: (gamma*u - f*R) equals gamma*R*f*(u/(R f) - 1/gamma)",
      sp.simplify((g * uu - f * R) - g * R * f * (uu / (R * f) - 1 / g)) == 0)
# free form: gamma = e/f  =>  f*R <= gamma*u  <=>  f^2 R <= e u  (times f > 0)
check("free form: f*(gamma*u - f*R) at gamma=e/f equals e*u - f^2*R",
      sp.simplify((f * ((e / f) * uu - f * R)) - (e * uu - f**2 * R)) == 0)
# the level share eps = f^2 R / u, and D = f^2 R - e u = u (eps - e)
eps = f**2 * R / u
check("MC-2: f^2 R - e u equals u*(eps - e)", sp.simplify((f**2 * R - e * u) - u * (eps - e)) == 0)
# with k = u/R: eps = f^2/k; at the meeting the object's clock rate f^2/e equals k
check("MC-2: eps equals f^2/k with k = u/R", sp.simplify(eps.subs(u, k * R) - f**2 / k) == 0)
check("at eps = e: object's clock rate f^2/e equals k", sp.simplify((f**2 / e).subs(e, f**2 / k) - k) == 0)
# critical gamma at a place: gamma_c = f/k = C^2/(2 abar R) with law (T)
check("gamma_c = f/k equals C^2/(2 abar R) under law (T)",
      sp.simplify((f / (uu / R)) - C**2 / (2 * abar_T * R)) == 0)

# ---------------------------------------------------------------- Part B: the instance
say("")
say("Part B. The instance: Worked Example I (all the amount in a thin shell of area radius 3L/2;")
say("B let go at rest at r = 4L; units L and L/C; no difference between inside and outside L)")
sq3 = mp.sqrt(3)
eB = sq3 / 2                                   # e_B = f(4L) = sqrt(1 - 1/4)
show("e_B = sqrt(3)/2", eB)
check("e_B equals f(4L)", abs(eB - mp.sqrt(1 - mp.mpf(1) / 4)) < mp.mpf(10) ** -55)


def F2(r):            # f^2 outside the shell (I.1)
    return 1 - 1 / r


def eps_out(r):       # eps = f^2 R / u with R = r, u = 1 (all the amount inside)
    return F2(r) * r


rm = 1 + eB
show("meeting place r_m/L = 1 + e_B", rm)
check("eps(r_m) equals e_B", abs(eps_out(rm) - eB) < mp.mpf(10) ** -55)
check("r_m lies in the empty part (r_m >= 3/2)", rm >= mp.mpf(3) / 2)
check("eps(r) = r - 1 in the empty part (at r = 2.7)", abs(eps_out(mp.mpf("2.7")) - mp.mpf("1.7")) < mp.mpf(10) ** -55)
show("eps at the start, r = 4L", eps_out(4))
check("B starts outside its own surface (eps(4) > e_B)", eps_out(4) > eB)
show("eps at the shell, outer side, r = 3L/2", eps_out(mp.mpf(3) / 2))
check("eps(3/2) < e_B (inside its own surface just outside the shell)", eps_out(mp.mpf(3) / 2) < eB)
fm2 = F2(rm)
show("f^2 at r_m = e/(1+e)", fm2)
check("f^2(r_m) equals e/(1+e) and is positive", abs(fm2 - eB / (1 + eB)) < mp.mpf(10) ** -55 and fm2 > 0)
fm = mp.sqrt(fm2)
show("f at r_m", fm)
fO = fm2 / eB
show("B's clock rate at the meeting, f^2/e = 1/(1+e) = 4 - 2 sqrt(3)", fO)
check("f^2/e equals 4 - 2 sqrt(3)", abs(fO - (4 - 2 * sq3)) < mp.mpf(10) ** -55)
km = 1 / rm
check("k(r_m) = L/r_m equals B's clock rate (the meeting: f_O = k)", abs(km - fO) < mp.mpf(10) ** -55)
gm = eB / fm
show("gamma of B relative to the platform at r_m, e/f = sqrt(e(1+e))", gm)
check("gamma_m equals sqrt(e(1+e))", abs(gm - mp.sqrt(eB * (1 + eB))) < mp.mpf(10) ** -55)
two_aR = km / fm        # 2 abar R / C^2 = k/f under law (T)
check("1/gamma_m equals 2 abar R / C^2 = k/f at r_m (F10.3 at equality)", abs(1 / gm - two_aR) < mp.mpf(10) ** -55)
fmin = 1 / sq3
show("least clock rate of the arrangement, 1/sqrt(3) (inside the shell)", fmin)
check("B's clock rate at the meeting is below every platform's (4 - 2 sqrt 3 < 1/sqrt 3)", fO < fmin)
# P at 8L/5, its own surface r = 2 sqrt(6)/3 L
fP = mp.sqrt(F2(mp.mpf(8) / 5))
show("f_P (P at 8L/5) = sqrt(6)/4", fP)
rP = 1 / fP
show("P's own surface r = L/f_P = 2 sqrt(6) L/3", rP)
check("B meets its own surface before P's own surface (r_m > r_P)", rm > rP)
check("A's own surface condition r <= 1 fails at every r >= 3/2 (I.2): r_m > 1", rm > 1)

# own time and A's time along r = 4 cos^2 chi (I.5)
def tau_of_chi(ch):
    return 8 * (ch + mp.sin(ch) * mp.cos(ch))


def tA_of_chi(ch):
    t = mp.tan(ch)
    return 6 * sq3 * ch + 2 * sq3 * mp.sin(2 * ch) + mp.log((sq3 + t) / (sq3 - t))


chi_m = mp.acos(mp.sqrt(rm / 4))
show("chi at r_m", chi_m)
tau_m = tau_of_chi(chi_m)
tA_m = tA_of_chi(chi_m)
show("tau_B at the meeting (units L/C)", tau_m)
show("t_A at the meeting (units L/C)", tA_m)
show("t_P = f_P t_A at the meeting (units L/C)", fP * tA_m)
check("tau_B(r_m) agrees with the published I.7 value 10.54235061320914220506206 to 25 digits",
      abs(tau_m - mp.mpf("10.54235061320914220506206")) < mp.mpf(10) ** -23)
# quadrature: d tau/dr = -1/sqrt(1/r - 1/4) (from (dr/dtau)^2 = (1/r - 1/r0) with r0 = 4);
# in chi (r = 4 cos^2 chi) the rate is d tau/d chi = 16 cos^2 chi, smooth: checked at 50 digits;
# in r the integrand has a square-root end at r = 4: checked at 25 digits
tau_qc = mp.quad(lambda c: 16 * mp.cos(c) ** 2, [0, chi_m])
check("tau_B(r_m) equals the quadrature of 16 cos^2 chi (50 digits)", abs(tau_qc - tau_m) < mp.mpf(10) ** -50)
tA_qc = mp.quad(lambda c: (eB / F2(4 * mp.cos(c) ** 2)) * 16 * mp.cos(c) ** 2, [0, chi_m])
check("t_A(r_m) equals the quadrature of e/f^2 d tau (Document 11, 3.2; 50 digits)", abs(tA_qc - tA_m) < mp.mpf(10) ** -50)
tau_q = mp.quad(lambda r: 1 / mp.sqrt(1 / r - mp.mpf(1) / 4), [rm, 4])
check("tau_B(r_m) equals the quadrature in r (25 digits)", abs(tau_q - tau_m) < mp.mpf(10) ** -25)
tA_q = mp.quad(lambda r: (eB / F2(r)) / mp.sqrt(1 / r - mp.mpf(1) / 4), [rm, 4])
check("t_A(r_m) equals the quadrature in r (25 digits)", abs(tA_q - tA_m) < mp.mpf(10) ** -25)
# bound of 3.2 (iii): t_A <= e*tau/f_min^2 on the part of the path from 4L to r_m
fmin_path = fm
check("3.2 (iii)'s bound holds: t_A(r_m) <= e tau_B / f(r_m)^2", tA_m <= eB * tau_m / fmin_path**2)
# the shell arrival (I.8), where eps jumps from 1/2 to the cavity's value
chi_s = mp.acos(mp.sqrt(mp.mpf(3) / 8))
show("tau_B at the shell (units L/C)", tau_of_chi(chi_s))
check("tau_B at the shell agrees with the published I.8 value 11.16688967395531797604718",
      abs(tau_of_chi(chi_s) - mp.mpf("11.16688967395531797604718")) < mp.mpf(10) ** -23)
# transversality: d eps/dr = 1 > 0 and dr/dtau < 0 at r_m
check("d eps/dr = 1 > 0 in the empty part (MC-4's eps' > 0)", abs(mp.diff(eps_out, rm) - 1) < mp.mpf(10) ** -40)
drdtau_m = -mp.sqrt(1 / rm - mp.mpf(1) / 4)
show("dr/dtau at r_m (units C)", drdtau_m)
check("dr/dtau < 0 at r_m (moving toward lower clock rate)", drdtau_m < 0)

# ---------------------------------------------------------------- Part C: the toy calculation
say("")
say("Part C. TOY CALCULATION (not load bearing): Worked Example I's arrangement, empty part;")
say("free path with e = 1 and l = r^2 dphi/dtau = 2 (units L, C); V(r) = (1 - 1/r)(1 + l^2/r^2)")
l2 = mp.mpf(4)


def V(r):
    return (1 - 1 / r) * (1 + l2 / r**2)


check("V(2) = 1 = e^2", abs(V(2) - 1) < mp.mpf(10) ** -55)
check("V'(2) = 0 (a circular path at r = 2L)", abs(mp.diff(V, 2)) < mp.mpf(10) ** -40)
show("V''(2) (negative: the circular path is not stable)", mp.diff(V, 2, 2))
check("1 - V(r) equals (r - 2)^2/r^3 at r = 3.3", abs((1 - V(mp.mpf("3.3"))) - (mp.mpf("3.3") - 2) ** 2 / mp.mpf("3.3") ** 3) < mp.mpf(10) ** -55)
check("eps(2) = 1 = e: the circular path at r = 2L lies on its own surface", abs(eps_out(2) - 1) < mp.mpf(10) ** -55)
check("eps(r) = r - 1 > 1 = e at every r > 2: outside its own surface (r = 2 + 1e-30)", eps_out(2 + mp.mpf(10) ** -30) > 1)
# own time from r = 3L to r = 2L + d grows without bound as d -> 0: integrand r^(3/2)/(r - 2)
for d in ["1e-5", "1e-10", "1e-20", "1e-40"]:
    dd = mp.mpf(d)
    T = mp.quad(lambda r: r ** mp.mpf(1.5) / (r - 2), [2 + dd, 3])
    show(f"own time from r = 3L to r = 2L + {d} L (units L/C)", T, 15)
say("The own time grows like 2^(3/2) ln(1/d): no finite own time reaches r = 2L.")

say("")
say(f"ALL CHECKS TRUE: {ok_all}")
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "meeting_class_checks_output.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
print("\n".join(OUT))
sys.exit(0 if ok_all else 1)
