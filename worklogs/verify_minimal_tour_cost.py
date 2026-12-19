"""Exact tree costs and weighted gap bounds, with no floating-point logarithms."""

from functools import cache
from itertools import combinations, permutations, product
from math import prod

from verify_compressed_positive_tree import compile_rows
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


@cache
def step(p, q):
    u = mul(inv(p), q)
    return u, len(u) - cycles(u)


def gaps(ps):
    return tuple(step(p, q) for p, q in zip(ps, ps[1:] + ps[:1]))


def intervals(ps, steps):
    k, n = len(ps), len(ps[0])
    costs = {}
    for start in range(k):
        run = steps[start:] + steps[:start]
        support = set()
        weight = 0
        for count in range(k + 1):
            if count:
                u, length = run[count - 1]
                support.update(i for i in range(n) if u[i] != i)
                weight += length
            stop = ps[(start + count) % k]
            q, boundary = step(ps[start], stop)
            expected = {
                i
                for i in range(n)
                if any(ps[(start + j) % k][i] != ps[start][i] for j in range(count + 1))
            }
            assert support == expected
            d = len(support)
            costs[start, count + 1] = d
            if not d:
                assert weight == boundary == 0
                continue
            outside = [p for p, length in run[count:]]
            assert mul(q, *outside) == perm(n)
            components = parts(*outside) if outside else [[i] for i in range(n)]
            assert all(support.intersection(block) for block in components)
            h = len(components)
            assert h <= d - boundary
            assert d <= 2 * weight
            assert weight <= 2 * h - 2 + boundary <= 2 * d - 2 - boundary
    return costs


def optimum(ps):
    """Try all cyclic root boundaries and all ordered binary splits by intervals."""
    k, n = len(ps), len(ps[0])

    @cache
    def below(i, j):
        if j == i + 1:
            return 0
        d = sum(
            any(ps[t % k][v] != ps[i][v] for t in range(i + 1, j)) for v in range(n)
        )
        return d + min(
            below(i, t) + below(t % k, t % k + j - t) for t in range(i + 1, j)
        )

    return n + min(
        below(i, j) + below(j, h) + below(h, i + k)
        for i, j, h in combinations(range(k), 3)
    )


def median_tree(weights):
    k = len(weights)
    depth = [None] * k

    def median(a, b):
        total = sum(weights[a:b])
        cumulative = 0
        for i in range(a, b):
            cumulative += weights[i]
            if 2 * cumulative >= total:
                return i
        raise AssertionError("No interior gap")

    def split(a, b, h):
        if b == a + 1:
            return ()
        i = median(a, b - 1)
        depth[i] = h
        return split(a, i + 1, h + 1), split(i + 1, b, h + 1)

    first = median(0, k - 1)
    i, j = sorted((first, 1 if first == 0 else 0))
    depth[i] = depth[j] = depth[-1] = 0
    tree = split(0, i + 1, 1), split(i + 1, j + 1, 1), split(j + 1, k, 1)
    return tree, depth


def verify(ps, steps, *, extra=False):
    k, n = len(ps), len(ps[0])
    changes, weights = zip(*steps)
    total = sum(weights)
    assert total == 2 * n - 2 and transitive(*changes)
    costs = intervals(ps, steps)
    # The entropy term T satisfies 2^T = numerator / denominator, even at n=1.
    numerator = total**total if total else 1
    denominator = prod(w**w for w in weights if w)
    best = optimum(ps)
    assert numerator <= denominator << (7 * best - n)
    for start in range(k if extra else 1):
        ordered = ps[start:] + ps[:start]
        w = weights[start:] + weights[:start]
        tree, depth = median_tree(w)
        assigned = sum(v * h for v, h in zip(w, depth))
        assert all(v << h <= total for v, h in zip(w, depth))
        assert denominator << assigned <= numerator
        assert 2 * sum(4 ** (k - h) for h in depth) <= 9 * 4**k

        def subtree(t, offset, start=start):
            if not t:
                return 1, 0
            a, left = subtree(t[0], offset)
            b, right = subtree(t[1], offset + a)
            return a + b, left + right + costs[(offset + start) % k, a + b]

        offset, cost = 0, n
        for child in tree:
            width, amount = subtree(child, offset)
            offset += width
            cost += amount
        assert offset == k and best <= cost
        assert assigned <= 2 * (cost - n) <= 4 * assigned
        assert denominator**2 << (cost - n) <= numerator**2
        if extra or start == 0:
            assert len(compile_rows(ordered, tree)[1]) == cost
        if extra:
            assert optimum(ordered + (ordered[0],)) == best


def main():
    # Simultaneous left multiplication normalizes P_0 without changing
    # differences, disagreements, or any tree cost.
    count = 0
    for n, largest in [(1, 7), (2, 7), (3, 6), (4, 4)]:
        for k in range(3, largest + 1):
            for tail in product(permutations(range(n)), repeat=k - 1):
                ps = (perm(n),) + tail
                steps = gaps(ps)
                if sum(w for _, w in steps) != 2 * n - 2:
                    continue
                if not transitive(*(p for p, _ in steps)):
                    continue
                verify(ps, steps, extra=count % 113 == 0)
                count += 1
    # Unequal weights, separated repeats, consecutive repeats and a zero seam.
    for sizes in [(1, 1), (1, 2, 3, 5, 8), (17, 1, 2, 1), (3, 1, 12)]:
        n = sum(sizes) + 1
        a = 1
        ps = [perm(n)]
        for width in sizes:
            p = perm(n, (0, *range(a, a + width)))
            ps.extend([p] * (1 + width % 3) + [perm(n)])
            a += width
        ps = tuple(mul(p, perm(n, tuple(range(n)))) for p in ps)
        verify(ps, gaps(ps), extra=True)
    print(f"Verified {count} normalized minimal tours and uneven repeated phases")


if __name__ == "__main__":
    main()
