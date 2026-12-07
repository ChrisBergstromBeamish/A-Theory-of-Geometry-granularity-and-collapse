# DERIVE-GYRO-TURN, script 3: the worked example (Gravity Probe B), at 50 significant digits (mpmath).
# A WORKED EXAMPLE · an instance of the general result (DERIVE-GYRO-TURN.md section 5); it proves nothing.
# Run: python -I -B -X utf8 gyro_turn_gpb.py > gyro_turn_gpb_output.txt
# Every input is written as its source prints it (strings), and nothing is rounded before display.
import mpmath as mp

mp.mp.dps = 50
D = lambda x: mp.mpf(x)

# ---- exact by definition -------------------------------------------------------------------
C = D('299792458')                           # m/s, SI definition (exact)
ARCSEC = mp.pi/648000                        # rad, exact
MAS = mp.pi/648000000                        # rad, exact (PRL prints "1 mas = 4.848 x 10^-9 rad", rounded)
YEAR = D('365.25')*86400                     # s: the Julian year, HYPOTHESIS (the sources do not say which year)
# ---- IERS Conventions (2010), Table 1.1 (file icc1.pdf, read here) ------------------------
GM_E, uGM_E = D('3.986004418e14'), D('8e5')            # m^3 s^-2, TCG-compatible
aE, u_aE = D('6378136.6'), D('0.1')                    # m
invf, u_invf = D('298.25642'), D('0.00001')
GM_S, uGM_S = D('1.32712442099e20'), D('1e10')         # m^3 s^-2, TCB-compatible
AU, u_AU = D('1.49597870700e11'), D('3')               # m (TDB-compatible, as printed)
EPS0, u_EPS0 = D('84381.406'), D('0.001')              # arcsec, obliquity of the ecliptic at J2000.0
LG = D('6.969290134e-10')                              # 1 - d(TT)/d(TCG), defining
# ---- Gravity Probe B, as printed ------------------------------------------------------------
ABER_ORB = D('5.18560')                      # arcsec, PRL 106 221101 (arXiv v1): "5.18560 arc-s orbital aberration"
PERIOD_MIN = D('97.6')                       # min, CQG 32 224018 section 3.5: "with 97.6 minute period" ("f_o ~ 170 uHz")
ALT = D('642000')                            # m, PRL and CQG 32 224001: "642 km"
ALPHA, DELTA = D('343.25949461'), D('16.84126106')     # deg, IM Pegasi, CQG 32 224018 eq (1)
NS_MEAS, uNS = D('-6601.8'), D('18.3')
WE_MEAS, uWE = D('-37.2'), D('7.2')
NS_GR, WE_GR = D('-6606.1'), D('-39.2')
SOL_NS, uSOL_NS = D('7.3'), D('0.3')
SOL_WE, uSOL_WE = D('-16.2'), D('0.6')
PM_NS, PM_WE = D('27.3'), D('-20.0')
SOL_TOTAL = D('19.2')                        # CQG 32 224020 section 5.4.6
E_SECONDARY = D('0.0014')                    # eccentricity: the mission's fact sheet (not read: HTTP 403); secondary

def nstr(x, n=16):
    return mp.nstr(x, n)

def rate_circ(GM, s):
    """Turn of the Levi-Civita-carried spin, in rad per second of A's time, on the circular free path of
    area radius s about a round still body (DERIVE-GYRO-TURN 4.3): Omega_A (1 - sqrt(1 - 3 G M/(C^2 s)))."""
    Om = mp.sqrt(GM/s**3)
    return Om*(1 - mp.sqrt(1 - 3*GM/(C**2*s)))

def to_mas_yr(r):
    return r*YEAR/MAS

