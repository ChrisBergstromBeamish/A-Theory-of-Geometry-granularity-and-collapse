"""K: the change of readings of (L) at one event, in every direction (DERIVE-SR-AT-PLACE, section 3, steps K0 to K6).

Exact symbolic algebra (sympy). kappa is the constant of (L); C is not used until kappa = 1/C^2 is
substituted. Every identity is checked as an identity of rational functions after the relation
g^2 (1 - kappa |V|^2) = 1 of each square root is used (no rounding anywhere).
Run: python -I -B -X utf8 k_kinematics.py
"""
import random
import sympy as sp

kap = sp.symbols('kappa', positive=True)
v1, v2, v3, w1, w2, w3, x1, x2, x3, t = sp.symbols('v1 v2 v3 w1 w2 w3 x1 x2 x3 t', real=True)
gV, gw = sp.symbols('gV gw', positive=True)   # gV = 1/sqrt(1 - kap|V|^2), gw = 1/sqrt(1 - kap|w|^2)
V = sp.Matrix([v1, v2, v3])
W = sp.Matrix([w1, w2, w3])
X = sp.Matrix([x1, x2, x3])


def dot(a, b):
    return sp.expand((a.T * b)[0])


VV, WW, VW = dot(V, V), dot(W, W), dot(V, W)
REL = [(gV, 1 / (1 - kap * VV)), (gw, 1 / (1 - kap * WW))]
results = []


