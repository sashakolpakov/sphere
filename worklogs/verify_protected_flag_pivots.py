"""Check the protected distant pivot bound, using exact binary cofactors."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

from verify_two_entry_growth import inverse, pivot, reverse, view


def priorities(c, weak=False):
    low = {j for j, col in c.items() if len(col) == 2}
    own = {x: j for j in low for x in c[j]}
    assert len(own) == 2 * len(low)
    contacts = {
        j: {own[x] for x in col if x in own}
        for j, col in c.items()
        if len(col) == 3 and col & own.keys()
    }
    q = Counter(u for owners in contacts.values() for u in owners)
    rich = {u for u in low if q[u] >= 2}
    multiple = {j for j, v in contacts.items() if len(v) > 1}
    single = contacts.keys() - multiple
    pairs = [
        (j, k) for j in single for k in single if j != k and (c[j] & c[k]) - own.keys()
    ]
    thin = {j for j, v in contacts.items() if v - rich}
    for d in [3, 2]:
        for j in sorted(multiple - thin):
            if len(contacts[j]) == d:
                return "A" + str(d), min(contacts[j]), thin
    for j in sorted(multiple):
        if contacts[j] & rich:
            return "A1", min(contacts[j] & rich), multiple
    if not weak or not multiple:
        for j, k in pairs:
            if not {j, k} & thin:
                return "B2", min(contacts[j]), multiple
    if multiple:
        return "A0", min(contacts[min(multiple)]), set(contacts)
    if pairs:
        return "B1", min(contacts[pairs[0][0]]), set(contacts)
    return "other", None, set(contacts)


def clear(a, u, j):
    _, cols = view(a)
    i, h = sorted(cols[u])
    assert (inverse(a)[j] >> i) & 1
    assert not cols[u] & cols[j]
    pivot(a, i, j)
    pivot(a, h, u)
    for x in cols[j]:
        reverse(a, x)
    assert inverse(a) is not None
    return view(a)[1]


def end(rng, d, high):
    edges = [{2 * i, 2 * i + 1} for i in range(d)]
    tops = (
        [{0, 2, 9, 10}, {1, 3, 11, 12}]
        if d == 2
        else [{0, 2, 6, 7}, {1, 4, 8, 9}, {3, 5, 10, 11}]
    )
    if high:
        tops[0].remove(9)
        tops[0].add(4)
    init = edges + tops + [{0, 2, 4}]
    # Fill the other ordinary incidences on the active rows separately.
    for i in range(d):
        init.append({2 * i + 1, 13 + 2 * i, 14 + 2 * i})
    extra = [i for i in range(27) for _ in range(3 - sum(i in col for col in init))]
    assert len(extra) % 3 == 0 and min(extra) >= 2 * d
    for _ in range(2000):
        rng.shuffle(extra)
        tail = [set(extra[k : k + 3]) for k in range(0, len(extra), 3)]
        if all(len(t) == 3 for t in tail):
            return init + tail
    raise AssertionError("filling failed")


def example(d):
    rng = Random(73085 + d)
    for _ in range(3000):
        left = end(rng, d, False)
        right = end(rng, d, d == 2)
        n = 224
        strip = [{(i + j) % n + 27 for j in range(3)} for i in range(n)]
        offset = n + 27
        right = [{x + offset for x in col} for col in right]
        # Retain a long stretch of cubic columns between the two tests.
        for box, start in [(left, 0), (right, n // 2)]:
            for t in range(2):
                x = rng.choice(sorted(box[-1 - t]))
                y = rng.choice(sorted(strip[start + t]))
                box[-1 - t].remove(x)
                box[-1 - t].add(y)
                strip[start + t].remove(y)
                strip[start + t].add(x)
        cols = left + strip + right
        a = {x: 0 for x in range(len(cols))}
        for j, col in enumerate(cols):
            for x in col:
                a[x] |= 1 << j
        inv = inverse(a)
        j = offset + 2 * d
        if not inv or not inv[j] & 1:
            continue
        # Inert copies put the example above the small threshold.
        for _ in range(201):
            k = len(a)
            a.update({k + h: b << k for h, b in enumerate((7, 11, 22, 50, 44, 56))})
        rows, c = view(a)
        label, u, ban = priorities(c)
        assert label == "A" + str(d) and u == 0 and j not in ban
        reach = set(c[u])
        for _ in range(51):
            reach.update(set().union(*(c[h] for x in reach for h in rows[x])))
        assert not reach & c[j]
        after = clear(a, u, j)
        loss = sum(len(t) == 2 for t in c.values()) - sum(
            len(t) <= 2 for t in after.values()
        )
        if loss != d - 1 or (d == 2 and max(map(len, after.values())) < 5):
            continue
        tree = set(after[2 * d])
        for t in after.values():
            if len(t) == 2 and tree & t:
                tree.update(t)
        assert len(tree) == d + 1
        if d == 2:
            assert any(len(t) == 3 and len(t & tree) == 1 for t in after.values())
        return label, loss, len(tree), max(map(len, after.values()))
    raise AssertionError("missing cofactor test")


def local_checks():
    # Tiny incidence patterns with a pair of single-owner contacts,
    # a multiple with two thin owners, and an optional fourth contact.
    c = {
        0: {0, 1},
        1: {2, 3},
        2: {4, 5},
        3: {6, 7},
        4: {0, 2, 8},
        5: {4, 9, 10},
        6: {6, 9, 11},
        7: {5, 12, 13},
        8: {7, 14, 15},
    }
    assert priorities(c)[0] == "B2"
    assert priorities(c, weak=True)[0] == "A0"
    c[9] = {1, 16, 17}
    assert priorities(c)[0] == "A1"
    del c[4]
    assert priorities(c)[0] == "B2"
    del c[7]
    assert priorities(c)[0] == "B1"


def balance():
    for size, cost in product((1, 2), (1, 2, 3, 4, 5, 6, 7, 8)):
        assert size + cost <= 5 * cost
        if cost >= 2:
            assert size + cost + 5 <= 5 * cost
    for f in (0, 1):
        for p in range(2 * f, 256):
            for runs in range(p + 1):
                d = p - runs
                t = min(5, runs)
                limit = 5 * p
                if f and d <= 2:
                    assert 5 * (t + d) + 2 * t <= 200
                    limit -= 3 * t
                    if runs and runs == p:
                        limit -= 1
                        if p <= 3:
                            assert limit < 6
                            continue
                        if p == 4:
                            assert limit == 7 and 3 + 3 + 3 > limit
                            assert 2 * (1 + 2 + 2 * runs + p) <= 11 * (p - 1)
                            continue
                    if p == 2 and runs == 1:
                        assert 2 + 5 < 3 + 3 + 3
                        assert 2 * max(1 + 2 + 2, 1 + 1 + 2) <= 11 * (p - 1)
                        continue
                good = (3 * (limit - 3 * f) + 5 * runs) // 8 if runs else 0
                bound = f + good + 2 * runs + p
                assert 2 * bound <= 11 * (p - f)
                assert 57 * bound <= 11 * (5 * bound + p - f)
    theta = F(11, 57)
    assert theta * (1 - F(5, 34)) == F(319, 1938)
    assert 1 - theta + theta * F(11, 34) == F(1685, 1938)
    assert F(319, 1938) < F(45276, 271765)


if __name__ == "__main__":
    local_checks()
    balance()
    print(
        "Protected choices, low losses, tree sizes and largest new degrees",
        example(2),
        example(3),
    )
