# DERIVE-TURNING-BODY, script 2: Gravity Probe B's WE rate against WE-1, and the Earth's turning read at source.
# Run: python -I -B -X utf8 turning_body_gpb.py   (writes turning_body_gpb_output.txt beside it)
# Exact decimal arithmetic (fractions) where the inputs are printed decimals; mpmath at 60 digits for pi, cos and powers.
# Every input is printed with its source; nothing is rounded before display, and each display says how many digits it shows.
import os, sys
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 60
OUT = []
def say(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s)
def show(x, n=15):
    return mp.nstr(mp.mpf(x) if not isinstance(x, F) else mp.mpf(x.numerator)/x.denominator, n)
say('DERIVE-TURNING-BODY script 2, mpmath', mp.__version__, ', Python', sys.version.split()[0], '; displays: 15 significant digits unless said')

# ---- inputs, as printed ------------------------------------------------------------------------------------------
WE_pub, WE_pub_u = F('-37.2'), F('7.2')          # GP-B joint WE, solar term removed (PRL table 2; CQG 224001 table 1; CQG 224020 table 7), 1 sigma
WE_solar = F('-16.2')                              # the solar geodetic WE part the papers remove (PRL section IV), 0.6 its printed uncertainty
WE_raw = WE_pub + WE_solar                         # the drift with only IM Pegasi's proper motion removed (DERIVE-GYRO-TURN section 7, exact)
LEAK = F(1)                                        # DA I 2.2.1: still-part leakage into WE from the off-plane star, "<~ 1 mas/yr" (IMPORT)
SUN_LC_WE = F('-16.2127819288157')                 # this work's round still Sun, Levi-Civita WE part (DERIVE-GYRO-TURN, on SUP)
GM = F('3.986004418e14'); GM_u = F('8e5')         # IERS Conventions (2010) Table 1.1, m^3 s^-2, TCG-compatible
aE = F('6378136.6'); aE_u = F('0.1')               # m, Table 1.1 (zero tide)
J2 = F('1.0826359e-3'); J2_u = F('1e-10')          # Table 1.1, dynamical form factor
Hd = F(3273795, 10**9); Hd_u = F(1, 10**9)         # Table 1.1, dynamical flattening "3273795 x 10^-9", uncertainty "1 x 10^-9", initial value at J2000.0
ERA_rate = F('1.00273781191135448')                # Table 1.1, defining: rate of advance of the Earth Rotation Angle, rev per UT1 day
OMEGA_GRS80 = F('7.292115e-5')                     # Table 1.2 (GRS80), nominal mean angular velocity, rad/s, no uncertainty
dec_IMPeg = F('16.84126106')                       # degrees, CQG 224018 (DA I) eq. (1)
a_orb = F('7027.4e3'); e_orb = F('0.0014')         # m; press kit / Post Flight Analysis, nominal orbit at the first ascending node; no uncertainty
Cl = F(299792458)                                  # m/s, exact by the definition of the metre
YR = F(31557600)                                   # s, Julian year (hypothesis H-YR)
mas = mp.pi/648000000                              # rad, exact
say('')
say('Inputs: WE-1', WE_pub, '+-', WE_pub_u, '; with the solar part restored', WE_raw, '; GM', GM, '+-', GM_u, '; a_E', aE, '+-', aE_u)
say('        J2', J2, '+-', J2_u, '; H', Hd, '+-', Hd_u, '; ERA rate', ERA_rate, 'rev/UT1 day; GRS80 omega', OMEGA_GRS80, '; delta(IM Peg)', dec_IMPeg, 'deg')
say('        orbit a', a_orb, 'm, e', e_orb)

# ---- (1) WE-1 against zero ----------------------------------------------------------------------------------------
say('')
say('(1) WE-1 against a WE turn of zero from the turning')
s0 = abs(WE_pub)/WE_pub_u
say('    |-37.2|/7.2 =', s0, '=', show(s0), 'sigma (exact fraction)')
say('    with the still parts\' leakage, |WE| between 36.2 and 38.2:', show((abs(WE_pub)-LEAK)/WE_pub_u), 'to', show((abs(WE_pub)+LEAK)/WE_pub_u), 'sigma')
s_raw = abs(WE_raw - SUN_LC_WE)/WE_pub_u
say('    solar part restored, against this work\'s round still Sun member (-16.2127819288157, on SUP): |', WE_raw, '-(', SUN_LC_WE, ')|/7.2 =', show(s_raw), 'sigma')

