"""Check the local rotations and actual cyclic words for cubic row transfers."""

from itertools import permutations, product

from verify_mixed_cubic_substitution import add_turns, dart, relative, rotations
from verify_three_phase_planar_interpolations import cycles, orbits
from verify_three_phase_planar_interpolations import product as compose


def free_reduce(word):
    reduced = []
    for x in word:
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    return reduced


def extras(start):
    return tuple(tuple(range(start + k, start + k + 3)) for k in (0, 3, 6))


def local_rotations(order, owner, signs, added, before, after):
    # Each added triple of occurrence names belongs to N, Y, Z respectively.
    others = list(before) + list(after)
    sites = list(order) + [i for u in others for block in added[u] for i in block]
    names = {site: i for i, site in enumerate(sites)}

    def port(site, plus):
        return dart(names[site], plus)

    internal = {}

    def pair(a, b):
        assert a not in internal and b not in internal and a != b
        internal[a], internal[b] = b, a

    boundary = {(u, p): port(u, p) for u in order for p in (True, False)}
    for p, inner_out in ((signs[owner], reversed(before)), (not signs[owner], after)):
        prev = port(owner, p)
        for u in inner_out:
            n, _, _ = added[u]
            pair(prev, port(n[0], False))
            prev = port(n[0], True)
        boundary[owner, p] = prev

    strips = []
    for u in others:
        n, y, z = added[u]
        pair(port(u, signs[u]), port(z[1], True))
        boundary[u, signs[u]] = port(z[0], True)
        # Turns in V=Z Y^-1 N, H=Y Y^-1 N. Z's other two minus
        # incidences are the two ends of a strip inserted on the exit from s.
        for a, b in (
            ((z[2], False), (y[0], False)),
            ((y[0], True), (n[1], True)),
            ((n[1], False), (z[2], True)),
            ((y[1], False), (y[2], False)),
            ((y[2], True), (n[2], True)),
            ((n[2], False), (y[1], True)),
        ):
            pair(port(*a), port(*b))
        strips += [port(z[0], False), port(z[1], False)]

    ends = [boundary[u, p] for u in order for p in (True, False)] + strips
    assert not set(ends).intersection(internal) and len(ends) + len(
        internal
    ) == 2 * len(sites)
    expected, _ = relative(rotations(3, [(0, 1, 2)]), {}, list(range(6)))
    quarters = {frozenset((0, 2, 4)), frozenset((1, 3, 5))}
    for a in range(6, len(ends), 2):
        expected[a], expected[a + 1] = a + 1, a
        quarters.add(frozenset((a, a + 1)))
    blocks = [block for u in others for block in added[u]]
    partial = [internal.get(i, i) for i in range(2 * len(sites))]
    for flips in product((False, True), repeat=len(blocks)):
        orders = [order] + [
            tuple(reversed(b)) if f else b for b, f in zip(blocks, flips)
        ]
        rot = rotations(len(sites), [[names[i] for i in b] for b in orders])
        boundary_return, faces = relative(rot, internal, ends)
        if boundary_return == expected and faces == 3 * len(others):
            components = {
                frozenset(k for k, e in enumerate(ends) if e in comp)
                for comp in orbits([rot, partial])
            }
            if components == quarters:
                return orders
    raise AssertionError((order, owner, signs, before, after))


def check_local():
    added = {i: extras(3 + 9 * i) for i in range(3)}
    for owner in range(3):
        others = [i for i in range(3) if i != owner]
        for signs in product((False, True), repeat=3):
            for insertion in [tuple(others[:1]), *permutations(others)]:
                before = [i for i in insertion if signs[i] == signs[owner]]
                after = [i for i in insertion if signs[i] != signs[owner]]
                for order in ((0, 1, 2), (0, 2, 1)):
                    local_rotations(order, owner, signs, added, before, after)


def chart(rows, signs, orders):
    n = sum(map(len, rows))
    assert sorted(i for row in rows for i in row) == list(range(n))
    assert sorted(i for order in orders for i in order) == list(range(n))
    turn = {}
    for row in rows:
        add_turns(turn, [(dart(i, signs[i]), dart(i, not signs[i])) for i in row])
    w = rotations(n, orders)
    jp = tuple(turn[i] for i in range(2 * n))
    return len(orbits([w, jp])), len(cycles(w)) - n + len(cycles(compose(w, jp)))


