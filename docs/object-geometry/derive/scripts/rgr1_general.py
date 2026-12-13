"""rgr1_general.py -- DERIVE-RULERS-GENERAL-RULE, the general identities (exact, sympy).

Run: python -I -B -X utf8 rgr1_general.py  (writes rgr1_general_output.txt beside itself)

Every symbol is general: f, fK, N, g, C, G, s, lengths. No number picks a case. Each check prints
True or False; the summary line says whether every check is True. The scripts carry nothing:
each result is carried by its proof in DERIVE-RULERS-GENERAL-RULE.md.

(a) The step's point amount matched in the units of a reference of clock value N (T1.5 with Y = f/N):
    its line, its own clock, its amount in its own units and in A's units. Clock and amount convert
    by N for every N: N*Y = f, N*M_s = f*m_s.
(b) The ruler. The observer let go at rest at the step point amount's infinite distance passes x along
    the force with energy factor e = N, speed factor gamma = N/f against the platform. Its reading of a
    platform step of own length dl is dl/gamma = f*dl/N. The observer of any frame K passing x along the
    same line has e = fK and reads f*dl/fK. Converted by the ratio of energy factors, the factor the
    step lends is fK/f for every N: N drops out (the chain of the relay).
(c) The same in tensor form, for every unit direction n in three distance coordinates:
    h_N = I + (N^2/f^2 - 1) n n^T in the grid of the N-observers; J = I + (fK/N - 1) n n^T;
    J^T h_N J = I + (fK^2/f^2 - 1) n n^T, free of N.
(d) FDR-5 (i) as written: the grid kept for every N. h_N - h_1 = ((N^2 - 1)/f^2) n n^T, and the ratio
    along n is N^2 = (e_N/e_1)^2: the square of the ruler factor left unconverted. In the reference form:
    a change of units (every clock divided by lam, the reference's too) leaves Gamma = f_ref/f; FDR-5 (i)
    divides the place's clock by N and keeps the reference's clock at 1: Gamma -> N*Gamma.
(e) For one point amount: the own distance between two spheres of given areas is N times the A-value
    when the grid is kept, and the A-value when the ruler is converted.
(f) R4's line Y^2 + 2 s g Y/C^2 = 1 and the change of the frame of the calculation: f -> f/lam,
    amounts -> /lam, g, s, Y (ratios of lengths and own readings) unchanged: the line is unchanged.
    Item 1's statement Y = f/f_ref is unchanged when f_ref is converted too (f_ref -> f_ref/lam), and
    changes to Y = lam*f/... when the reference's clock is kept at 1.
(g) Result C inside a round shell, as the conservation cycle gives it (R4 C1, C4) with law (T) through
    the spheres (r^2 Y f' = G M_in/C^2) and the clock step: the rods inside are unchanged, Y1 = Y0.
    A reading whose rods respond to the content outside by a factor on Y is excluded there: Y = f
    (item 1) gives Y1/Y0 = N.
(h) The chain with a reference of any energy factor: Gamma(K, x) = Gamma(K, R) * Gamma(R, x) for every
    energy factor e_R of the middle observer R (BRIDGE E5).
"""
import os
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rgr1_general_output.txt")
lines = []
results = []


def check(label, expr_true):
    ok = bool(expr_true)
    results.append(ok)
    lines.append(f"{label}: {ok}")


def is_zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


f, fK, N, g, C, G, lam, fref = sp.symbols("f f_K N g C G lambda f_ref", positive=True)
dl = sp.symbols("dl", positive=True)

# (a) the step's point amount matched in N's units
Y = f / N
s = C**2 * (1 - Y**2) / (2 * g * Y)          # its distance (T1.5 with Y = f/N)
m_s = g * s**2 / G                            # the amount read at x (T1.3)
M_s = Y * m_s                                 # its own amount, in its reference's units (T1.3)
lines.append("(a) the step's point amount matched in the units of a reference of clock value N")
check("(a1) its line Y^2 + 2 s g Y/C^2 = 1", is_zero(Y**2 + 2 * s * g * Y / C**2 - 1))
check("(a2) its own clock: 1 - 2 G M_s/(C^2 s) = Y^2", is_zero(1 - 2 * G * M_s / (C**2 * s) - Y**2))
check("(a3) its clock in A's units: N*Y = f, for every N", is_zero(N * Y - f))
check("(a4) its amount in A's units: N*M_s = f*m_s (A3.2, A3.3), for every N", is_zero(N * M_s - f * m_s))