def rate_ecc(GM, s1, s2):
    """Secular turn rate (rad per s of A's time) on the free path between area radii s1 < s2 (4.4)."""
    L = 2*GM/C**2
    u1, u2 = 1/s1, 1/s2
    F1, F2 = 1 - L*u1, 1 - L*u2
    j2 = C**2*(F2 - F1)/(F1*u1**2 - F2*u2**2)
    j = mp.sqrt(j2)
    eps = mp.sqrt(F1*(1 + j2*u1**2/C**2))
    u3 = 1/L - u1 - u2
    uc = lambda x: (u1 + u2)/2 + (u1 - u2)/2*mp.cos(x)
    rt = lambda x: mp.sqrt(L*(u3 - uc(x)))
    dpsi = 2*mp.quad(lambda x: 1/rt(x), [0, mp.pi])
    dphi = 2*mp.quad(lambda x: C**2*eps/((C**2 + j2*uc(x)**2)*rt(x)), [0, mp.pi])
    dT = 2*mp.quad(lambda x: eps/((1 - L*uc(x))*uc(x)**2*j*rt(x)), [0, mp.pi])
    return (dpsi - dphi)/dT, dpsi, dphi, dT

print("== inputs (as printed; exact values exact)")
print("  C =", C, "m/s (exact);  1 mas =", nstr(MAS, 20), "rad (exact: pi/648000000);  year = 31557600 s (Julian, HYPOTHESIS)")
print("  G M_E =", GM_E, "+/-", uGM_E, "m^3/s^2 (IERS 2010 Table 1.1, TCG-compatible)")
print("  a_E =", aE, "+/-", u_aE, "m;  1/f =", invf, "+/-", u_invf)
L_E = 2*GM_E/C**2
print("  L = 2 G M_E / C^2 =", nstr(L_E, 30), "m")

print()
print("== (1) the rate as a function of the area radius s of a circular free path (round still Earth, K = 0 member)")
for skm in ['7000', '7010', '7020', '7030']:
    s = D(skm)*1000
    print(f"  s = {skm} km: {nstr(to_mas_yr(rate_circ(GM_E, s)), 15)} mas/yr")
s0 = D('7020000')
dr_ds = mp.diff(lambda x: to_mas_yr(rate_circ(GM_E, x)), s0)
print("  slope at 7020 km:", nstr(dr_ds*1000, 12), "mas/yr per km  (the rate goes as s^(-5/2): 1 km moves it by about 2.35 mas/yr)")

readings = {}
print()
print("== (2) reading R-AB: the orbital aberration 5.18560 arcsec as the own speed v/C of a circular free path")
theta = ABER_ORB*ARCSEC
for name, beta in [('sin', mp.sin(theta)), ('angle', theta), ('tan', mp.tan(theta))]:
    s = (GM_E/C**2)*(2 + 1/beta**2)          # |v|^2/C^2 = L/(2(s - L))  (Document 9: own speed on the sphere)
    r = to_mas_yr(rate_circ(GM_E, s))
    print(f"  beta = {name}(theta) = {nstr(beta, 25)}: s = {nstr(s, 20)} m; rate = {nstr(r, 20)} mas/yr")
    if name == 'sin':
        readings['R-AB'] = (s, r)
# closed form in beta: rate = C^3 beta^3/(G M (1+2 beta^2)^(3/2)) * (1 - sqrt((1 - beta^2)/(1 + 2 beta^2)))
beta = mp.sin(theta)
closed = C**3*beta**3/(GM_E*(1 + 2*beta**2)**D('1.5'))*(1 - mp.sqrt((1 - beta**2)/(1 + 2*beta**2)))
print("  closed form in beta agrees:", nstr(to_mas_yr(closed) - readings['R-AB'][1], 5))
print("  one unit of the last printed digit (0.00001 arcsec) moves it by",
      nstr(to_mas_yr(rate_circ(GM_E, (GM_E/C**2)*(2 + 1/mp.sin((ABER_ORB + D('0.00001'))*ARCSEC)**2))) - readings['R-AB'][1], 10), "mas/yr")
print("  the eccentricity bound: if the printed amplitude were the speed at an apse of a path with e = 0.0014,")
print("  v would differ from the mean by up to a factor 1 +/- e and the rate (as v^5) by about 5e = 0.7 per cent")

print()
print("== (3) reading R-T: the period 97.6 min as the period in A's time of a circular free path (G M = 4 pi^2 s^3 / T_A^2)")
T_A = PERIOD_MIN*60
Om = 2*mp.pi/T_A
s = (GM_E/Om**2)**(D(1)/3)
r = to_mas_yr(rate_circ(GM_E, s))
readings['R-T'] = (s, r)
print(f"  s = {nstr(s, 20)} m; rate = {nstr(r, 20)} mas/yr")
for dT in ['-0.05', '0.05']:
    s2 = (GM_E/(2*mp.pi/((PERIOD_MIN + D(dT))*60))**2)**(D(1)/3)
    print(f"  period {PERIOD_MIN + D(dT)} min: rate {nstr(to_mas_yr(rate_circ(GM_E, s2)), 15)} mas/yr (half a unit of the printed last digit)")