# ---- (2) the Earth's turning, read at source -----------------------------------------------------------------------
say('')
say('(2) The Earth\'s turning from IERS Table 1.1')
k_mom = J2/Hd                                     # I_polar / (amount a_E^2) = J2/H (J2 = (C-A)/(M a^2), H = (C-A)/C: definitions)
rel_u_k = mp.sqrt((mp.mpf(J2_u.numerator)/J2_u.denominator/(mp.mpf(J2.numerator)/J2.denominator))**2 + (mp.mpf(Hd_u.numerator)/Hd_u.denominator/(mp.mpf(Hd.numerator)/Hd.denominator))**2)
say('    I_pol/(amount x a_E^2) = J2/H =', k_mom, '=', show(k_mom, 20), '; relative uncertainty', show(rel_u_k, 6))
GI = k_mom*GM*aE**2                                # G I_pol, m^5 s^-2
rel_u_GI = mp.sqrt(rel_u_k**2 + (mp.mpf(GM_u.numerator)/GM_u.denominator/(mp.mpf(GM.numerator)/GM.denominator))**2 + (2*mp.mpf(aE_u.numerator)/aE_u.denominator/(mp.mpf(aE.numerator)/aE.denominator))**2)
say('    G I_pol =', show(GI, 20), 'm^5 s^-2 ; relative uncertainty', show(rel_u_GI, 6))
omega_ERA = 2*mp.pi*mp.mpf(ERA_rate.numerator)/ERA_rate.denominator/86400
say('    omega from the ERA rate (rad per UT1 second of 86400 per day) =', mp.nstr(omega_ERA, 20), 'rad/s ; GRS80 nominal', OMEGA_GRS80)
GJ = mp.mpf(GI.numerator)/GI.denominator*omega_ERA
say('    G J = G I_pol omega =', mp.nstr(GJ, 20), 'm^5 s^-3')

# ---- (3) per unit kappa = alpha + beta, the open class of section 6 ---------------------------------------------------
say('')
say('(3) The open class of section 6 (pair entries of degree one in each velocity, distance dependence 1/r): r_we = kappa X1')
cosd = mp.cos(mp.mpf(dec_IMPeg.numerator)/dec_IMPeg.denominator*mp.pi/180)
a_m = mp.mpf(a_orb.numerator)/a_orb.denominator; e_m = mp.mpf(e_orb.numerator)/e_orb.denominator
C2 = mp.mpf(Cl.numerator)**2
X1_rad_s = GJ*cosd/(8*C2*a_m**3*(1 - e_m**2)**mp.mpf(1.5))
X1 = X1_rad_s*YR.numerator/mas
say('    cos(delta) =', mp.nstr(cosd, 20))
say('    X1 = G J cos(delta)/(8 C^2 a^3 (1-e^2)^(3/2)) =', mp.nstr(X1, 20), 'mas/yr per unit kappa')
kap = (mp.mpf(WE_pub.numerator)/WE_pub.denominator)/X1
kap_u = (mp.mpf(WE_pub_u.numerator)/WE_pub_u.denominator)/X1
say('    WE-1 fixes kappa =', mp.nstr(kap, 15), '+-', mp.nstr(kap_u, 15), '(the 7.2 of WE-1 only; X1\'s own uncertainty is', mp.nstr(rel_u_GI, 3), 'relative)')
# sensitivity to the reading of the orbit (not load bearing): a from 642 km above a_E rounded as printed, and from the press kit's apogee/perigee
a_642 = (aE + F(642000)); X1_642 = GJ*cosd/(8*C2*(mp.mpf(a_642.numerator)/a_642.denominator)**3)*YR.numerator/mas
say('    (not load bearing) X1 with a = a_E + 642 km and e = 0:', mp.nstr(X1_642, 12), '; kappa', mp.nstr((mp.mpf(-372)/10)/X1_642, 12))
X1_nom = GJ/omega_ERA*(mp.mpf(OMEGA_GRS80.numerator)/OMEGA_GRS80.denominator)*cosd/(8*C2*a_m**3*(1 - e_m**2)**mp.mpf(1.5))*YR.numerator/mas
say('    (not load bearing) X1 with the GRS80 nominal omega:', mp.nstr(X1_nom, 15))

# ---- (4) comparison side (IMPORT): Schiff's printed frame-dragging term, its average on the same path ---------------------
say('')
say('(4) Comparison side (IMPORT, DA I 2.2.1): Omega_fd = (G I/(c^2 r^3))[3 (omega.rhat) rhat - omega], averaged on the same path')
GR_we = -4*X1
say('    r_we(GR form, round Earth, Kepler path of the printed elements) = -4 X1 =', mp.nstr(GR_we, 15), 'mas/yr; printed prediction -39.2')
say('    printed -39.2 corresponds in the open class to kappa =', mp.nstr(mp.mpf(-392)/10/X1, 15))
say('    WE-1 minus printed prediction: +2.0 mas/yr =', mp.nstr(mp.mpf(2)/mp.mpf('7.2'), 15), 'sigma (exact decimals: 2.0/7.2 = 5/18)')
say('')
say('Done.')
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, 'turning_body_gpb_output.txt'), 'w', encoding='utf-8').write('\n'.join(OUT) + '\n')
