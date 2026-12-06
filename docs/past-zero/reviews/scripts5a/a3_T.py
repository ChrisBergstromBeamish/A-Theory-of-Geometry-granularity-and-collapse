# CHECK-PAST-ZERO-5A, script a3: the three corrections of T.
# Run: python -I -B -X utf8 a3_T.py
import sympy as sp

ok_all = []
def check(name, cond):
    ok_all.append(bool(cond)); print(f"{name}: {bool(cond)}")

# ---- two_readings / two_readings_native -----------------------------------
c, f, M, m, dT, u2 = sp.symbols('c f M m dT u2', positive=True)   # u2 = |u|^2 < c^2
F = 1 - u2 / c**2
gam = 1 / sp.sqrt(F)
e = gam * f
N = M / e
check("(t1) conjunct 1: f/gamma = e F (gamma^2 F = 1)", sp.simplify(f / gam - e * F) == 0)
check("(t2) conjunct 2: f/gamma * m = M  <=>  m = N/F (both sides equal M gamma / f)", sp.simplify(M / (f / gam) - N / F) == 0)
check("(t3) conjunct 4: dT + |u|^2 dT/(c^2 F) = dT/F", sp.simplify(dT + u2 * dT / (c**2 * F) - dT / F) == 0)
# conjunct 3 of the native form: properStep C s v v 1 = sqrt((C^2*1 - s(0,0))/C^2) = 1 for every s, v
C = sp.symbols('C', nonzero=True, real=True)
check("(t4) properStep C s v v 1 = sqrt((C^2 - s(v - v, v - v))/C^2) = 1 (s bilinear: s(0,0) = 0)", sp.simplify(sp.sqrt((C**2 * 1 - 0) / C**2)) == 1)
print("note (t4'): two_readings_native's conjunct 3 is native_clock's second conjunct; its content is properStep(v, v, 1) = 1;"
      " the member's v and ruler s are free and are not tied to u, f or F.")

# ---- regional_amounts_general: linearity ----------------------------------
# A - eN = int (w - e) r + Aother - e Nother, checked on a finite measure (n atoms, symbolic)
n = 4
w = sp.symbols(f'w0:{n}', real=True); r_ = sp.symbols(f'r0:{n}', real=True); mu = sp.symbols(f'mu0:{n}', positive=True)
ee, Ao, No = sp.symbols('e Aother Nother', real=True)
A = sum(mu[i] * w[i] * r_[i] for i in range(n)) + Ao
Nn = sum(mu[i] * r_[i] for i in range(n)) + No
check("(t5) regional_amounts_general on a finite measure with 4 atoms, any signs", sp.expand(A - ee * Nn - (sum(mu[i] * (w[i] - ee) * r_[i] for i in range(n)) + Ao - ee * No)) == 0)

# ---- regional_amounts_with_remainder: the divisor is free ---------------
# with a common calibrated weight e (gamma_i f_i = e), A = e * int r + Aother.
I, x = sp.symbols('I x', real=True)
Aw = ee * I + Ao
Nw = I + No
# A/(e x) = N/x  <=>  A = e N  <=>  Aother = e Nother, for every nonzero x (not only x = sqrt F or F)
lhs = sp.simplify(Aw / (ee * x) - Nw / x)
check("(t6) A/(e x) - N/x = (Aother - e Nother)/(e x) for every nonzero x: the factor sqrt F or F is a common divisor only",
      sp.simplify(lhs - (Ao - ee * No) / (ee * x)) == 0)

# ---- inward_path_sharp ------------------------------------------------------
rr, Cc, kk = sp.symbols('r C k', positive=True)     # r = sqrt(s(v,v)) > C
old = kk * (rr**2 - Cc**2) / 2
new = kk * rr * (rr - Cc)
check("(t7) new threshold - old threshold = k (r - C)^2 / 2 >= 0 (the reply's 'increase')", sp.simplify(new - old - kk * (rr - Cc)**2 / 2) == 0)
# minimum of s(v, v + w) over s(w,w) <= C^2 (semidefinite s): r^2 - C r, attained at w = -(C/r) v
# so g' = drift - k s(v, v + w) < 0 for every admitted w exactly when drift < k (r^2 - C r)
check("(t8) min over the ball of s(v,v+w) = r^2 - C r (Cauchy-Schwarz), i.e. the new bound is exactly sharp",
      sp.simplify((rr**2 + (-(Cc / rr)) * rr**2) - (rr**2 - Cc * rr)) == 0)
# a member admitted by the new statement and not by the old: s Euclidean on R, C = 1, v = 2, k = 1, drift = 9/5
Cv, vv, kv, drift = 1, 2, 1, sp.Rational(9, 5)
check("(t9) member: drift 9/5 < new threshold 2 and not < old threshold 3/2",
      drift < kv * vv * (vv - Cv) and not drift < kv * (vv**2 - Cv**2) / sp.Integer(2))
# worst admitted w = -C/r v = -1: g' = drift - k v (v + w) = 9/5 - 2 = -1/5 < 0
check("(t10) at the worst w the derivative is -1/5 < 0", drift - kv * vv * (vv + (-1)) == sp.Rational(-1, 5))
print("ALL a3 checks True:", all(ok_all))
