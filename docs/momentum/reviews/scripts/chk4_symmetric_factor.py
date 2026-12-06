# CHECK-MOM, script 4: does a factor of the odds made by the curvature force S = 0?
#
# The settled odds (THEORY_COMMON 2a) carry a local factor w made by every curvature, each body's own
# included; where it depends on where all the bodies are, w is a function of the option. Its form is
# not yet derived (DERIVE-COND). Test: three bodies of equal amounts on the corners of an equilateral
# triangle, each body's own odds the cyclic two-place odds (alpha at p_a, 1 - alpha at p_(a+1)), and
# ANY positive factor w that is the same on options carried into each other by the turn of the
# triangle (one value per orbit). Then the centre's condition X_R = X0 holds for every such w (by the
# symmetry), and S is computed with every w a free symbol.
# Then the same with each body's own odds on all three corners (full support): shares a, b, c.
#
# Run: python -I -B -X utf8 chk4_symmetric_factor.py

from itertools import product
import sympy as sp

FAIL = []
LOG = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


s3 = sp.sqrt(3)
P = [sp.Matrix([1, 0]), sp.Matrix([-sp.Rational(1, 2), s3 / 2]), sp.Matrix([-sp.Rational(1, 2), -s3 / 2])]
N = 3


def wedge(u, v):
    return sp.expand(u[0] * v[1] - u[1] * v[0])


def orbit_key(o):
    # the turn of the triangle: body a at corner c  ->  body a+1 at corner c+1
    shifts = []
    for r in range(N):
        shifted = tuple((o[(a - r) % N] + r) % N for a in range(N))
        shifts.append(shifted)
    return min(shifts)


def run(own):
    # own(a, c): body a's own share at corner c (before the factor w)
    opts = list(product(range(N), repeat=N))                 # o[a] = corner of body a
    support = [o for o in opts if all(own(a, o[a]) != 0 for a in range(N))]
    keys = sorted({orbit_key(o) for o in support})
    wsym = {k: sp.Symbol(f"w_{''.join(map(str, k))}", positive=True) for k in keys}
    raw = {o: sp.Mul(*[own(a, o[a]) for a in range(N)]) * wsym[orbit_key(o)] for o in support}
    Z = sp.together(sum(raw.values()))
    P0 = {o: raw[o] / Z for o in support}
    removed = [o for o in support if len(set(o)) < N]
    rho = sp.together(sum(P0[o] for o in removed))
    xbar = [sp.simplify(sum((P0[o] * P[o[a]] for o in support), sp.zeros(2, 1))) for a in range(N)]
    m = [sp.simplify(sum((P0[o] * P[o[a]] for o in removed), sp.zeros(2, 1)) / rho) for a in range(N)]
    X0 = sp.simplify((xbar[0] + xbar[1] + xbar[2]) / 3)
    XR = sp.simplify((m[0] + m[1] + m[2]) / 3)
    check(sp.simplify(X0) == sp.zeros(2, 1), "X0 is not the centre of the triangle")
    check(sp.simplify(XR - X0) == sp.zeros(2, 1), "X_R != X0 for some symmetric factor")
    S = sp.simplify(sum(wedge(xbar[a] - X0, m[a] - X0) for a in range(N)))
    return S, wsym, rho


al = sp.Symbol("alpha", positive=True)
S2, w2, rho2 = run(lambda a, c: al if c == a else ((1 - al) if c == (a + 1) % N else 0))
S2f = sp.factor(S2)
LOG.append(f"two corners each, factor one free value per orbit {sorted(map(str, w2.values()))}: X_R = X0 for every factor; S = {S2f}")
# generic value nonzero
subs = {al: sp.Rational(1, 3)}
for i, wv in enumerate(sorted(w2.values(), key=str)):
    subs[wv] = sp.Rational(i + 2, 3)
check(sp.simplify(S2.subs(subs)) != 0, "S = 0 at a generic positive factor")
# S with the flat factor (every w = 1) equals the cyclic member's S, -(beta - alpha) sum p^p / (-k)
flat = {wv: 1 for wv in w2.values()}
S_flat = sp.simplify(S2.subs(flat))
LOG.append(f"flat factor (every w = 1): S = {sp.factor(S_flat)}; at alpha = 1/3: {sp.nsimplify(S_flat.subs(al, sp.Rational(1, 3)))}")

aa, bb, cc = sp.symbols("a b c", positive=True)
S3, w3, rho3 = run(lambda a, c: [aa, bb, cc][(c - a) % N])
num3 = sp.numer(sp.together(S3))
LOG.append(f"three corners each (positive on every option), shares a, b, c, {len(w3)} free orbit values: X_R = X0 for every factor")
subs3 = {aa: sp.Rational(1, 2), bb: sp.Rational(1, 3), cc: sp.Rational(1, 6)}
for i, wv in enumerate(sorted(w3.values(), key=str)):
    subs3[wv] = sp.Rational(i + 3, 4)
val = sp.nsimplify(sp.simplify(S3.subs(subs3)))
check(val != 0, "full support, generic factor: S = 0")
LOG.append(f"  at a, b, c = 1/2, 1/3, 1/6 and orbit values 3/4, 4/4, 5/4, ...: S = {val}")
# mirror-symmetric own odds (b = c): S = 0 for every factor? (the turn needs a handedness)
Smirror = sp.simplify(S3.subs(cc, bb))
LOG.append(f"  own odds with b = c (no handedness): S = {Smirror}")
# does S change sign as b - c changes sign, the factor held? (one handedness turns one way)
sA = sp.simplify(S3.subs(subs3))
subs3b = dict(subs3)
subs3b[bb], subs3b[cc] = subs3[cc], subs3[bb]
sB = sp.simplify(S3.subs(subs3b))
LOG.append(f"  b and c exchanged, factor held: S = {sp.nsimplify(sB)} (before: {sp.nsimplify(sA)})")

print("CHECK-MOM script 4: a symmetric factor of the odds")
for line in LOG:
    print("  " + line)
if FAIL:
    print("FAILURES:", len(FAIL))
    for f_ in FAIL:
        print("  ", f_)
else:
    print("ALL CHECKS PASS")
