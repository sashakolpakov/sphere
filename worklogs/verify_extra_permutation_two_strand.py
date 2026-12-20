"""Verify the two-list reduction with an additional permutation and cube turns."""

from random import Random

from verify_idempotent_registration_wires import orbits
from verify_residue_complements import cycles, from_cycles, inv, mul, prefix
from verify_six_tree_batches import cc, transitive


def components(*perms):
    todo = set(range(len(perms[0])))
    seen = []
    while todo:
        start = todo.pop()
        stack = [start]
        orbit = {start}
        while stack:
            i = stack.pop()
            for p in perms:
                if p[i] in todo:
                    todo.remove(p[i])
                    orbit.add(p[i])
                    stack.append(p[i])
        seen.append(orbit)
    return seen


def poles(s, t, g):
    # Use actual signed occurrences in the two rows.
    m = len(s)
    a = lambda i: i + 1
    b = lambda i: i + m + 1
    words = [(a(i), a(s[i]), -b(i)) for i in range(m)] + [
        (b(i), -b(t[i]), -a(g[i])) for i in range(m)
    ]
    links = []
    for row in words:
        darts = [3 * (abs(x) - 1) + j for j, x in enumerate(row)]
        for j in range(3):
            k = (j + 1) % 3
            links.append(
                (darts[j] + 6 * m * (row[j] > 0), darts[k] + 6 * m * (row[k] < 0))
            )
    rot = tuple(
        j - j % 3 + (j % 3 + (1 if j < 6 * m else -1)) % 3 for j in range(12 * m)
    )
    return words, rot, from_cycles(links)


def inverse(word):
    return tuple(-k for k in reversed(word))


def reduce_letters(word):
    stack = []
    for k in word:
        if stack and stack[-1] == -k:
            stack.pop()
        else:
            stack.append(k)
    return tuple(stack)


def test(s, t, g):
    m = len(s)
    x = mul(s, g)
    r = mul(inv(x), t, x)
    l = mul(inv(g), x)
    p = mul(x, x, inv(r), inv(x))
    cube = mul(l, l, l)
    q0 = mul(cube, r, inv(cube))
    q = mul(g, q0, inv(g))
    assert g == mul(x, inv(l))
    assert s == mul(x, inv(g))
    assert t == mul(inv(p), x)
    assert q == mul(s, s, t, inv(s), inv(s))
    f = mul(q0, inv(p))
    words, rot, turn = poles(s, t, g)
    no = len(components(p, q0, g))
    faces = cc(p) + cc(g) + cc(q0) + cc(mul(f, g))
    assert len(components(rot, turn)) == no
    assert cc(mul(rot, turn)) == faces
    # Return directly on the g- slots (third incidence at a^+).
    face = mul(rot, turn)
    for i, j in enumerate(mul(inv(q), p, inv(g))):
        a = face[3 * i + 2]
        while a >= 3 * m or a % 3 != 2:
            a = face[a]
        assert a == 3 * j + 2
    # Read the indices directly from the two marked lists.
    assert tuple(row[1] - 1 for row in words[:m]) == s
    assert tuple(-row[1] - m - 1 for row in words[m:]) == t
    assert tuple(-row[2] - 1 for row in words[m:]) == g
    # Noncommuting substitutions, including order and cancellation.
    val = {g[i] + 1: (i + 1,) for i in range(m)}
    w = [(l[i] + 1, l[l[i]] + 1) for i in range(m)]
    val.update({x[i] + 1 + m: w[i] for i in range(m)})

    def sub(row):
        return sum((val[k] if k > 0 else inverse(val[-k]) for k in row), ())

    for i in range(m):
        assert reduce_letters(sub(words[i])) == ()
        assert sub(words[m + x[i]]) == w[i] + inverse(w[r[i]]) + (-x[i] - 1,)
    # Test each orbit and each edge in the two-pair criterion independently.
    pairs = [(q0, inv(p)), (f, g)]
    parts = [list(orbits(a, b)) for a, b in pairs]
    plane = all(
        cc(a) + cc(b) + cc(mul(a, b)) == m + 2 * len(part)
        for (a, b), part in zip(pairs, parts, strict=True)
    )
    count = len(parts[0]) + len(parts[1])
    adjacency = [set() for _ in range(count)]
    for edge in cycles(f):
        i, j = [
            next(u for u, part in enumerate(side) if set(edge) <= part)
            for side in parts
        ]
        j += len(parts[0])
        adjacency[i].add(j)
        adjacency[j].add(i)
    seen = {0}
    queue = [0]
    while queue:
        for j in adjacency[queue.pop()]:
            if j not in seen:
                seen.add(j)
                queue.append(j)
    tree = len(seen) == count and cc(f) + 1 == count
    numerical = no == 1 and faces == 2 * m + 2
    assert numerical == (plane and tree)
    identity = tuple(range(m))
    if cube == identity:
        assert q0 == r
        if transitive(q0, p) and cc(q0) + cc(p) + cc(f) == m + 2:
            assert numerical == prefix(g, inv(f))
    if g == identity:
        assert q0 == mul(x, x, inv(p), inv(x))
        assert mul(x, x) == mul(q0, x, p)
        for i in range(m):
            assert sub(words[m + i])[1:-1] == (
                x[i] + 1,
                -(x[t[i]] + 1),
                -(t[i] + 1),
            )
            assert p[t[i]] == x[i]
    return numerical, words


