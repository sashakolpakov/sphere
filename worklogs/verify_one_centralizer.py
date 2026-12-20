"""Lift a centralizer and plane pair and check the three-edge tree comparison."""

from collections import Counter, defaultdict
from itertools import pairwise, product
from random import Random

from verify_commuting_banks import cycles, invert, rotate
from verify_independent_lattice_words import tour


def mul(*maps):
    return {i: apply(i, tuple(reversed(maps))) for i in maps[0]}


def apply(i, path):
    for p in path:
        i = p[i]
    return i


def rank(rows):
    pivots = {}
    for row in rows:
        bits = 0
        for j in row:
            bits ^= 1 << j
        while bits:
            i = bits.bit_length()
            if i not in pivots:
                pivots[i] = bits
                break
            bits ^= pivots[i]
    return len(pivots)


def read_lifts(t, h, v):
    n = len(t)
    assert mul(t, h) == mul(h, t)
    pos = {1: t, 2: h, 3: v}
    maps = pos | {-i: invert(p) for i, p in pos.items()}
    words = ((1,), (3,), (1, 2, -1, -2), (1, 3, 2), (3, 1, 3, 2))
    rows = []
    ends = defaultdict(dict)
    mate = {}
    slots = []
    count = Counter()
    for word in words:
        ids = []
        for s in word:
            ids.append(count[abs(s)])
            count[abs(s)] += 1
        perm = mul(*(maps[s] for s in reversed(word)))
        for cyc in cycles(perm):
            corners = []
            row = []
            for root in cyc:
                i = root
                for s, idx in zip(word, ids, strict=True):
                    j = maps[s][i]
                    edge = (abs(s), i if s > 0 else j)
                    row.append((edge[0] - 1) * n + edge[1])
                    pair = []
                    for vertex, letter in ((i, s), (j, -s)):
                        dart = len(slots)
                        slots.append((vertex, letter, edge))
                        assert idx not in ends[vertex, letter]
                        ends[vertex, letter][idx] = dart
                        pair.append(dart)
                    corners.append(pair)
                    i = j
                assert i == perm[root]
            for (_, x), (y, _) in pairwise(corners + [corners[0]]):
                mate[x] = y
                mate[y] = x
            rows.append(row)
    assert len(slots) == 26 * n
    orders = {1: (0, 1, 4, 3, 2), 2: (0, 3, 2, 1), 3: (0, 3, 1, 2)}
    orders |= {-i: row[::-1] for i, row in orders.items()}
    recovered = {}
    for i in t:
        rotations = {a: [ends[i, a][j] for j in orders[a]] for a in orders}
        r = rotate(rotations.values())
        faces = mul(r, {x: mate[x] for x in r})
        assert sorted(map(len, cycles(faces))) == [2, 2, 2, 3, 3, 3, 3, 4, 4]
        adj = {
            a: Counter(slots[mate[j]][1] for j in row) for a, row in rotations.items()
        }
        x, y = [a for a, row in rotations.items() if len(row) == 5]
        common = set(adj[x]) & set(adj[y])
        if all(adj[x][z] == 1 for z in common):
            x, y = y, x
        b = next(z for z in common if adj[x][z] == 2)
        (a,) = common - {b}
        c = next(z for z in adj[y] if adj[y][z] == 2)
        (d,) = set(orders) - {a, b, c, x, y}
        for recovered_letter, name in enumerate((x, a, c), 1):
            plus = slots[rotations[name][0]][2]
            recovered[plus] = i, recovered_letter
        assert (x, y, a, b, c, d) == (1, -1, 2, -2, 3, -3)
    for i in t:
        for s, p in pos.items():
            assert recovered[s, i] == (i, s)
            assert {slots[j][2] for j in ends[p[i], -s].values()} == {(s, i)}
    return 3 * n - (n - 1) - rank(rows)


