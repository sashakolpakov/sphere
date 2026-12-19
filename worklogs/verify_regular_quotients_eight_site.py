"""Verify the lift words, determinants and exact native reduction in the eight-site circuit."""

from itertools import combinations, product
from random import Random

from verify_relative_involutions import (
    check_group,
    components,
    compose,
    cycles,
    inverse,
)

A0 = [1, 0, 3, 2, 5, 4, 7, 6]
Z0 = [2, 4, 0, 7, 3, 5, 1, 6]
PI0 = [4, 5, 6, 7, 0, 1, 2, 3]
RAW_RETURNS = ("x", "tyz", "w", "xzWxYtt", "yX", "TywzwZ")
SUBSTITUTIONS = {"w": "urU", "v": "rux", "t": "ruxR", "y": "ruxzuux"}
VARIABLES = "xurz"


def expand(word):
    result = ""
    for letter in word:
        term = SUBSTITUTIONS.get(letter.lower(), letter.lower())
        result += term if letter.islower() else term[::-1].swapcase()
    return result


WORDS = tuple(map(expand, RAW_RETURNS))


def evaluate(word, data):
    return compose(
        *(data[c] if c.islower() else inverse(data[c.lower()]) for c in word)
    )


def lift(roles, transports):
    m = len(transports[0])
    return [m * r + x for r, p in zip(roles, transports, strict=True) for x in p]


def lengths(p):
    return len(p) - len(list(cycles(p)))


def returns(p, base, m):
    result = []
    for orbit in cycles(base):
        start = orbit[0] * m
        images = range(start, start + m)
        for _ in orbit:
            images = [p[x] for x in images]
        ret = [x - start for x in images]
        assert sorted(ret) == list(range(m))
        result.append(ret)
    return result


def check_instance(x, u, r, z):
    data = dict(zip(VARIABLES, (x, u, r, z), strict=True))
    w, v, t, y = [evaluate(SUBSTITUTIONS[c], data) for c in "wvty"]
    m = len(x)
    one = list(range(m))
    a = lift(A0, [one] * 8)
    zz = lift(Z0, [one, one, x, y, z, w, one, t])
    pi = lift(PI0, [u, u, v, v, inverse(u), inverse(u), inverse(v), inverse(v)])
    q = compose(zz, a)
    k = compose(q, pi)
    yy = compose(q, q, inverse(zz), inverse(q))
    c = compose(inverse(zz), pi, zz)
    assert pi == inverse(pi) == compose(a, c, a, c)
    assert compose(k, k) == compose(yy, k, zz)
    assert inverse(yy) == yy
    assert compose(inverse(u), w, u) == r
    assert compose(inverse(r), t, r, inverse(x)) == u
    y0 = [3, 4, 6, 0, 1, 7, 2, 5]
    assert returns(yy, y0, m) == [one] * 4
    computed = returns(zz, Z0, m) + returns(compose(yy, zz), compose(y0, Z0), m)
    assert computed == [evaluate(word, data) for word in WORDS]
    assert sum(map(lengths, computed)) == 10 * m - sum(
        len(list(cycles(p))) for p in (yy, zz, compose(yy, zz))
    )
    if x == w == one:
        check_reduction(q, k, zz, u, y)
    return q, k, yy, zz, computed


