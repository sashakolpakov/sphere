"""Order A4 orbits and check both rank costs and the packet reconstruction."""

from collections import Counter
from random import Random

from verify_flag_matching_closure import state
from verify_hexagon_strips import diagram, flags
from verify_residue_complements import cycles, mul
from verify_split_vertex_angles import count, flag_matchings, regina


def strips(length):
    packets, mates = diagram(length)
    u, v = flags(packets, mates)
    index = {x: j for j, x in enumerate(u)}
    a = {}
    for i in range(0, len(index), 3):
        for k in range(3):
            a[i + k] = i + (k + 1) % 3
    return tuple(a.values()), *(tuple(index[g[x]] for x in u) for g in (u, v))


def check(tables, order):
    a, u, v = tables
    sigma, B = mul(u, v), mul(v, a)
    n = len(order)
    assert all(B[B[i]] == i != B[i] for i in range(12 * n))
    assert set(map(len, cycles(mul(a, u)))) == {3}
    assert all(i // 12 == u[i] // 12 == a[i] // 12 for i in range(12 * n))
    pos = {i: j for j, i in enumerate(order)}
    words = cycles(sigma)
    E = len(words) // 2
    assert sum(len(cycles(g)) for g in (sigma, B, mul(sigma, B))) == 12 * n + 2 * (
        E - n
    )
    earlier = [0] * n
    loops = 0
    for x, y, z in cycles(a):
        i, j = x // 12, v[x] // 12
        assert j == v[y] // 12 == v[z] // 12
        earlier[i] += pos[j] < pos[i]
        loops += i == j
    assert loops % 2 == 0
    c = Counter(earlier)
    d = 5 * c[0] + 3 * c[1] + c[2] - E + 1
    assert d == c[3] + 3 * c[4] + loops - (E - n) + 1
    if not loops:
        minima = 0
        for word in words:
            h = [pos[x // 12] for x in word]
            minima += sum(h[j - 1] > t < h[(j + 1) % len(h)] for j, t in enumerate(h))
        assert minima == 2 * (d + E + c[0] - 1)

    known = set()
    start = set()
    for i in order:
        sites = range(12 * i, 12 * i + 12)
        labels = {x: min(x, u[x]) for x in sites}
        for x in sorted(sites, key=lambda x: x not in known):
            r, s = labels[x], labels[a[x]]
            if r == s:
                continue
            if x not in known:
                start.update((x, B[x]))
            for y in sites:
                if labels[y] == s:
                    labels[y] = r
        assert len(set(labels.values())) == 1
        known.update(sites)
        known.update(B[x] for x in sites)
    assert len(start) // 2 <= d + E - 1
    ends, edges, local = state(a, u, v, sigma, B, start)
    charge = E + 1 - count(ends)
    assert count(edges) == 1 and 0 <= charge <= d
    # Replay solely from the starting pairs, checking all local paths.
    parent = list(range(12 * n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def install(x):
        parent[root(x)] = root(a[x])

    for x, y in enumerate(u):
        parent[root(x)] = root(y)
    for x in start:
        install(x)
    assert all(root(x) == root(y) for x, y in local.items())
    for i in order:
        sites = range(12 * i, 12 * i + 12)
        assert len({root(x) for x in sites}) == 1
        for x in sites:
            install(B[x])
    return d, charge


if __name__ == "__main__":
    rng = Random(771)
    for ex in (
        regina.Example3.threeSphere,
        regina.Example3.sphere,
        regina.Example3.simplicialSphere,
    ):
        inputs = flag_matchings(ex())
        print(len(inputs[0]) // 12, check(inputs, list(range(len(inputs[0]) // 12))))
    for length in (0, 1, 4, 8, 50):
        inputs = strips(length)
        ids = list(range(len(inputs[0]) // 12))
        best = check(inputs, ids)
        assert best[0] <= 384
        rng.shuffle(ids)
        print(len(ids), best, check(inputs, ids))
