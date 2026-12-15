"""Check batch midpoint words, guard erasures and the strict bipartite matching."""

from itertools import combinations, permutations
from math import factorial, prod

from verify_factorial_prefix_partners import cycles, cyclically_reduce


def partners(row):
    position = {letter: i for i, letter in enumerate(row)}
    return [position.get(-letter, i) for i, letter in enumerate(row)]


def face_orbits(row, support):
    rotate = list(range(len(row)))
    for a, b in zip(support, support[1:] + support[:1]):
        rotate[a] = b
    return list(cycles([rotate[i] for i in partners(row)]))


def erase_units(row, support, killed):
    faces = face_orbits(row, support)
    while True:
        words = [cyclically_reduce(row[i] for i in f if abs(row[i]) not in killed)
                 for f in faces]
        units = {abs(w[0]) for w in words if len(w) == 1}
        if not units:
            return
        killed.update(units)


def allocations(available, batches):
    if not batches:
        yield []
        return
    for subset in combinations(available, batches[0]):
        rest = [x for x in available if x not in subset]
        for tail in allocations(rest, batches[1:]):
            yield [subset, *tail]


def check_batches(batches):
    m = sum(batches)
    targets = range(1, m + 1)
    outputs = set()
    for blocks in allocations(targets, batches):
        row = [0, *targets]
        checkpoints = []
        pending = set(targets)
        next_guard = m + 1
        for block in blocks:
            boundaries = face_orbits(row, list(range(len(row))))
            assert len(boundaries) == 1 and boundaries[0][0] == 0
            assert [row[i] for i in boundaries[0] if row[i] in pending] == sorted(pending)
            order = [row[i] for i in reversed(boundaries[0]) if row[i] in block]
            assert order == sorted(block, reverse=True)
            gen = list(range(next_guard, next_guard + len(order)))
            for a, g in zip(order, gen):
                row.extend([g, -a])
            checkpoints.append((len(row), set(order)))
            row.extend(-g for g in reversed(gen))
            pending.difference_update(block)
            next_guard += len(order)
        assert len(face_orbits(row, list(range(len(row))))) == 1
        outputs.add(tuple(partners(row)))
        killed = {0}
        erase_units(row, [0, *range(m + 1, len(row))], killed)
        assert killed == {0, *range(m + 1, 2 * m + 1)}
        guards_only = killed.copy()
        for length, new in checkpoints:
            independent = guards_only.copy()
            erase_units(row, list(range(length)), independent)
            assert independent == guards_only | new
            old = killed.copy()
            erase_units(row, list(range(length)), killed)
            assert killed == old | new
    asserted_count = factorial(m) // prod(factorial(b) for b in batches)
    assert len(outputs) == asserted_count
    return asserted_count


def check_bipartite(m):
    ear = 2 * m + 1
    for order in permutations(range(1, m + 1)):
        row = [ear, *range(1, m + 1), *range(2 * m, m, -1)]
        half = len(row)
        for j, a in enumerate(order, start=1):
            row.extend([-a, -(m + j)])
        row.append(-ear)
        assert all(mate >= half for mate in partners(row)[:half])
        killed = set()
        erase_units(row, [0, *range(m + 1, len(row))], killed)
        assert killed == {ear, *range(m + 1, 2 * m + 1)}
        for j, a in enumerate(order):
            old = killed.copy()
            erase_units(row, list(range(half + 2 * j + 1)), killed)
            assert killed == old | {a}


if __name__ == "__main__":
    for sizes in ([1] * 5, [2, 2, 2], [2, 3, 2], [3, 3], [4], [1, 3, 1, 2]):
        print(f"batches {sizes}: {check_batches(sizes)} distinct successful matchings")
    for size in range(1, 7):
        check_bipartite(size)
        print(f"strict bipartite size {size}: all {factorial(size)} matchings passed")