def check(t, h, v):
    n = len(t)
    dim = read_lifts(t, h, v)
    u = mul(h, v, t)
    left = mul(invert(u), t, u)
    assert left == mul(invert(t), invert(v), t, v, t)
    seen = {0}
    while len(more := seen | {p[i] for p in (u, v) for i in seen}) > len(seen):
        seen = more
    s = sum(len(list(cycles(p))) for p in (u, v, mul(u, v)))
    if len(seen) == n:
        assert dim >= n + 2 - s
        if s == n + 2:
            rows = list(cycles(t)) + [[i, v[t[i]], u[i], left[i]] for i in t]
            assert dim == n - rank(rows)
    return dim


def arms(t, h, v):
    """Compare each tree factor after the bA elimination, including its starting site."""
    t_inv = invert(t)
    tau = mul(t_inv, v, t)
    ht = mul(h, t)
    u = mul(ht, tau)
    d = len(t)

    def step(i, word):
        layer, index = i
        product = []
        for op in word:
            if op == "a":
                layer = (1, 0, 2)[layer]
            elif op == "b":
                if layer == 0:
                    index = t[index]
                layer = (0, 2, 1)[layer]
            elif op == "A":
                index = (t_inv, t_inv, t)[layer][index]
            else:
                assert op == "B"
                product.append(d if layer == 0 else index)
                index = (ht, tau, tau)[layer][index]
        return (layer, index), product

    for i in t:
        assert step((0, i), "Ab") == ((0, i), [])
        assert step((1, i), "Ab") == ((2, t_inv[i]), [])
        assert step((2, i), "Ab") == ((1, t[i]), [])
        assert step((2, i), "aB") == ((2, tau[i]), [i])
        assert step((0, i), "aBaB") == ((0, u[i]), [i, d])
        assert step((0, i), "AaBb" * 3) == ((0, u[v[i]]), [t_inv[i], v[i], d])