print()
print("== (4) reading R-H: 642 km above a surface of the Earth (the source names none)")
b = aE*(1 - 1/invf)
# mean of the ellipsoid's radius over a polar circle, at uniform geocentric latitude
rmean = mp.quad(lambda ph: aE*b/mp.sqrt(b**2*mp.cos(ph)**2 + aE**2*mp.sin(ph)**2), [0, mp.pi/2])/(mp.pi/2)
for name, base in [('H1 above the equatorial radius a_E', aE), ('H3 above the mean radius under a polar circle', rmean), ('H2 above the polar radius b', b)]:
    s = base + ALT
    r = to_mas_yr(rate_circ(GM_E, s))
    readings[name.split()[0]] = (s, r)
    print(f"  {name}: base {nstr(base, 15)} m, s = {nstr(s, 15)} m, rate = {nstr(r, 20)} mas/yr")

print()
print("== (5) the uncertainty from G M_E (IERS), for each reading")
for k, (s, r) in readings.items():
    if k == 'R-AB':
        f = lambda gm: to_mas_yr(rate_circ(gm, (gm/C**2)*(2 + 1/mp.sin(theta)**2)))
    elif k == 'R-T':
        f = lambda gm: to_mas_yr(rate_circ(gm, (gm/Om**2)**(D(1)/3)))
    else:
        f = lambda gm, s=s: to_mas_yr(rate_circ(gm, s))
    du = abs(mp.diff(f, GM_E))*uGM_E
    print(f"  {k}: {nstr(r, 15)} +/- {nstr(du, 3)} mas/yr (from G M_E alone)")

print()
print("== (6) the exact free path with turning points, against the circular one (sensitivity to e; e = 0.0014 is secondary)")
for k in ['R-T', 'H1']:
    a = readings[k][0]
    for e in [D('0'), E_SECONDARY]:
        if e == 0:
            rr = rate_circ(GM_E, a)
            print(f"  {k}: a = {nstr(a, 12)} m, e = 0: {nstr(to_mas_yr(rr), 20)} mas/yr")
        else:
            rr, dpsi, dphi, dT = rate_ecc(GM_E, a*(1 - e), a*(1 + e))
            print(f"  {k}: a = {nstr(a, 12)} m, e = {e}: {nstr(to_mas_yr(rr), 20)} mas/yr; ratio to e = 0: {nstr(rr/rate_circ(GM_E, a), 15)}")

print()
print("== (7) the clock factors (A's year against the gyroscope's own year and TT's)")
s = readings['R-T'][0]
f2 = 1 - L_E/s
Om = mp.sqrt(GM_E/s**3)
eps = f2*C/mp.sqrt(C**2*f2 - s**2*Om**2)
print("  dtau/dT_A on the path = f^2/eps =", nstr(f2/eps, 20), "; 1 - it =", nstr(1 - f2/eps, 6))
print("  per year of the gyroscope's own clock the rate is larger by the factor dT_A/dtau: a change of",
      nstr(readings['R-T'][1]*(eps/f2 - 1), 6), "mas/yr")
print("  L_G (TT against TCG):", LG, "; its effect:", nstr(readings['R-T'][1]*LG, 6), "mas/yr")
x = 3*GM_E/(C**2*s)
print("  exact factor against the linear one (3/2)(G M/(C^2 s)) Omega_A: (1 - sqrt(1 - x))/(x/2) - 1 =", nstr((1 - mp.sqrt(1 - x))/(x/2) - 1, 10),
      "; in mas/yr:", nstr(readings['R-T'][1]*(1 - (x/2)/(1 - mp.sqrt(1 - x))), 6))
dr = GM_E/C**2
print("  area radius against a radius smaller by G M/C^2 =", nstr(dr, 12), "m: rate change", nstr(mp.diff(lambda q: to_mas_yr(rate_circ(GM_E, q)), s)*dr, 6), "mas/yr")

