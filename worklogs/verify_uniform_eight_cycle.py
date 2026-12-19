"""Check the eight-cycle mother, including substitutions in the free group."""

from itertools import permutations

from verify_two_block_return_endomorphism import (
    cycles,
    eliminate,
    inv,
    mul,
    perm,
    reduce_word,
    two_blocks,
)


def transitive(*gens):
    orbit = [0]
    seen = {0}
    for i in orbit:
        for g in gens:
            if g[i] not in seen:
                seen.add(g[i])
                orbit.append(g[i])
    return len(orbit) == len(gens[0])


def inverse(w):
    return [-x for x in w[::-1]]


def cyclic(w):
    w = reduce_word(w)
    return min((w[j:] + w[:j] for j in range(len(w))), default=[])


def numerical(p, R, S):
    h = inv(p)
    return mul(h, R, p), mul(p, p, S, h, h), mul(p, S, R)


def lift(u, v, t):
    m = len(t)
    y = (
        tuple(u)
        + tuple(3 * m + i for i in t)
        + tuple(2 * m + i for i in v)
        + tuple(m + i for i in inv(t))
    )
    z = tuple((i + m) % (4 * m) for i in range(4 * m))
    return y, z


def verify(p, R, S, *, passed=False):
    m = len(p)
    h = inv(p)
    u, v, t = numerical(p, R, S)
    assert mul(p, t, p) == mul(v, p, p, p, u)
    r = mul(p, u, h)
    f = mul(h, v, p)
    assert (r, mul(h, f, p)) == (R, S)
    assert mul(f, p, r) == t
    y, z = lift(u, v, t)
    b = (
        tuple(2 * m + i for i in p)
        + tuple(m + i for i in r)
        + h
        + tuple(3 * m + i for i in f)
    )
    k = mul(b, z)
    assert mul(b, b) == perm(4 * m)
    assert mul(k, k) == mul(y, k, z)
    assert mul(k, b, inv(k)) == y
    assert transitive(y, z) == transitive(u, v, t)
    score = cycles(u) + cycles(v) + cycles(mul(u, t)) + cycles(mul(inv(t), v))
    assert cycles(y) + cycles(z) + cycles(mul(y, z)) == score + 2 * m
    one = perm(4 * m)
    s = two_blocks(one, inv(z), True)
    a = mul(two_blocks(one, b), inv(s))
    assert mul(*([s] * 8)) == perm(8 * m) and cycles(s) == m
    assert mul(a, a, two_blocks(one, b), inv(a), inv(a)) == two_blocks(one, y)
    # Evaluate the 4m native relations as words on the m retained letters.
    g = (
        [[1 + i] for i in range(m)]
        + [[-1 - h[i], 1 + h[r[i]]] for i in range(m)]
        + [[-1 - h[i]] for i in range(m)]
        + [[1 + i, -1 - f[i]] for i in range(m)]
    )
    words = [
        [1 + i, 1 + p[i], 1 + p[p[i]], -1 - t[p[u[i]]], -1 - u[i]] for i in range(m)
    ]
    for i in range(m):
        word = [1 + i, 1 + p[i], -1 - p[S[i]], -1 - h[R[i]], 1 + h[i]]
        assert cyclic(word) == cyclic(words[h[i]])
    for i in range(4 * m):
        w = g[z[i]] + g[z[k[i]]] + inverse(g[z[z[i]]])
        role, j = divmod(z[i], m)
        expected = {0: words[h[j]], 2: inverse(words[h[h[j]]])}.get(role, [])
        assert cyclic(w) == cyclic(expected)
    if passed:
        assert score == 2 * m + 2 and transitive(y, z)
        eliminate(words, m)
        eliminate([[1 + i, 1 + k[i], -1 - z[i]] for i in range(4 * m)], 4 * m)
    return b


def involutions(names):
    if not names:
        yield []
        return
    i, *rest = names
    yield from involutions(rest)
    for j in rest:
        for pairs in involutions([k for k in rest if k != j]):
            yield [(i, j)] + pairs


def forced_roles():
    # Independently recover solutions from the coefficient equation on eight
    # sites, including numerical solutions failing the binary test.
    m = 2
    ident = perm(m)
    swap = perm(m, (0, 1))
    for u, v, t in [(ident, swap, ident), (swap, swap, swap), (swap, ident, swap)]:
        y, z = lift(u, v, t)
        raw = set()
        for pairs in involutions(list(range(4 * m))):
            b = perm(4 * m, *pairs)
            k = mul(b, z)
            if mul(k, k) != mul(y, k, z):
                continue
            low = [(1 ^ (k[i] // m) ^ (i // m)) & 1 for i in range(4 * m)]
            high = [(k[i] // (2 * m)) ^ (i // (2 * m)) for i in range(4 * m)]
            for error in [low, high]:
                assert all(error[i] ^ error[k[i]] == error[z[i]] for i in range(4 * m))
                if any(error):
                    break
            else:
                raw.add(b)
        expected = set()
        for p in [ident, swap]:
            h = inv(p)
            if mul(p, t, p) == mul(v, p, p, p, u):
                expected.add(verify(p, mul(p, u, h), mul(h, h, v, p, p)))
        assert raw == expected


def check():
    forced_roles()
    for m in range(1, 5):
        pool = [perm(m, *pairs) for pairs in involutions(list(range(m)))]
        for p in permutations(range(m)):
            for R in pool:
                for S in pool:
                    verify(p, R, S)
    m = 12
    t = perm(m, tuple(range(7)), (7, 8), (9, 10, 11))
    v = perm(m, (0, 8), (7, 10))
    for b in [perm(m, (6, 11), (8, 9)), perm(m, (5, 9), (6, 7))]:
        p = mul(b, t)
        h = inv(p)
        S = mul(h, h, v, p, p)
        assert numerical(p, perm(m), S) == (perm(m), v, t)
        verify(p, perm(m), S, passed=True)
    print("Eight-cycle actions, binary forcing and free-word substitutions verified.")


if __name__ == "__main__":
    check()