def check(words, orders, owners):
    """Keep exact names on darts moved from an original word to a new U row."""
    g = len(words)
    labels = [abs(x) for row in words for x in row]
    signs = [x > 0 for row in words for x in row]
    rows = []
    offset = 0
    for word in words:
        rows.append(list(range(offset, offset + len(word))))
        offset += len(word)
    for r, order in enumerate(orders, 1):
        assert len(order) == 3 and sorted(order) == [
            i for i, x in enumerate(labels) if x == r
        ]
    assert len(owners) == len(rows) == g and all(
        o in row for o, row in zip(owners, rows)
    )
    assert len({labels[o] for o in owners}) == g
    assert chart(rows, signs, orders) == (1, 2)
    added = {}
    for u in range(3 * g):
        if u in owners:
            continue
        new = extras(len(labels))
        added[u] = new
        for block in new:
            labels.extend([max(labels) + 1] * len(block))
            signs.extend([True] * len(block))

    new_orders = []
    blocks = {}
    for o in owners:
        old_order = orders[labels[o] - 1]
        others = sorted(i for i in old_order if i != o)
        before = [u for u in others if signs[u] == signs[o]]
        after = [u for u in others if signs[u] != signs[o]]
        for u in others:
            signs[added[u][0][0]] = u in before
        blocks[o] = (
            [added[u][0][0] for u in before] + [o] + [added[u][0][0] for u in after]
        )
        new_orders.extend(local_rotations(old_order, o, signs, added, before, after))

    images = {i: [i] for i in range(1, g + 1)}
    for n, _, _ in added.values():
        images[labels[n[0]]] = []

    def value(i):
        v = images[labels[i]]
        return v if signs[i] else [-x for x in reversed(v)]

    transformed = []
    auxiliary = []
    for row, o in zip(rows, owners):
        pivot = row.index(o)
        others = row[pivot + 1 :] + row[:pivot]
        block = blocks[o][:]
        for u in reversed(others):
            n, y, z = added[u]
            s = block[0]
            signs[z[1]], signs[y[0]], signs[y[2]] = False, False, False
            auxiliary.extend(((z[1], u, s), (z[2], y[0], n[1]), (y[1], y[2], n[2])))
            images[labels[z[0]]] = images[labels[y[0]]] = value(u) + value(s)
            block[0] = z[0]
        transformed.append(block)
    assert len(transformed + auxiliary) == len(new_orders) == 7 * g
    assert all(len(row) == 3 for row in transformed + auxiliary)
    for order in new_orders:
        assert len({labels[i] for i in order}) == 1
    assert chart(transformed + auxiliary, signs, new_orders) == (1, 2)
    for word, new_row in zip(words, transformed):
        expanded = [x for i in new_row for x in value(i)]
        assert any(word[k:] + word[:k] == expanded for k in range(len(word)))
    for new_row in auxiliary:
        assert not free_reduce([x for i in new_row for x in value(i)])


def k4():
    # Actual one-tetrahedron native K4 pairing, all four triples rotate forwards.
    turn = (3, 6, 9, 0, 11, 7, 1, 5, 10, 2, 8, 4)
    match = (3, 5, 4, 0, 2, 1, 10, 9, 11, 7, 6, 8)
    assert {tuple(sorted((i // 3, turn[i] // 3))) for i in range(12)} == {
        (i, j) for i in range(4) for j in range(i + 1, 4)
    }
    used = set()
    position = {}
    words = []
    for orbit in cycles(compose(match, turn)):
        if orbit[0] in used:
            continue
        word = []
        for i in orbit:
            used.update((i, match[i]))
            position[i] = position[match[i]] = len(position) // 2
            word.append((1 + i // 6) * (1 if i % 6 < 3 else -1))
        words.append(word)
    orders = [tuple(position[i] for i in group) for group in ((0, 1, 2), (6, 7, 8))]
    labels = [abs(i) for word in words for i in word]
    offset = len(words[0])
    for x in range(offset):
        for y in range(offset, len(labels)):
            if labels[x] != labels[y]:
                check(words, orders, [x, y])


def main():
    check_local()
    k4()
    for o in (1, 3, 5):
        check([[1], [-2, 1, 2, 1, 2]], [(0, 2, 4), (1, 3, 5)], (0, o))
    check([[1, 1, 1]], [(0, 1, 2)], (1,))
    print(
        "Checked all local signs, owner strips, the native K4, and the complete 7g cubic lists."
    )


if __name__ == "__main__":
    main()
