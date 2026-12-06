# toy_recompute.py: list (a) a6 of docs\attr-exclusion\SPEC.md: the six toy calculations recomputed
# (BUILD-attr-exclusion, 6 December 2026). Each illustrates a general result of the page and carries
# nothing; none is load bearing. Exact arithmetic where possible (sympy); the channel in 60-digit
# arithmetic (mpmath, mp.dps = 60). Output: ..\reviews\TOY_RECOMPUTE.txt.
# Run: python -I -B -X utf8 toy_recompute.py
import os
import sympy as sp
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "reviews", "TOY_RECOMPUTE.txt")
LINES = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


I = sp.I
half = sp.Rational(1, 2)


def spin_mats(j):
    """Spin-j generators (J_x, J_y, J_z) in the basis m = j, j-1, ..., -j (exact)."""
    d = int(2 * j + 1)
    ms = [j - k for k in range(d)]
    Jz = sp.diag(*ms)
    Jp = sp.zeros(d, d)
    for k in range(1, d):
        m = ms[k]
        Jp[k - 1, k] = sp.sqrt(j * (j + 1) - m * (m + 1))
    Jm = Jp.T
    return ((Jp + Jm) / 2, (Jp - Jm) / (2 * I), Jz)


def kron(a, b):
    return sp.kronecker_product(a, b)


def swap(d):
    P = sp.zeros(d * d, d * d)
    for a in range(d):
        for b in range(d):
            P[b * d + a, a * d + b] = 1
    return P


# T1 (3.2): a = b on the doublet; the two candidates a(x)a +/- a(x)a; value at c = z = (1, 0)
say("T1  3.2: the doublet with a = b")
a = sp.Matrix([1, 0])
plus = kron(a, a) + kron(a, a)
minus = kron(a, a) - kron(a, a)
say("   positive candidate at c = z = (1,0):", plus[0], "  negative candidate:", list(minus))
Jx, Jy, Jz = spin_mats(half)
cas = Jx ** 2 + Jy ** 2 + Jz ** 2
lap1 = 4 * cas  # -Delta_K = 4 sum J_a^2 on the round unit S3: eigenvalue 3 on the doublet
say("   one-slot internal eigenvalue 4j(j+1) at j = 1/2:", sp.simplify(lap1[0, 0]),
    "  sum over the two slots on both candidates:", 2 * sp.simplify(lap1[0, 0]))

# T2 (3.3): one s and one p family about a third centre: W = (V0 + V1) (x) V_1/2
say("T2  3.3: one s and one p orbital family about a third centre")
Lx, Ly, Lz = spin_mats(1)
Z1 = sp.zeros(1, 1)
orb = [sp.diag(Z1, M) for M in (Lx, Ly, Lz)]          # V0 (+) V1, dimension 4
spn = spin_mats(half)
W = [kron(orb[k], sp.eye(2)) + kron(sp.eye(4), spn[k]) for k in range(3)]   # dimension 8
dW = 8
tot = [kron(W[k], sp.eye(dW)) + kron(sp.eye(dW), W[k]) for k in range(3)]
cas2 = sum((t ** 2 for t in tot), sp.zeros(dW * dW, dW * dW))
inv = cas2.nullspace()
P = swap(dW)
neg = pos = 0
basis = sp.Matrix.hstack(*inv)
sym_proj = (sp.eye(dW * dW) + P) / 2
asym_proj = (sp.eye(dW * dW) - P) / 2
pos = (sym_proj * basis).rank()
neg = (asym_proj * basis).rank()
say("   invariant pair waves:", len(inv), "  positive full exchange:", pos, "  negative full exchange:", neg)

# T3 (3.5): latitude pi/3, holonomies of n = 1, 2, 3
say("T3  3.5: the doublet at latitude pi/3")
th = sp.pi / 3
loop = sp.simplify((1 - sp.cos(th)) / 2 * 2 * sp.pi)
say("   loop integral of a_N:", loop)
for n in (1, 2, 3):
    say("   n =", n, " holonomy exp(-i n loop):", sp.simplify(sp.exp(-I * n * loop)))

# T4 (3.8): the doublet pair's four rows
say("T4  3.8: the doublet pair, four internal pair waves (units of s, J = (sigma(x)1 + 1(x)sigma)/2)")
sig = [2 * m for m in spn]
Jt = [(kron(s, sp.eye(2)) + kron(sp.eye(2), s)) / 2 for s in sig]
J2 = sum((t * t for t in Jt), sp.zeros(4, 4))
up, dn = sp.Matrix([1, 0]), sp.Matrix([0, 1])
rows = [("normalized determinant", (kron(up, dn) - kron(dn, up)) / sp.sqrt(2)),
        ("(|+-> + |-+>)/sqrt 2", (kron(up, dn) + kron(dn, up)) / sp.sqrt(2)),
        ("|+->", kron(up, dn)),
        ("u (x) u, u = |+>", kron(up, up))]
for name, v in rows:
    mean = [sp.simplify((v.H * t * v)[0]) for t in Jt]
    norm = sp.sqrt(sum(sp.Abs(x) ** 2 for x in mean))
    sq = sp.simplify((v.H * J2 * v)[0])
    say("   %-26s |<J>| = %s   <J^2> = %s" % (name, sp.simplify(norm), sq))
P4 = swap(2)
for name, v in rows:
    pp = sp.simplify((((sp.eye(4) + P4) / 2) * v).norm() ** 2)
    pm = sp.simplify((((sp.eye(4) - P4) / 2) * v).norm() ** 2)
    say("   %-26s squared share in the + sector %s, in the - sector %s" % (name, pp, pm))

# T5 (3.9): the two-port shares p_LR = (1 - eta |s|^2)/2
say("T5  3.9: the two-port shares")
for s_ in (sp.Integer(1), sp.Rational(3, 5), sp.Integer(0)):
    say("   |s| = %s:  eta = -1: %s   eta = +1: %s" % (s_, (1 + s_ ** 2) / 2, (1 - s_ ** 2) / 2))

# T6 (3.7): ten patterns in the published channel (D = 1), s = omega0 = C = 1, two modes per index
say("T6  3.7: ten patterns in the published channel, units s = omega0 = C = 1, 60-digit arithmetic")
mp.mp.dps = 60


def om(n, L):
    return mp.sqrt(1 + (2 * mp.pi * n / L) ** 2)


def Eminus(L):
    return 2 * om(0, L) + 4 * om(1, L) + 4 * om(2, L)


def force(L):
    return 4 * (2 * mp.pi) ** 2 / (L ** 3 * om(1, L)) + 4 * (4 * mp.pi) ** 2 / (L ** 3 * om(2, L))


for L in (40, 20, 10, 5):
    say("   L = %-3d E_- = %s   E_+ = 10" % (L, mp.nstr(Eminus(mp.mpf(L)), 30)))
num = -mp.diff(Eminus, mp.mpf(10))
say("   -dE_-/dL at L = 10: formula %s ; numerical derivative %s" % (mp.nstr(force(mp.mpf(10)), 30),
                                                                   mp.nstr(num, 30)))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")
