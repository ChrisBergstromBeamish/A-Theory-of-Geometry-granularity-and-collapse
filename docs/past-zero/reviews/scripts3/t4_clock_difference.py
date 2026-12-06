"""CHECK-PAST-ZERO-3, t4: claim H recomputed.

Q(sigma, V) = sigma^{-1}(dF - i_V db / C^2) on a cut, b = sigma(V, .), F = 1 - sigma(V,V)/C^2.
The platform moment t_s = t is the graph T = t - w(x); the family's slice is T = T0 = t - w(x0).

(a) every field (no class): sigma(Q_S - Q_T) = -F_T dw + (dw(V) b_T - b_T(V) dw)/C^2 at the common event
    (two distance coordinates, polynomial sigma(T,x,y), V(T,x,y), w(x,y) with fixed rational coefficients; 50 digits).
(b) the one-time-function class, b = C^2 F dw at every T and place: built from sigma(T,x,y), w(x,y) by
    F = 2/(1 + sqrt(1 + 4 C^2 |dw|^2_{sigma^-1})), V = C^2 F sigma^{-1} dw. Then at the common event
    Q_S - Q_T = sigma(V, d_T V) V / C^4 and d_T F = -(F/C^2) sigma(V, d_T V) (50 digits, three events),
    and Q_S = Q_T exactly where d_T F = 0.
(c) the draft's member: C = 1, w(x) = x, V(T,x) = 1 + T^2, sigma = F/V with F = 1/(1 + V):
    share = F, b = F dw, and at (T, x) = (1, 0) Q_S - Q_T = 4/3 exactly; d_T F = -2/9.

Run: python -I -B -X utf8 t4_clock_difference.py
"""
import pathlib
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


T, x, y = sp.symbols("T x y", real=True)
C = sp.Rational(3, 2)            # used only inside identity checks; carries nothing
pl = [x, y]


def Q_of(sig, V, vars_):
    """Q on a cut: sig, V functions of the cut's place variables vars_."""
    b = sig * V
    F = 1 - (V.T * sig * V)[0, 0] / C**2
    dF = sp.Matrix([sp.diff(F, v) for v in vars_])
    db = sp.Matrix(2, 2, lambda i, j: sp.diff(b[j], vars_[i]) - sp.diff(b[i], vars_[j]))
    iVdb = sp.Matrix([sum(V[i] * db[i, j] for i in range(2)) for j in range(2)])
    return sig.inv() * (dF - iVdb / C**2)


def ev(e, sub):
    return mp.mpf(str(sp.N(e.subs(sub), 60)))


# (a) every field
sig_g = sp.Matrix([[2 + x**2 / 5 + T / 7, x * y / 9 + T * x / 11], [x * y / 9 + T * x / 11, 3 + y**2 / 4 + T**2 / 13]])
V_g = sp.Matrix([sp.Rational(1, 3) + T * x / 5 + y**2 / 7, sp.Rational(-1, 4) + T**2 / 3 + x * y / 6])
w_g = x / 3 + x * y / 8 + y**2 / 10
t0, x0, y0 = sp.Rational(7, 5), sp.Rational(1, 3), sp.Rational(-2, 7)
T0 = t0 - w_g.subs({x: x0, y: y0})
graph = {T: t0 - w_g}
QS = Q_of(sig_g.subs(graph), V_g.subs(graph), pl)
QT = Q_of(sig_g.subs(T, T0), V_g.subs(T, T0), pl)
ev0 = {x: x0, y: y0}
evT = {T: T0, x: x0, y: y0}
b_g = sig_g * V_g
F_g = 1 - (V_g.T * sig_g * V_g)[0, 0] / C**2
Ft = sp.diff(F_g, T)
bt = sp.diff(b_g, T)
dw = sp.Matrix([sp.diff(w_g, v) for v in pl])
lhs = sig_g.subs(evT) * (QS.subs(ev0) - QT.subs(ev0))
Vv = V_g.subs(evT)
rhs = -Ft.subs(evT) * dw.subs(ev0) + ((dw.subs(ev0).T * Vv)[0, 0] * bt.subs(evT) - (bt.subs(evT).T * Vv)[0, 0] * dw.subs(ev0)) / C**2
diffa = max(abs(ev(lhs[i] - rhs[i], {})) for i in range(2))
say("(a) every field: sigma(Q_S - Q_T) = -F_T dw + (dw(V) b_T - b_T(V) dw)/C^2, max deviation:", mp.nstr(diffa, 5), "->", diffa < mp.mpf(10)**-45)
say("    the correction there is not zero:", mp.nstr(max(abs(ev(rhs[i], {})) for i in range(2)), 15))