def cyclic_reduce(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    while len(stack) > 1 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    rotations = []
    for v in (stack, [-x for x in reversed(stack)]):
        rotations.extend(tuple(v[i:] + v[:i]) for i in range(len(v)))
    return min(rotations, default=())


def check_reduction(q, k, zz, u, y):
    """Substitute the proposed free words into all rows, before imposing (7)."""
    m = len(u)
    one = [[] for _ in range(m)]
    gen = [[i + 1] for i in range(m)]
    neg = [[-i - 1] for i in range(m)]

    def at(words, perm):
        return [words[i] for i in perm]

    expected = sorted(cyclic_reduce([i + 1, u[i] + 1, -y[i] - 1]) for i in range(m))
    for d, words in (
        (q, [at(neg, y), at(gen, y), one, one, at(gen, y), at(neg, y), gen, neg]),
        (
            k,
            [
                at(gen, compose(u, u)),
                gen,
                one,
                at(neg, u),
                at(neg, inverse(u)),
                at(neg, u),
                gen,
                one,
            ],
        ),
    ):
        values = [item for word in words for item in word]
        partner = compose(inverse(zz), d)
        assert inverse(partner) == partner
        for i, j in enumerate(partner):
            assert i != j and values[j] == [-x for x in reversed(values[i])]
        assert len(values) == 8 * m
        residual = []
        for i in range(8 * m):
            row = values[i] + values[d[i]] + [-j for j in reversed(values[zz[i]])]
            reduced = cyclic_reduce(row)
            if reduced:
                residual.append(reduced)
        assert sorted(residual) == sorted(expected * 2)


def determinant(matrix):
    if not matrix:
        return 1
    return sum(
        (-1) ** j * x * determinant([row[:j] + row[j + 1 :] for row in matrix[1:]])
        for j, x in enumerate(matrix[0])
    )


def linearize(signs):
    neg, matrix = [], []
    for number, word in enumerate(WORDS, 1):
        row = [0] * 4
        multiplier = 1
        for c in word:
            i = VARIABLES.index(c.lower())
            row[i] += multiplier * (1 if c.islower() else -signs[i])
            multiplier *= signs[i]
        matrix.append(row)
        if multiplier == -1:
            neg.append(number)
    return neg, matrix


def check_minors():
    empty, matrix = linearize([1] * 4)
    assert not empty
    assert matrix == [
        [1, 0, 0, 0],
        [3, 4, 1, 2],
        [0, 0, 1, 0],
        [2, -1, -2, 0],
        [1, 3, 1, 1],
        [1, 2, 3, 1],
    ]
    assert [
        abs(determinant([r for i, r in enumerate(matrix) if i not in omit]))
        for omit in combinations(range(6), 2)
    ] == [2, 6, 1, 1, 3, 4, 1, 1, 1, 5, 5, 3, 0, 2, 2]
    table = {}
    for signs in product((1, -1), repeat=4):
        neg, matrix = linearize(signs)
        if len(neg) != 2:
            continue
        pivot = signs.index(-1)
        entries = []
        for j in range(1, 7):
            if j not in neg:
                minor = [
                    r[:pivot] + r[pivot + 1 :]
                    for i, r in enumerate(matrix, 1)
                    if i not in neg and i != j
                ]
                entries.append(abs(determinant(minor)))
        table["".join("+" if s > 0 else "-" for s in signs)] = (neg, entries)
    assert table == {
        "+-++": ([4, 5], [1, 1, 3, 2]),
        "-+-+": ([1, 3], [4, 9, 21, 1]),
        "+++-": ([5, 6], [3, 3, 3, 0]),
        "-++-": ([1, 2], [4, 1, 3, 3]),
        "+-+-": ([4, 6], [1, 1, 1, 0]),
        "++--": ([2, 3], [6, 3, 3, 3]),
    }


def check_matrix_witness():
    # Exact finite-field instance for a primitive 63rd root of unity.
    p, q = 127, 63
    mu = next(
        a
        for a in range(2, p)
        if pow(a, q, p) == 1 and all(pow(a, q // s, p) != 1 for s in (3, 7))
    )
    alpha = mu**2 * pow(mu - 1, -1, p) % p
    delta = -pow(mu * (mu - 1), -1, p) % p
    c = (alpha * delta - 1) % p

    def matrix(i):
        return alpha, pow(mu, i, p), c * pow(mu, -i, p) % p, delta

    def mul(left, right):
        a, b, c0, d = left
        e, f, g, h = right
        return (
            (a * e + b * g) % p,
            (a * f + b * h) % p,
            (c0 * e + d * g) % p,
            (c0 * f + d * h) % p,
        )

    for i in range(q):
        a, b, c0, d = matrix(i)
        assert (a * d - b * c0) % p == 1 and b
        assert mul(matrix(i + 1), matrix(i - 1)) == matrix(i)


def main():
    check_minors()
    check_matrix_witness()
    rng = Random(8412)
    for m in range(1, 12):
        one = list(range(m))
        for _ in range(12):
            x, u, r, z = (rng.sample(one, m) for _ in VARIABLES)
            check_instance(x, u, r, z)
            check_instance(one, u, one, z)
            _, _, _, _, rets = check_instance(x, one, inverse(x), z)
            p, rr, s = (
                evaluate(w, {"x": x, "z": z}) for w in ("xzxz", "xxxzxZ", "XzzXZ")
            )
            assert lengths(rets[1]) == lengths(p)
            assert lengths(rets[3]) == lengths(rr)
            assert lengths(rets[5]) == lengths(s)
            assert lengths(z) <= sum(map(lengths, (p, rr, s)))
        u = one[1:] + one[:1]
        _, _, yy, zz, ret = check_instance(one, u, one, inverse(compose(u, u)))
        assert ret == [one, one, one, inverse(u), u, one]
        assert len(list(components(yy, zz))) == 1
        # Both eight-role systems were reduced to (7) above.
        check_group(u, u)
    print(
        "Verified normalized lifts, all return minors, native words and cyclic passes."
    )


if __name__ == "__main__":
    main()
