"""Test anonymous chart alignment by successively installing large stars."""

from itertools import permutations, product
from math import factorial
from random import Random

from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_twin_tour import orb, rank


def projection_onto(p, v, d):
    # The dimension added to the X incidence row rank by the labels
    # is precisely the dimension of the projected circulation space.
    def rows(t):
        return [sum(1 << i for i in row) for row in cycles(t)]

    x = rows(p) + rows(v)
    return rank(x + rows(d)) - rank(x) == len(cycles(d)) + 1 - len(orb(p, d)) - len(
        orb(v, d)
    )


def components(p, v, d, selected):
    n = len(d)
    rot = p + tuple(n + i for i in v)
    adj = tuple(
        (j + n) % (2 * n) if j % n in selected else d[j % n] + j // n * n
        for j in range(2 * n)
    )
    return len(orb(rot, adj))


def shore_isos(t, fixed_stars, s, u, root, pairs):
    # Enumerate rooted identifications compatible with uninstalled stars.
    src = tuple(row for row in cycles(u) if row[0] not in pairs)
    avail = set(fixed_stars)
    for tail in permutations(i for i in range(len(t)) if i != root):
        a = (root,) + tail
        if mul(t, a) != mul(a, s):
            continue
        images = tuple(frozenset(a[i] for i in row) for row in src)
        if set(images) == avail:
            yield a, images


def gamma_forest(p, v, d, selected):
    names = [
        {i: (side, j) for j, row in enumerate(orb(t, d)) for i in row}
        for side, t in enumerate((p, v))
    ]
    parent = {i: i for side in names for i in side.values()}

    def leader(i):
        while parent[i] != i:
            i = parent[i]
        return i

    forest = []
    for row in cycles(d):
        if row[0] in selected:
            a, b = [leader(ns[row[0]]) for ns in names]
            if a != b:
                forest.append(set(row))
                parent[a] = b
    return len(parent) - len(forest), forest


def install_tree(tree, a, b, u, w, s, t):
    # Order the rooted forest by numbered child stars in anonymous coordinates.
    anon = (a, b)
    ds = (u, w)
    comp = [
        {i: (j, r) for r, row in enumerate(orb(z, y)) for i in row}
        for j, (z, y) in enumerate(((s, u), (t, w)))
    ]
    nbr = {}
    records = {}
    for label in tree:
        ends = [
            next(z for z in cycles(ds[j]) if anon[j][z[0]] in label) for j in (0, 1)
        ]
        for j in (0, 1):
            here = comp[j][ends[j][0]]
            other = comp[1 - j][ends[1 - j][0]]
            shift = next(
                h
                for h, i in enumerate(ends[1 - j])
                if anon[1 - j][i] == anon[j][ends[j][0]]
            )
            nbr.setdefault(here, []).append((ends[j], other))
            records[here, other] = (ends[1 - j], shift)

    def encode(root, parent):
        children = sorted((z, y) for z, y in nbr.get(root, []) if y != parent)
        return (
            records[parent, root] if parent is not None else None,
            [z for z, _ in children],
            [encode(y, root) for _, y in children],
        )

    installed = {}

    def decode(record, side):
        _, z, children = record
        for source, child in zip(z, children, strict=True):
            target, h = child[0]
            for i, r in zip(source, target[h:] + target[:h], strict=True):
                lft, rgt = (i, r) if side == 0 else (r, i)
                installed[lft] = rgt
            decode(child, 1 - side)

    decode(encode((0, 0), None), 0)
    assert len(installed) == sum(map(len, tree))
    assert all(a[i] == b[r] for i, r in installed.items())
    return installed


