"""Check the four return words and the disk-decoration fibres.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_telescopic_sphere_subgroups.py
"""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb

from verify_alternating_johansson_pairs import compose, cycles, inverse, transitive
from verify_edge_orbit_sphere_registration import triangulation
from verify_two_tree_sphere_registrations import presentation


def disk_decorations(k):
    cycle = tuple((i + 1) % k for i in range(k))
    identity = tuple(range(k))
    involutions = {p for p in permutations(identity) if compose(p, p) == identity}
    lengths = {p: k - len(cycles(p)) for p in involutions}
    for a, b in product(involutions, repeat=2):
        c = compose(b, compose(a, cycle))
        if c not in involutions or lengths[a] + lengths[b] + lengths[c] != k - 1:
            continue
        assert compose(a, compose(b, c)) == cycle
        yield a, b, c


def disk_check(k):
    fixed = [0] * k
    for triple in disk_decorations(k):
        for shift in range(k):
            if all(
                p[(j + shift) % k] == (p[j] + shift) % k
                for p in triple
                for j in range(k)
            ):
                fixed[shift] += 1
    expected = [0] * k
    expected[0] = 3 * comb(2 * k + 1, k - 1) // (2 * k + 1)
    if k % 2 == 0:
        h = k // 2
        expected[h] = 3 * h * comb(2 * h, h) // (h + 1)
    assert fixed == expected, (fixed, expected)
    return fixed[0], fixed[k // 2] if k % 2 == 0 else 0


def unbased_fibre_check():
    # r=g=(0123); rg has two 2-cycles and rg^-1 fixes every sheet.
    long_choices = list(disk_decorations(4))
    short_choices = list(disk_decorations(2))
    rg_choices = []
    for a, b in product(short_choices, repeat=2):
        rg_choices.append(
            tuple(
                tuple(2 * (a, b)[j % 2][c][j // 2] + j % 2 for j in range(4))
                for c in range(3)
            )
        )
    records = set()
    for r, g, rg in product(long_choices, long_choices, rg_choices):
        rows = r + g + rg
        records.add(
            min(
                tuple(
                    tuple((p[(j - shift) % 4] + shift) % 4 for j in range(4))
                    for p in rows
                )
                for shift in range(4)
            )
        )
    assert len(records) == (28**2 * 9 + 12**2 * 9) // 4 == 2088
    return len(records)


def matching_pair(rows):
    m = len(rows[0])
    return tuple(tuple(m + x for x in a) + inverse(b) for a, b in (rows[:2], rows[2:]))


def return_curves(r, g):
    """Signed oriented edges. Number the r-edges 1,...,d and the g-edges d+1,...,2d."""
    d, back = len(r), inverse(g)
    words = [tuple(1 + x for x in c) for c in cycles(r)]
    words.extend(tuple(d + 1 + x for x in c) for c in cycles(g))
    for nxt, backwards in ((g, False), (back, True)):
        for c in cycles(compose(nxt, r)):
            steps = []
            for x in c:
                u = r[x]
                steps.extend([1 + x, -(d + 1 + back[u]) if backwards else d + 1 + u])
            words.append(tuple(steps))
    return words


def normalize_curve(c):
    c = tuple(c)
    rev = tuple(-v for v in reversed(c))
    return min(s[i:] + s[:i] for s in (c, rev) for i in range(len(s)))


def coloured_curves(r, g):
    d, m = len(r), len(r) // 2
    darts = [{} for _ in range(d)]
    for block, p in enumerate((r, g)):
        for x, y in enumerate(p):
            colour = 2 * block + (x >= m)
            edge = 1 + block * d + x
            darts[x][colour], darts[y][colour] = (y, edge), (x, -edge)
    words = []
    for a, b in combinations(range(4), 2):
        remaining = set(range(d))
        while remaining:
            start = x = min(remaining)
            c, word = a, []
            while x in remaining:
                remaining.remove(x)
                x, e = darts[x][c]
                word.append(e)
                c = b if c == a else a
            assert x == start and c == a
            words.append(normalize_curve(word))
    return sorted(words)


def disk_group(r, g, words):
    parent = list(range(len(r)))

    def component(v):
        while parent[v] != v:
            v = parent[v]
        return v

    labels = {}
    for i, p in enumerate((r, g)):
        for x, y in enumerate(p):
            a, b = component(x), component(y)
            if a != b:
                parent[a] = b
            else:
                labels[1 + i * len(r) + x] = len(labels) + 1
    relators = [
        [labels[abs(v)] * (1 if v > 0 else -1) for v in word if abs(v) in labels]
        for word in words
    ]
    return presentation(len(labels), relators)


def native_check(m):
    counts = Counter()
    identity = tuple(range(m))
    for tail in product(tuple(permutations(identity)), repeat=3):
        rows = (identity,) + tail
        r, g = matching_pair(rows)
        if not transitive(r, g):
            continue
        words = return_curves(r, g)
        assert sorted(map(normalize_curve, words)) == coloured_curves(r, g)
        group = disk_group(r, g, words)
        tri = triangulation(rows)
        assert tri.isValid() and group.abelianisation() == tri.homology()
        group.simplify()
        if group.countGenerators() == 0:
            assert tri.isSphere()
            counts["sphere"] += 1
        elif not tri.homology().isTrivial():
            assert not tri.isSphere()
            counts["homology obstruction"] += 1
        else:
            counts["undecided by simplification"] += 1
    return dict(counts)


if __name__ == "__main__":
    print("disk (all, half-turn)", [disk_check(k) for k in range(1, 8)])
    print("unbased decorations of r=g=(0123)", unbased_fibre_check())
    for m in range(1, 4):
        print("degree", 2 * m, native_check(m))
