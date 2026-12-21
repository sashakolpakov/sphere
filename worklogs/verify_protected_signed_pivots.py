"""Field checks for protected flag pivots and the terminal cubic rows."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from random import Random

from verify_low_column_propagation import Reduction
from verify_seven_ninths_cubic_rows import inverse


def local_patterns(stats):
    # Three rows left with two columns apiece after the remote deletion.
    # Use all 2-slot supports; row scaling sets the first slot equal to 1.
    for p in (2, 3, 5):
        for n in range(2, 7):
            for edges in combinations_with_replacement(combinations(range(n), 2), 3):
                deg = Counter(x for e in edges for x in e)
                if len(deg) != n:
                    continue
                for coefs in product(range(1, p), repeat=3):
                    a = [{i: 1, j: z} for (i, j), z in zip(edges, coefs, strict=True)]
                    # Reverse elimination tracking the original columns
                    # that have been merged, and those that have vanished.
                    groups = {i: {i} for i in range(n)}
                    while a:
                        row = a.pop()
                        if not row:
                            break
                        u, *rest = row
                        source = groups.pop(u)
                        if rest:
                            (v,) = rest
                            factor = -row[v] * pow(row[u], -1, p) % p
                            groups[v].update(source)
                        for r in a:
                            x = r.pop(u, 0)
                            if rest:
                                y = (r.get(v, 0) + factor * x) % p
                                if y:
                                    r[v] = y
                                else:
                                    r.pop(v, None)
                    else:
                        if len(groups) != n - 3:
                            raise AssertionError
                        removed = set(range(n)).difference(*groups.values())
                        if removed:
                            external = sum(3 - deg[i] for i in removed)
                            assert external == len(removed) > 0
                            stats["column removed"] += 1
                            continue
                        sizes = [
                            sum(3 - deg[i] for i in group) for group in groups.values()
                        ]
                        assert sizes == [len(group) + 2 for group in groups.values()]
                        assert max(sizes) >= 4
                        stats["tree merges"] += 1


def check_double(p, rng, stats):
    # A degree-two column and a repeated neighbour. Both rows use
    # that neighbour with the same sign, but opposite low signs.
    support = [{0, 1}, {0, 1, 2}, {0, 3, 4}, {1, 5, 6}, {7, 8, 9}, {3, 6, 10, 11}]
    n = 19
    missing = [i for i in range(n) for _ in range(3 - sum(i in s for s in support))]
    for _ in range(5000):
        rng.shuffle(missing)
        cols = support + [set(missing[j : j + 3]) for j in range(0, len(missing), 3)]
        if not all(len(c) == 3 for c in cols[6:]):
            continue
        a = [[int(i in c) for c in cols] for i in range(n)]
        a[1][0] = p - 1
        if any(i in c and c & {0, 1, 2} for i in cols[4] for c in cols[6:]):
            continue
        inv = inverse(a, p)
        if not inv or not inv[4][0]:
            continue
        assert all(sum(bool(x) for x in row) == 3 for row in a)
        state = Reduction(a, p)
        state.seed(0, 4)
        _, _, inv = state.view()
        assert state.forward(state.rows.index(1), inv) == 1
        for i in [7, 8, 9]:
            rows, _, _ = state.view()
            h = state.rows.index(i)
            state.backward(h, rows[h])
        _, cs, inv = state.view()
        i = state.rows.index(2)
        assert {i} in cs
        assert state.forward(i, inv) == 1
        state.view()
        stats["repeated contact"] += 1
        return
    raise AssertionError("repeated contact fixture failed")


def small_intervals():
    for p in [3, 4]:
        g = 2 * p - 6
        assert 2 * (1 + g + 1 + 2 * (p - 1) + (p - 1)) <= 11 * (p - 1)
    for p in [2, 3, 4]:
        # An ordinary five then a repeated contact before any positive.
        assert 3 + 3 + 1 > 2 * p - 2
    assert 3 + 3 + 1 > 1 + 5
    assert F(29, 34) * F(11, 57) == F(319, 1938)
    assert 1 - F(23, 34) * F(11, 57) == F(1685, 1938)


if __name__ == "__main__":
    stats = Counter()
    local_patterns(stats)
    rng = Random(2007)
    for p in (3, 5, 7, 11):
        check_double(p, rng, stats)
    small_intervals()
    print(dict(stats))
