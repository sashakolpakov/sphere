"""Check the rank projection and the two decoders of the turn graph."""

from random import Random

from verify_positive_rotation_padding import pad, transversal
from verify_three_phase_planar_interpolations import cycles, inverse, product


def ids(p):
    return {x: i for i, row in enumerate(cycles(p)) for x in row}


def pieces(n, pairs):
    neighbors = [set() for _ in range(n)]
    for a, b in pairs:
        neighbors[a].add(b)
        neighbors[b].add(a)
    todo = set(range(n))
    parts = []
    while todo:
        root = todo.pop()
        reached = {root}
        queue = [root]
        while queue:
            u = queue.pop()
            for v in neighbors[u] & todo:
                todo.remove(v)
                reached.add(v)
                queue.append(v)
        parts.append(frozenset(reached))
    return set(parts)


def projected(u, v, high, classes):
    lab = ids(u)
    genus = 0
    excess = 0
    for part in classes:
        kept = sorted(i for i in part if lab[i] not in high)
        t = sum(row[0] in part for row in cycles(v))
        if not kept:
            excess += t
            continue

        def back_to_set(i, kept=kept):
            i = v[i]
            while i not in kept:
                i = v[i]
            return kept.index(i)

        a = tuple(kept.index(u[i]) for i in kept)
        c = tuple(back_to_set(i) for i in kept)
        b = product(inverse(c), inverse(a), c)
        assert len(pieces(len(a), list(enumerate(a)) + list(enumerate(b)))) == 1
        assert t == len(cycles(c)) >= len(cycles(a))
        excess += t - len(cycles(a))
        twice_genus = (
            2 + len(a) - len(cycles(a)) - len(cycles(b)) - len(cycles(product(a, b)))
        )
        assert twice_genus >= 0 and twice_genus % 2 == 0
        genus += twice_genus // 2
    assert excess == len(high)
    assert genus <= len(high)


def run(u, v, high, random):
    names = ids(u)
    n = len(u)
    both = product(inverse(v), inverse(u), v)
    # start at a named word, link via the letters outside high
    original = pieces(
        n, list(enumerate(v)) + [(i, u[i]) for i in range(n) if names[i] not in high]
    )
    projected(u, v, high, original)
    label = random.sample(range(n), n)
    a, b, c = [product(inverse(label), f, label) for f in [u, both, v]]
    paired = {label[i]: label[v[i]] for i in range(n) if names[i] in high}
    edges = list(paired.items())
    edges.extend((i, a[i]) for i in range(n) if i not in paired)
    edges.extend((i, b[i]) for i in range(n) if i not in paired.values())
    anonymous = pieces(n, edges)
    assert anonymous == {frozenset(label[i] for i in part) for part in original}
    out = dict(paired)
    for j, part in enumerate(sorted(anonymous, key=min)):
        if j % 2:
            # copy the unlabelled alignment from one marked pair per letter
            for row in cycles(a):
                x = row[0]
                if x in part and x not in paired:
                    y = c[x]
                    for i in row:
                        out[i] = y
                        y = inverse(b)[y]
        else:
            root = min(part)
            idx = {root: inverse(label)[root]}
            stack = [root]
            back = {y: x for x, y in paired.items()}
            while stack:
                x = stack.pop()
                old = idx[x]
                steps = [
                    (paired[x], v[old]) if x in paired else (a[x], u[old]),
                    (back[x], inverse(v)[old]) if x in back else (b[x], both[old]),
                ]
                for y, other in steps:
                    if y not in idx:
                        idx[y] = other
                        stack.append(y)
                    assert idx[y] == other
            assert set(idx) == part
            new = {old: i for i, old in idx.items()}
            out.update({i: new[v[old]] for i, old in idx.items()})
    assert tuple(out[i] for i in range(n)) == c
    return len(anonymous)


if __name__ == "__main__":
    rng = Random(427)
    for u, v in [((0,), (0,)), ((0, 3, 1, 2), (1, 2, 0, 3)), ((0, 2, 1), (1, 0, 2))]:
        u, v, _ = pad(u, v, transversal(u, v))
        k = len(cycles(u))
        for high in (set(), set(range(k)), set(range(0, k, 2)), set(range(1, k, 2))):
            count = run(u, v, high, rng)
            if len(high) == k:
                assert count == len(cycles(v))
    print("Checked the rank projection and both inverses under independent renaming.")
