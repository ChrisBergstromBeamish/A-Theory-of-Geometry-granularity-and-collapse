# CHECK-PAST-ZERO-5A, script a2b: exact comparison for the positive family, and
# a pairwise (sampled) comparison of members.  Uses the closed form of R4 printed
# by a2_invariants.py for g = -C^2 dT^2 + e^{2 phi}(dr - V dT)^2 + e^{2 phi} r^2 dOmega^2,
# V = -C sqrt(1 - eta) e^{-phi}:
#   R4 = (2 - 2 e0 - 4 r e1 - r^2 e2 - 2 e0 r^2 p1^2 - 8 e0 r p1 - 4 e0 r^2 p2 - 3 e1 r^2 p1) e^{-2 p0} / r^2
# and the Kretschmann scalar K, recomputed here symbolically for the seed only.
# Run: python -I -B -X utf8 a2b_pairs.py
import mpmath as mp
mp.mp.dps = 50

def R4(r, p0, p1, p2, e0, e1, e2):
    return (2 - 2*e0 - 4*r*e1 - r**2*e2 - 2*e0*r**2*p1**2 - 8*e0*r*p1 - 4*e0*r**2*p2 - 3*e1*r**2*p1) * mp.e**(-2*p0) / r**2

def B(u, lam, b):
    return lam * mp.e**(-1 / (b - u)) if u < b else mp.mpf(0)
def dB(u, lam, b):
    return B(u, lam, b) * (-1 / (b - u)**2) if u < b else mp.mpf(0)
def d2B(u, lam, b):
    if u >= b:
        return mp.mpf(0)
    w = b - u
    return lam * mp.e**(-1 / w) * (1 / w**4 - 2 / w**3)
def H(u, lam, b):
    return mp.quad(lambda s_: mp.e**(-B(s_, lam, b)), [0, b, u]) if u < b else u
def vals(Fv, dFv, d2Fv, lam, b):
    return (B(Fv, lam, b), dB(Fv, lam, b) * dFv, d2B(Fv, lam, b) * dFv**2 + dB(Fv, lam, b) * d2Fv,
            H(Fv, lam, b), mp.e**(-B(Fv, lam, b)) * dFv,
            -dB(Fv, lam, b) * mp.e**(-B(Fv, lam, b)) * dFv**2 + mp.e**(-B(Fv, lam, b)) * d2Fv)

ok_all = []
def check(name, cond):
    ok_all.append(bool(cond)); print(f"{name}: {bool(cond)}")

# (f) positive family, k = z = C = 1: seed R4(r) = 2(1 + kz - 6 k r^2)/r^2 is strictly decreasing in r,
#     K_seed(r) = 4(5k^2 r^4 + k^2 (r^2 - z)^2 - 2k(r^2 - z) + 1)/r^4 (a2 output).
k, z = mp.mpf(1), mp.mpf(1)
b = -k * z / 2
def R4seed(r): return 2 * (1 + k*z - 6*k*r**2) / r**2
def Kseed(r): return 4 * (5*k**2*r**4 + k**2*(r**2 - z)**2 - 2*k*(r**2 - z) + 1) / r**4
# Kretschmann of the member: recompute with the same symbolic machinery would be long; use a2's
# printed member values at the mark (r0 = 1/2) for lam = +1 and -1:
member = {mp.mpf(1): (mp.mpf('6.3970317450701510638'), mp.mpf('153.33745511715255859')),
          mp.mpf(-1): (mp.mpf('1.652873788099759437'), mp.mpf('321.9427444646902534'))}
for lam, (R4m, Km) in member.items():
    # unique r* with R4seed(r*) = R4m:  r*^2 = 2(1+kz)/(R4m + 12k)
    rs = mp.sqrt(2 * (1 + k*z) / (R4m + 12*k))
    inD = rs**2 < z + 1/k
    print(f"  lam={mp.nstr(lam,3)}: unique seed radius with the same R4: r* = {mp.nstr(rs, 20)} (in D: {inD}); "
          f"K_seed(r*) = {mp.nstr(Kseed(rs), 20)} vs K_member = {mp.nstr(Km, 20)}")
    check(f"(f1) positive member lam={mp.nstr(lam,3)}: no place of the seed has the member's pair (R4, K) at the mark (to the 20 digits a2 printed)",
          (not inD) or abs(Kseed(rs) - Km) > mp.mpf(10)**-10)

# (g) Example II, C = L = 1, b = -1/2: pairwise comparison of members by the curve
#     r -> (R4(r), K(r)) is long; use the orbit-free pair (R4, dR4/dl) is also long.
#     A sampled comparison by the image of R4 alone: the set of values R4 takes on
#     the deformed region (0, 2L/3) is a property of the whole member (any relabeling
#     maps it onto itself).  Its supremum over the sampled places is reported.
L = mp.mpf(1); bII = mp.mpf(-1) / 2
def R4_member_II(r, lam):
    Fv = 1 - L / r
    return R4(r, *vals(Fv, L / r**2, -2 * L / r**3, lam, bII))
grid = [mp.mpf(i) / 300 for i in range(30, 200)]   # r from 0.1 to 0.663 < 2/3
sups = {}
for lam in (mp.mpf(1) / 10, mp.mpf(1) / 2, mp.mpf(1), mp.mpf(-1)):
    vals_ = [abs(R4_member_II(r, lam)) for r in grid]
    sups[lam] = max(vals_)
    print(f"  Example II member lam={mp.nstr(lam,3)}: max |R4| over sampled r in [0.1, 0.663]: {mp.nstr(sups[lam], 15)}")
check("(g1) the four sampled members give four different sampled maxima of |R4| (indication, sampled, not a proof of pairwise non-isometry)",
      len({mp.nstr(v, 12) for v in sups.values()}) == 4)
print("ALL a2b checks True:", all(ok_all))
