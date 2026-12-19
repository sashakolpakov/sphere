"""Check cubic inversion on labelled ports and replay binary deductions in the dual."""

from collections import Counter
from itertools import product

from verify_cubic_parity_decoder import verify as check_decoder
from verify_relative_involutions import (
    binary_rank,
    components,
    compose,
    cycles,
    inverse,
    mixed,
)


def invert(k, z):
    ki = inverse(k)
    return ki, inverse(z), compose(ki, ki, z, k)


def profile(y, z):
    return tuple(len(list(cycles(p))) for p in (y, z, compose(inverse(y), z)))


def connect(table, p, q):
    assert p != q and p not in table and q not in table
    table[p], table[q] = q, p


def port_table(k, z, y):
    """Read the circuits of this triple only from its links and matched slots."""
    n = len(k)
    # Outer ports are Z-out, vertical, Z-in.
    # Inner ports are vertical, Y-in, Y-out, in corresponding order.
    links, crossing, mates = {}, {}, {}
    for i in range(n):
        connect(links, (i, 0), (z[i], 2))
        connect(links, (i, 1), (n + i, 0))
        connect(links, (n + i, 2), (n + y[i], 1))
        connect(mates, i, n + k[i])
        for slot in range(3):
            connect(crossing, (i, slot), (n + k[i], slot))
    assert len(links) == len(crossing) == 6 * n

    occurrences, rows, seen = {}, [{} for _ in range(n)], set()
    for col in range(n):
        start = p = (col, 0)
        for slot, expected in enumerate((col, k[col], z[col])):
            q = crossing[p]
            assert not seen.intersection((p, q))
            seen.update((p, q))
            outer, inner = (p, q) if p[0] < n else (q, p)
            sign = 1 if p == outer else -1
            row = outer[0]
            assert row == expected and outer[1] == inner[1] == slot
            assert sign == (1, 1, -1)[slot]
            assert slot not in rows[row]
            rows[row][slot] = (col, sign)
            occurrences[col, slot] = row, outer, inner
            p = links[q]
        assert p == start
    assert seen == links.keys()
    labels = {p: q[1] for p, q in crossing.items()}
    return rows, (mates, links, labels, occurrences)


def replay(k, z, dual_rows, reverse_order, stats):
    n = len(k)
    # The original process uses letter labels. The dual instead stores
    # column vectors as sets of remaining pairs, with XOR as addition.
    live = list(range(n))
    columns = {i: set() for i in range(n)}
    for i, row in enumerate(dual_rows):
        for col, _ in row.values():
            columns[col].symmetric_difference_update({i})
    unused = set(range(n))
    while unused:
        original = {}
        for i in range(n):
            raw = [live[j] for j in (i, k[i], z[i]) if live[j] is not None]
            odd = {h for h, count in Counter(raw).items() if count % 2}
            if i not in unused:
                assert not odd
                continue
            assert odd == {c for c, vector in columns.items() if i in vector}
            if len(odd) in (1, 2):
                original[i] = (sorted(odd), raw)
        assert set(columns) == set(live) - {None}
        if not original:
            break
        i = (max if reverse_order else min)(original)
        odd, raw = original[i]
        src = odd[0]
        if len(odd) == 2:
            dst = odd[1]
            assert len(raw) == 2
            columns[dst] ^= columns.pop(src)
            stats["merges"] += 1
        else:
            dst = None
            columns.pop(src)
            stats["deaths"] += 1
            if len(raw) == 3 and len(set(raw)) == 2 and len({i, k[i], z[i]}) == 3:
                stats["cancellations after identification"] += 1
        live = [dst if x == src else x for x in live]
        unused.remove(i)
        for vector in columns.values():
            vector.discard(i)
    assert len(columns) == len(unused)
    if binary_rank(k, z) == n:
        for i in unused:
            assert sum(i in vector for vector in columns.values()) == 3
    return len(unused)


def check(k, z, y, stats):
    k, z, y = list(k), list(z), list(y)
    n = len(k)
    assert compose(k, k) == compose(y, k, z)
    assert len(list(components(y, z))) == 1
    assert sum(profile(y, z)) == n + 2
    kp, zp, yp = invert(k, z)
    assert invert(kp, zp) == (k, z, y)
    assert compose(kp, kp) == compose(yp, kp, zp)
    assert yp == compose(kp, kp, kp, inverse(y), k, k, k)
    assert compose(inverse(yp), zp) == compose(kp, zp, y, k)
    assert profile(y, z) == profile(yp, zp)
    assert binary_rank(k, z) == binary_rank(kp, zp)
    dual, data = port_table(kp, zp, yp)
    for i in range(n):
        assert dual[i] == {0: (i, 1), 1: (k[i], 1), 2: (z[i], -1)}
    check_decoder(data)
    remaining = tuple(replay(k, z, dual, order, stats) for order in (False, True))
    if 0 in remaining:
        assert binary_rank(k, z) == n
        assert len(list(components(yp, zp))) == 1
        stats["complete"] += 1
    else:
        stats["stalled"] += 1
    return remaining


if __name__ == "__main__":
    stats = Counter()
    for m in range(1, 5):
        for bits in product((0, 1), repeat=m):
            _, y, z, k = mixed(bits)
            assert check(k, z, y, stats) == (0, 0)

    # A triple of distinct letters becomes a cancellation after two merges.
    assert check([0, 2, 1, 4, 3], [1, 0, 3, 2, 4], [1, 3, 0, 4, 2], stats)[0] == 0
    assert stats["cancellations after identification"]
    assert check([0], [0], [0], stats) == (0, 0)

    # The Klein four action has full binary rank and stalls immediately.
    k, z, y = [1, 0, 3, 2], [2, 3, 0, 1], [3, 2, 1, 0]
    assert binary_rank(k, z) == 4
    assert check(k, z, y, stats) == (4, 4)
    # A singular transitive action also stalls.
    assert check([1, 2, 0], [2, 0, 1], [2, 0, 1], stats) == (3, 3)
    print("All checks passed.", dict(stats))
