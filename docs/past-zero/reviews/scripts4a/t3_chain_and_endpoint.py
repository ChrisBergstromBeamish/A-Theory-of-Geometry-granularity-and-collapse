"""CHECK-PAST-ZERO-4A, t3: claim L, recomputed exactly (sympy) and at 50 digits (mpmath).

The draft: relay start [x1..xn] = (start/x1)(x1/x2)...; platformValues = none at F = 0,
else (eB/(eC^2 F), s(u,u) + s(v,u)^2/(C^2 F)); f^2 = eC^2 F.
Every check prints True when it holds. Run: python -I -B -X utf8 t3_chain_and_endpoint.py
"""
import pathlib
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


# (a) the relay telescopes (any length; shown for lengths 1 to 8, the Lean proof is by induction)
ok = True
for n in range(1, 9):
    xs = sp.symbols(f"e1:{n + 1}", nonzero=True)
    st = sp.Symbol("eA", nonzero=True)
    prod = 1
    prev = st
    for x in xs:
        prod *= prev / x
        prev = x
    ok = ok and sp.simplify(prod - st / xs[-1]) == 0
say("(a) relay telescopes to start/last, lengths 1 to 8:", ok)

C = sp.symbols("C", positive=True)
eC, eB = sp.symbols("e_C e_B", nonzero=True)
F = sp.symbols("F", real=True)
svv = C**2 * (1 - F)          # s(V,V) = C^2 (1 - F)
# (b) the longitudinal value: s(V,V) + s(V,V)^2/(C^2 F) = s(V,V)/F
say("(b1) h(V,V) = s(V,V) + s(V,V)^2/(C^2 F) equals s(V,V)/F:", sp.simplify(svv + svv**2 / (C**2 * F) - svv / F) == 0)
# undivided: F h = s(V,V); at F = 0 it reads 0 h = C^2
say("(b2) at F = 0 the undivided ruler equation is 0*h = C^2 (s(V,V) = C^2):", sp.simplify(svv.subs(F, 0) - C**2) == 0)
# clock: dt_A/dtau = eB/(eC^2 F); undivided (eC^2 F) t = eB; member eB = eC at F = 0: 0 t = eC
say("(b3) at F = 0 the undivided clock equation (eC^2 F) t = eC reads 0*t = eC:", sp.simplify((eC**2 * F).subs(F, 0)) == 0)
say("(b4) squared scale f^2 = eC^2 F at F = 0:", sp.simplify((eC**2 * F).subs(F, 0)) == 0)
# (c) the family member's energy factor: e (F + s(V,V)/C^2) = e at every F
say("(c) e_C (F + s(V,V)/C^2) = e_C at every F:", sp.simplify(eC * (F + svv / C**2) - eC) == 0)
# (d) reversal: s(-v,u)^2 = s(v,u)^2 and F unchanged, so the reconstructed values are equal
sv_u = sp.Symbol("s_vu", real=True)
say("(d) reversal leaves s(v,u)^2 and F, hence platformValues, unchanged:", sp.simplify((-sv_u)**2 - sv_u**2) == 0)


# (e) the one-coordinate family at 50 digits: at a far place x > z (z = 0), members p < q give
#     e^2 F_q < e^2 F_p, e/(e^2 F_p) < e/(e^2 F_q), and s_q/F_q < s_p/F_p once exp(u_p) >= 2.
#     Values below are a recomputation of the Lean inequalities on sample members, not a result.
def gl(x):
    return mp.e ** (-1 / x) if x > 0 else mp.mpf(0)


def gld(x):
    return gl(x) / x**2 if x > 0 else mp.mpf(0)


def uu(pp, x):
    return x + pp * gl(x)


def share(pp, x):
    return 1 - mp.e ** uu(pp, x)


def sig(pp, x):
    return (mp.e ** x * mp.e ** uu(pp, x) * (1 + pp * gld(x))) ** 2


e = mp.mpf(1)
allok = True
for x in (mp.mpf(1) / 10, mp.mpf(1), mp.mpf(3)):
    ps = [mp.mpf(k) for k in (0, 1, 2, 5)]
    for i in range(len(ps) - 1):
        pp, qq = ps[i], ps[i + 1]
        Fp, Fq = share(pp, x), share(qq, x)
        c1 = e**2 * Fq < e**2 * Fp
        c2 = e / (e**2 * Fp) < e / (e**2 * Fq)
        c3 = (sig(qq, x) / Fq < sig(pp, x) / Fp) if mp.e ** uu(pp, x) >= 2 else True
        allok = allok and c1 and c2 and c3 and Fp < 0
say("(e1) separation of squared scale, A-duration rate and longitudinal entry, x = 1/10, 1, 3; p = 0,1,2,5:", allok)
x = mp.mpf(1)
say("(e2) at x = 1 (z = 0): F for p = 0, 1, 2:", ", ".join(mp.nstr(share(mp.mpf(k), x), 30) for k in (0, 1, 2)))
say("     A-duration rate per unit e_B, 1/(e_C^2 F), p = 0, 1, 2:", ", ".join(mp.nstr(1 / share(mp.mpf(k), x), 30) for k in (0, 1, 2)))
say("     longitudinal entry s(1,1)/F, p = 0, 1, 2:", ", ".join(mp.nstr(sig(mp.mpf(k), x) / share(mp.mpf(k), x), 30) for k in (0, 1, 2)))
# (f) the share range at fixed x > 0 over p >= 0: (-inf, 1 - e^x]; p(y) = (log(1-y) - x)/g(x)
y = mp.mpf(-7)
pp = (mp.log(1 - y) - x) / gl(x)
say("(f) the p giving share -7 at x = 1 reproduces it:", mp.almosteq(share(pp, x), y, 1e-45), "; p =", mp.nstr(pp, 30))
# (g) u^2/(u-1) increases for u >= 2: derivative u(u-2)/(u-1)^2
uu_ = sp.symbols("u", positive=True)
say("(g) d/du [u^2/(u-1)] = u(u-2)/(u-1)^2 (>= 0 for u >= 2):",
    sp.simplify(sp.diff(uu_**2 / (uu_ - 1), uu_) - uu_ * (uu_ - 2) / (uu_ - 1)**2) == 0)

p_ = pathlib.Path(__file__).with_name("t3_chain_and_endpoint_output.txt")
p_.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
