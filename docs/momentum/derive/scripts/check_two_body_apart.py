"""DERIVE-MOM, script 4: two bodies, a filter that removes an option with the bodies apart (3.4 (3)).

The general argument: for any centres xA != xB (d >= 2), amounts EA, EB > 0, rho in (0, 1), and removed
means mA, mB with EA mA + EB mB = EA xA + EB xB, the joint odds with one removed option (mA, mB) of share
rho and one kept option ((xA - rho mA)/(1 - rho), (xB - rho mB)/(1 - rho)) of share 1 - rho have centres
xA, xB and removed means mA, mB; X_R = X0; and S = EA (xA - X0) ^ (mA - mB) with
xA - X0 = (EB/(EA + EB)) (xA - xB). Checked with every symbol free in d = 2 (one wedge component).
Run:  python -I -B -X utf8 check_two_body_apart.py
"""
import sympy as sp

EA, EB, r = sp.symbols("E_A E_B rho", positive=True)
xA = sp.Matrix(sp.symbols("xA1 xA2", real=True))
xB = sp.Matrix(sp.symbols("xB1 xB2", real=True))
mA = sp.Matrix(sp.symbols("mA1 mA2", real=True))
mB = (EA * xA + EB * xB - EA * mA) / EB          # the balance EA mA + EB mB = EA xA + EB xB
kA = (xA - r * mA) / (1 - r)
kB = (xB - r * mB) / (1 - r)
ok = True
ok &= sp.simplify(r * mA + (1 - r) * kA - xA) == sp.zeros(2, 1)   # centre of A
ok &= sp.simplify(r * mB + (1 - r) * kB - xB) == sp.zeros(2, 1)   # centre of B
X0 = (EA * xA + EB * xB) / (EA + EB)
XR = (EA * mA + EB * mB) / (EA + EB)
ok &= sp.simplify(XR - X0) == sp.zeros(2, 1)


def w(u, v):
    return u[0] * v[1] - u[1] * v[0]


S = EA * w(xA - X0, mA - X0) + EB * w(xB - X0, mB - X0)
ok &= sp.simplify(S - EA * w(xA - X0, mA - mB)) == 0
ok &= sp.simplify((xA - X0) - EB / (EA + EB) * (xA - xB)) == sp.zeros(2, 1)
# S in closed form: (EA EB/(EA + EB)) (xA - xB) ^ (mA - mB): not zero when mA - mB is not parallel to xA - xB
ok &= sp.simplify(S - EA * EB / (EA + EB) * w(xA - xB, mA - mB)) == 0
print("two bodies, a removed option with the bodies apart: centres, removed means, X_R = X0, and")
print("S = (E_A E_B / (E_A + E_B)) (xA - xB) ^ (mA - mB): checked with every symbol free")
print()
print("ALL CHECKS PASS" if ok else "FAILURE")
