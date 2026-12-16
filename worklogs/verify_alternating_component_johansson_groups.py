"""Check local alternating presentations against the independent registration matrix and native covers."""

import argparse
from collections import Counter
from itertools import permutations
from math import gcd

from verify_cross_cycle_label_exchanges import smith


def involutions(d):
    y = list(range(d))

    def extend(free):
        if not free:
            yield tuple(y)
            return
        i, *rest = free
        yield from extend(rest)
        for at, j in enumerate(rest):
            y[i], y[j] = j, i
            yield from extend(rest[:at] + rest[at + 1 :])
            y[i], y[j] = i, j

    yield from extend(list(range(d)))


def preserves(y, b):
    return all(y[i] % b == y[i % b] % b for i in range(b, len(y)))


def lifts_of_block_action(d, block_count, base):
    fiber_size = d // block_count
    representatives = [i for i, j in enumerate(base) if i <= j]
    y = list(range(d))

    def extend(at):
        if at == len(representatives):
            yield tuple(y)
            return
        i = representatives[at]
        j = base[i]
        choices = involutions(fiber_size) if i == j else permutations(range(fiber_size))
        for match in choices:
            for sheet, dest in enumerate(match):
                left = i + block_count * sheet
                right = j + block_count * dest
                y[left], y[right] = right, left
            yield from extend(at + 1)

    yield from extend(0)


def imprimitive_involutions(d):
    # A full cycle has exactly one block system of each divisor block count.
    previous = []
    for b in range(2, d):
        if d % b:
            continue
        for base in involutions(b):
            for y in lifts_of_block_action(d, b, base):
                if not any(preserves(y, old) for old in previous):
                    yield y
        previous.append(b)


def noncrossing(c):
    closes = []
    for i, j in enumerate(c):
        if i < j:
            closes.append(j)
        if j < i and closes.pop() != i:
            return False
    return True


def local(y, z):
    d = len(y)
    colors = (y, z)
    names = {}
    unseen = set(range(d))
    next_name = 0
    cube = []
    triangles = []
    while unseen:
        seen = set()
        stack = [next(iter(unseen))]
        while stack:
            i = stack.pop()
            if i in seen:
                continue
            seen.add(i)
            stack.extend(c[i] for c in colors)
        unseen -= seen
        ends = [(i, j) for i in seen for j, c in enumerate(colors) if c[i] == i]
        if ends:
            i, j = ends[0]
            length = 2 * len(seen)
            use = bool(len(seen) % 3 == 0)
            next_name += use
            period = (0, next_name, -next_name) if use else (0, 0, 0)
        else:
            i, j = min(seen), 0
            length = len(seen)
            if length % 3:
                next_name += 1
                cube.append(next_name)
                period = (next_name,) * 3
            else:
                period = tuple(range(next_name + 1, next_name + 4))
                next_name += 3
                triangles.append(period)
        for k in range(length):
            other = colors[j][i]
            a = period[k % 3]
            assert names.get((j, i), a) == a
            names[j, i] = a
            assert names.get((j, other), -a) == -a
            names[j, other] = -a
            i, j = other, j ^ 1
    assert len(names) == 2 * d
    parent = {i: i for i in range(-next_name, next_name + 1)}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def merge(a, b):
        if find(a) == find(b):
            return False
        for i, j in ((a, b), (-a, -b)):
            left, right = find(i), find(j)
            if left != right:
                parent[left] = right
        return True

    for i in range(d):
        merge(names[0, i], names[1, (i - 1) % d])
    changed = True
    while changed:
        changed = False
        for triple in triangles:
            alive = [x for x in triple if find(x) != find(0)]
            if len(alive) == 1:
                changed |= merge(alive[0], 0)
            if len(alive) == 2:
                changed |= merge(alive[0], -alive[1])
        for x in cube:
            if find(x) == find(-x):
                changed |= merge(x, 0)
    orient = {find(0): 0}
    torsion = {}
    for x in range(1, next_name + 1):
        a, b = find(x), find(-x)
        if a not in orient:
            k = len(torsion) + 1
            orient[b] = -k
            orient[a] = k
            torsion[k] = 2 if a == b else 0
    for x in cube:
        k = abs(orient[find(x)])
        if k:
            torsion[k] = gcd(torsion[k], 3)
    words = []
    for triple in triangles:
        word = [orient[find(x)] for x in triple if orient[find(x)]]
        words.append(word)
    powers = all(len(set(map(abs, w))) <= 2 for w in words)
    matrix = [[w.count(i) - w.count(-i) for i in torsion] for w in words]
    matrix.extend(
        [
            [power if i == k else 0 for i in torsion]
            for k, power in torsion.items()
            if power
        ]
    )
    diagonal = smith(matrix) if matrix and torsion else []
    signature = tuple(x for x in diagonal if x != 1) + (0,) * (
        len(torsion) - len(diagonal)
    )
    return not triangles, powers, signature


