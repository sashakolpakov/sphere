"""Check the mother action and first-return presentations after detaching two darts."""

from collections import Counter, defaultdict
from math import gcd

from verify_factorial_three_corner_registrations import compose, inverse, verify_caps
from verify_modular_corner_returns import cubic_chart, cycles, then
from verify_phase_port_cyclic_repair import cyclic_reduce, eliminate_short_rows


# Left site role, source colour, traversal sign.
P = ((14, 1, -1), (8, 1, 1), (17, 1, 1))
Q = ((17, 0, -1), (22, 0, 1), (1, 0, 1), (17, 1, 1))


def site(role, owner, registration):
    layer, offset = divmod(role, 6)
    visit = owner if offset < 2 else registration[owner]
    return 6 * len(registration) * layer + 6 * visit + offset


def detached(registration):
    p, minus, u = verify_caps(registration)
    h = compose(p, minus)
    n = len(h)
    e, r, t, labels = cubic_chart((range(n), p, compose(p, inverse(u))), h)
    phased = {site(role, i, registration) for i in range(len(registration))
              for role in (1, 17)}
    for i in range(n):
        for colour in range(3):
            left = 3 * i + colour
            right = 3 * (n + h[i]) + (colour + (i in phased)) % 3
            t[left], t[right] = right, left
    predecessor = inverse(r)
    for dart, letter in ((2, n + 1), (t[2], -n - 1)):
        r[predecessor[dart]], r[dart] = r[dart], dart
        labels[dart] = letter
    return e, r, t, labels


def darts_of(path, owner, registration, j):
    darts = []
    for role, colour, sign in path:
        left = 3 * site(role, owner, registration) + colour
        darts.append(left if sign > 0 else j[left])
    return darts


def add_returns(table, registration):
    e, r, t, labels = table
    j = then(r, t)
    new_e, new_r, new_t, new_labels = (list(row) for row in table)
    slots = defaultdict(list)
    for owner in range(len(registration)):
        for path, priority in ((P, 1), (Q, 0)):
            start = len(new_e)
            for dart in darts_of(path, owner, registration, j):
                index = len(new_e)
                for offset, corner in enumerate((dart, j[dart])):
                    order = priority if labels[corner] > 0 else -priority
                    slots[corner].append((order, index + offset))
                    new_labels.append(labels[corner])
                new_t.extend((index + 1, index))
                new_e.extend((None, None))
                new_r.extend((None, None))
            end = len(new_e)
            for previous in range(start + 1, end, 2):
                following = previous + 1 if previous + 1 < end else start
                new_e[previous], new_e[following] = following, previous
    for corner, entries in slots.items():
        ordered = [index for _, index in sorted(entries)]
        for old, new in zip([corner] + ordered, ordered + [r[corner]]):
            new_r[old] = new
    return new_e, new_r, new_t, new_labels


def check_action(table):
    e, r, t, labels = table
    identity = tuple(range(len(e)))
    assert then(e, e) == then(t, t) == identity
    assert then(then(t, r), t) == tuple(inverse(r))
    assert all(i != e[i] and labels[i] == labels[r[i]] == -labels[t[i]]
               for i in identity)
    orbit = {0}
    queue = [0]
    for i in queue:
        for other in (e[i], r[i]):
            if other not in orbit:
                orbit.add(other)
                queue.append(other)
    assert len(orbit) == len(e)
    assert len(cycles(r)) + len(cycles(then(r, e))) == len(e) // 2 + 2


def forest_words(table):
    e, r, t, labels = table
    j = then(r, t)
    vertices = cycles(then(r, e))
    at = {dart: i for i, vertex in enumerate(vertices) for dart in vertex}
    prefix = {}
    for root in range(len(vertices)):
        if root in prefix:
            continue
        prefix[root] = ()
        queue = [root]
        for tail in queue:
            for dart in vertices[tail]:
                head = at[j[dart]]
                if head not in prefix:
                    prefix[head] = prefix[tail] + (labels[dart],)
                    queue.append(head)
    return [cyclic_reduce(prefix[at[d]] + (letter,) +
                          tuple(-x for x in reversed(prefix[at[j[d]]])))
            for d, letter in enumerate(labels) if letter > 0]


def check(registration):
    k = len(registration)
    table = detached(registration)
    check_action(table)
    e, r, t, labels = table
    n = max(labels) - 1
    rows = [[labels[d] for d in orbit] for orbit in cycles(then(t, e))]
    positive = [w for w in rows if all(x > 0 for x in w)]
    assert len(rows) == 2 * len(positive)
    exceptional = [w for w in positive if n + 1 in w]
    assert len(exceptional) == exceptional[0].count(n + 1) == 1
    assert len(exceptional[0]) == 15 * k
    images, rest = eliminate_short_rows(n, [w for w in positive if n + 1 not in w])
    assert not rest and len(set(map(abs, images))) == 3 * k + 1
    if k == 1:
        names, relations = eliminate_short_rows(n + 1, forest_words(table))
        surviving = set(map(abs, names)) - {0}
        assert len(surviving) <= 1
        if surviving:
            assert gcd(*(abs(sum(1 if x > 0 else -1 for x in w))
                         for w in relations)) == 1
    j = then(r, t)
    hub = next(orbit for orbit in cycles(then(r, e)) if 1 in orbit)
    start = hub.index(1)
    hub = hub[start:] + hub[:start]
    assert len(hub) == 30 * k
    for i in range(k):
        a, b, c = (images[site(role, i, registration) + 1] for role in (0, 1, 17))
        for path, expected, start_position in ((P, [a, c], 30*k - 18*i - 1),
                                               (Q, [-c, -a, b, c], 30*k - 18*i - 3)):
            darts = darts_of(path, i, registration, j)
            assert (hub.index(darts[0]), hub.index(j[darts[-1]])) == (
                start_position, 12*i + 5)
            word = [images[abs(labels[d])] * (1 if labels[d] > 0 else -1) for d in darts]
            assert [x for x in word if x] == expected
    extended = add_returns(table, registration)
    check_action(extended)
    e2, r2, t2, labels2 = extended
    assert len(e2) == 182 * k
    assert max(map(len, cycles(then(r2, e2)))) <= 30
    rows2 = [cyclic_reduce(labels2[d] for d in orbit) for orbit in cycles(then(t2, e2))]
    images2, rest2 = eliminate_short_rows(n + 1, rows2)
    assert not rest2 and len(set(map(abs, images2))) == k + 1

    owner_of_name = {n + 1: 0}
    for i, packed_position in enumerate(registration):
        for role in range(24):
            owner_of_name[site(role, i, registration) + 1] = i
        for cap in range(4):
            owner_of_name[24*k + 4*packed_position + cap + 1] = i
    owner = [owner_of_name[abs(name)] for name in labels2]
    sizes = Counter(owner)
    assert len(sizes) == k and set(sizes.values()) == {182}
    assert all(owner[d] == owner[r2[d]] == owner[t2[d]] for d in range(len(owner)))
    crossing = {d for d in range(len(owner)) if owner[d] != owner[e2[d]]}
    traversals = [orbit for orbit in cycles(then(t2, e2)) if not crossing.isdisjoint(orbit)]
    assert len(traversals) == (2 if crossing else 0)
    if traversals:
        assert {t2[d] for d in traversals[0]} == set(traversals[1])


if __name__ == "__main__":
    for registration in ([0], [1, 0], [0, 1, 2, 3], [2, 0, 3, 1], [3, 0, 4, 1, 2]):
        check(registration)
    print("Verified the mother actions, local saturation, hub positions and free presentations.")
