"""CHECK-PAST-ZERO-4A, t2: the members of K, recomputed exactly (sympy), and the
freedom they carry.

One distance coordinate, r = x - z, labels fixed. The draft's family (lines 974-979):
  u = r + p g(r), g = expNegInvGlue (0 for r <= 0, exp(-1/r) for r > 0),
  a = exp(r) exp(u) u', sigma = a^2, V = C exp(u/2)/a, F = 1 - exp(u).
Here u is ANY function with u' > 0: the draft's family is u = r + p g.
Every check prints True when it holds. Run: python -I -B -X utf8 t2_members.py
"""
import pathlib
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
out = []


def say(*a):
    out.append(" ".join(str(x) for x in a))


r = sp.symbols("r", real=True)
C, G = sp.symbols("C G", positive=True)
u = sp.Function("u")(r)
up = sp.diff(u, r)

# (a) one coordinate, ANY u with u' > 0: share, current, density
a = sp.exp(r) * sp.exp(u) * up
V = C * sp.exp(u / 2) / a
F = 1 - sp.exp(u)
say("(a1) share 1 - a^2 V^2 / C^2 = 1 - exp(u), every u:", sp.simplify(1 - a**2 * V**2 / C**2 - F) == 0)
# in one coordinate: Q = sigma^{-1}(dF - curl/C^2) = F'/a^2 (the curl is zero), J = a
current = (a / 2) * (sp.diff(F, r) / a**2)
say("(a2) current (J/2) Q = -exp(-r)/2 for EVERY u with u' > 0:", sp.simplify(current + sp.exp(-r) / 2) == 0)
dens = C**2 * sp.diff(current, r) / (4 * sp.pi * G)
say("(a3) density C^2 div X /(4 pi G) = C^2 exp(-r)/(8 pi G) > 0:", sp.simplify(dens - C**2 * sp.exp(-r) / (8 * sp.pi * G)) == 0)
say("note (from a1 to a3, not a separate computation): the 1D freedom is the whole increasing function u on r > 0"
    " (u = r on r <= 0); the draft's u = r + p g is one curve in it")

# (b) one coordinate: the full spatial equation is empty (every F, b)
Fx, bx = sp.Function("F")(r), sp.Function("b")(r)
D11 = Fx * (sp.diff(bx, r) - sp.diff(bx, r)) - sp.diff(Fx, r) * bx + bx * sp.diff(Fx, r)
say("(b) in one coordinate defect(e)(e) = 0 for every F and b (line_HZ):", sp.simplify(D11) == 0)

# (c) diagonal family, d = 2 and d = 3: sigma = diag(a(r)^2, d(r,y,..)^2, 1), V = C sqrt(1-f)/a e_r, f' = k a
k = sp.symbols("k", real=True)
for dim in (2, 3):
    Xs = sp.symbols(f"r y1:{dim}", real=True)
    rr = Xs[0]
    A = sp.Function("a")(rr)
    f = sp.Function("f")(rr)
    dd = sp.Function("d")(*Xs)
    diag = [A**2, dd**2] + [1] * (dim - 2)
    Vd = [C * sp.sqrt(1 - f) / A] + [0] * (dim - 1)
    b = [diag[i] * Vd[i] for i in range(dim)]
    Fd = 1 - sum(diag[i] * Vd[i]**2 for i in range(dim)) / C**2
    say(f"(c1) d = {dim}: share = f:", sp.simplify(Fd - f) == 0)
    # full defect zero: b = m(r) dr, F = f(r)
    ok = True
    for i in range(dim):
        for j in range(dim):
            Dij = Fd * (sp.diff(b[j], Xs[i]) - sp.diff(b[i], Xs[j])) - sp.diff(Fd, Xs[i]) * b[j] + b[i] * sp.diff(Fd, Xs[j])
            ok = ok and sp.simplify(Dij) == 0
    say(f"(c2) d = {dim}: full spatial defect zero:", ok)
    # current (J/2) Q with Q = sigma^{-1} dF (curl zero), J = a d; then impose f' = k a
    J = A * dd
    Qv = [sp.diff(Fd, Xs[i]) / diag[i] for i in range(dim)]
    X = [sp.simplify((J / 2 * Qv[i]).subs(sp.Derivative(f, rr), k * A)) for i in range(dim)]
    say(f"(c3) d = {dim}: with f' = k a the current is (k d/2) e_r, free of a:",
        sp.simplify(X[0] - k * dd / 2) == 0 and all(sp.simplify(x) == 0 for x in X[1:]))
    divX = sum(sp.diff(X[i], Xs[i]) for i in range(dim))
    say(f"(c4) d = {dim}: div X = (k/2) d_r d:", sp.simplify(divX - k * sp.diff(dd, rr) / 2) == 0)

