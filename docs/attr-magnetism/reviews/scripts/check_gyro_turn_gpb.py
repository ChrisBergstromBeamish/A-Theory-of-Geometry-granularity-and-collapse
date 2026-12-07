# CHECK-GYRO-TURN, script B: Gravity Probe B numbers, recomputed by the checker at 50 significant digits.
# Not load bearing (a worked example proves nothing). Nothing of the deriver's scripts is imported or copied.
# Run: python -I -B -X utf8 check_gyro_turn_gpb.py > check_gyro_turn_gpb_output.txt
# Every input is typed as its source prints it (strings). Sources (saved, read as untrusted data):
#   PK  = NASA press kit, April 2004 (sources\fetched_gyro_check\presskit_2004), "Nominal Orbit" p. 40-41
#   PFA = GP-B Post Flight Analysis Final Report, Appendix A "Quick Facts" (fetched_gyro_check\execsum_2007)
#   FR  = GP-B Science Results, NASA Final Report, December 2008, Figure 13 table (fetched_gyro_check\nasa_final_report_2009)
#   NS  = NSSDCA trajectory page for 2004-014A (fetched_gyro_check\nssdca_2004-014A)
#   PRL = arXiv:1105.3456v1 (fetched_gyro\gpb_prl_html); DA I = CQG 32 224018; DA III = CQG 32 224020 (fetched_gyro\)
#   IERS = IERS Conventions (2010) chapter 1, Table 1.1 (fetched_gyro\iers_ch1)
import mpmath as mp
from fractions import Fraction as Fr

mp.mp.dps = 50
D = mp.mpf
C = D('299792458')                     # exact
MAS = mp.pi/648000000                  # exact
ARCSEC = mp.pi/648000                  # exact
YR = D('31557600')                     # Julian year (the deriver's H-YR; kept as a hypothesis)
GM, uGM = D('3.986004418e14'), D('8e5')            # IERS, TCG-compatible
aE = D('6378136.6'); invf = D('298.25642'); J2 = D('1.0826359e-3')
GMS = D('1.32712442099e20'); AU = D('1.49597870700e11'); EPS0 = D('84381.406')
# PK / PFA nominal orbit "as measured at the first ascending node (Earth Centered, Earth Equator, Inertial of 2000)"
PK_a, PK_e, PK_i = D('7027.4e3'), D('0.0014'), D('90.007')
PK_apo, PK_per, PK_nu = D('659.1e3'), D('639.5e3'), D('288.7')
# NS (NSSDCA): periapsis 641.00 km, apoapsis 645.00 km, period 97.60 minutes, inclination 90.000 deg, eccentricity 0.00000
NS_per, NS_apo, NS_T = D('641.00e3'), D('645.00e3'), D('97.60')
# PRL / DA I / DA III
ALT642 = D('642e3'); ABER = D('5.18560'); T976 = D('97.6')
ALPHA, DELTA = D('343.25949461'), D('16.84126106')

def to_mas_yr(r):
    return r*YR/MAS

def rate_circ(s, gm=GM):
    """K = 0 member, round still body, circular free path of area radius s: Omega_A (1 - sqrt(1 - 3 G M/(C^2 s)))."""
    return mp.sqrt(gm/s**3)*(1 - mp.sqrt(1 - 3*gm/(C**2*s)))

def rate_bound(s1, s2, gm=GM):
    """K = 0 member, round still body, free path between area radii s1 < s2 (outside: Y = f, f^2 = 1 - L/s).
    The checker's own route: quadrature in s (s = sm - sd cos c), the constants from the two turning points."""
    Lr = 2*gm/C**2
    f2 = lambda q: 1 - Lr/q
    # turning points: eps^2/f_k^2 - J/s_k^2 = 1 with J = j^2/C^2 (linear)
    A = mp.matrix([[1/f2(s1), -1/s1**2], [1/f2(s2), -1/s2**2]])
    e2, J = mp.lu_solve(A, mp.matrix([1, 1]))
    eps, j = mp.sqrt(e2), C*mp.sqrt(J)
    sm, sd = (s1 + s2)/2, (s2 - s1)/2
    sdot2 = lambda q: f2(q)*(C**2*e2/f2(q) - C**2 - j**2/q**2)       # Y^2 = f^2
    def I(fun):
        return 2*mp.quad(lambda c: fun(sm - sd*mp.cos(c))*sd*mp.sin(c)/mp.sqrt(abs(sdot2(sm - sd*mp.cos(c)))), [0, mp.pi])
    dpsi = I(lambda q: j/q**2)
    dphi = I(lambda q: C**2*eps*j*mp.sqrt(f2(q))/(mp.sqrt(f2(q))*(C**2*q**2 + j**2)))   # w with Y/f = 1
    dT = I(lambda q: eps/f2(q))
    return (dpsi - dphi)/dT