# (b) the ruler: two passing observers at x along the force
gamma_N = N / f          # energy factor N = gamma_N * f
gamma_K = fK / f
ds_N = dl / gamma_N      # its reading of a platform step of own length dl
ds_K = dl / gamma_K
lines.append("(b) the ruler converted between the two passing observers at x")
check("(b1) the factor the step lends against its own passing observer: dl/ds_N = N/f", is_zero(dl / ds_N - N / f))
check("(b2) the conversion between the two observers' readings is the ratio of energy factors: ds_K = (N/f_K) ds_N",
      is_zero(ds_K - (N / fK) * ds_N))
lent_converted = (dl / ds_N) * (ds_N / ds_K)
check("(b3) converted in full: dl/ds_K = f_K/f, free of N", is_zero(lent_converted - fK / f))
check("(b4) d/dN of the converted factor is zero", is_zero(sp.diff(lent_converted, N)))

# (c) tensor form, every unit direction n
th, ph = sp.symbols("theta phi", real=True)
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
I3 = sp.eye(3)
hN = I3 + (N**2 / f**2 - 1) * n * n.T
J = I3 + (fK / N - 1) * n * n.T
hK = sp.simplify(J.T * hN * J)
target = I3 + (fK**2 / f**2 - 1) * n * n.T
lines.append("(c) tensor form for every unit direction n (three distance coordinates)")
check("(c1) J^T h_N J = I + (f_K^2/f^2 - 1) n n^T", all(is_zero(x) for x in (hK - target)))
check("(c2) J^T h_N J does not depend on N", all(is_zero(sp.diff(x, N)) for x in hK))
check("(c3) n^T h_N n = N^2/f^2 (the factor lent, squared, in the N-observers' grid)", is_zero((n.T * hN * n)[0] - N**2 / f**2))

# (d) FDR-5 (i) as written: the grid kept for every N
h1 = I3 + (1 / f**2 - 1) * n * n.T
diff = sp.simplify(hN - h1)
lines.append("(d) FDR-5 (i): the grid kept for every N")
check("(d1) h_N - h_1 = ((N^2 - 1)/f^2) n n^T", all(is_zero(x) for x in (diff - ((N**2 - 1) / f**2) * n * n.T)))
ratio = sp.simplify((n.T * hN * n)[0] / (n.T * h1 * n)[0])
check("(d2) along n, h_N/h_1 = N^2 = (e_N/e_1)^2, the ruler factor left unconverted, squared", is_zero(ratio - N**2))
Gam = fref / f
check("(d3) a change of units (every clock / lam, the reference's too) leaves Gamma = f_ref/f",
      is_zero((fref / lam) / (f / lam) - Gam))
check("(d4) FDR-5 (i): the place's clock / N with the reference's clock kept at 1 gives Gamma = N/f, i.e. N times A's",
      is_zero(1 / (f / N) - N * (1 / f)))

# (e) one point amount: own distance between two spheres of given areas
L, r, r1, r2 = sp.symbols("L r r_1 r_2", positive=True)
fr = sp.sqrt(1 - L / r)
lines.append("(e) one point amount, the own distance between two spheres of given areas")
integrand_kept = N / fr               # dl = (N/f) dr with the grid kept
integrand_conv = (N / fr) * (1 / N)   # with the ruler converted to A's observers' grid (ds_A = N ds_N)
check("(e1) grid kept: N times the A-value", is_zero(integrand_kept - N * (1 / fr)))
check("(e2) ruler converted: the A-value dr/f, free of N", is_zero(integrand_conv - 1 / fr))

# (f) R4's line and the change of the frame of the calculation
Yv, sv, gv = sp.symbols("Y s g_v", positive=True)
line_R4 = Yv**2 + 2 * sv * gv * Yv / C**2 - 1
lines.append("(f) the change of the frame of the calculation (f -> f/lam, amounts -> /lam; lengths and own readings unchanged)")
check("(f1) R4's line contains no clock rate and no amount in A's units: unchanged", is_zero(line_R4 - line_R4.subs({f: f / lam})))
item1 = Yv - f / fref
item1_conv = Yv - (f / lam) / (fref / lam)
item1_kept = Yv - (f / lam) / 1
check("(f2) item 1 with the reference's clock converted too: Y = f/f_ref, unchanged", is_zero(item1 - item1_conv))
check("(f3) item 1 with the reference's clock kept at 1 (f_ref = 1): a different statement unless lam = 1",
      not is_zero((item1.subs(fref, 1)) - item1_kept))

