"""Check the double-coset transposes and Schreier branch sets on finite groups."""

from collections import deque
from functools import lru_cache


def cycle(size, entries):
    values = list(range(size))
    for i, j in zip(entries, entries[1:] + entries[:1]):
        values[i] = j
    return tuple(values)


@lru_cache(maxsize=100_000)
def multiply(a, b):
    return tuple(a[i] for i in b)


@lru_cache(maxsize=None)
def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def subgroup(generators):
    identity = tuple(range(len(generators[0])))
    seen = {identity}
    queue = deque([identity])
    while queue:
        x = queue.popleft()
        for gen in generators:
            y = multiply(x, gen)
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return seen


def coset_representatives(whole, part, left):
    unused = set(whole)
    reps = []
    while unused:
        root = min(unused)
        reps.append(root)
        coset = {multiply(root, x) if left else multiply(x, root) for x in part}
        assert coset <= unused
        unused -= coset
    return reps


def inspect_mixed(group, p_group, h_group, generators):
    unused = set(group)
    final_blocks = {}
    pieces = 0
    while unused:
        t = min(unused)
        ti = inverse(t)
        k_prime = {x for x in p_group if multiply(multiply(t, x), ti) in h_group}
        k = {multiply(multiply(t, x), ti) for x in k_prime}
        x_reps = coset_representatives(h_group, k, left=True)
        y_reps = coset_representatives(p_group, k_prime, left=False)
        before = []
        by_j = [[] for _ in y_reps]
        for x in x_reps:
            coset_start = len(before)
            xt = multiply(x, t)
            for j, y in enumerate(y_reps):
                for z in sorted(k_prime):
                    source = multiply(xt, multiply(z, y))
                    conjugate = multiply(multiply(t, z), ti)
                    target = multiply(multiply(x, conjugate), multiply(t, y))
                    assert target == source
                    before.append(source)
                    by_j[j].append(target)
            assert set(before[coset_start:]) == {multiply(xt, p) for p in p_group}
        assert len(before) == len(set(before)) == len(h_group) * len(p_group) // len(k)
        assert set(before) <= unused
        unused.difference_update(before)
        for y, block in zip(y_reps, by_j):
            ty = multiply(t, y)
            assert set(block) == {multiply(h, ty) for h in h_group}
            for element in block:
                assert element not in final_blocks
                final_blocks[element] = ty
        pieces += 1
    assert set(final_blocks) == group
    for gen in generators:
        for x, root in final_blocks.items():
            assert final_blocks[multiply(root, gen)] == final_blocks[multiply(x, gen)]
    return pieces


def check(size, alternating=False):
    long_cycle = cycle(size, list(range(size)))
    second = cycle(size, [0, 1, 2] if alternating else [0, 1])
    generators = [long_cycle, second]
    group = subgroup(generators)
    if alternating:
        p_group = subgroup([long_cycle])
    else:
        p_generators = [cycle(size, [0, 1, 2, 3]), cycle(size, [1, 3])]
        if size == 6:
            p_generators.append(cycle(size, [4, 5]))
        p_group = subgroup(p_generators)
    subgroups = [p_group, group, subgroup([second]), subgroup([long_cycle]),
                 subgroup([cycle(size, [0, 1, 2]), cycle(size, [1, 2, 3])])]
    if not alternating:
        subgroups.append(subgroup([cycle(size, [0, 1]), cycle(size, [1, 2])]))
    pieces = sum(inspect_mixed(group, p_group, h, generators) for h in subgroups)
    for root in coset_representatives(group, p_group, left=True):
        assert {inverse(multiply(root, p)) for p in p_group} == {
            multiply(p, inverse(root)) for p in p_group
        }
    return len(group), len(p_group), len(subgroups), pieces


if __name__ == "__main__":
    for size, alternating in [(4, False), (5, True), (5, False), (6, False)]:
        order, sylow, tests, pieces = check(size, alternating)
        print(f"Group order {order}, Sylow order {sylow}: {tests} subgroups, "
              f"{pieces} double cosets, all sheet and generator incidences verified.")