def kernel(n, rows):
    piv = {}
    for row in rows:
        z = 0
        for i in row:
            z ^= 1 << i
        while z:
            k = z.bit_length() - 1
            if k not in piv:
                piv[k] = z
                break
            z ^= piv[k]
    for i in range(n):
        if i not in piv:
            z = 1 << i
            for k in sorted(piv):
                if (piv[k] & z).bit_count() % 2:
                    z ^= 1 << k
            yield tuple((z >> j) & 1 for j in range(n))


def character_check(s, d, block=True):
    m = len(s)
    ident = tuple(range(m))
    M = mul(d, d)
    assert all(len(row) == 2 for row in cycles(M))
    assert mul(s, s, s) == ident
    p = mul(d, inv(s))
    t = mul(inv(p), s, M)
    passed, words = test(s, t, M)
    assert block == (mul(s, M, s, M, s, M) == ident)
    if block:
        x = mul(s, M)
        assert mul(x, x, x) == ident
        assert mul(s, s, t, s) == mul(p, M)
        assert passed == (transitive(p, M) and cc(p) + cc(mul(p, M)) == m // 2 + 2)
        v = mul(inv(p), M, p)
        assert mul(M, v) == mul(v, M) == mul(inv(s), M, s)
        assert all(len(c) == 4 for c in orbits(M, v))
        for orbit in orbits(s, M):
            assert len(orbit) in (4, 12)
            assert sum(c[0] in orbit for c in cycles(s)) == len(orbit) // 4 + 1
    eq = [*cycles(s), *cycles(M)]
    o = len(components(s, M))
    assert len(list(kernel(m, eq))) == m // 2 - cc(s) + o
    eq.extend((i, d[i], m) for i in range(m))
    vectors = list(kernel(m + 1, eq))
    if block:
        assert cc(s) - o == m // 4 and vectors
    invalid = 0
    for vec in vectors:
        c = vec[:m]
        assert any(c)
        b = tuple(c[i] for i in inv(s))
        a = tuple(b[M[i]] ^ c[s[i]] ^ vec[m] for i in range(m))
        invalid += any(sum((a + b)[abs(z) - 1] for z in row) % 2 for row in words)
    # Both negative controls witness that the turn identity needs (SM)^3.
    assert (invalid == 0) == block
    return passed, len(vectors)


def triples(n, rng):
    arr = list(range(n))
    rng.shuffle(arr)
    t = rng.randrange(n // 3 + 1)
    return from_cycles(
        [tuple(arr[3 * i : 3 * i + 3]) for i in range(t)] + [(j,) for j in arr[3 * t :]]
    )


def main():
    rng = Random(3721)
    # Unconstrained, cube, and original square sectors.
    for m in range(1, 30):
        for _ in range(10):
            s, t, g = (tuple(rng.sample(range(m), m)) for _ in range(3))
            test(s, t, g)
            test(triples(m, rng), t, g)
            test(s, t, tuple(range(m)))
    # The four-point packet and two linked regular twelve-point packets
    # both realize the plane condition.
    assert character_check((0, 2, 3, 1), (2, 3, 1, 0))[0]
    s = tuple(
        4 * (3 * (i // 12) + (i // 4 + 1) % 3) + (0, 2, 3, 1)[i % 4] for i in range(24)
    )
    d = from_cycles(
        [
            (0, 14, 1, 15),
            (2, 18, 3, 19),
            (4, 12, 5, 13),
            (6, 21, 7, 20),
            (8, 23, 9, 22),
            (10, 17, 11, 16),
        ]
    )
    assert character_check(s, d)[0]
    for n in range(1, 16):
        shift = triples(n, rng)
        s = tuple(4 * shift[i // 4] + (0, 2, 3, 1)[i % 4] for i in range(4 * n))
        edges = list(range(0, 4 * n, 2))
        rng.shuffle(edges)
        rows = []
        while edges:
            i, j = edges.pop(), edges.pop() ^ rng.randrange(2)
            rows.append((i, j, i ^ 1, j ^ 1))
        d = from_cycles(rows)
        character_check(s, d)
    character_check((5, 3, 2, 7, 4, 6, 0, 1), (2, 3, 1, 0, 6, 7, 5, 4), False)
    character_check(
        (4, 8, 1, 7, 10, 11, 5, 9, 2, 3, 0, 6),
        (2, 3, 1, 0, 6, 7, 5, 4, 10, 11, 9, 8),
        False,
    )
    print(
        "Verified two-list rotations, group words, plane pairs and binary characters."
    )


if __name__ == "__main__":
    main()