out = []
def show(label, val, n=20):
    print(f"  {label}: {mp.nstr(val, n)}")

print("== B1 the deriver's readings, recomputed (deriver's printed value in brackets)")
s_RT = (GM*(T976*60/(2*mp.pi))**2)**(D(1)/3)
beta = mp.sin(ABER*ARCSEC)
s_AB = (GM/C**2)*(2 + 1/beta**2)
b = aE*(1 - 1/invf)
rmean = mp.quad(lambda ph: aE*b/mp.sqrt(b**2*mp.cos(ph)**2 + aE**2*mp.sin(ph)**2), [0, mp.pi/2])/(mp.pi/2)
der = {'R-T': (s_RT, '6616.6090000569941612'), 'R-AB': (s_AB, '6628.482187233663975'), 'H1': (aE + ALT642, '6620.9713730463322044'),
       'H3': (rmean + ALT642, '6646.2816521304876361'), 'H2': (b + ALT642, '6671.6634106323866125')}
for k, (sv, dv) in der.items():
    r = to_mas_yr(rate_circ(sv))
    print(f"  {k}: s = {mp.nstr(sv, 20)} m, rate = {mp.nstr(r, 20)} mas/yr [{dv}], difference {mp.nstr(r - D(dv), 3)}")
sl = mp.diff(lambda q: to_mas_yr(rate_circ(q)), D('7020000'))*1000
show("slope at 7020 km (mas/yr per km) [-2.35801049415]", sl, 12)
show("R-T with eccentricity 0.0014 (turning points a(1 -/+ e)) [6616.6219686360915945]", to_mas_yr(rate_bound(s_RT*(1 - D('0.0014')), s_RT*(1 + D('0.0014')))), 20)

print("== B2 GP-B's printed orbit (PK nominal, repeated in PFA), read at source")
print("  a = 7027.4 km, e = 0.0014, i = 90.007 deg, apogee altitude 659.1 km, perigee altitude 639.5 km, true anomaly 288.7 deg;")
print("  no uncertainty printed for any of them.")
show("base radius of the printed altitudes, a - (659.1 + 639.5)/2 (m)", PK_a - (PK_apo + PK_per)/2, 12)
show("a(1 + e) - 659.1 km (m)", PK_a*(1 + PK_e) - PK_apo, 12)
show("a(1 - e) - 639.5 km (m)", PK_a*(1 - PK_e) - PK_per, 12)
show("IERS a_E (m)", aE, 12)
r_circ = to_mas_yr(rate_circ(PK_a))
r_bnd = to_mas_yr(rate_bound(PK_a*(1 - PK_e), PK_a*(1 + PK_e)))
show("K = 0 member, circular free path of area radius s = a = 7027.4 km (mas/yr)", r_circ, 20)
show("K = 0 member, free path with turning points a(1 -/+ e), a = 7027.4 km, e = 0.0014 (mas/yr)", r_bnd, 20)
d_a = to_mas_yr(rate_bound((PK_a + 50)*(1 - PK_e), (PK_a + 50)*(1 + PK_e))) - r_bnd
d_e = to_mas_yr(rate_bound(PK_a*(1 - PK_e - D('0.00005')), PK_a*(1 + PK_e + D('0.00005')))) - r_bnd
d_gm = abs(mp.diff(lambda gm: to_mas_yr(rate_circ(PK_a, gm)), GM))*uGM
show("change for a + 0.05 km (half a unit of the last printed digit; NOT a printed uncertainty)", d_a, 6)
show("change for e + 0.00005 (half a unit of the last printed digit; NOT a printed uncertainty)", d_e, 6)
show("from G M_E's IERS uncertainty 8e5 m^3 s^-2", d_gm, 3)
show("inclination: does not enter a round still body's turn (every plane through the centre is alike, GO-1)", D(0), 2)
# the radius at the first ascending node of the osculating ellipse (geometry of the printed elements)
nu = PK_nu*mp.pi/180
r_node = PK_a*(1 - PK_e**2)/(1 + PK_e*mp.cos(nu))
show("radius at the first ascending node from the printed elements, a(1 - e^2)/(1 + e cos nu) (m)", r_node, 15)
show("K = 0 member, circular path read at that radius (mas/yr)", to_mas_yr(rate_circ(r_node)), 15)
# size of the flattening's short-period term in an osculating semi-major axis (Newtonian J2 theory, IMPORT, size only):
# 1/a_osc = -2E/GM + 2 J2 aE^2 P2(sin u)/r^3; at the node P2 = -1/2, averaged over a polar circle <P2> = 1/4
da = D(3)/2*J2*aE**2/PK_a
show("osculating a at the node minus its orbit average, (3/2) J2 aE^2/a (m; IMPORT, size only)", da, 8)
show("K = 0 member at a - that (mas/yr)", to_mas_yr(rate_circ(PK_a - da)), 12)
show("  difference from s = a (mas/yr)", to_mas_yr(rate_circ(PK_a - da)) - r_circ, 8)

