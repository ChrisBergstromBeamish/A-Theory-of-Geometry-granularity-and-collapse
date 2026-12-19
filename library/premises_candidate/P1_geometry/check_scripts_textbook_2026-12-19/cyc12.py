# Exact arithmetic in Q(w), w = exp(2 pi i / 12), minimal polynomial x^4 - x^2 + 1.
# zeta = w^4 = exp(2 pi i / 3); i = w^3; -1 = w^6; exp(i pi / 3) = w^2.
# Written for the second check of Codex's textbook comparison of the Geometry, 19 December 2026.
from fractions import Fraction as Fr


class C:
    __slots__ = ("c",)

    def __init__(self, c):
        c = [Fr(x) for x in c]
        while len(c) < 4:
            c.append(Fr(0))
        # reduce with w^4 = w^2 - 1
        c = list(c)
        while len(c) > 4:
            top = c.pop()
            k = len(c) - 4  # top was coefficient of w^(k+4)
            c[k + 2] += top
            c[k] -= top
        self.c = tuple(c)

    @staticmethod
    def of(x):
        return x if isinstance(x, C) else C([x])

    def __add__(self, o):
        o = C.of(o)
        return C([a + b for a, b in zip(self.c, o.c)])

    __radd__ = __add__

    def __neg__(self):
        return C([-a for a in self.c])

    def __sub__(self, o):
        return self + (-C.of(o))

    def __rsub__(self, o):
        return C.of(o) - self

    def __mul__(self, o):
        o = C.of(o)
        r = [Fr(0)] * 7
        for i, a in enumerate(self.c):
            if a:
                for j, b in enumerate(o.c):
                    if b:
                        r[i + j] += a * b
        return C(r)

    __rmul__ = __mul__

    def __eq__(self, o):
        return self.c == C.of(o).c

    def __hash__(self):
        return hash(self.c)

    def conj(self):
        # w -> w^-1 = w^11 = w^3 * w^8 ... compute powers directly
        r = C([0])
        for k, a in enumerate(self.c):
            if a:
                r = r + C([a]) * WPOW[(12 - k) % 12]
        return r

    def __pow__(self, n):
        if n < 0:
            base = self.inv()
            n = -n
        else:
            base = self
        r = C([1])
        for _ in range(n):
            r = r * base
        return r

    def inv(self):
        # only used for roots of unity here: inverse = conjugate when |x| = 1
        x = self.conj()
        assert self * x == C([1]), "inv() used on a number that is not of size 1"
        return x

    def is_zero(self):
        return all(a == 0 for a in self.c)

    def __repr__(self):
        return "C(%s)" % ", ".join(str(a) for a in self.c)


W = C([0, 1])
WPOW = []
_p = C([1])
for _k in range(12):
    WPOW.append(_p)
    _p = _p * W
ZETA = WPOW[4]
I_ = WPOW[3]
ONE = C([1])
ZERO = C([0])


def mat(rows):
    return [[C.of(x) for x in r] for r in rows]


def mmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(m)), ZERO) for j in range(p)] for i in range(n)]


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def diag(*d):
    n = len(d)
    return [[C.of(d[i]) if i == j else ZERO for j in range(n)] for i in range(n)]


def dagger(A):
    return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]


def meq(A, B):
    return all(A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0])))


def scal(s, A):
    return [[C.of(s) * x for x in r] for r in A]


def det(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    r = ZERO
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in A[1:]]
        term = A[0][j] * det(minor)
        r = r + term if j % 2 == 0 else r - term
    return r


def kron(A, B):
    return [[A[i][j] * B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]


def trace(A):
    return sum((A[i][i] for i in range(len(A))), ZERO)


def minv_unitary(A):
    return dagger(A)
