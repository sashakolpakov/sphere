"""Compare lifts, colours and noncommuting Schreier labels for the reversed clock."""

from itertools import combinations

from verify_schreier_separator_rank import mapped_graph
from verify_three_moved_letters import cycles, inverse, mul, orbit_labels


def check():
    m = (3, 5, 7, 0, 6, 1, 4, 2)
    l = (1, 2, 3, 4, 5, 6, 7, 0)
    n = len(m)
    unit = tuple(range(3))
    s = [unit] * n
    for i, g in zip((6, 0, 7, 1), ((0, 2, 1), (1, 2, 0), (1, 2, 0), (1, 0, 2))):
        s[i] = g
        s[m[i]] = inverse(g)
    assert mul(s[0], s[1]) != mul(s[1], s[0])
    il = inverse(l)
    for i, j in enumerate(m):
        assert mul(s[i], s[il[i]]) == s[il[j]]
    f = mul(l, m)
    ff = mul(l, mul(f, il))
    assert orbit_labels(ff, m)[1] == 1
    assert len(cycles(f)) + len(cycles(mul(ff, m))) == n // 2 + 2
    w = mul(mul(l, mul(m, il)), mul(m, l))
    assert inverse(w) == mul(mul(il, mul(m, l)), mul(m, il))
    source, map_edge, ends, image = mapped_graph(m, l)
    potentials = {x: unit if x < n else s[il[x - n]] for x in image}
    # Store oriented target labels using the central occurrence of every edge.
    darts = [d for i, j in enumerate(m) if i < j for d in (il[i], i, m[il[j]])]
    reverse = [d > m[d] for d in darts]
    labels = {}
    for a, (u, v) in enumerate(source):
        e = map_edge[a]
        if a % 3 == 1:
            labels[e] = mul(potentials[u], inverse(potentials[v]))
    for a, (u, v) in enumerate(source):
        val = mul(potentials[u], inverse(potentials[v]))
        assert val == (
            inverse(labels[map_edge[a]]) if reverse[a] else labels[map_edge[a]]
        )

    # Subdivide, giving each midpoint the potential at the starting lift in
    # target orientation. All first half-edges then have the identity label.
    halves = []
    for a, (x, y) in enumerate(source):
        if reverse[a]:
            x, y = y, x
        z = 2 * n + a
        e = map_edge[a]
        assert (image[x], image[y]) == ends[e]
        image[z] = n + e
        potentials[z] = potentials[x]
        halves.extend(((x, z), (z, y)))
    slots = {v: {} for v in set(image.values())}
    colours = {}
    for x, y in halves:
        u, v = image[x], image[y]
        forbidden = slots[u].keys() | slots[v].keys()
        a = next(t for t in range(71) if t not in forbidden)
        slots[u][a] = x
        slots[v][a] = y
        colours.setdefault((u, v), []).append(a)

    def change(v, i, j):
        return mul(inverse(potentials[slots[v][i]]), potentials[slots[v][j]])

    for (u, v), entries in colours.items():
        for a, b in combinations(entries, 2):
            assert change(u, a, b) == change(v, a, b)
    for v, incident in slots.items():
        ref = min(incident)
        for a, b, c in combinations(incident, 3):
            assert mul(change(v, a, b), change(v, b, c)) == change(v, a, c)
        for a, x in incident.items():
            assert mul(potentials[incident[ref]], change(v, ref, a)) == potentials[x]


if __name__ == "__main__":
    check()
    print(
        "Verified the reversed word, all three lifts, colour relations and reconstruction in S3."
    )