# (d) diagonal_common_source: a = exp(u) u' (continuedLength), f = 1 - exp(u): f' = -a (k = -1);
#     d = exp(-(r - anchor)): div X = d/2, density C^2 d/(8 pi G), free of p, z
anc = sp.symbols("anchor", real=True)
ac = sp.exp(u) * up
say("(d1) f = 1 - exp(u) has f' = -a with a = exp(u) u' (k = -1), every u:", sp.simplify(sp.diff(1 - sp.exp(u), r) + ac) == 0)
dexp = sp.exp(-(r - anc))
say("(d2) k = -1, d = exp(-(r - anchor)): div X = d/2, free of u, z:", sp.simplify(-sp.diff(dexp, r) / 2 - dexp / 2) == 0)

# (e) the draft's family: g flat at 0 (every derivative from the right tends to 0), so the
#     members agree with p = 0 in every derivative at Z
t = sp.symbols("t", positive=True)
g = sp.exp(-1 / t)
flat = all(sp.limit(sp.diff(g, t, n), t, 0, "+") == 0 for n in range(0, 7))
say("(e1) g = exp(-1/r) and its derivatives of order 0 to 6 tend to 0 as r -> 0+:", flat)
# p = 0 member: sigma = exp(4r), V = C exp(-3r/2): analytic; p > 0 members agree on r <= 0 and differ on r > 0
a0 = (sp.exp(r) * sp.exp(u) * up).subs(u, r).doit()
say("(e2) p = 0: a = exp(2r), sigma = exp(4r), V = C exp(-3r/2):",
    sp.simplify(a0 - sp.exp(2 * r)) == 0 and sp.simplify((C * sp.exp(r / 2) / a0) - C * sp.exp(-3 * r / 2)) == 0)
say("note (the identity theorem with e1, e2, not a separate computation): a member equal to the analytic p = 0 member"
    " on r < 0 and different at r > 0 is not analytic, so every p > 0 member lies outside the analytic class")

# (f) relabeling cannot hide the difference: a relabeling y -> phi(y) that keeps the label
#     source measure exp(-y) dy and fixes r <= 0 is the identity
yy = sp.symbols("y", real=True)
phi = sp.Function("phi")
sol = sp.dsolve(sp.Eq(sp.exp(-phi(yy)) * sp.diff(phi(yy), yy), sp.exp(-yy)), phi(yy))
sols = sol if isinstance(sol, list) else [sol]
ids = []
for s_ in sols:
    c1 = sp.Symbol("C1")
    rhs = s_.rhs
    cval = sp.solve(sp.Eq(rhs.subs(yy, 0), 0), c1)
    ids.append(any(sp.simplify(rhs.subs(c1, cv) - yy) == 0 for cv in cval))
say("(f1) phi' exp(-phi) = exp(-y), phi(0) = 0 gives phi = y:", any(ids))

# (f2) the invariant comparison: F as a function of the source total measured from Z.
#      N(0 -> r) is proportional to 1 - exp(-r), the same function of r in every member;
#      so F at the place where the source total from Z reaches a given value differs
#      between members. 50 digits, at the places where 1 - exp(-r) = 1/4, 1/2, 3/4.
def gl(x):
    return mp.e ** (-1 / x) if x > 0 else mp.mpf(0)


def gld(x):
    return gl(x) / x**2 if x > 0 else mp.mpf(0)


def share(pp, x):
    return 1 - mp.e ** (x + pp * gl(x))


def length(pp, x):   # the draft's lineLength at r = x
    return mp.e ** x * mp.e ** (x + pp * gl(x)) * (1 + pp * gld(x))


for frac in (mp.mpf(1) / 4, mp.mpf(1) / 2, mp.mpf(3) / 4):
    x = -mp.log(1 - frac)
    vals = [share(pp, x) for pp in (0, mp.mpf(1) / 2, 1)]
    say(f"(f2) source fraction {mp.nstr(frac, 3)} (r = {mp.nstr(x, 30)}): F for p = 0, 1/2, 1 =",
        ", ".join(mp.nstr(vv, 30) for vv in vals), "; strictly decreasing in p:", vals[0] > vals[1] > vals[2])

# (f3) the proper length of the rod between the source marks 1/4 and 3/4, per member (50 digits)
x1, x2 = -mp.log(mp.mpf(3) / 4), -mp.log(mp.mpf(1) / 4)
rods = [mp.quad(lambda s: length(pp, s), [x1, x2]) for pp in (0, mp.mpf(1) / 2, 1)]
say("(f3) rod between the source marks 1/4 and 3/4, p = 0, 1/2, 1:", ", ".join(mp.nstr(rv, 30) for rv in rods),
    "; strictly increasing in p:", rods[0] < rods[1] < rods[2])

p_ = pathlib.Path(__file__).with_name("t2_members_output.txt")
p_.write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
