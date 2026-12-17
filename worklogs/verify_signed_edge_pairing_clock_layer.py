"""Certify a signed C-clock and an independently selected noncrossing comparison."""
from itertools import permutations
from random import Random

from verify_growing_common_power_roots import compose, cycles, inverse


def build(mate, s, t):
    n = len(mate)
    clock = tuple((i+1) % n for i in range(n))
    ci, si, ti = map(inverse, (clock, s, t))
    p = compose(clock, mate)

    def dart(family, i, end):
        return 2*(family*n+i)+end

    a = list(range(16*n))
    h = a.copy()
    c = tuple(i ^ 1 for i in a)
    for i in range(n):
        # 0,1 are the two central horizontal families, 2,3 their common rungs.
        # 4,5 are the exterior numerical polygons, 6,7 their radial bonds.
        for j, k, flip in ((0, 1, 0), (2, 3, 1), (4, 5, 0), (6, 7, 0)):
            for e in (0, 1):
                u, v = dart(j, i, e), dart(k, p[i], e ^ flip)
                h[u], h[v] = v, u
        rings = [[(0, i, 0), (2, i, 0), (3, i, 0), (0, ci[i], 1), (6, i, 0)],
                 [(1, i, 0), (3, i, 1), (2, i, 1), (1, clock[i], 1), (7, i, 0)],
                 [(4, i, 0), (4, si[i], 1), (6, i, 1)],
                 [(5, i, 0), (5, ti[i], 1), (7, i, 1)]]
        for ring in rings:
            for j, u in enumerate(ring):
                a[dart(*u)] = dart(*ring[(j+1) % len(ring)])
    return tuple(a), c, tuple(h), p


def canonical(word):
    w = []
    for z in word:
        if w and w[-1] == -z:
            w.pop()
        else:
            w.append(z)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    if not w:
        return ()
    return min(tuple(seq[i:] + seq[:i]) for seq in (w, [-z for z in reversed(w)])
               for i in range(len(seq)))


def row_sets(mate, s, t):
    n = len(mate)
    a, c, h, p = build(mate, s, t)
    assert len(list(cycles(a))) - len(c)//2 + len(list(cycles(compose(a, c)))) == 2
    pi, ai = inverse(p), inverse(a)
    clock = tuple((i+1) % n for i in range(n))
    ci = inverse(clock)
    xs = [0]*n
    for i in range(n):
        if not xs[i]:
            xs[i], xs[mate[i]] = i+1, -i-1
    names, collapse = {}, {}
    raw_orbits = cycles(compose(h, compose(a, compose(h, ai))))
    for i in range(len(c)):
        if i in names:
            continue
        v = 1 + len(names)//4
        names[i] = names[c[i]] = v
        names[h[i]] = names[h[c[i]]] = -v
        family, j = divmod(i//2, n)
        expression = (xs[j], -xs[pi[j]], xs[j], xs[ci[j]],
                      xs[j], -xs[pi[j]], xs[j], -xs[pi[j]])[family]
        collapse[v], collapse[-v] = expression, -expression
    seen, actual, edges = set(), set(), {}
    for v in collapse:
        edges[v] = set()
    for circuit in raw_orbits:
        if circuit[0] in seen:
            continue
        seen.update(h[j] for j in circuit)
        raw = tuple(z for i in circuit for z in (-names[i], names[ai[i]]))
        w = canonical([collapse[z] for z in raw])
        if w:
            actual.add(w)
        elif len(raw) == 2:
            u, v = -raw[0], raw[1]
            for x, y in ((u, v), (-u, -v)):
                edges[x].add(y)
                edges[y].add(x)
    seen = set()
    for root in edges:
        if root not in seen:
            parts = [root]
            seen.add(root)
            for u in parts:
                for v in edges[u] - seen:
                    seen.add(v)
                    parts.append(v)
            assert set(parts) == {w for w in collapse if collapse[w] == collapse[root]}

    expected = set()
    for block in cycles(p):
        expected.add(canonical([xs[i] for i in block]*(1+len(block)%2)))
    linear = compose(pi, compose(t, p))
    li = inverse(linear)
    for block in cycles(compose(s, li)):
        expected.add(canonical([z for i in block for z in (xs[i], -xs[li[i]])]))
    expected.discard(())
    assert actual == expected
    return a, c, h, p, actual


def crossings(z, clock):
    # Geodesic equality for a noncrossing permutation in the supplied direction.
    n = len(z)
    return len(list(cycles(z)))+len(list(cycles(compose(inverse(z), clock)))) != n+1


def random_nc(order, rng):
    p = list(range(len(order)))

    def visit(slots):
        if not slots:
            return
        k = rng.randrange(1, min(5, len(slots))+1)
        positions = [0]+sorted(rng.sample(range(1, len(slots)), k-1))
        for j, v in enumerate(positions):
            p[slots[v]] = slots[positions[(j+1) % k]]
            visit(slots[v+1:positions[j+1] if j+1 < k else len(slots)])
    visit(order)
    return tuple(p)


def check_boundaries(mate, s, t):
    _, _, _, p, _ = row_sets(mate, s, t)
    n = len(p)
    # The central product before the new layer is obtained by deleting the
    # four exterior edge families and shortcutting them in the rotation.
    a, c, h, _ = build(mate, s, t)
    size = 8*n
    sub = []
    for i in range(size):
        j = a[i]
        while j >= size:
            j = a[j]
        sub.append(j)
    a, c, h = tuple(sub), tuple(c[:size]), tuple(h[:size])
    b = compose(a, c)
    x = compose(a, compose(h, compose(inverse(a), h)))
    for family, direction in ((0, 1), (1, -1)):
        for i in range(n):
            j = 2*(family*n+i)
            assert b[j] == 2*(family*n+(i+direction) % n)
            assert x[j] == 2*(family*n+(p[p[i]] if family == 0 else inverse(p)[inverse(p)[i]]))


if __name__ == '__main__':
    rng = Random(218)
    count = 0
    for n in (2, 4):
        clock = tuple((i+1) % n for i in range(n))
        perms = list(permutations(range(n)))
        sources = [u for u in perms if not crossings(u, inverse(clock))]
        targets = [u for u in perms if not crossings(u, clock)]
        for mate in perms:
            if any(mate[i] == i or mate[mate[i]] != i for i in range(n)):
                continue
            for s in sources:
                for t in targets:
                    check_boundaries(mate, s, t)
                    count += 1
    for n in (6, 8, 12, 20, 32, 60):
        for trial in range(15):
            order = list(range(n))
            rng.shuffle(order)
            mate = [0]*n
            for i, j in zip(order[::2], order[1::2]):
                mate[i], mate[j] = j, i
            s = random_nc(list(reversed(range(n))), rng)
            t = random_nc(list(range(n)), rng)
            check_boundaries(tuple(mate), s, t)
            count += 1
    print(f'{count} plane maps: exact Tietze identifications, cyclic relators, and both central boundaries verified.')
