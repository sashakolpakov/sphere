"""Direct checks of temporary-relays-on-preferred-child-paths.md."""

from collections import Counter
from itertools import chain, pairwise
from random import Random


def inverse(word):
    return tuple(-a for a in reversed(word))


def reduce_words(words):
    result = []
    for a in chain.from_iterable(words):
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def forest_basis(letters, lists):
    """Greedily keep ordered pairs in a forest, counting all missed uses."""
    nodes = set(letters)
    ends = nodes | {-v for v in nodes}
    groups = {i: i for i in nodes}
    vertices = {i: i for i in ends}

    def merge(d, u, v):
        first, second = d[u], d[v]
        assert first != second
        for i in d:
            if d[i] == second:
                d[i] = first

    pairs = Counter(p for row in lists for p in pairwise(row))
    missed = 0
    for (u, v), count in pairs.most_common():
        if groups[u] == groups[v]:
            missed += count
        else:
            merge(groups, u, v)
            merge(vertices, u, -v)
    pins = {vertices[-r] for r in set(groups.values())}
    new = {p: (i,) for i, p in enumerate(set(vertices.values()) - pins, 1)}
    assert len(new) == len(nodes)
    value = {k: new.get(v, ()) for k, v in vertices.items()}
    basis = {i: inverse(value[-i]) + value[i] for i in nodes}
    return basis, missed


def check(leaves, visits, dummies, fresh):
    nodes = {w[:i] for w in leaves for i in range(len(w) + 1)}
    inner = nodes - set(leaves)
    changes = 0
    for v in inner:
        sides = [w[len(v)] for w in visits if w.startswith(v)]
        changes += sum(a != b for a, b in pairwise(sides))
    factors, edits, letters, charged = {}, [], [], []
    stack, targets, relay, preferred = {}, {}, {}, {}
    live = []

    def new_letter():
        letters.append(len(letters) + 1)
        return (letters[-1],)

    def product(ids):
        return reduce_words(factors[i] for i in ids)

    def section(v):
        if v in stack:
            result, cursor = stack[v].copy(), 0
        else:
            left, a = section(v + "0")
            right, b = section(v + "1")
            result = left + right
            child = preferred.get(v)
            cursor = (
                len(left) if child is None else a if child == v + "0" else len(left) + b
            )
        if v in relay:
            result.insert(cursor, relay[v])
        return result, cursor

    def edit(i, insert):
        expected, _ = section("")
        j = expected.index(i) if insert else live.index(i)
        edits.append((i, product(live[:j])))
        if insert:
            live.insert(j, i)
        else:
            assert live.pop(j) == i
        assert live == expected

    for v in leaves:
        stack[v] = []
    for v in leaves:
        count = visits.count(v) + (v in dummies)
        suffix = [new_letter() for _ in range(count)] + [()]
        for a, b in pairwise(suffix):
            i = len(factors)
            factors[i] = a + inverse(b)
            stack[v].append(i)
            edit(i, True)
    initial = len(factors)

    def sides(v):
        if v in stack:
            return (), product(stack[v])
        if v not in preferred:
            return targets[v + "0"], targets[v + "1"]
        child = preferred[v]
        a, b = sides(child)
        if child.endswith("0"):
            return a, b + targets[v + "1"]
        return targets[v + "0"] + a, b

    def freeze(v):
        assert v not in targets
        ids, cursor = section(v)
        a, b = sides(v)
        assert (a, b) == (product(ids[:cursor]), product(ids[cursor:]))
        charged.extend((a, b))
        if fresh(v, len(charged) // 2):
            targets[v] = new_letter()
            i = relay[v] = len(factors)
            factors[i] = inverse(a) + targets[v] + inverse(b)
            edit(i, True)
        else:
            targets[v] = a + b
        assert product(section(v)[0]) == targets[v]

    def initialize(v):
        if v in inner:
            initialize(v + "0")
            initialize(v + "1")
        if v:
            freeze(v)

    initialize("")
    for w in visits:
        for depth in range(len(w)):
            v, child = w[:depth], w[: depth + 1]
            old = preferred.get(v)
            if child == old:
                continue
            if old is not None:
                freeze(old)
            assert product(section(child)[0]) == targets.pop(child)
            if child in relay:
                edit(relay.pop(child), False)
            preferred[v] = child
        i = stack[w].pop(0)
        assert section("")[1] == live.index(i)
        edit(i, False)
    before_sweep = len(edits)
    for i in live:
        edits.append((i, ()))
    assert Counter(i for i, _ in edits) == {i: 2 for i in factors}
    assert len(letters) == len(factors)
    assert len(charged) == 2 * (2 * len(leaves) - 2 + changes)

    # Decode using only the pairing, the mark and, if needed, stack sizes.
    if len(dummies) == len(leaves):
        survivors = {i for i, _ in edits[before_sweep:] if i < initial}
        names = [leaves[sum(j < i for j in survivors)] for i in range(initial)]
    else:
        names = [v for v in leaves for _ in range(visits.count(v) + (v in dummies))]
    assert [names[i] for i, _ in edits[initial:before_sweep] if i < initial] == visits

    basis, missed = forest_basis(letters, charged)
    for assignment in (basis, {i: (i,) for i in letters}):

        def length(word, assignment=assignment):
            return len(
                reduce_words(
                    assignment[a] if a > 0 else inverse(assignment[-a]) for a in word
                )
            )

        price = (
            len(leaves) + sum(map(len, assignment.values())) + sum(map(length, charged))
        )
        if assignment is basis:
            assert price <= len(leaves) + 2 * (len(letters) + len(charged) + missed)
        prefixes = [p for _, p in edits]
        actual = sum(map(length, factors.values()))
        actual += sum(length(inverse(a) + b) for a, b in pairwise(prefixes))
        assert actual <= 40 * price


def main():
    rng = Random(71)
    tests = 0
    for h in (1, 2, 3, 7, 10, 16):
        leaves = [""]
        while len(leaves) < h:
            w = rng.choice(leaves)
            leaves.remove(w)
            leaves.extend((w + "0", w + "1"))
        leaves.sort()
        for visits in (
            [],
            leaves,
            leaves[::-1] * 2,
            [leaves[0]] * 6,
            rng.choices(leaves, k=3 * h),
        ):
            for dummies in (set(), set(leaves), set(leaves[::2])):
                for fresh in (
                    lambda v, j: True,
                    lambda v, j: False,
                    lambda v, j: j % 3 != 1,
                ):
                    check(leaves, visits, dummies, fresh)
                    tests += 1
    print(f"{tests} schedules checked")


if __name__ == "__main__":
    main()
