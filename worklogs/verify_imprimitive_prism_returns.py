"""Check free reductions and full lifts in the order-five prism argument."""

from itertools import combinations, product
from random import Random


def inverse_word(word):
    return tuple(-x for x in reversed(word))


def reduced(*words):
    out = []
    for word in words:
        for x in word:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return tuple(out)


def cyclic(word):
    w = reduced(word)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min(
        (u[i:] + u[:i] for u in (w, inverse_word(w)) for i in range(len(u))),
        default=(),
    )


def mul(*factors):
    out = factors[-1]
    for f in reversed(factors[:-1]):
        out = tuple(f[x] for x in out)
    return out


def inv(p):
    out = [None] * len(p)
    for i, j in enumerate(p):
        assert out[j] is None
        out[j] = i
    assert None not in out
    return tuple(out)


def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        row = []
        j = i
        while j not in seen:
            seen.add(j)
            row.append(j)
            j = p[j]
        assert j == i
        yield row


def lengths(p):
    return sorted(map(len, cycles(p)))


def transitive(*moves):
    todo = [0]
    seen = {0}
    for x in todo:
        for g in moves:
            if g[x] not in seen:
                seen.add(g[x])
                todo.append(g[x])
    return len(todo) == len(moves[0])


T = (1, 2, 3, 4, 0)
K = (0, 2, 4, 3, 1)
J = (0, 4, 2, 1, 3)


def five_words():
    p, q = mul(inv(K), inv(T), K), mul(inv(J), T, J)
    assert p == (2, 4, 3, 1, 0)
    assert q == (3, 0, 4, 2, 1) == mul(T, p)
    u, m = (1,), (2,)
    a, b = u + m, u * 3 + m * 2
    c = reduced(u, u, m, inverse_word(u))
    e = reduced(inverse_word(u), c)
    assert reduced(c, inverse_word(e)) == u
    assert reduced(inverse_word(u) * 2, c, u) == m
    f = reduced(c, inverse_word(e), c)
    s = [(), u, e, c, f]
    t = [(), reduced(inverse_word(f), u), (), e, reduced(inverse_word(e), c)]
    for i in range(5):
        assert reduced(inverse_word(s[i]), s[p[i]]) == reduced(
            inverse_word(t[i]), t[q[i]]
        )
    for row in cycles(inv(J)):
        assert reduced(*(t[i] for i in row)) == ()
    by_origin = {row[0]: reduced(*(s[i] for i in row)) for row in cycles(inv(K))}
    assert by_origin == {
        0: (),
        1: reduced(u, b, inverse_word(u)),
        3: reduced(u, a, inverse_word(u)),
    }
    return s, t


def evaluate(word, gens):
    out = tuple(range(len(gens[0])))
    for x in word:
        f = gens[abs(x) - 1]
        out = mul(out, f if x > 0 else inv(f))
    return out


def lift(blocks, labels):
    m = len(labels[0])
    return tuple(m * blocks[i] + j for i, row in enumerate(labels) for j in row)


def five_lift(u, m):
    assert transitive(u, m)
    d = len(u)
    one = tuple(range(d))
    s, t = five_words()
    tt = lift(T, [one] * 5)
    kk, jj = (
        lift(p, [evaluate(row, (u, m)) for row in words])
        for p, words in [(K, s), (J, t)]
    )
    assert transitive(tt, kk, jj)
    assert mul(tt, inv(kk), inv(tt), kk) == mul(inv(jj), tt, jj)
    assert lengths(tt) == [5] * d
    assert lengths(jj) == [1] * (2 * d) + [3] * d
    a, b = mul(u, m), mul(u, u, u, m, m)
    assert lengths(kk) == sorted([1] * d + lengths(a) + [3 * x for x in lengths(b)])


def two_words():
    # Positive symbols 1,2,3,4 for a,x,s,y in the final basis.
    # First "a" before inversion is -1 in these coordinates.
    a, x, s, y = (-1,), (2,), (3,), (4,)
    r = s + y
    z = [inverse_word(a), s + a, x + a]
    ell = r + z[2]
    d = reduced(z[1], z[2], inverse_word(ell))
    assert reduced(inverse_word(d), z[1]) == r
    # Traverse the two returns rightmost first in three layers.
    words = []
    for w, i in product(((1, 1, -2), (2, 2, -1)), range(3)):
        j, value = i, ()
        for role in reversed(w):
            step = 1 if abs(role) == 1 else -1
            labels = [(), (), ell] if abs(role) == 1 else z
            if role < 0:
                j = (j - step) % 3
                factor = inverse_word(labels[j])
            else:
                factor = labels[j]
                j = (j + step) % 3
            value = reduced(factor, value)
        assert j == i
        words.append(cyclic(value))
    target = [cyclic(pre + (j,)) for pre, j in product(((), y), (1, 2, 3))]
    assert sorted(words) == sorted(target)
    return z, ell


def two_lift(gens):
    z, ell = two_words()
    m = len(gens[0])
    one = tuple(range(m))
    x = lift((1, 2, 0), [one, one, evaluate(ell, gens)])
    y = lift((2, 0, 1), [evaluate(row, gens) for row in z])
    u = x + tuple(3 * m + j for j in y)
    a = tuple((i + 3 * m) % (6 * m) for i in range(6 * m))
    mat = mul(inv(u), a)
    b = mul(u, u, u, mat, mat)
    assert lengths(a) == [2] * (3 * m)
    expected = [j for t in gens[:3] for f in (t, mul(gens[3], t)) for j in lengths(f)]
    assert lengths(b) == sorted(expected)
    five_lift(u, mat)