# (g) Result C inside a round shell from R4's C1 and C4 with law (T) through the spheres
rr = sp.symbols("r", positive=True)
f0 = sp.Function("f0")(rr)
Y0 = sp.Function("Y0")(rr)
Y1 = sp.Function("Y1")(rr)
Min0 = sp.symbols("M_in0", positive=True)
Nf = sp.symbols("N_shell", positive=True)
f1 = Nf * f0                                   # C1: one factor on every clock inside
flux0 = rr**2 * Y0 * sp.diff(f0, rr) - G * Min0 / C**2          # law (T) on the ball before
flux1 = rr**2 * Y1 * sp.diff(f1, rr) - G * (Nf * Min0) / C**2   # after; C4: amount inside x N
sol = sp.solve(sp.Eq(flux1.subs(sp.diff(f0, rr), G * Min0 / (C**2 * rr**2 * Y0)), 0), Y1)
lines.append("(g) Result C inside a round shell (R4 C1, C4; law (T) through the spheres; the clock step)")
check("(g1) the rods inside are unchanged: Y1 = Y0", len(sol) == 1 and is_zero(sol[0] - Y0))
g0 = C**2 * Y0 * sp.diff(f0, rr) / f0
g1 = C**2 * Y0 * sp.diff(f1, rr) / f1
check("(g2) and the holding acceleration inside is unchanged (C2): g1 = g0", is_zero(g1 - g0))
check("(g3) item 1 (Y = f) gives Y1/Y0 = N_shell: excluded there unless N_shell = 1",
      is_zero((Nf * f0) / f0 - Nf))
# (g4) the whole total as read at x (CHECK-RULERS-FDR R2b): Y is a decreasing function of q = s g/C^2 with
# (s g)^2 = G M_tot g/f; with g1 = g0 (g2) and f1 = N f0, Y1 = Y0 needs M_tot1 = N M_tot0. R4's C1 step 1
# (a thin round shell of rest amount m at R around a core of length L_c = 2 G M_c/C^2):
# sqrt(1 - L_tot/R) = sqrt(1 - L_c/R) - b, b = G m/(C^2 R) > 0, and N = sqrt(1 - L_tot/R)/sqrt(1 - L_c/R).
a_, b_, R_ = sp.symbols("a b R", positive=True)   # a = sqrt(1 - L_c/R) in (0, 1)
L_c = R_ * (1 - a_**2)
L_tot = R_ * (1 - (a_ - b_)**2)
N_sh = (a_ - b_) / a_
excess = sp.simplify(L_tot - N_sh * L_c)
check("(g4a) L_tot - N L_c is zero when the shell is empty (b = 0)", is_zero(excess.subs(b_, 0)))
d_excess = sp.simplify(sp.diff(excess, b_).subs(b_, 0))
check("(g4b) its derivative in b at b = 0 is R (2a + (1 - a^2)/a) > 0: a shell of positive amount gives L_tot != N L_c, so R2b's rods inside change",
      is_zero(d_excess - R_ * (2 * a_ + (1 - a_**2) / a_)))
check("(g4c) exactly: L_tot - N L_c = R b ((1 + a^2)/a - b), positive for every 0 < b < a (then (1 + a^2)/a - b > 1/a > 0)",
      is_zero(excess - R_ * b_ * ((1 + a_**2) / a_ - b_)))

# (h) the chain with a middle observer of any energy factor
eK, eR, ex = sp.symbols("e_K e_R e_x", positive=True)
lines.append("(h) the chain (BRIDGE E5) with a middle observer of any energy factor")
check("(h1) Gamma(K, x) = Gamma(K, R) Gamma(R, x) for every e_R", is_zero((eK / eR) * (eR / ex) - eK / ex))
check("(h2) the product does not depend on e_R", is_zero(sp.diff((eK / eR) * (eR / ex), eR)))

lines.append("")
lines.append(f"SUMMARY: {sum(results)} of {len(results)} True; all True: {all(results)}")
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