def zero_mod(expr, rels=REL):
    """True when expr is identically zero once each symbol s of rels is reduced by s^2 = q."""
    num = sp.expand(sp.numer(sp.together(expr)))
    for s, q in rels:
        if not num.has(s):
            continue
        P = sp.Poly(num, s)
        new = sum(c * s ** (k % 2) * q ** (k // 2) for (k,), c in P.terms())
        num = sp.expand(sp.numer(sp.together(new)))
    return sp.expand(num) == 0


def check(name, ok):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name)


# K0. (L) along the line, as the page prints it: M(v) = [[A, -vA], [D, E]], with A = 1/sqrt(1 - kap v^2),
# D = -kap v A (the page), E = A (SR-L2, SR-L3: reciprocity is a result).  Acting on (x, t).
v = sp.symbols('v', real=True)
A = 1 / sp.sqrt(1 - kap * v ** 2)
M = sp.Matrix([[A, -v * A], [-kap * v * A, A]])
check('K0a det M(v) = 1', sp.simplify(M.det() - 1) == 0)
check('K0b M(v) M(-v) = identity (each frame reads the other at the opposite velocity)',
      sp.simplify(M * M.subs(v, -v) - sp.eye(2)) == sp.zeros(2))
u_ = sp.symbols('u', real=True)
Mu = M.subs(v, u_)
prod = sp.simplify(M * Mu)
comp = sp.simplify(-prod[0, 1] / prod[0, 0])
check('K0c two changes in a row are one change, at the velocity (u + v)/(1 + kap u v)',
      sp.simplify(comp - (u_ + v) / (1 + kap * u_ * v)) == 0 and sp.simplify(prod[0, 0] - prod[1, 1]) == 0)

# K1. The moving clock and the moving ruler (SA-5's first two formulas), from M(v).
# A clock at rest in S' sits at x = v t in S; its reading t' = D x + E t.
tprime = (M * sp.Matrix([v * t, t]))[1]
check("K1a moving clock: dtau'/dt = sqrt(1 - kap v^2)", sp.simplify(tprime / t - sp.sqrt(1 - kap * v ** 2)) == 0)
# A rod at rest in S' from x' = 0 to x' = l0, read in S at one moment t of S: x' = A (x - v t).
l0, xa, xb = sp.symbols('l0 xa xb', real=True)
sol_a = sp.solve(sp.Eq(A * (xa - v * t), 0), xa)[0]
sol_b = sp.solve(sp.Eq(A * (xb - v * t), l0), xb)[0]
check('K1b moving ruler: l = l0 sqrt(1 - kap v^2)', sp.simplify((sol_b - sol_a) - l0 * sp.sqrt(1 - kap * v ** 2)) == 0)

# K2. Every direction: (L) along the line of V and the sideways rulers unchanged (SA-5's math; DERIVE_SR1 2.9).
# t' = gV (t - kap V.x);  x' = x + ((gV - 1)/|V|^2)(V.x) V - gV V t.   Note (gV - 1)/|V|^2 = kap gV^2/(1 + gV).
check('K2a (gV - 1)/|V|^2 = kap gV^2/(1 + gV) on gV^2 (1 - kap|V|^2) = 1',
      zero_mod((gV - 1) / VV - kap * gV ** 2 / (1 + gV)))
coef = kap * gV ** 2 / (1 + gV)
# A body moving at w in S: x = w t.  Read in S': w' = x'/t'.
xp = W * t + coef * dot(V, W * t) * V - gV * V * t
tp = gV * (t - kap * dot(V, W * t))
wprime = sp.simplify(xp / tp)
# The Lean's boostVel (CircumstancesCounterexamples.lean): N(w)/(gV (1 - kap V.w)), N(w) = w + coef (V.w) V - gV V.
Nw = W + coef * VW * V - gV * V
boostVel = Nw / (gV * (1 - kap * VW))
check("K2b the velocity read in S' is the Lean's boostVel (every direction)",
      all(zero_mod(wprime[i] - boostVel[i]) for i in range(3)))

# K3. gamma of the velocity read in S': 1 - kap|w'|^2 = (1 - kap|V|^2)(1 - kap|w|^2)/(1 - kap V.w)^2,
# so gamma(w') = gV gw (1 - kap V.w) (1 - kap V.w > 0 for speeds below 1/sqrt(kap): Cauchy-Schwarz, boost_denom_pos).
lhs = 1 - kap * dot(boostVel, boostVel)
rhs = (1 - kap * VV) * (1 - kap * WW) / (1 - kap * VW) ** 2
check('K3 1 - kap|w\'|^2 = (1 - kap|V|^2)(1 - kap|w|^2)/(1 - kap V.w)^2', zero_mod(lhs - rhs))

# K3b. The four-velocity is carried linearly (per body): gamma(w') = gV (gw - kap V.(gw w)),
# gamma(w') w' = gw N(w)  (linear in (gw, gw w)).  This is what makes every balance of N bodies kept in
# one frame kept in every frame when energy and momentum are multiples of (gamma, gamma w).
gwp = gV * gw * (1 - kap * VW)
check('K3b gamma(w\') = gV (gw - kap V.(gw w))', zero_mod(gwp - gV * (gw - kap * gw * VW)))
check("K3c gamma(w') w' = gw N(w), N linear", all(zero_mod(gwp * boostVel[i] - gw * Nw[i]) for i in range(3)))

# K4. The step used by the energy function (section 4): b(+-w) + V = +-Y/(1 -+ kap V.w),
# Y = (w - (kap gV/(1 + gV))(V.w) V)/gV, linear in w; Y = 0 only for w = 0.
Y = (W - (kap * gV / (1 + gV)) * VW * V) / gV
bplus = boostVel
bminus = boostVel.subs({w1: -w1, w2: -w2, w3: -w3}, simultaneous=True)
check('K4a b(w) + V = Y/(1 - kap V.w)', all(zero_mod(bplus[i] + V[i] - Y[i] / (1 - kap * VW)) for i in range(3)))
check('K4b b(-w) + V = -Y/(1 + kap V.w)', all(zero_mod(bminus[i] + V[i] + Y[i] / (1 + kap * VW)) for i in range(3)))
# Y along V is (1/gV^2) times w's part along V, across V it is (1/gV) times w's part across V: both factors > 0.
check('K4c V.Y = (V.w)/gV^2 (so Y = 0 exactly when w = 0)', zero_mod(dot(V, Y) - VW / gV ** 2))
# The lump at rest in S is read at -V in S': boostVel(V, 0) = -V.
check('K4d a body at rest in S is read at -V', all(zero_mod(boostVel.subs({w1: 0, w2: 0, w3: 0})[i] + V[i]) for i in range(3)))

# K5. Every two velocities below 1/sqrt(kap) are read as opposite in one frame: the frame moving at
# Vc = (g1 u1 + g2 u2)/(g1 + g2).  Proof in words: the four-velocities U1, U2 are carried linearly (K3b);
# in the frame of U1 + U2 their space parts add to zero and their Minkowski norms are equal, so their
# time parts are equal and the velocities are opposite.  Exact rational check on random cases.
def bvel_num(kv, Vn, wn):
    VVn = sum(a * a for a in Vn)
    VWn = sum(a * b for a, b in zip(Vn, wn))
    g = 1 / sp.sqrt(1 - kv * VVn)
    c = kv * g ** 2 / (1 + g)
    N = [wn[i] + c * VWn * Vn[i] - g * Vn[i] for i in range(3)]
    return [sp.nsimplify(N[i] / (g * (1 - kv * VWn))) for i in range(3)]


random.seed(20261207)
ok5 = True
for _ in range(12):
    # velocities with rational gamma: speed 3/5 (gamma 5/4), 5/13 (13/12), 8/17 (17/15), 7/25 (25/24)
    speeds = [(sp.Rational(3, 5), sp.Rational(5, 4)), (sp.Rational(5, 13), sp.Rational(13, 12)),
              (sp.Rational(8, 17), sp.Rational(17, 15)), (sp.Rational(7, 25), sp.Rational(25, 24))]
    dirs = [(sp.Rational(2, 3), sp.Rational(1, 3), sp.Rational(2, 3)), (sp.Rational(1, 3), -sp.Rational(2, 3), sp.Rational(2, 3)),
            (sp.Rational(-2, 7), sp.Rational(3, 7), sp.Rational(6, 7)), (sp.Rational(6, 7), sp.Rational(-2, 7), sp.Rational(-3, 7)),
            (1, 0, 0), (0, sp.Rational(3, 5), sp.Rational(-4, 5))]
    s1, g1 = random.choice(speeds)
    s2, g2 = random.choice(speeds)
    d1, d2 = random.choice(dirs), random.choice(dirs)
    u1 = [s1 * c for c in d1]
    u2 = [s2 * c for c in d2]
    Vc = [(g1 * u1[i] + g2 * u2[i]) / (g1 + g2) for i in range(3)]
    a = bvel_num(1, Vc, u1)
    b = bvel_num(1, Vc, u2)
    ok5 = ok5 and all(sp.simplify(a[i] + b[i]) == 0 for i in range(3))
check('K5 every two velocities are opposite in the frame of (g1 u1 + g2 u2)/(g1 + g2) (exact, 12 random cases, kap = 1)', ok5)

# K6. kap = 0 (the case (L)'s clauses L-1 to L-5 leave open beside kap > 0): no clock or ruler changes.
check('K6 kap = 0: dtau\'/dt = 1 and l = l0', sp.simplify(sp.sqrt(1 - kap * v ** 2).subs(kap, 0) - 1) == 0)

print()
print('K: %d checks, %d pass' % (len(results), sum(ok for _, ok in results)))
