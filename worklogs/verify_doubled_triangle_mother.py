"""Check free word substitutions and the two planar projections, in path order."""

from collections import Counter
from itertools import permutations, product
from random import Random


def inverse(w):
    return tuple(-i for i in w[::-1])


def reduce_word(w):
    stack = []
    for x in w:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def necklace(w):
    w = reduce_word(w)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    assert w
    return min(u[i:] + u[:i] for u in (w, inverse(w)) for i in range(len(w)))


def check_basis():
    X, Y, A, B = [(i,) for i in range(1, 5)]
    u, v, w, z = X + A, X + Y + A, inverse(B) + A, Y + A
    x = reduce_word(v + inverse(z))
    a = reduce_word(inverse(x) + u)
    assert (x, reduce_word(z + inverse(a)), a, reduce_word(a + inverse(w))) == (
        X,
        Y,
        A,
        B,
    )
    rectangles = [
        u,
        v,
        w,
        z,
        u + inverse(v),
        w + inverse(z),
        u + inverse(w),
        v + inverse(z),
        u + inverse(w) + z + inverse(v),
    ]
    actions = [(X, Y, B), ((), (), A)]
    lifts = []
    for word in [(1, -2), (1, 1, 2), (1, 2, 2)]:
        for start in range(3):
            i = start
            path = ()
            for j in word:
                if j < 0:
                    i = (i - 1) % 3
                    path += inverse(actions[-j - 1][i])
                else:
                    path += actions[j - 1][i]
                    i = (i + 1) % 3
            assert i == start
            lifts.append(path)
    assert Counter(map(necklace, lifts)) == Counter(map(necklace, rectangles))


def mul(x, y, *more):
    z = tuple(y[i] for i in x)
    return mul(z, *more) if more else z


def inv(x):
    out = [None] * len(x)
    for i, j in enumerate(x):
        out[j] = i
    return tuple(out)


def orbits(x, *more):
    rest = set(range(len(x)))
    while rest:
        todo = [rest.pop()]
        for i in todo:
            for action in (x, *more):
                j = action[i]
                if j in rest:
                    rest.remove(j)
                    todo.append(j)
        yield todo


def count(*actions):
    return sum(1 for _ in orbits(*actions))


def binary_rank(a, c):
    pivots = {}
    n = len(c)
    for path in [(1, -2), (1, 1, 2), (1, 2, 2)]:
        pending = set(range(n))
        while pending:
            x = pending.pop()
            i = x
            row = 0
            while True:
                pending.discard(i)
                for step in path:
                    if step == -2:
                        i = inv(c)[i]
                    row ^= 1 << (i + (abs(step) - 1) * n)
                    if step > 0:
                        i = (a if step == 1 else c)[i]
                if i == x:
                    break
            while row:
                j = row.bit_length()
                if j not in pivots:
                    pivots[j] = row
                    break
                row ^= pivots[j]
    return len(pivots)


def check_pair(a, c):
    n = len(c)
    P, Q = mul(a, a, c), mul(a, c, c)
    R, S = mul(c, a, a), mul(c, c, a)
    o, other = count(P, Q), count(R, S)
    r = count(P) + count(Q) + count(mul(P, inv(Q)))
    rank = binary_rank(a, c)
    assert rank <= r - o - other + 1
    assert r <= n + 2 * min(o, other)
    if rank == n + 1:
        assert o == other and r == n + 2 * o
    return rank == n + 1


def check_blocks(F, *X):
    if count(F, *X) != 1:
        return False
    p = len(F)
    identity = tuple(range(p))

    def lift(data):
        return tuple(
            ((i + 1) % 3) * p + j for i, block in enumerate(data) for j in block
        )

    a = lift((X[0], X[1], mul(X[2], F)))
    c = lift((identity, identity, F))
    good = check_pair(a, c)
    P, Q = mul(a, a, c), mul(a, c, c)
    f = count(F)
    G = b = 0
    h = 0
    Y = X + (mul(F, X[0], inv(F)),)
    for i in range(3):
        L = Y[i], mul(Y[i + 1], F)
        R = mul(Y[i], F), mul(inv(F), Y[i + 1], F)
        Z = mul(*L)
        assert Z == mul(*R) == tuple(P[i * p + j] - i * p for j in range(p))
        assert mul(inv(L[0]), R[0]) == F
        t = count(F, X[i])
        h += t
        G += p + 2 * t - f - count(X[i]) - count(mul(X[i], F))
        if good:
            for u, v in (L, R):
                assert count(u) + count(v) + count(Z) == p + 2 * count(u, v)
    b = 2 * f + 1 - h
    assert G >= 0 and G % 2 == 0 and b >= 0
    if good:
        assert 2 * b + G == 2 + f + count(P) - 2 * count(P, Q)
    return good


def main():
    check_basis()
    rng = Random(621)
    checks = 0
    passes = 0
    for n in range(1, 13):
        for _ in range(35):
            a, c = [tuple(rng.sample(range(n), n)) for _ in range(2)]
            if count(a, c) == 1:
                check_pair(a, c)
                checks += 1
    for p in range(1, 9):
        if p <= 3:
            data = product(permutations(range(p)), repeat=4)
        else:
            data = (
                [tuple(rng.sample(range(p), p)) for _ in range(4)] for _ in range(50)
            )
        for args in data:
            passes += check_blocks(*args)
            checks += 1
        pure = tuple(range(p))
        full = pure[1:] + pure[:1]
        assert check_blocks(full, pure, pure, pure)
    print(
        f"Basis and {checks} action checks, including {passes} transitive binary passes in the projected sample."
    )


if __name__ == "__main__":
    main()