# Quaternion symbols 1, 2, 3, 4 for 1, i, j, k, respectively.
V = (1, -1, 2, -2, 3, -3, 4, -4)


def rot(e):
    return e if abs(e) == 1 else (1 if e > 0 else -1) * (2 + (abs(e) - 1) % 3)


def quaternion(x, y):
    if x < 0:
        return -quaternion(-x, y)
    if y < 0:
        return -quaternion(x, -y)
    if x == 1 or y == 1:
        return x * y
    if x == y:
        return -1
    return rot(y) if rot(x) == y else -rot(x)


def regular():
    for x, y, z in product(V, repeat=3):
        assert quaternion(quaternion(x, y), z) == quaternion(x, quaternion(y, z))
        assert rot(quaternion(x, y)) == quaternion(rot(x), rot(y))
    # Index a site by (j,v) for a^j v. U=i a acts on the left.
    sites = list(product(range(3), V))
    a = tuple(sites.index(((j + 1) % 3, v)) for j, v in sites)
    u = []
    for j, v in sites:
        e = 2
        for _ in range((-j - 1) % 3):
            e = rot(e)
        u.append(sites.index(((j + 1) % 3, quaternion(e, v))))
    u = tuple(u)
    mat = mul(inv(u), a)
    assert (
        mul(u, u, u) == mul(mat, mat) == tuple(sites.index((j, -v)) for j, v in sites)
    )
    assert transitive(u, a)
    arcs = [(v, sites[u[t]][1]) for t, (_, v) in enumerate(sites)]
    assert len(set(arcs)) == len({frozenset(e) for e in arcs}) == 24
    faces = []
    for start in range(24):
        j = mul(a, inv(u), a)[start]
        assert u[u[j]] == start
        v, b = arcs[j]
        e = next(e for e in (2, 3, 4) if quaternion(e, v) == b)
        w = quaternion(rot(e), v)
        assert arcs[u[j]] == (b, w) and arcs[inv(a)[j]] == (v, w)
        faces.append(frozenset((v, b, w)))
    return u, a, arcs, faces


def prism(faces):
    triangles = {frozenset(t) for t in combinations(V, 3) if len(set(map(abs, t))) == 3}
    assert len(set(faces)) == 24 and len(triangles.difference(faces)) == 8
    for clique in product(*[(i, -i) for i in range(1, 5)]):
        assert sum(t <= set(clique) for t in faces) == 3
    # Starting at the -1 tree, eliminate outside edges by actual triangular rows.
    known = {frozenset((-1, v)) for v in V if abs(v) != 1}
    outside = [f for f in faces if 1 not in f]
    assert len(outside) == 15
    while True:
        old = len(known)
        for f in outside:
            missing = {frozenset(e) for e in combinations(f, 2)} - known
            if len(missing) == 1:
                known.update(missing)
        if old == len(known):
            break
    assert len(known) == 18
    pairs = {f - {1} for f in faces if 1 in f}
    expected = set()
    for e in (2, 3, 4):
        expected.update(
            (
                frozenset((e, rot(e))),
                frozenset((-e, -rot(e))),
                frozenset((-e, rot(rot(e)))),
            )
        )
    assert pairs == expected and len(pairs) == 9
    # Contract two links and check that all six comparisons survive.
    names = {2: 0, 3: 1, 4: 2, -2: 2, -3: 0, -4: 3}
    assert {
        frozenset(names[v] for v in pair)
        for pair in pairs
        if len({names[v] for v in pair}) == 2
    } == {frozenset(edge) for edge in combinations(range(4), 2)}
    return pairs


def three_lift(spokes):
    u0, a0, arcs, faces = regular()
    pairs = prism(faces)
    m = len(spokes[2])
    one = tuple(range(m))
    labels = []
    for i, j in arcs:
        if i == 1:
            labels.append(spokes[j])
        elif j == 1:
            labels.append(inv(spokes[i]))
        else:
            labels.append(one)
    u = lift(u0, labels)
    a = lift(a0, [one] * 24)
    mat = mul(inv(u), a)
    b = mul(u, u, u, mat, mat)
    assert lengths(a) == [3] * (8 * m)
    for i, face in enumerate(faces):
        row = tuple(b[m * i + j] - m * i for j in range(m))
        if 1 not in face:
            assert row == one
        else:
            pair = face - {1}
            assert pair in pairs
            j, k = pair
            assert lengths(row) == lengths(mul(inv(spokes[j]), spokes[k]))
    five_lift(u, mat)


if __name__ == "__main__":
    rng = Random(741351)
    for n in (1, 2, 3, 5, 8, 13):
        one = tuple(range(n))
        full = one[1:] + one[:1]
        # With only one full matching distinct, the tree and its first return suffice.
        two_lift([full, one, one, one])
        spokes = dict.fromkeys(V[2:], one)
        spokes[-2] = full
        three_lift(spokes)
        # Also check arbitrary transports, without assuming the group test.
        rand = [tuple(rng.sample(one, n)) for _ in range(8)]
        two_lift([full, *rand[:3]])
        three_lift(dict(zip(V[2:], [one, full, *rand[3:7]])))
    print(
        "Verified free words, both kernels, 24 triangles, prism and five-block lifts."
    )
