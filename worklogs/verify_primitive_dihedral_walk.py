"""Check the primitive replacement walk on the dihedral table of order 3."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd

N = 3
PARAMETERS = (
    (0, 0, 0, 0),
    (0, 0, 0, 2),
    (2, 2, 0, 1),
    (1, 1, -2, 2),
)


def vertex(kind, bit, value):
    return kind, bit, value % N


def original():
    for u, v in product(range(N), repeat=2):
        for a, b, c in product(range(2), repeat=3):
            layer = a ^ b ^ c
            if not (layer and a == 0 and u in (1, N - 1) and v == 0):
                yield (
                    layer,
                    [
                        vertex(0, a, u),
                        vertex(1, b, v),
                        vertex(2, c, u + v if c else u - v),
                    ],
                )
            if layer:
                yield (
                    5,
                    [
                        vertex(0, a, u + a),
                        vertex(1, b, v + b),
                        vertex(2, c, u + v + 1 if c else u - v),
                    ],
                )


def layer_turns(a, b, rotation, s, t, mode):
    # Local slots in the forward orientation L,K,k,main,m,M use indices 0..5.
    c = 1 ^ a ^ b
    bits = (a, b, c)
    factors = (1, 2 * c - 1, -1)
    x, y, z = [(rotation + i) % 3 for i in range(3)]
    delta = -(1 - 2 * a) * factors[z]

    def first(u):
        return vertex(x, bits[x], -factors[x] * factors[z] * u)

    def second(v):
        return vertex(y, bits[y], -factors[y] * factors[z] * v)

    def third(u, v):
        return vertex(z, bits[z], u + v)

    pending = set(product(range(N), repeat=2))
    while pending:
        u, v = start = min(pending)
        walk = []
        while (u, v) in pending:
            pending.remove((u, v))
            walk.append(first(u))
            v = (t - v) % N
            walk.append(second(v))
            u = (s - u) % N
            walk.append(third(u, v))
            total = u + v
            u = (s - u, u + 2 * v - t, v)[mode] % N
            v = (total - u) % N
        assert (u, v) == start
        yield 3, walk

    # Constant phases give rectangles. Omitting both fixed lines removes
    # exactly the open paths and leaves every cyclic component.
    for slot, offset in ((2, 0), (4, delta)):
        for u, v in product(range(N), repeat=2):
            i, j = (s - offset - u) % N, (t - offset - v) % N
            if u < i and v < j:
                yield slot, [first(u), second(v), first(i), second(j)]


def walks(choice):
    yield from original()
    for ab, params in zip(product(range(2), repeat=2), PARAMETERS, strict=True):
        yield from layer_turns(*ab, *params)
    a, b, c = vertex(0, 0, 1), vertex(1, 0, 0), vertex(2, 1, 1)
    aa, bb = vertex(0, 0, -1), vertex(1, 1, 0)
    if choice == "mu":
        yield 1, [a, b, c]
    elif choice == "lambda":
        yield 1, [a, b, aa, bb]
    elif choice == "primitive":
        yield 1, [b, aa, bb, a, c, b, a, c]
    else:
        raise ValueError(choice)


def check_rotations(data):
    orders = defaultdict(list)
    turns = {}
    for k, (slot, walk) in enumerate(data):
        for i, u in enumerate(walk):
            v = walk[(i + 1) % len(walk)]
            assert u[0] != v[0]
            for key in ((u, v), (v, u)):
                orders[key].append((slot, i, k))
            turns[u, k, i] = (u, k, (i - 1) % len(walk))
            turns[u, k, (i - 1) % len(walk)] = (u, k, i)

    by_vertex = defaultdict(dict)
    for (u, v), items in orders.items():
        ports = [(u, k, i) for _, i, k in sorted(items, reverse=(v[0] - u[0]) % 3 != 1)]
        by_vertex[u].update(zip(ports, ports[1:] + ports[:1], strict=True))
    assert len(by_vertex) == 6 * N
    for u, rotation in by_vertex.items():
        unseen = set(rotation)
        stack = [next(iter(unseen))]
        while stack:
            p = stack.pop()
            if p in unseen:
                unseen.remove(p)
                stack.extend((turns[p], rotation[p]))
        assert not unseen

        faces = 0
        unseen = set(rotation)
        while unseen:
            faces += 1
            start = p = next(iter(unseen))
            while p in unseen:
                unseen.remove(p)
                p = rotation[turns[p]]
            assert p == start
        degree = sum(i == u for i, j in orders)
        assert degree == 4 * N and degree - len(rotation) // 2 + faces == 2


def presentation(data):
    variables = {}
    rels = []
    for _, walk in data:
        word = []
        for i, j in zip(walk, walk[1:] + walk[:1], strict=True):
            e = (min(i, j), max(i, j))
            name = variables.setdefault(e, len(variables) + 1)
            word.append(name if i < j else -name)
        rels.append(tuple(word))
    assert len(variables) == 12 * N * N
    # Pin all edges from A_0(0), then attach the other A vertices to B_0(0).
    for (i, j), name in variables.items():
        if i == vertex(0, 0, 0) or i[0] == 0 and j == vertex(1, 0, 0):
            rels.append((name,))
    return set(variables.values()), rels


def reduce_word(letters):
    out = []
    for x in letters:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while len(out) > 1 and out[0] == -out[-1]:
        out = out[1:-1]
    return tuple(out)


def cyclic_order(generators, rels):
    while True:
        rels = [word for word in rels if word]
        counts = Counter(abs(x) for word in rels for x in word)
        candidates = []
        for k, word in enumerate(rels):
            for j, x in enumerate(word):
                if word.count(x) + word.count(-x) == 1:
                    cost = (len(word) - 2) * (counts[abs(x)] - 1)
                    candidates.append((cost, len(word), k, j))
        if not candidates:
            break
        _, _, k, j = min(candidates)
        word = rels.pop(k)
        x = word[j]
        generators.remove(abs(x))
        rest = word[j + 1 :] + word[:j]
        inverse = tuple(-y for y in reversed(rest))
        rels = [
            reduce_word(
                z for y in w for z in (rest if y == -x else inverse if y == x else (y,))
            )
            for w in rels
        ]
    if not generators:
        assert not rels
        return 1
    assert len(generators) == 1 and all(len(set(w)) == 1 for w in rels)
    return gcd(*(len(w) for w in rels))


if __name__ == "__main__":
    for name, expected in (("mu", 9), ("lambda", 19), ("primitive", 1)):
        family = list(walks(name))
        check_rotations(family)
        order = cyclic_order(*presentation(family))
        assert order == expected
        print(
            f"{name} gives connected plane charts and a cyclic group of order {order}."
        )