print("== B3 the other printed values, read at source")
show("NSSDCA: area radius from the mean of 641.00 and 645.00 km above a_E (m)", aE + (NS_per + NS_apo)/2, 12)
show("  K = 0 member there (mas/yr)", to_mas_yr(rate_circ(aE + (NS_per + NS_apo)/2)), 15)
show("  with turning points aE + 641.00 km, aE + 645.00 km (mas/yr)", to_mas_yr(rate_bound(aE + NS_per, aE + NS_apo)), 15)
show("  eccentricity implied by 641/645 about a_E (NSSDCA prints 0.00000)", (NS_apo - NS_per)/(2*aE + NS_per + NS_apo), 6)
show("NSSDCA period 97.60 min: the same as DA I's 97.6 min (R-T), rate (mas/yr)", to_mas_yr(rate_circ((GM*(NS_T*60/(2*mp.pi))**2)**(D(1)/3))), 15)
show("Keplerian period of a circular free path at s = 7027.4 km (min)", 2*mp.pi*mp.sqrt(PK_a**3/GM)/60, 10)
spread = [to_mas_yr(rate_circ(q)) for q in (PK_a, r_node, PK_a - da, s_RT, s_AB, aE + ALT642, aE + (NS_per + NS_apo)/2)]
show("spread of the readings supported by the printed values (max - min, mas/yr)", max(spread) - min(spread), 8)

print("== B4 exact turn against Schiff's printed linear formula (DA I), and the radius convention")
x = GM/(C**2*s_RT)
Om = mp.sqrt(GM/s_RT**3)
show("x = G M/(C^2 s) at R-T", x, 15)
show("exact minus (3/2) x Omega_A (mas/yr) [3.13425e-6]", to_mas_yr(Om*(1 - mp.sqrt(1 - 3*x)) - D(3)/2*x*Om), 8)
show("rate at s minus rate at s - G M/C^2 (mas/yr) [deriver: -1.04475e-5]",
     to_mas_yr(rate_circ(s_RT)) - to_mas_yr(rate_circ(s_RT - GM/C**2)), 8)

print("== B4b the clocks (deriver's 5.4): on a circular free path outside, dtau/dT_A = f^2/eps = sqrt(1 - 3 G M/(C^2 s))")
fac = mp.sqrt(1 - 3*GM/(C**2*s_RT))
show("dtau/dT_A at R-T [0.99999999905261267344]", fac, 20)
show("rate per year of the gyroscope's own clock minus per year of A's time (mas/yr) [6.26849e-6]", to_mas_yr(rate_circ(s_RT))*(1/fac - 1), 6)
show("L_G times the rate (mas/yr) [4.61131e-6]", to_mas_yr(rate_circ(s_RT))*D('6.969290134e-10'), 6)

print("== B5 what the observation constrains among the shared, derived content (not load bearing):")
print("   rulers along the force Y = f^p outside (Document 9 derives p = 1); K = 0; circular path at R-T's radius")
Lr = 2*GM/C**2
def rate_p(pv, s=s_RT):
    ratio2 = (2*s - 3*Lr)*(1 - Lr/s)**pv/(2*(s - Lr))
    return to_mas_yr(mp.sqrt(GM/s**3)*(1 - mp.sqrt(ratio2)))