def samples():
    rng = Random(9128)
    for n in range(1, 21):
        t = {i: (i + 1) % n for i in range(n)}
        identity = {i: i for i in t}
        assert check(t, invert(t), identity) == 0
        for s in (0, 1, -1, 2, n // 2):
            h = {i: (i + s) % n for i in t}
            v = dict(enumerate(rng.sample(range(n), n)))
            dim = check(t, h, v)
            assert dim > 0 or n % 2 or (v == identity and h == invert(t))
            arms(t, h, v)
        if n % 2:
            t = {i: -i % n for i in t}
            v = {i: (1 - i) % n for i in t}
            assert check(t, identity, v) == 0
            u = mul(v, t)
            left = mul(invert(u), t, u)
            # T pairs have inverse labels. The other equation conjugates
            # along left. Propagation from a fixed T site kills all labels.
            killed = {i for i in t if t[i] == i}
            while more := ({p[i] for p in (t, left) for i in killed} - killed):
                killed |= more
            assert killed == set(t)
            m = n // 2
            signed = {0: 0}
            for j, z in enumerate(rng.sample(range(1, m + 1), m), start=1):
                z = z * rng.choice((1, -1)) % n
                signed[j] = z
                signed[-j % n] = -z % n
            check(t, signed, v)
            u = mul(signed, v, t)
            left = mul(invert(u), t, u)
            assert left == {i: (-i - 2) % n for i in t}

            def letter(i, n=n, m=m):
                i %= n
                if i == 0:
                    return ()
                return (i if i <= m else i - n,)

            for j in range(1, m + 1):
                i = (j - 1) % n
                assert letter(u[i]) == letter(signed[j])
                assert letter(i) + letter(v[t[i]]) + tuple(
                    -x for x in letter(left[i])
                ) == (letter(j - 1) + letter(j) + letter(j + 1))
                if j == m:
                    assert letter(j + 1) == (-m,)
    print(
        "Orders, recovery, tree readings and plane-pair ranks checked through 20 sites."
    )


def local_extra(extra):
    # Number slots again after removing the pure T list.
    base = ((3,), (1, 2, -1, -2), (1, 3, 2), (3, 1, 3, 2))
    ends = defaultdict(list)
    j = {}
    for row in base:
        start = len(j)
        for letter in row:
            h = len(j)
            ends[letter].append(h)
            ends[-letter].append(h + 1)
            j[h] = h - 1
            j[h + 1] = h + 2
        j[start] = len(j) - 1
        j[len(j) - 1] = start
    orders = {}
    for e, slots in ends.items():
        seq = (0, 3, 2, 1) if abs(e) != 3 else (0, 3, 1, 2)
        orders[e] = [slots[x] for x in seq][:: 1 if e > 0 else -1]
    r = rotate(orders.values())
    faces = list(cycles(mul(r, j)))
    gap = (4, 6, 8, 2)
    assert len(faces) == 8 and any(set(c) == set(gap) for c in faces)
    assert all(r[j[a]] == b for a, b in pairwise(gap + gap[:1]))
    adj = {
        e: Counter(
            f for f, targets in orders.items() for src in sources if j[src] in targets
        )
        for e, sources in orders.items()
    }
    ring = (1, 2, -1, -2, 3, -3)
    assert all(adj[e][g] == 1 for e, g in pairwise(ring + ring[:1]))
    assert [
        a for a, b in zip(ring, ring[3:] + ring[:3], strict=True) if adj[a][b] == 2
    ] == [1, -2]
    add = defaultdict(list)
    # The first lattice direction of tour is H, the second T.
    code = {1: 2, 2: 1, -1: -2, -2: -1}
    for _, (left, right) in sorted(extra.items()):
        h = len(j)
        j[h] = h + 1
        j[h + 1] = h
        add[code[left]].append(h)
        add[code[right]].insert(0, h + 1)
    for e, start in zip((2, -1, -2, 1), gap, strict=True):
        pos = orders[e].index(start)
        orders[e][pos:pos] = add[e]
    r = rotate(orders.values())
    assert len(list(cycles(mul(r, j)))) == len(j) // 2 - 4


def slopes():
    count = 0
    for k, r, shift in ((1, 1, 0), (4, 1, 1), (4, 3, 0), (3, 5, 2)):
        t = tuple(i - i % k + (i + 1) % k for i in range(k * r))
        h = tuple(i + k if i + k < k * r else (i + shift) % k for i in range(k * r))
        for p, q in product(range(-7, 8), repeat=2):
            if not (p or q):
                continue
            slots = tour(h, t, 0, q, p)
            if slots:
                for row in slots:
                    local_extra(row)
                count += 1
    print(count, "primitive lattice insertions passed.")


def variable_powers():
    # H=T^-2, V=T, U=1. Verify the signed word itself after the
    # single cancellation at the cyclic join of the three-letter row.
    for n in range(2, 19):
        t = {i: (i + 1) % n for i in range(n)}
        ti = invert(t)
        h = mul(ti, ti)
        assert all(h[t[t[i]]] == i for i in t)
        for i, nxt in t.items():
            word = [i + 1, -(ti[t[nxt]] + 1), -(ti[ti[t[nxt]]] + 1)]
            assert word[0] == -word[-1] and word[1] == -(nxt + 1)
    # W an involution, with a different exponent on each T cycle.
    rng = Random(647)
    for n in range(2, 21):
        t = dict(enumerate(rng.sample(range(n), n)))
        a, h = {}, {}
        for row in cycles(t):
            s = rng.randrange(-7, 8)
            for pos, i in enumerate(row):
                h[i] = row[(pos + s) % len(row)]
                a[i] = row[(pos + s - 1) % len(row)]
        w = {i: i for i in t}
        order = rng.sample(range(n), n)
        for i, j in zip(order[::2], order[1::2], strict=False):
            w[i] = j
            w[j] = i
        v = mul(w, invert(t))
        u = mul(h, w)
        assert mul(u, v) == a
        assert mul(w, a, w) == mul(v, a, invert(v))


if __name__ == "__main__":
    samples()
    slopes()
    variable_powers()
