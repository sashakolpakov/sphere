"""Construct the eight regular blocks and check their actual six-return groups."""

from argparse import ArgumentParser
from itertools import permutations
from math import lcm


def inv(p):
    result = list(range(len(p)))
    for i, j in enumerate(p):
        result[j] = i
    return result


def then(p, q):
    return [q[j] for j in p]


def cycles(p):
    groups = []
    label = [-1] * len(p)
    for i in range(len(p)):
        if label[i] >= 0:
            continue
        cycle = []
        while label[i] == -1:
            label[i] = len(groups)
            cycle.append(i)
            i = p[i]
        groups.append(cycle)
    return groups, label


def connected(p, q):
    seen = {0}
    tour = [0]
    for i in tour:
        for j in (p[i], q[i]):
            if j not in seen:
                tour.append(j)
                seen.add(j)
    return len(seen) == len(p)


def compatible(p, q):
    return connected(p, q) and (
        len(cycles(p)[0]) + len(cycles(q)[0]) + len(cycles(then(inv(q), p))[0])
        == len(p) + 2
    )


def spacer(p, q):
    h = list(p)
    while True:
        hs, hc = cycles(h)
        if len(hs) == 1:
            break
        # h^{-1}q in function notation; h' = h (a b)
        for face in cycles(then(q, inv(h)))[0]:
            a = face[0]
            b = next((j for j in face if hc[j] != hc[a]), None)
            if b is not None:
                h[a], h[b] = h[b], h[a]
                break
        else:
            raise AssertionError("two different cycles must share a face")
    assert compatible(p, h) and compatible(q, h)
    return inv(h)


def roles(triple):
    a, b, c = triple
    f = spacer(a, b)
    return [a, f, inv(f), f, b, spacer(b, c), c, spacer(c, a)]


def padded(triple):
    p = [list(t) for t in triple]

    def insert(colours):
        n = len(p[0])
        for i, t in enumerate(p):
            t.append(n)
            if i in colours:
                t[0], t[n] = t[n], t[0]

    def sizes():
        return [len(cycles(t)[0][0]) for t in p]

    if sum(len(t) - len(cycles(t)[0]) for t in p) % 2 == 0:
        insert((0, 1, 2))
    gap = len(p[0]) - sizes()[0]
    while gap < 4 or gap % 2:
        insert((1, 2))
        gap += 1
    if sizes()[0] == sizes()[1]:
        insert((1, 2))
        insert((1, 2))
    n = len(p[0])
    prime = 2 * n + 1
    while any(prime % j == 0 for j in range(2, 1 + int(prime ** 0.5))):
        prime += 1
    for _ in range(prime - sizes()[0]):
        insert((0, 1))
    assert all(compatible(p[i], p[(i + 1) % 3]) for i in range(3))
    t = roles(p)
    size = len(p[0])
    all_lengths = [len(c) for row in t for c in cycles(row)[0]]
    assert all_lengths.count(prime) == 1 and size // 2 < prime <= size - 4
    power = lcm(*(h for h in all_lengths if h != prime))
    assert power % prime != 0 and size % 2 and sum(size - len(cycles(row)[0]) for row in t) % 2
    return p, t


def presentation(engine, generators, words):
    group = engine.GroupPresentation(generators)
    for w in words:
        expr = engine.GroupExpression()
        for letter in w:
            expr.addTermLast(abs(letter) - 1, 1 if letter > 0 else -1)
        group.addRelation(expr)
    group.simplify()
    return group


def original(engine, triple):
    block = []
    nvars = 0
    for row in triple:
        parts, ids = cycles(row)
        labels = [0] + list(range(nvars + 1, nvars + len(parts)))
        block.append([labels[i] for i in ids])
        nvars += len(parts) - 1
    return presentation(engine, nvars, ([r[j] for r in block if r[j]] for j in range(len(triple[0]))))


def native(engine, rows):
    size = len(rows[0])
    order = len(rows)
    x, y, z = [], [], []
    for t, row in enumerate(rows):
        tx = (t + (1 if t % 2 == 0 else -1)) % order
        ty = (t + (-1 if t % 2 == 0 else 1)) % order
        for j in range(size):
            x.append(tx * size + j)
            y.append(ty * size + j)
            z.append(t * size + row[j])
    n = order * size
    tt = [x, y, z]
    reverse = [inv(p) for p in tt]
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    edge = [[0] * n for _ in tt]
    nvars = 0
    for r, perm in enumerate(tt):
        for i, j in enumerate(perm):
            s, t = find(i), find(j)
            if s != t:
                parent[s] = t
            else:
                nvars += 1
                edge[r][i] = nvars
    rels = []
    for a in range(3):
        for b in range(a + 1, 4):
            step = then(tt[a], reverse[b]) if b < 3 else tt[a]
            for component in cycles(step)[0]:
                w = []
                for i in component:
                    if edge[a][i]:
                        w.append(edge[a][i])
                    if b < 3 and edge[b][step[i]]:
                        w.append(-edge[b][step[i]])
                rels.append(w)
    return presentation(engine, nvars, rels)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--native", action="store_true")
    opts = parser.parse_args()
    engine = None
    if opts.native:
        from regina import engine
    count = compared = special = 0
    for n in range(1, 5):
        pp = list(permutations(range(n)))
        for a in pp:
            for b in pp:
                if not compatible(a, b):
                    continue
                for c in pp:
                    if not compatible(a, c) or not compatible(b, c):
                        continue
                    p = [a, b, c]
                    rr = roles(p)
                    count += 1
                    if n <= 3 or count % 37 == 0:
                        pad, big = padded(p)
                        special += 1
                        if engine is not None:
                            small = original(engine, p)
                            other = native(engine, rr)
                            assert small.abelianisation() == other.abelianisation()
                            assert (not small.countGenerators()) == (not other.countGenerators())
                            compared += 1
                            if special <= 5:
                                direct = native(engine, big)
                                assert small.abelianisation() == direct.abelianisation()
                                assert (not small.countGenerators()) == (not direct.countGenerators())
    print(f"Checked {count} donor registrations, {special} isolated prime markers, "
          f"and {compared} literal six-return presentations.")
