"""Verify support compression in cube-root alignment, using forced test tables."""

from itertools import product

from verify_relative_involutions import binary_rank, cycles
from verify_short_common_returns import close_orbit, coordinates, independent


def check(j, z, l):
    # Any proposed unresolved set with no singleton row works in the argument.
    k, w, a = coordinates(j, z)
    n = len(j)
    good = binary_rank(k, z) == n
    v = {j[i] for i in l}
    s = l | v
    full = set()
    labels = {i: i for i in l}

    def join(i, t):
        u, b = labels[i], labels[t]
        for p in l:
            if labels[p] == b:
                labels[p] = u

    for i in l:
        join(i, w[i])
    for i in range(n):
        touch = [d if d in l else j[d] for d in (i, k[i], z[i]) if d in s]
        assert len(touch) != 1
        if len(touch) == 2:
            join(*touch)
        if len(touch) == 3:
            full.add(i)
    d = independent(j, z, l)
    assert full == d | {j[i] for i in d}
    internal = [c for c in cycles(k) if c[0] in d]
    cube_id = {}
    for perm_cycle in cycles([k[k[k[i]]] for i in range(n)]):
        if perm_cycle[0] in d:
            assert len({labels[i] for i in perm_cycle}) == 1
            cube_id.update(dict.fromkeys(perm_cycle, perm_cycle[0]))
    for c in cycles(w):
        portion = set(c) & d
        if not portion:
            continue
        assert all(w[i] == k[k[k[i]]] for i in portion if w[i] in d)
        assert len({cube_id[i] for i in portion}) <= max(1, len(c) // 2)
    prime = {i for c in internal if len(c) % 3 for i in c}
    unmarked = set(labels.values()) - {labels[t] for t in prime}
    bit = {x: b for b, x in enumerate(sorted(unmarked))}
    zeros = 0
    for values in product(range(2), repeat=len(bit)):
        h = [
            values[bit[labels[i]]] if i in l and labels[i] in bit else 0
            for i in range(n)
        ]
        x = [h[i] ^ h[j[i]] for i in range(n)]
        y = [x[i] ^ x[k[i]] ^ x[z[i]] for i in range(n)]
        assert all(i in full or t == 0 for i, t in enumerate(y))
        for c in internal:
            assert len({y[i] for i in c}) == 1
            assert all(h[i] == h[k[k[k[i]]]] for i in c)
            assert all(y[i] == h[i] ^ h[k[i]] ^ h[k[k[i]]] for i in c)
        zeros += not any(y)
    if good:
        assert zeros == 1 and len(bit) <= sum(len(c) % 3 == 0 for c in internal)
    g = {j[i]: j[w[i]] for i in l}
    known = {i: j[i] for i in range(n) if i not in s}

    def put(i, b):
        assert j[i] == b
        known[i] = b
        known[b] = i

    cube = {i: w[a[g[w[a[i]]]]] for i in prime}
    for i in prime:
        orbit = [i]
        while cube[orbit[-1]] != i:
            orbit.append(cube[orbit[-1]])
        target = orbit[pow(3, -1, len(orbit))] if len(orbit) > 1 else i
        assert k[i] == target
        put(i, z.index(target))
    for i in unmarked:
        put(i, j[i])
    while True:
        old = len(known)
        for i in l & known.keys():
            put(w[i], g[known[i]])
        for i in range(n):
            if i in known:
                mid = z[known[i]]
                if mid in known:
                    put(z[i], a[known[mid]])
                if z[i] in known:
                    put(mid, a[known[z[i]]])
            if z[i] in known and a[known[z[i]]] in known:
                put(i, z.index(known[a[known[z[i]]]]))
        if len(known) == old:
            break
    assert len(known) == n
    return len(internal), len(bit), zeros


if __name__ == "__main__":
    for m in (1, 2, 3, 6):
        j, z = close_orbit(m)
        print(
            "Orbit length, full orbits, uncovered components, binary kernel size",
            m,
            *check(j, z, set(range(2 * m))),
        )
