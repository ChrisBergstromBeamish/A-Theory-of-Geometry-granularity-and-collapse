"""CHECK-RULERS-FDR, script 2. WORKED EXAMPLE (not load bearing): an independent recomputation of
DERIVE-RULERS-FDR section 11, written afresh (other formulas where possible: f and |grad f| instead
of F and |grad F|; Gauss-Legendre quadrature instead of tanh-sinh; mpmath findroot instead of a
bracketed Newton), to compare with the derivation's printed digits. It carries no result.

Setup as the derivation's (its own choice, not ours): L1 = 1 at (0,0,0), L2 = 1/2 at (20,0,0),
F = f^2 = 1 - L1/|x - y1| - L2/|x - y2|, C = 1, P = (6,8,0), Q = (14,8,0), B = (10,20,0).
Precision (instruction 11): sympy exact where possible; mpmath at 60 significant digits; printed digits
stated on each line.
Run: python -I -B -X utf8 crf2_independent_worked.py
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
results = []


def check(label, cond):
    ok = bool(cond)
    results.append((label, ok))
    print(f"CHECK {label}: {ok}")


def num(s):
    return mp.mpf(s)


# the derivation's printed values (DERIVE-RULERS-FDR section 11), as text
printed = {
    "F_P": "0.8689913163526978859524361029603701110341",
    "f_P": "0.9321970373009656191719132223742720452523",
    "f_Q": "0.9423283040986277049655216456991693199639",
    "Gamma": "0.9892486867330669625723929724573466397935",
    "lnGamma": "-0.01080952625545073402058635209426903791593",
    "sA_P": "13.1716814430613139330370367346",
    "LA_P": "1.72560464727705947027138801329",
    "sA_Q": "18.9283530046192507084868756643",
    "LA_Q": "2.12030427080036012791553162176",
    "g_P": "0.00533483694612703994109137609233",
    "len_PQ": "8.06999755492491265312640842855",
    "len_PBQ": "26.3635854694157382300882573919",
    "area": "1612.664000262413251484713",
    "arearad": "11.32835926310850775952691",
    "x0": "11.71572875253809902396622551580603842861",
    "F0": "0.8542893218813452475599155637895150960715",
    "lam": "0.00150130095501070674467589713473640210424",
    "seg_axis": "2.16449049304629463889521837158",
    "seg_across": "2.1633913132685905723950719682",
    "gradF_P": "0.00994623839132671552667671715656",
    "gradF_a": "0.013518508194708393671139341715",
}

L1, L2 = mp.mpf(1), mp.mpf(1) / 2
Y1 = mp.matrix([0, 0, 0])
Y2 = mp.matrix([20, 0, 0])


def Ffun(X):
    X = mp.matrix(X)
    return 1 - L1 / mp.norm(X - Y1) - L2 / mp.norm(X - Y2)


def gradF(X):
    X = mp.matrix(X)
    d1, d2 = X - Y1, X - Y2
    return L1 * d1 / mp.norm(d1)**3 + L2 * d2 / mp.norm(d2)**3


def fval(X):
    return mp.sqrt(Ffun(X))


def gradf(X):
    return gradF(X) / (2 * fval(X))


def agree(name, val, digits):
    ref = num(printed[name])
    rel = abs(val - ref) / abs(ref)
    print(f"  {name}: mine = {mp.nstr(val, digits)}   printed = {printed[name]}   rel. diff = {mp.nstr(rel, 3)}")
    return rel


print("(1) clocks and the bridge")
x, y, z = sp.symbols("x y z", real=True)
Fs = 1 - 1 / sp.sqrt(x**2 + y**2 + z**2) - sp.Rational(1, 2) / sp.sqrt((x - 20)**2 + y**2 + z**2)
FP_exact = Fs.subs({x: 6, y: 8, z: 0})   # exact as it stands (nsimplify would rewrite it in floating powers)
check("(1) F_P exact = 9/10 - sqrt(65)/260", sp.simplify(FP_exact - (sp.Rational(9, 10) - sp.sqrt(65) / 260)) == 0)
FQ_exact = Fs.subs({x: 14, y: 8, z: 0})
check("(1) F_Q exact = 19/20 - sqrt(65)/130", sp.simplify(FQ_exact - (sp.Rational(19, 20) - sp.sqrt(65) / 130)) == 0)
P, Q, B = [6, 8, 0], [14, 8, 0], [10, 20, 0]
rels = [agree("F_P", Ffun(P), 40), agree("f_P", fval(P), 40), agree("f_Q", fval(Q), 40),
        agree("Gamma", fval(P) / fval(Q), 40), agree("lnGamma", mp.log(fval(P) / fval(Q)), 40)]
check("(1) clocks, Gamma, ln Gamma agree with the printed 40 digits (rel. diff < 1e-38)", max(rels) < num("1e-38"))

print("(2) item 1's point amount at P and Q from f and |grad f| (s_A = (1 - f^2)/(2 f g), L_A = (1 - f^2)^2/(2 f g), g = |grad f|)")
rels = []
for nm, X in (("P", P), ("Q", Q)):
    fv = fval(X)
    gv = mp.norm(gradf(X))
    sA = (1 - fv**2) / (2 * fv * gv)
    LA = (1 - fv**2)**2 / (2 * fv * gv)
    rels += [agree(f"sA_{nm}", sA, 30), agree(f"LA_{nm}", LA, 30)]
    if nm == "P":
        rels.append(agree("g_P", gv, 30))
check("(2) s_A, L_A at P and Q and g(P) agree with the printed 30 digits (rel. diff < 1e-28)", max(rels) < num("1e-28"))

print("(3) own lengths on item 1's rods, Gauss-Legendre")


def own_len(A, Bp):
    A, Bp = mp.matrix(A), mp.matrix(Bp)
    D = Bp - A

    def integrand(t):
        X = A + t * D
        n = gradF(X) / mp.norm(gradF(X))
        nd = (n.T * D)[0]
        return mp.sqrt((D.T * D)[0] + (1 / Ffun(X) - 1) * nd**2)
    return mp.quad(integrand, [0, 1], method="gauss-legendre")


rels = [agree("len_PQ", own_len(P, Q), 30), agree("len_PBQ", own_len(P, B) + own_len(B, Q), 30)]
check("(3) both own lengths agree with the printed 30 digits (rel. diff < 1e-28)", max(rels) < num("1e-28"))

print("(4) the surface of equal clock rate through P: area on item 1's rods (the grid's area), findroot profile")
FP = Ffun(P)


def axis_root(x_start):
    return mp.findroot(lambda t: Ffun([t, 0, 0]) - FP, x_start)


a_end = axis_root(mp.mpf(-8.8))
b_end = axis_root(mp.mpf(25.45))


def profile_newton(t, y0):
    return mp.findroot(lambda yy: Ffun([t, yy, 0]) - FP, y0)


def area_integrand(t):
    yy = profile_newton(t, profile_guess(t))
    gx, gy = gradF([t, yy, 0])[0], gradF([t, yy, 0])[1]
    dydt = -gx / gy                  # implicit derivative along the profile
    return 2 * mp.pi * yy * mp.sqrt(1 + dydt**2)


def profile_guess(t):
    # a coarse bracketed value (bisection at low precision) to start Newton from
    lo, hi = mp.mpf("1e-25"), mp.mpf(80)
    for _ in range(80):
        mid = (lo + hi) / 2
        if Ffun([t, mid, 0]) - FP < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# near the axis ends dy/dt grows without bound; substitute t = end -/+ u^2 so the integrand is smooth there
def area_piece(t0, t1, end_left, end_right):
    def g_sub(u, end, sign):
        t = end + sign * u**2
        return area_integrand(t) * 2 * u
    total = mp.mpf(0)
    total += mp.quad(lambda u: g_sub(u, end_left, +1), [mp.mpf(0), mp.sqrt(t0 - end_left)], method="gauss-legendre")
    total += mp.quad(area_integrand, [t0, t1], method="gauss-legendre")
    total += mp.quad(lambda u: g_sub(u, end_right, -1), [mp.mpf(0), mp.sqrt(end_right - t1)], method="gauss-legendre")
    return total


mp.mp.dps = 40
area = area_piece(mp.mpf(-8), mp.mpf(24), a_end, b_end)
rels = [agree("area", area, 25), agree("arearad", mp.sqrt(area / (4 * mp.pi)), 25)]
check("(4) the area and its area radius agree with the printed 25 digits (rel. diff < 1e-20)", max(rels) < num("1e-20"))
mp.mp.dps = 60

print("(5) the place where the forces cancel; the second derivatives; own lengths of segments through it")
x0 = 40 - 20 * mp.sqrt(2)
lamv = L1 / x0**3 + L2 / (20 - x0)**3
rels = [agree("x0", x0, 40), agree("F0", Ffun([x0, 0, 0]), 40), agree("lam", lamv, 40)]
check("(5) x0, F0, lambda agree with the printed 40 digits (rel. diff < 1e-38)", max(rels) < num("1e-38"))
seg_axis = mp.quad(lambda t: 1 / mp.sqrt(Ffun([t, 0, 0])), [x0 - 1, x0, x0 + 1], method="gauss-legendre")


def across(yy):
    if yy == 0:
        return mp.mpf(1)
    G_ = gradF([x0, yy, 0])
    n = G_ / mp.norm(G_)
    return mp.sqrt(1 + (1 / Ffun([x0, yy, 0]) - 1) * n[1]**2)


seg_across = mp.quad(across, [-1, 0, 1], method="gauss-legendre")
rels = [agree("seg_axis", seg_axis, 30), agree("seg_across", seg_across, 30)]
check("(5) the two own lengths through x0 agree with the printed digits (rel. diff < 1e-27)", max(rels) < num("1e-27"))

print("(6) |grad F| at P and at the axis end a of the same surface")
rels = [agree("gradF_P", mp.norm(gradF(P)), 30), agree("gradF_a", mp.norm(gradF([a_end, 0, 0])), 30)]
check("(6) both agree with the printed 30 digits (rel. diff < 1e-27)", max(rels) < num("1e-27"))

print()
print("SUMMARY:", "all True" if all(ok for _, ok in results) else "NOT ALL TRUE",
      f"({sum(ok for _, ok in results)} of {len(results)})")
