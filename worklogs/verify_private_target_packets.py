"""Occurrence checks for repeated writes that retire one private target packet each."""
from verify_nested_pair_register_reset import (
    ed, faces, getface, hub_at, new_pair, point, rails, ring, split, transfer, word,
)


def cyclically_equal(a, b):
    if not a:
        return not b
    for orient in (b, list(reversed(b))):
        j = orient.index(a[0])
        if a == orient[j:] + orient[:j]:
            return True
    return False


def check(requests):
    n = len(requests)
    source = [[s + str(i) for s in ("s", "p", "t", "e")] for i in range(n)]
    packets = [[s + str(i) for s in ("a", "x", "c")] for i in range(n)]
    right = ["R" + str(i) for i in range(n)]
    names = sum(source + packets, []) + right
    ports = {name: (2 * i + 1, 0, 1) for i, name in enumerate(names)}
    t = ring(len(names))
    active = (0, 2)
    backing = (0, 3)
    unused = set(names)
    archived = []
    ordered = {name: ports[name] for name in right}
    for stage, (packet, index) in enumerate(requests):
        sour = source[stage]
        left, x, last = packets[packet]
        y = right[index]
        view = word(t, {k: ports[k] for k in sour + [x, y]}, active)
        i = view.index(sour[0])
        view = view[i:] + view[:i]
        if view[1] != sour[1]:
            view = [view[0]] + view[:0:-1]
        assert view[:4] == sour
        earlier, later = view[4:]
        d0, p, q, d1 = [ports[k] for k in sour]
        w1, hubs, _ = split(t, [p, ports[later]], active)
        inside = hub_at(t, q, hubs)
        outside, = [h for h in hubs if point(t, *h) != point(t, *inside)]
        assert point(t, *inside) == point(t, *hub_at(t, ports[earlier], hubs))
        w2, donors, _ = split(t, [q, ports[earlier]], inside)
        candidates = []
        for donor in donors:
            cell, corner = donor
            k, = [j for j in range(4) if point(t, cell, j) == point(t, 0, 0)]
            axis = ed(t, cell, k, corner)
            if faces(t, axis, point(t, *w1)) and faces(t, axis, point(t, *w2)):
                candidates.append((donor, axis))
        (middle, axis), = candidates
        other, = [h for h in donors if point(t, *h) != point(t, *middle)]
        physical_pair = new_pair(t, axis, w1, w2)
        pool, branches, _ = split(t, [d0, d1], backing)
        long = hub_at(t, ports[x], branches)
        transfer(t, d0, pool, outside)
        transfer(t, d1, pool, other)
        active, branches, _ = split(t, [ports[left], ports[last]], long)
        backing = hub_at(t, ports[y], branches)
        short = hub_at(t, ports[x], branches)
        assert point(t, *short) != point(t, *backing)
        tips = [hub_at(t, ports[g], [pool, middle]) for g in (left, last)]
        assert point(t, *tips[0]) != point(t, *tips[1])
        transfer(t, ports[left], active, tips[0])
        transfer(t, ports[last], active, tips[1])
        archived.append((earlier, w2, later, w1, physical_pair, x, short))
        unused.difference_update(sour + packets[packet] + [y])
        assert len({rails(t, ports[k], active) for k in unused}) <= 1
        assert cyclically_equal(word(t, ordered, backing), right)
        for a, u, b, v, edge, xx, cap in archived:
            getface(t, ports[a], u)
            getface(t, ports[b], v)
            assert {point(t, edge[0], j) for j in edge[1:]} == {point(t, *u), point(t, *v)}
            getface(t, ports[xx], cap)
            assert not faces(t, ed(t, *ports[xx]), point(t, *backing))
    assert t.isValid() and t.isSphere()
    assert t.size() == 2 * len(names) + 18 * n
    return t.size()


if __name__ == "__main__":
    result = check([(2, 4), (0, 1), (3, 2), (4, 0), (1, 3)])
    print(f"five writes, {result} tetrahedra, every right index and receipt checked")
