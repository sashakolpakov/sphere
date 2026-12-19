"""Check two-stage registrations on fixed connected planar permutation anchors."""

from itertools import pairwise, permutations, product
from math import comb, prod

from verify_three_phase_full_contour import cycles, inverse


def compose(p, q):
    return tuple(p[i] for i in q)


def length(p):
    return len(p) - len(cycles(p))


def below(p, q):
    return length(p) + length(compose(inverse(p), q)) == length(q)


def from_cycles(n, parts):
    result = list(range(n))
    for part in parts:
        for i, j in zip(part, part[1:] + part[:1]):
            result[i] = j
    return tuple(result)


def components(n, parts):
    labels = list(range(n))
    for part in parts:
        involved = {labels[i] for i in part}
        labels = [min(involved) if j in involved else j for j in labels]
    return labels


def check_switch(rows, current, i, j, require_reverse):
    loops = [cycles(compose(inverse(row), current)) for row in rows]
    common = [any(i in part and j in part for part in row) for row in loops]
    if sum(common) == 1:
        other = [
            part for row, shared in zip(loops, common) if not shared for part in row
        ]
        labels = components(len(current), other)
        assert labels[i] != labels[j]
    else:
        assert not require_reverse and sum(common) == 2
    return compose(current, from_cycles(len(current), [(i, j)]))


def follow(rows, start, delta, require_reverse):
    current = start
    for cycle in cycles(delta):
        for i, j in pairwise(cycle):
            current = check_switch(rows, current, i, j, require_reverse)
    assert current == compose(start, delta)
    return current


def tree_neighbours(a, f):
    left, right = cycles(a), cycles(f)
    labels = list(range(len(left) + len(right)))
    incident = [set() for _ in right]
    for i in range(len(a)):
        u = next(j for j, c in enumerate(left) if i in c)
        v = next(j for j, c in enumerate(right) if i in c)
        x, y = labels[u], labels[len(left) + v]
        if x != y:
            incident[v].add(i)
            labels = [x if z == y else z for z in labels]
    assert len(set(labels)) == 1
    return [
        tuple(i for i in reversed(c) if i in use) for c, use in zip(right, incident)
    ]


def nc_choices(n, order):
    full = from_cycles(n, [order])
    for values in permutations(order):
        p = list(range(n))
        for i, j in zip(order, values):
            p[i] = j
        if below(tuple(p), full):
            yield cycles(tuple(p))


def first_returns(p, partition):
    result = list(range(len(p)))
    for part in partition:
        for i in part:
            j = p[i]
            while j not in part:
                j = p[j]
            result[i] = j
    return tuple(result)


def catalan(k):
    return comb(2 * k, k) // (k + 1)


def check(n, a_parts, b_parts):
    sites = tuple(range(n))
    a, b = from_cycles(n, a_parts), from_cycles(n, b_parts)
    rows = (sites, a, b)
    assert len(set(components(n, cycles(a) + cycles(b)))) == 1
    assert (
        len(cycles(a)) + len(cycles(b)) + len(cycles(compose(inverse(a), b))) == n + 2
    )
    outputs = set()
    interval = [d for d in permutations(sites) if below(d, a)]
    for d in interval:
        follow(rows, sites, d, False)
        tree = tree_neighbours(a, compose(inverse(b), d))
        local_count = 0
        for choices in product(*(nc_choices(n, block) for block in tree)):
            h = from_cycles(n, [c for parts in choices for c in parts if len(c) > 1])
            end = follow(rows, d, h, True)
            assert first_returns(end, cycles(a)) == d
            assert end not in outputs
            outputs.add(end)
            local_count += 1
        assert local_count == prod(catalan(len(v)) for v in tree)
    assert len(outputs) >= len(interval) * 2 ** (len(cycles(a)) - 1)
    print(
        f"{n} sites, {len(interval)} interval states, {len(outputs)} distinct endpoints"
    )


if __name__ == "__main__":
    check(5, [(0, 1, 2), (3, 4)], [(0, 3), (2, 4)])
    check(6, [(0, 1, 2), (3, 4, 5)], [(0, 3), (1, 5), (2, 4)])
    check(6, [(0, 1), (2, 3), (4, 5)], [(0, 2, 4), (1, 5, 3)])
