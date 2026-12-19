# Second check of Codex's textbook comparison of the Collapse (v0.4).
# Exact arithmetic (fractions, sympy). Run: python -I -B -X utf8 check_textbook_exact.py
from fractions import Fraction as Fr
import itertools
import sympy as sp

out = []
def say(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)

# ---------- N13a: the author's numbers of msg_46, exact ----------
say("== N13a")
before = [Fr(-1), Fr(0), Fr(1)]
after_i = [Fr("-0.56"), Fr("0.5"), Fr("0.52")]
after_ii = [Fr("-0.56"), Fr("0.5"), Fr("1.52")]
for name, aft in (("(i)", after_i), ("(ii)", after_ii)):
    ch = [a - b for a, b in zip(aft, before)]
    d1 = [aft[1] - aft[0], aft[2] - aft[1]]
    d2 = aft[2] - 2 * aft[1] + aft[0]
    say(name, "changes", [str(x) for x in ch], "successive differences", [str(x) for x in d1],
        "second difference", str(d2), "= -1.04?" , d2 == Fr("-1.04"), "= -0.04?", d2 == Fr("-0.04"))

# ---------- N22b / N22d / list C: the face condition and the deciding case ----------
say("== N22d toy and N22b deciding case")
b2 = [Fr(1, 2), Fr(1, 2)]          # |b_j|^2
q = [Fr(0), Fr(2)]
w = sum(x * y for x, y in zip(q, b2))
var = sum(p * (qq - w) ** 2 for p, qq in zip(b2, q))
say("wtotal(q,b) =", w, " readings of the two rolls:", q, " variance =", var)
p, E1, E2 = sp.symbols("p E1 E2", real=True)
Ebar = p * E1 + (1 - p) * E2
say("Ebar - E1 =", sp.factor(Ebar - E1), "; E2 - Ebar =", sp.factor(E2 - Ebar))
V = sp.factor(p * (E1 - Ebar) ** 2 + (1 - p) * (E2 - Ebar) ** 2)
say("Var = ", V, " (positive for 0<p<1 and E1 != E2)")

# exact agreement domain with a non-passing occupied mode (C1, its last case)
say("== C1: a non-passing occupied mode")
s, qp, qn = sp.symbols("s q_p q_n", real=True)   # s = share of the passing occupied mode(s), all reading q_p
wt = s * qp + (1 - s) * qn
say("face condition q_p = wtotal  <=>", sp.solve(sp.Eq(qp, wt), qn), "(for s<1): the non-passing mean must equal q_p")

# ---------- N24b: geometric survival, exact for sample p ----------
say("== N24b")
for pp in (Fr(1, 3), Fr(1, 2), Fr(1)):
    S = [(1 - pp) ** n for n in range(6)]
    pmf = [(1 - pp) ** (n - 1) * pp for n in range(1, 6)]
    say("p =", pp, "S_0..S_5 =", [str(x) for x in S], " P(N=1..5) =", [str(x) for x in pmf])
P = sp.symbols("P", positive=True)
n = sp.symbols("n", integer=True, nonnegative=True)
mean = sp.summation((1 - P) ** n, (n, 0, sp.oo))
say("sum_{n>=0} (1-p)^n =", sp.simplify(mean.args[0][0]) if isinstance(mean, sp.Piecewise) else sp.simplify(mean))

# ---------- N8b: the nine elements of H and the factors in which each differs from e ----------
say("== N8b")
for a, bb in itertools.product(range(3), range(3)):
    spin = a % 3 != 0            # Delta^a = diag(z^a, z^-a) is I exactly when 3 | a
    colour = (a + bb) % 3 != 0   # z^(a+b) I3
    elec = bb % 3 != 0           # z^b
    k = spin + colour + elec
    central = (a % 3 == 0)       # Delta^a in {I, -I} exactly when 3 | a (Delta^a has eigenvalues z^a, z^-a)
    say(f"h1^{a} h2^{bb}: spin {int(spin)} colour {int(colour)} electric {int(elec)} -> {k} factors; central in G: {central}")

# ---------- N19d (ii) and Codex's normaliser criterion ----------
say("== N19d (ii)")
z = sp.exp(2 * sp.pi * sp.I / 3)
Delta = sp.diag(z, z ** -1)
al, be = sp.symbols("alpha beta")
M = sp.Matrix([[al, be], [-sp.conjugate(be), sp.conjugate(al)]])
C = sp.simplify(M * Delta - Delta * M)
say("M*Delta - Delta*M =", C, " (zero exactly when beta = 0, since z - z^-1 =", sp.simplify(z - z ** -1), "!= 0)")
# conjugation by the antidiagonal Weyl element sends Delta to Delta^-1 = Delta^2; the colour factor forbids a = 2
W = sp.Matrix([[0, 1], [-1, 0]])
say("W^-1 Delta W == Delta^2 :", sp.simplify(W.inv() * Delta * W - Delta ** 2) == sp.zeros(2, 2))

# ---------- N3c: numbers of configurations ----------
say("== N3c")
for c_, f_ in ((2, 2), (2, 3), (3, 2), (3, 3)):
    say(f"|Choice|={c_}, |F|={f_}: one label -> at most {c_}; separate draws -> {c_ ** f_}")

# ---------- N16c (iv) and Codex's two-equal-share formula ----------
say("== N16c")
t1, t2 = sp.symbols("theta1 theta2", real=True)
A = (sp.exp(sp.I * t1) + sp.exp(sp.I * t2)) / 2
diff = sp.simplify(sp.expand(A * sp.conjugate(A)) - (1 + sp.cos(t1 - t2)) / 2)
say("|A|^2 - (1+cos(t1-t2))/2 =", sp.simplify(sp.expand_trig(sp.expand_complex(diff))))