show("p = 1 (Document 9) (mas/yr)", rate_p(1), 15)
show("p = 0 (rulers ds along the force) (mas/yr)", rate_p(0), 15)
dp = mp.diff(rate_p, 1)
show("d rate/d p at p = 1 (mas/yr)", dp, 12)
show("18.3 mas/yr corresponds to |delta p| (one sigma)", D('18.3')/dp, 6)

print("== B6 the solar term (K = 0 member, round still Sun, circular path of 1 au; SUP assumed, as in GP-B's removal)")
rS = to_mas_yr(rate_circ(AU, GMS))
show("rate (mas/yr) [19.188140415313617528]", rS, 20)
ep = EPS0*ARCSEC; al = ALPHA*mp.pi/180; de = DELTA*mp.pi/180
n_ecl = [D(0), -mp.sin(ep), mp.cos(ep)]
g_s = [mp.cos(de)*mp.cos(al), mp.cos(de)*mp.sin(al), mp.sin(de)]
zc = [D(0), D(0), D(1)]
cross = lambda u, v: [u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]]
dot = lambda u, v: sum(u[i]*v[i] for i in range(3))
we = cross(g_s, zc); nw = mp.sqrt(dot(we, we)); we = [c/nw for c in we]
ns = cross(we, g_s)
show("r_ns = <Omega . e_we> (mas/yr) [7.30912390609842]", rS*dot(n_ecl, we), 15)
show("r_we = -<Omega . e_ns> (mas/yr) [-16.2127819288157]", -rS*dot(n_ecl, ns), 15)
print("  FR (December 2008) Figure 13 table, as printed: NS: Earth -6606, Solar Geodetic +7, Proper Motion +28 +/- 1, Net Expected -6571 +/- 1;")
print("                                                  EW: Earth -39, Solar Geodetic -16, Proper Motion -20 +/- 1, Net Expected -75 +/- 1")
print("  sums (exact):", -6606 + 7 + 28, "and", -39 - 16 - 20, "= the printed Net Expected: the solar and proper-motion parts ADD to the Earth's in the drift")
print("  so the published values are the drift minus them (PRL: 'referenced to inertial space by correcting for' them):")
NSm, WEm = Fr('-6601.8'), Fr('-37.2')
print("  NS with the solar part kept:", float(NSm + Fr('7.3')), "; WE:", float(WEm + Fr('-16.2')), "(mas/yr; the deriver's H-SOL, now read at source)")

print("== B7 exact decimal arithmetic on the printed values")
u = Fr('18.3'); uw = Fr('7.2')
print("  NS measured - GR printed prediction:", float(NSm - Fr('-6606.1')), "; in sigma:", float((NSm - Fr('-6606.1'))/u), "; as share of -6606.1:", float((NSm - Fr('-6606.1'))/Fr('6606.1')), "+/-", float(u/Fr('6606.1')))
print("  WE: -37.2/7.2 =", float(WEm/uw), "; with GR's off-plane geodetic leakage bound 1 mas/yr (DA I, IMPORT):", float((WEm + 1)/uw), "to", float((WEm - 1)/uw))
print("  WE with the solar part kept: -53.4/7.2 =", float(Fr('-53.4')/uw), "; measured - GR's -39.2:", float(WEm - Fr('-39.2')))
print("  NS quadrature with the solar 0.3: sqrt(18.3^2 + 0.3^2) =", mp.nstr(mp.sqrt(D('18.3')**2 + D('0.3')**2), 8), "; WE with 0.6:", mp.nstr(mp.sqrt(D('7.2')**2 + D('0.6')**2), 8))
days = 351   # 28 August 2004 to 14 August 2005 (PRL: "Data collection started 28 August 2004 and ended 14 August 2005")
ang = to_mas_yr(rate_circ(s_RT))*D(days)/D('365.25')*MAS
show("Levi-Civita turn over the science period (rad): the largest angle between the carried triad and star-fixed axes", ang, 8)
show("so a rate of 18.3 mas/yr read in the one or the other differs in a component by at most (mas/yr)", D('18.3')*ang, 4)
print()
print("done")