# (b) the one-time-function class
sig_c = sp.Matrix([[2 + x**2 / 5 + T / 7 + T**2 / 17, x * y / 9 + T * y / 11], [x * y / 9 + T * y / 11, 3 + y**2 / 4 + T / 13]])
w_c = x / 2 + x**2 / 6 + x * y / 8 + y**2 / 5
dw_c = sp.Matrix([sp.diff(w_c, v) for v in pl])
q = (dw_c.T * sig_c.inv() * dw_c)[0, 0]
F_c = 2 / (1 + sp.sqrt(1 + 4 * C**2 * q))
V_c = C**2 * F_c * sig_c.inv() * dw_c
b_c = sig_c * V_c
share_c = 1 - (V_c.T * sig_c * V_c)[0, 0] / C**2
okb = True
for (tt, xx, yy) in [(sp.Rational(7, 5), sp.Rational(1, 3), sp.Rational(-2, 7)),
                     (sp.Rational(-1, 2), sp.Rational(3, 4), sp.Rational(1, 5)),
                     (sp.Rational(2, 1), sp.Rational(-1, 3), sp.Rational(2, 3))]:
    T0c = tt - w_c.subs({x: xx, y: yy})
    evc = {T: T0c, x: xx, y: yy}
    e1 = ev(share_c - F_c, evc)
    e2 = max(abs(ev(b_c[i] - C**2 * F_c * dw_c[i], evc)) for i in range(2))
    QSc = Q_of(sig_c.subs(T, tt - w_c), V_c.subs(T, tt - w_c), pl)
    QTc = Q_of(sig_c.subs(T, T0c), V_c.subs(T, T0c), pl)
    VT = sp.diff(V_c, T)
    sVVt = (V_c.T * sig_c * VT)[0, 0]
    dQ = [ev(QSc[i].subs({x: xx, y: yy}) - QTc[i].subs({x: xx, y: yy}), {}) for i in range(2)]
    tgt = [ev(sVVt * V_c[i] / C**4, evc) for i in range(2)]
    FT = ev(sp.diff(F_c, T), evc)
    FTt = ev(-F_c / C**2 * sVVt, evc)
    okb = okb and abs(e1) < mp.mpf(10)**-45 and e2 < mp.mpf(10)**-45 and \
        max(abs(dQ[i] - tgt[i]) for i in range(2)) < mp.mpf(10)**-40 and abs(FT - FTt) < mp.mpf(10)**-45
    say(f"    event T0 = {sp.nsimplify(T0c)}, place ({xx}, {yy}): Q_S - Q_T =", [mp.nstr(v, 20) for v in dQ],
        "; sigma(V, d_T V) V / C^4 =", [mp.nstr(v, 20) for v in tgt], "; d_T F =", mp.nstr(FT, 20))
say("(b) one time function: share = F, b = C^2 F dw, Q_S - Q_T = sigma(V, d_T V) V/C^4, d_T F = -(F/C^2) sigma(V, d_T V), three events, 50 digits:", okb)
say("(b2) so Q_S - Q_T = -(d_T F / (F C^2)) V: zero exactly where d_T F = 0 (F > 0, V != 0); where V = 0, b = 0 and both sides are zero")

# (c) the draft's member, exact
v = 1 + T**2
Fm = 1 / (1 + v)
sm = Fm / v
share_m = sp.simplify(1 - sm * v**2)
say("(c1) share = F:", sp.simplify(share_m - Fm) == 0, "; b = sigma V = F (= F dw, dw = 1, C = 1):", sp.simplify(sm * v - Fm) == 0)
# 1D: db = 0, Q = sigma^{-1} dF along the cut
Fg = Fm.subs(T, 1 - x)        # graph t = 1, w(x) = x
QSm = (1 / sm.subs(T, 1 - x)) * sp.diff(Fg, x)
QTm = (1 / sm.subs(T, 1)) * sp.diff(Fm.subs(T, 1), x)
val = sp.nsimplify(sp.simplify((QSm - QTm).subs(x, 0)))
say("(c2) Q_S - Q_T at (T, x) = (1, 0):", val, "== 4/3:", val == sp.Rational(4, 3))
sv = sp.simplify((sm * v * sp.diff(v, T) * v).subs(T, 1))
say("(c3) sigma(V, d_T V) V / C^4 at T = 1:", sv, "; d_T F at T = 1:", sp.simplify(sp.diff(Fm, T).subs(T, 1)), "== -2/9:",
    sp.simplify(sp.diff(Fm, T).subs(T, 1) + sp.Rational(2, 9)) == 0)

pathlib.Path(__file__).with_name("t4_clock_difference_output.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