print()
print("== (8) the solar term, K = 0 member, on the premises named in section 6 (circular path of area radius 1 au)")
rS = rate_circ(GM_S, AU)
rS_mas = to_mas_yr(rS)
urS = abs(mp.diff(lambda gm: to_mas_yr(rate_circ(gm, AU)), GM_S))*uGM_S + abs(mp.diff(lambda a: to_mas_yr(rate_circ(GM_S, a)), AU))*u_AU
print("  rate =", nstr(rS_mas, 20), "+/-", nstr(urS, 3), "mas/yr (printed: 19.2, CQG 32 224020 5.4.6)")
ep = EPS0*ARCSEC
al, de = ALPHA*mp.pi/180, DELTA*mp.pi/180
n_ecl = [D(0), -mp.sin(ep), mp.cos(ep)]                 # the Earth's orbital normal (the sense of its path)
e_we = [mp.sin(al), -mp.cos(al), D(0)]                   # CQG 32 224018 eq (4)
e_ns = [-mp.sin(de)*mp.cos(al), -mp.sin(de)*mp.sin(al), mp.cos(de)]
dotp = lambda A, B: sum(A[i]*B[i] for i in range(3))
r_ns_sun = rS_mas*dotp(n_ecl, e_we)                      # r_ns = <Omega_we>  (CQG 32 224018 eq (11))
r_we_sun = -rS_mas*dotp(n_ecl, e_ns)                     # r_we = -<Omega_ns>
print("  projected: r_ns =", nstr(r_ns_sun, 15), " r_we =", nstr(r_we_sun, 15), "mas/yr (printed contribution: 7.3, -16.2)")
print("  with the printed 19.2 instead:", nstr(SOL_TOTAL*dotp(n_ecl, e_we), 6), nstr(-SOL_TOTAL*dotp(n_ecl, e_ns), 6))

print()
print("== (9) the comparison (NS); GP-B's sign: r_ns is negative for the Earth's turn on its orbit")
print("  measured (published):", NS_MEAS, "+/-", uNS, ";  GR's printed prediction:", NS_GR, "(it includes a J2 term of about 7, sign not printed)")
for k, (s, r) in readings.items():
    d = NS_MEAS - (-r)
    print(f"  {k}: K = 0 member, round still Earth: {nstr(-r, 12)}; measured minus it = {nstr(d, 8)} mas/yr = {nstr(d/uNS, 6)} sigma")
d = NS_MEAS - NS_GR
print("  measured minus GR's printed prediction:", nstr(d, 6), "=", nstr(d/uNS, 6), "sigma")
print("  with the solar contribution put back (published + printed contribution):", NS_MEAS + SOL_NS, ";",
      "WE:", WE_MEAS + SOL_WE)
print("  the K = 0 member's own solar part, projected, enters both sides: (published + 7.3) - (-r + r_ns_sun) differs from")
print("  (published) - (-r) by", nstr(SOL_NS - r_ns_sun, 6), "mas/yr (NS) and", nstr(SOL_WE - r_we_sun, 6), "(WE)")
print("  WE: the round still Earth gives no WE turn on an ideal polar path (the turn is about the path's normal);")
print("  measured", WE_MEAS, "+/-", uWE, "=", nstr(WE_MEAS/uWE, 6), "sigma from zero; with the solar contribution put back:",
      WE_MEAS + SOL_WE, "=", nstr((WE_MEAS + SOL_WE)/uWE, 6), "sigma; the other sign:", WE_MEAS - SOL_WE, "=", nstr((WE_MEAS - SOL_WE)/uWE, 6), "sigma")
print()
print("== (10) what the published values imply for the turn this work leaves open (K), on GR's orbit, J2 and solar computations (IMPORT)")
print("  <K>_NS = measured - GR prediction =", nstr(NS_MEAS - NS_GR, 6), "+/-", uNS, "mas/yr;",
      "as a share of the Levi-Civita turn:", nstr((NS_MEAS - NS_GR)/(-NS_GR), 6), "+/-", nstr(uNS/(-NS_GR), 6))
print("  <K>_WE + (the turning Earth's part, not yet understood here) = measured =", WE_MEAS, "+/-", uWE)
