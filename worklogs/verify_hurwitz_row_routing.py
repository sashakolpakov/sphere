"""Check disk-cover permutations and mirror-switch routes on all small widths."""

from collections import defaultdict
from itertools import permutations
from math import comb, factorial


def product(left, right):
    return tuple(left[i] for i in right)


def inverse(p):
    answer = list(p)
    for i, target in enumerate(p):
        answer[target] = i
    return tuple(answer)


def cycle_count(p):
    unseen = set(range(len(p)))
    count = 0
    while unseen:
        i = next(iter(unseen))
        while i in unseen:
            unseen.remove(i)
            i = p[i]
        count += 1
    return count


def successor(size):
    return tuple((i + 1) % size for i in range(size))


def at_isolated_sites(p):
    result = list(range(2 * len(p) + 1))
    for i, target in enumerate(p):
        result[2*i + 1] = 2*target + 1
    return tuple(result)


def row(c, y):
    w = product(inverse(c), product(y, c))
    return product(inverse(y), product(c, y)), product(w, product(c, inverse(w)))


def check_hurwitz(width):
    q = 2*width + 1
    c = successor(q)
    boundary = product(c, c)
    small_cycle = successor(width)
    factors = [at_isolated_sites(p) for p in permutations(range(width))
               if cycle_count(p) + cycle_count(product(inverse(p), small_cycle)) == width + 1]
    assert len(factors) == comb(2*width, width) // (width + 1)
    first_factors = set()
    for p in permutations(range(width)):
        y = at_isolated_sites(p)
        a, b = row(c, y)
        assert cycle_count(a) == cycle_count(b) == 1
        assert product(a, b) == boundary
        assert a not in first_factors
        first_factors.add(a)
        for t in factors:
            z = product(inverse(t), b)
            assert cycle_count(t) + cycle_count(z) == q + 1
            new_a = product(inverse(t), product(a, t))
            new_t = product(inverse(new_a), product(t, new_a))
            new_b = product(new_t, z)
            assert (new_a, new_b) == row(c, product(y, t))
            assert cycle_count(new_t) + cycle_count(z) == q + 1
    return len(first_factors) * len(factors)


def route(destinations):
    """Return layers of reflecting switches sending input i to destinations[i]."""
    n = len(destinations)
    if n < 2:
        return []
    if n == 2:
        return [[(0, 1)] if destinations[0] == 1 else []]
    groups = defaultdict(list)
    for i, target in enumerate(destinations):
        groups[0, min(i, n-1-i)].append(i)
        groups[1, min(target, n-1-target)].append(i)
    neighbours = [[] for _ in destinations]
    starts = []
    for edges in groups.values():
        if len(edges) == 1:
            starts.extend(edges)
        else:
            a, b = edges
            neighbours[a].append(b)
            neighbours[b].append(a)
    colours = [None] * n
    for start in starts + list(range(n)):
        if colours[start] is not None:
            continue
        colours[start] = 0
        stack = [start]
        while stack:
            i = stack.pop()
            for j in neighbours[i]:
                if colours[j] is None:
                    colours[j] = 1 - colours[i]
                    stack.append(j)
                assert colours[j] != colours[i]

    middle = (n + 1) // 2
    first, last = set(), set()
    left = [None] * middle
    right = [None] * (n-middle)
    for i, j in enumerate(destinations):
        a, b = min(i, n-1-i), min(j, n-1-j)
        if colours[i] == 0:
            inside, outside = a, b
            left[inside] = outside
        else:
            inside, outside = n-1-a, n-1-b
            right[inside-middle] = outside-middle
        if i != inside:
            first.add((a, n-1-a))
        if j != outside:
            last.add((b, n-1-b))
    left_layers = route(left)
    right_layers = route(right)
    inner = [[] for _ in range(max(len(left_layers), len(right_layers)))]
    for i, layer in enumerate(left_layers):
        inner[i].extend(layer)
    for i, layer in enumerate(right_layers):
        inner[i].extend((a+middle, b+middle) for a, b in layer)
    return [sorted(first), *inner, sorted(last)]


def verify_routes(n):
    for p in permutations(range(n)):
        at_position = list(range(n))
        layers = route(p)
        assert len(layers) <= max(0, 2*(n-1).bit_length()-1)
        for pairs in layers:
            assert len({x for pair in pairs for x in pair}) == 2*len(pairs)
            for a, b in pairs:
                assert all(not (a < x < b < y) for x, y in pairs)
                at_position[a], at_position[b] = at_position[b], at_position[a]
        assert inverse(at_position) == p
    return factorial(n)


def check_disk_walls(width):
    """Check the cut rectangle via its branch cycles, for all shortest words."""
    q = 2*width + 1
    identity = tuple(range(q))
    c = successor(q)
    c_inverse = inverse(c)
    sites = range(1, q, 2)
    swaps = []
    for u in sites:
        for v in sites:
            if u < v:
                t = list(identity)
                t[u], t[v] = v, u
                swaps.append((u, v, tuple(t)))

    def visit(y, crossings):
        length = len(crossings)//2
        wall_boundary = identity
        component = list(identity)
        for branch in crossings:
            i, j = [i for i in range(q) if branch[i] != i]
            old, new = component[i], component[j]
            assert old != new
            component = [new if label == old else label for label in component]
            wall_boundary = product(wall_boundary, branch)
        a, b = row(c, y)
        assert wall_boundary == product(c_inverse, a)
        assert cycle_count(wall_boundary) == len(set(component)) == q-2*length
        count = 1
        for u, v, t in swaps:
            next_y = product(y, t)
            if cycle_count(next_y) >= cycle_count(y):
                continue
            z = product(t, b)
            remaining = set(range(q))
            lengths = []
            while remaining:
                i = next(iter(remaining))
                size = 0
                while i in remaining:
                    remaining.remove(i)
                    size += 1
                    i = z[i]
                lengths.append(size)
            assert sorted(lengths) == sorted((v-u, q-(v-u)))
            transported = product(y, product(t, inverse(y)))
            exit_swap = product(c_inverse, product(transported, c))
            count += visit(next_y, crossings + [t, exit_swap])
        return count

    return visit(identity, [])


if __name__ == '__main__':
    print('Registered permutation transitions:', sum(check_hurwitz(m) for m in range(1, 6)))
    print('Mirror-switch routes:', sum(verify_routes(m) for m in range(1, 9)))
    print('Disk walls of shortest words:', sum(check_disk_walls(m) for m in range(1, 6)))
