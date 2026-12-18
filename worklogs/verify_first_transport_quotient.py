"""Check two transport equations against the seven rows with noncommuting labels."""

from itertools import permutations, product
from random import Random

from verify_opposite_quartic_conjugations import chain
from verify_quartic_rail_equation import inv

S3 = list(permutations(range(3)))
MUL = [[S3.index(tuple(chain(a, b))) for b in S3] for a in S3]
INV = [S3.index(tuple(inv(a))) for a in S3]


def mul(*args):
    g, x = args[0]
    for h, y in args[1:]:
        x = [MUL[a][y[k]] for a, k in zip(x, g)]
        g = [h[j] for j in g]
    return g, x


def inverse(g):
    p, x = g
    v = inv(p)
    return v, [INV[x[i]] for i in v]


def pure(g):
    return g, [0] * len(g)


def cube(g):
    return mul(g, g, g)


def check(a, c, s, r, ell, i, j):
    identity = pure(list(range(len(a[0]))))
    x = mul(s, r, s)
    b = mul(r, s, a)
    u = mul(b, inverse(c))
    R = mul(u, s)
    v = mul(x, c, c, u, u, x)
    G = mul(s, c, v, s, r, inverse(c), inverse(c), s)
    rec = mul(G, r, inverse(G)) == R

    y = mul(a, ell)
    yy = mul((y[0], [0] + y[1][1:]), y)
    other = mul(ell, yy) == mul(i, v, j)
    S = mul(s, a)
    N = mul(inverse(a), v, s)
    E = mul(N, S, inverse(c), s)
    F = mul(s, c, c, r, inverse(N))
    assert G == mul(s, c, a, inverse(F))

    original = [
        mul(ell, yy) == mul(i, a, N, s, j),
        mul(r, G, r, F) == mul(S, a),
        mul(s, c, s, S) == mul(G, F),
        mul(N, r, G, r) == mul(E, G),
        mul(s, S, E, s) == mul(s, r, F, E),
        mul(r, F, N, r) == mul(r, s, c, c),
        mul(E, s, c, s) == mul(N, S, s),
    ]
    assert other == original[0] and rec == all(original[1:])
    if a == pure(a[0]):
        assert (rec and other) == (
            cube(u) == cube(c) == identity and mul(s, u, s) == inverse(u)
        )
    return rec and other


def test(s, b, u):
    n = len(u)
    s = pure(s)
    b = pure(b)
    u = pure(u)
    r = mul(s, inverse(b), s, b, s)
    a = mul(s, r, b)
    c = mul(inverse(u), b)
    # For the label identity alone one may use any ell giving cube
    # and fixed origin. Here a ell is identity.
    ell = inverse(a)
    identity = pure(list(range(n)))
    assert check(a, c, s, r, ell, identity, identity)
    count = 0
    for y in product(range(6), repeat=n):
        if check(a, (c[0], list(y)), s, r, ell, identity, identity):
            count += 1
    return count


def actual():
    a = [6, 1, 3, 5, 0, 2, 4]
    r = [1, 0, 2, 3, 4, 5, 6]
    s = [6, 1, 2, 3, 4, 5, 0]
    j = [0, 1, 2, 4, 3, 6, 5]
    i = chain(inv(a), inv(j), a)
    rng = Random(20261218)
    data = list(map(pure, [s, r, [1, 2, 3, 4, 5, 6, 0], i, j]))

    for c in [a, [0, 4, 3, 5, 6, 2, 1], chain(r, s, a)]:
        assert check(pure(a), pure(c), *data)
        for k in range(100):
            y = [rng.randrange(6) for _ in a]
            x = [rng.randrange(6) for _ in a] if k % 2 else [0] * 7
            check((a, x), (c, y), *data)


if __name__ == "__main__":
    actual()
    assert test([3, 1, 2, 0], [1, 2, 0, 3], [3, 1, 0, 2]) == 1
    # A fixed site transposition between two singleton components
    # gives a free choice of one element of order dividing three.
    assert test([1, 0], [0, 1], [0, 1]) == 3
    print(
        "Checked 300 sets of S3 labels and both rigid and nonrigid first-transport quotients."
    )