# ---------- N6a, Codex's special case ----------
say("== N6a")
po = sp.symbols("p1:4", nonnegative=True)
wo = sp.symbols("w1:4", positive=True)
mo = (1, 0, 1)
lam = sp.symbols("lam", positive=True)
acc = [lam * m_ * w_ for m_, w_ in zip(mo, wo)]
cond = [po[i] * acc[i] / sum(po[j] * acc[j] for j in range(3)) for i in range(3)]
Z = sum(mo[j] * po[j] * wo[j] for j in range(3))
say("conditioned == m p w / Z :", [sp.simplify(cond[i] - mo[i] * po[i] * wo[i] / Z) == 0 for i in range(3)])

# ---------- N4d (spin one half probabilities) ----------
say("== N4d")
mx, my, mz, nx, ny, nz = sp.symbols("mx my mz nx ny nz", real=True)
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
rho = (sp.eye(2) + mx * sx + my * sy + mz * sz) / 2
Pp = (sp.eye(2) + nx * sx + ny * sy + nz * sz) / 2
say("Tr(rho P+) - (1 + m.n)/2 =", sp.simplify((rho * Pp).trace() - (1 + mx * nx + my * ny + mz * nz) / 2))

# ---------- B17 against the N2g toy (toy only, not load bearing) ----------
say("== B17 and the N2g toy")
hb, Om, eta = sp.symbols("hbar Omega eta", positive=True)
dE = hb * Om / 2   # two equal shares at energies hbar*w1, hbar*w2 with |w2-w1| = Omega
say("hbar*arccos(eta)/DeltaE - 2*arccos(eta)/Omega =", sp.simplify(hb * sp.acos(eta) / dE - 2 * sp.acos(eta) / Om))
tt = sp.symbols("t", real=True)
say("overlap of the toy: |cos(Omega t/2)| ; Fleming bound cos(DeltaE t/hbar) =", sp.simplify(sp.cos(dE * tt / hb)))

# ---------- B18 short time ----------
say("== B18")
E = sp.symbols("E1:4", real=True); w3 = sp.symbols("c1:4", positive=True)
Amp = sum(w3[i] * sp.exp(-sp.I * E[i] * tt / hb) for i in range(3))
S2 = sp.expand(Amp * sp.conjugate(Amp))
lim = sp.limit((sum(w3) ** 2 - S2) / tt ** 2, tt, 0)
mean_ = sum(w3[i] * E[i] for i in range(3)) / sum(w3); m2 = sum(w3[i] * E[i] ** 2 for i in range(3)) / sum(w3)
say("lim (1-S)/t^2 - Var/hbar^2 (shares summing to 1) =",
    sp.simplify(lim / sum(w3) ** 2 - (m2 - mean_ ** 2) / hb ** 2))
r_, tau_ = sp.symbols("r tau", positive=True)   # r = 1 - p, 0 < r < 1
lam_ = -sp.log(r_) / tau_
say("(1-p)^n = exp(-lambda n tau) with lambda = -ln(1-p)/tau:",
    sp.simplify(sp.powsimp(sp.expand_log(sp.exp(-lam_ * n * tau_), force=True), force=True) - r_ ** n) == 0)

# ---------- B19 two-body decay ----------
say("== B19")
Mm, m1, m2_, c = sp.symbols("M m1 m2 c", positive=True)
E1_ = (Mm ** 2 + m1 ** 2 - m2_ ** 2) / (2 * Mm) * c ** 2
E2_ = (Mm ** 2 + m2_ ** 2 - m1 ** 2) / (2 * Mm) * c ** 2
pp_ = c / (2 * Mm) * sp.sqrt((Mm ** 2 - (m1 + m2_) ** 2) * (Mm ** 2 - (m1 - m2_) ** 2))
say("E1+E2-Mc^2 =", sp.simplify(E1_ + E2_ - Mm * c ** 2))
say("E1^2 - c^2 p^2 - m1^2 c^4 =", sp.simplify(sp.expand(E1_ ** 2 - c ** 2 * pp_ ** 2 - m1 ** 2 * c ** 4)))
say("E2^2 - c^2 p^2 - m2^2 c^4 =", sp.simplify(sp.expand(E2_ ** 2 - c ** 2 * pp_ ** 2 - m2_ ** 2 * c ** 4)))

# ---------- N14b / section 7 simultaneity (special relativity) ----------
say("== N14b")
v, dx, dt = sp.symbols("v dx dt", real=True)
g = 1 / sp.sqrt(1 - v ** 2 / c ** 2)
say("dt' at dt = 0:", sp.simplify((g * (dt - v * dx / c ** 2)).subs(dt, 0)))

# ---------- B12: scattering selection rule ----------
say("== B12: <f|SQ - QS|i> = (q_i - q_f)<f|S|i>  (S, Q commuting) -> (q_f - q_i)<f|S|i> = 0 : algebraic, see the report")

# ---------- N1c / N5a / N7a with exact fractions on one example ----------
say("== N1c, N5a, N7a example")
B = {"o1": (Fr(1, 2), True), "o2": (Fr(1, 3), True), "o3": (Fr(1, 6), False), "o4": (Fr(0), True)}
Qp = sum(x for x, ok in B.values() if ok)
odds = {k: (x / Qp if ok else Fr(0)) for k, (x, ok) in B.items()}
say("Q_pass =", Qp, "odds =", {k: str(v_) for k, v_ in odds.items()}, "sum =", sum(odds.values()))

# The output is printed only; its copy in check_textbook_exact_output.txt was written with the file tool.