def cycle_ids(permutation):
    cycles = {}
    total = 0
    for i in range(len(permutation)):
        if i in cycles:
            continue
        j = i
        while j not in cycles:
            cycles[j] = total
            j = permutation[j]
        total += 1
    return cycles, total


def check_support_bound(y, c, e, signature):
    d = len(y)
    v = tuple((j + 1) % d for j in c)
    cycle, total = cycle_ids(v)
    support = {i for i in range(d) if c[i] != e[i]}
    touched = {cycle[i] for i in support}
    paired = set()
    half_turns = set()
    for i, target in enumerate(y):
        if cycle[i] in touched:
            continue
        assert cycle[target] not in touched
        if cycle[i] != cycle[target]:
            paired.add(tuple(sorted((cycle[i], cycle[target]))))
        elif i != target:
            half_turns.add(cycle[i])
    assert 2 * len(paired) + len(half_turns) + len(touched) <= total
    unseen = set(range(d)) - support
    orbits = Counter()
    while unseen:
        reached = set()
        stack = [next(iter(unseen))]
        while stack:
            i = stack.pop()
            if i in reached:
                continue
            reached.add(i)
            stack.extend((c[i], y[i]))
        assert reached <= unseen and len(reached) in (1, 2, 3, 6)
        unseen -= reached
        orbits[len(reached)] += 1
    p, k, r = len(paired), len(half_turns), len(touched)
    triangles, cubes = orbits[6], orbits[2]
    dim_two = sum(n % 2 == 0 for n in signature)
    dim_three = sum(n % 3 == 0 for n in signature)
    assert p <= triangles + dim_three
    assert p + k <= triangles + cubes + dim_two
    if 2 * p + k + r:
        assert 3 * triangles + cubes <= 2 * p + k + r - 1
    if not signature:
        assert (p < r) if r else all(i == j for i, j in enumerate(y))


def registration(y, z, c):
    e = tuple(z[y[z[i]]] for i in range(len(y)))
    w = tuple((v + 1) % len(y) for v in e)
    cycle, total = cycle_ids(w)
    matrix = []
    for i in range(len(y)):
        row = [0] * total
        row[cycle[i]] += 1
        row[cycle[c[y[i]]]] += 1
        row[cycle[e[i]]] -= 1
        matrix.append(row)
    diagonal = smith(matrix)
    signature = tuple(x for x in diagonal if x != 1) + (0,) * (total - len(diagonal))
    check_support_bound(y, c, e, signature)
    return signature


def native_check(y, expected):
    from verify_johansson_cube_fillings import cubical_filling
    from verify_johansson_partial_matching_lifts import lifted_tables

    x = tuple((j + 1) % len(y) for j in y)
    t = cubical_filling(*lifted_tables(x, y))
    assert t.size() == 24 * len(y) and t.isValid() and t.isClosed()
    t.simplify()
    assert t.isSphere() == expected, (y, expected)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--max-degree", type=int, default=12)
    p.add_argument("--min-degree", type=int, default=4)
    p.add_argument("--native-through", type=int, default=0)
    p.add_argument("--native-exceptions-through", type=int, default=0)
    args = p.parse_args()
    for d in range(args.min_degree, args.max_degree + 1):
        if all(d % j for j in range(2, d)):
            continue
        count = Counter()
        for y in imprimitive_involutions(d):
            count["imprimitive"] += 1
            z = tuple((y[(i + 1) % d] - 1) % d for i in range(d))
            c = tuple(y[z[y[i]]] for i in range(d))
            if not noncrossing(c):
                continue
            count["planar"] += 1
            no_six, power, h = local(y, z)
            assert h == registration(y, z, c), (y, h, registration(y, z, c))
            if all(i != j for i, j in enumerate(y)):
                prime = 2 if any((i - j) % 2 == 0 for i, j in enumerate(y)) else 3
                assert any(n % prime == 0 for n in h)
            if no_six:
                assert bool(h) == any(n == 0 or n % 2 == 0 or n % 3 == 0 for n in h)
                count["without six"] += 1
                count["sphere without six"] += not h
            if power:
                count["power class"] += 1
                count["power sphere"] += not h
            if not h:
                count["H1 zero"] += 1
            if d <= args.native_through or (
                d <= args.native_exceptions_through and not no_six and power and not h
            ):
                if not power and not h:
                    count["undecided"] += 1
                else:
                    native_check(y, not h)
                    count["native"] += 1
        print(d, dict(count), flush=True)


if __name__ == "__main__":
    main()