def verify(p, v, d, rng, root=None):
    n = len(d)
    rows = cycles(d)
    for flags in product((False, True), repeat=len(rows)):
        selected = {i for yes, row in zip(flags, rows) if yes for i in row}
        assert components(p, v, d, selected) == gamma_forest(p, v, d, selected)[0]
    a, b = [tuple(rng.sample(range(n), n)) for _ in range(2)]

    if root is not None:
        a = (root,) + tuple(i for i in a if i != root)

    def anon(t, a):
        return mul(inv(a), t, a)

    s, t, u, w = anon(p, a), anon(v, b), anon(d, a), anon(d, b)
    ncomponents, tree = gamma_forest(p, v, d, set(range(n)))
    assert ncomponents == 1
    if len(tree) == 1:
        tree = []
    installed = install_tree(tree, a, b, u, w, s, t)
    selected = {i for z in tree for i in z}
    largest = 1
    for j in range((n - 1).bit_length(), -1, -1):
        k = 1 << j
        if not any(k < 2 * len(row) <= 2 * k for row in rows):
            continue
        stars = [frozenset(row) for row in rows if row[0] not in selected]
        left = list(shore_isos(p, stars, s, u, a[0], installed))
        right = list(shore_isos(v, stars, t, w, b[0], set(installed.values())))

        def current(h, k=k):
            return tuple(z for z in h if 2 * len(z) > k)

        images = set()
        chosen = None
        for (aa, za), (bb, zb) in product(left, right):
            if any(aa[i] != bb[r] for i, r in installed.items()):
                continue
            restriction = (current(za), current(zb))
            images.add(restriction)
            if (aa, bb) == (a, b):
                chosen = restriction
        assert chosen in images
        size = len(images)
        largest = max(largest, size)
        assert factorial(2 * len(chosen[0])) % size == 0
        for i in range(2, k + 1):
            while size % i == 0:
                size //= i
        assert size == 1

        def indexed(c, used, labels, k=k):
            parts = (z for z in cycles(c) if z[0] not in used and 2 * len(z) > k)
            return dict(zip(labels, parts, strict=True))

        l = indexed(u, installed, chosen[0])
        r = indexed(w, set(installed.values()), chosen[1])
        for label, z in l.items():
            y = r[label]
            offset = next(q for q, h in enumerate(y) if b[h] == a[z[0]])
            installed.update(zip(z, y[offset:] + y[:offset]))
            selected.update(label)
    assert len(installed) == n
    # Final identities are recovered from the installed pairs and one dart.
    f = {0: a[0]}
    g = {}
    match = {r: i for i, r in installed.items()}
    stack = [(False, 0)]
    while stack:
        other, i = stack.pop()
        src, dst, theta, phi, link = (
            (g, f, t, v, match) if other else (f, g, s, p, installed)
        )
        for h, j, val, colour in [
            (src, theta[i], phi[src[i]], other),
            (dst, link[i], src[i], not other),
        ]:
            if j not in h:
                stack.append((colour, j))
                h[j] = val
            assert h[j] == val
    assert len(f) == len(g) == n
    assert all(f[u[i]] == d[f[i]] and g[w[i]] == d[g[i]] for i in range(n))
    return largest


def main():
    rng = Random(1026)
    stats = []
    for n in range(2, 8):
        for _ in range(48):
            p, v, d = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            if any(len(orb(a, b)) > 1 for a, b in [(p, d), (v, d), (p, v)]):
                continue
            if projection_onto(p, v, d):
                stats.append(verify(p, v, d, rng))
    multi = 0
    for n in range(2, 8):
        for _ in range(60):
            p, v, d = [tuple(rng.sample(range(n), n)) for _ in range(3)]
            if len(orb(p, v)) != 1 or len(orb(p, d)) + len(orb(v, d)) <= 2:
                continue
            if projection_onto(p, v, d):
                stats.append(verify(p, v, d, rng))
                multi += 1
    print(multi, "with more than two target vertices")
    # The first shore has two equivalent arms even with the centre rooted.
    n = 9
    p = from_cycles([(0, 3), (1, 6), (2,), (4,), (5,), (7,), (8,)])
    d = from_cycles([(2, 1, 0), (5, 4, 3), (8, 7, 6)])
    v = tuple((i + 1) % n for i in range(n))
    assert projection_onto(p, v, d)
    stats.append(verify(p, v, d, rng, 2))
    print(len(stats), "chart alignments checked, largest band image", max(stats))
    assert max(stats) > 1


if __name__ == "__main__":
    main()
