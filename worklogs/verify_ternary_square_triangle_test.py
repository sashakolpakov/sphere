"""Check ternary square actions and the rational triangle test in Regina."""

from itertools import permutations
from random import Random

from regina import engine as regina

from verify_removed_exceptional_cycle import constellations, deletion_test, orbit_sets


def compose(left, right):
    return tuple(left[x] for x in right)


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return tuple(result)


def cycle(permutation, sites):
    for i, j in zip(sites, sites[1:] + sites[:1]):
        permutation[i] = j


def presentation(number, rows):
    group = regina.GroupPresentation(number)
    for row in rows:
        word = regina.GroupExpression()
        for generator, sign in row:
            word.addTermLast(generator, sign)
        group.addRelation(word)
    return group


def check(w, v, p, expected=None):
    w, v, p = tuple(w), tuple(v), tuple(p)
    n = len(w)
    identity = tuple(range(n))
    x = compose(p, v)
    assert compose(p, p) == compose(v, v) == compose(compose(x, x), x) == identity
    assert compose(w, p) == compose(p, w)
    u = compose(w, v)
    q = compose(compose(p, u), p)
    assert compose(compose(inverse(q), p), q) == v

    squares = [[(i, 1), (q[i], -1), (p[i], -1)] for i in range(n)]
    actual = presentation(n, squares)
    vertices = orbit_sets([w])
    vertex = {i: j for j, part in enumerate(vertices) for i in part}
    rows = []
    for i in range(n):
        rows.append([(vertex[i], 1), (vertex[p[i]], 1)])
        rows.append([(vertex[j], 1) for j in (i, x[i], x[x[i]])])
    rational = presentation(len(vertices), rows).abelianisation().rank()
    assert actual.abelianisation().rank() == rational
    if expected is None:
        return

    actual.simplify()
    assert (actual.countGenerators(), actual.countRelations()) == (expected, 0)
    flags = list(range(4 * n))
    qinv = inverse(q)
    for i in range(n):
        cycle(flags, [4 * p[i] + 1, 4 * i + 2, 4 * qinv[i] + 3])
    flags = tuple(flags)
    ports = tuple(range(0, 4 * n, 4))
    for mask, returns in ((1, u), (3, v)):
        matching = tuple(i ^ mask for i in range(4 * n))
        assert constellations(flags, matching, ports) == returns
    assert len(deletion_test(flags)) == 1

    # Join the cycles of U^-1 across a common RV face. This maximizes
    # the two Euler counts at every step and produces a common port order.
    root = inverse(u)
    while len(orbit_sets([root])) > 1:
        owner = {j: t for t, part in enumerate(orbit_sets([root])) for j in part}
        face = compose(root, v)
        i = next(i for i, j in enumerate(face) if owner[i] != owner[j])
        j = face[i]
        root = tuple(j if y == i else i if y == j else y for y in root)
    restored = list(flags)
    for i, j in enumerate(root):
        restored[4 * i] = 4 * j
    ab = tuple(i ^ 2 for i in range(4 * n))
    ac = tuple(j ^ 1 for j in restored)
    assert len(orbit_sets([ab, ac])) == 1
    faces = compose(ab, ac)
    assert sum(len(orbit_sets([p])) for p in (ab, ac, faces)) == 4 * n + 2


def anchored_wheel(order):
    addresses = [(bank, i) for i in range(len(order)) for bank in range(3)]
    fields = [(side, address, role) for side in "AB" for address in addresses for role in (0, 1)]
    fields.extend(("S", address, 0) for address in addresses)
    number = {value: i for i, value in enumerate(fields)}
    w = list(range(len(fields)))
    v, p = w.copy(), w.copy()
    pi = {}
    for i, target in enumerate(order):
        cycle(pi, [(0, i), (1, target), (2, target)])
    cycle(w, [number["S", index, 0] for index in addresses])
    for index in addresses:
        bank, i = index
        mirror = (0 if bank == 0 else 3 - bank, i)
        cycle(w, [number["A", index, 0], number["A", index, 1],
                  number["B", mirror, 0], number["B", mirror, 1]])
        cycle(v, [number["A", index, 0], number["B", index, 0]])
        cycle(v, [number["A", index, 1], number["S", index, 0]])
        for role in (0, 1):
            cycle(p, [number["A", index, role], number["B", pi[index], role]])
    return w, v, p


def general_norm(rng):
    """Make arbitrary S3 packets, followed by a random commuting rotation."""
    templates = [(1, [], []), (2, [(0, 1)], [(0, 1)]),
                 (3, [(0, 1)], [(1, 2)]),
                 (6, [(0, 1), (2, 3), (4, 5)], [(1, 2), (3, 4), (5, 0)])]
    p, v = [], []
    for size, pp, vv in rng.choices(templates, k=rng.randrange(2, 9)):
        offset = len(p)
        for target, edges in ((p, pp), (v, vv)):
            target.extend(range(offset, offset + size))
            for a, b in edges:
                cycle(target, [offset + a, offset + b])
    w = [None] * len(p)
    for size in (1, 2):
        parts = [part for part in orbit_sets([p]) if len(part) == size]
        shuffled = rng.sample(parts, len(parts))
        for before, after in zip(parts, shuffled):
            after = rng.choice([after, tuple(reversed(after))])
            for a, b in zip(before, after):
                w[a] = b
    return w, v, p


if __name__ == "__main__":
    cases = 0
    for k in range(1, 6):
        for order in permutations(range(k)):
            check(*anchored_wheel(order), expected=k)
            cases += 1
    rng = Random(1964)
    for _ in range(200):
        check(*general_norm(rng))
    print(f"{cases} factorial-family native groups, 200 further rational triangle tests")
