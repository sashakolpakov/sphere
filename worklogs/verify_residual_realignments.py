"""Check the two directions of the four-crossing argument."""

from collections import Counter
from itertools import combinations
from itertools import product as tuples

from verify_disagreement_cycles import rank
from verify_residual_flag_actions import (
    inverse,
    orbits,
    product,
    regina,
    residual,
    tetrahedron_trees,
)


def local():
    signs = (1, -1, 1, -1)
    for k in range(3, 16):
        for mask in tuples([False, True], repeat=4):
            steps = [s for s, m in zip(signs, mask) if m]
            if sum(steps) % k:
                continue
            assert sum(steps) == 0
            j = 0
            positions = []
            for s in steps:
                positions.append((j + min(s, 0)) % k)
                j += s
            assert len(positions) % 2 == 0 and len(set(positions)) <= 1


def words(t, c):
    return [(i, t[i], c[t[i]], c[i]) for i in range(len(t))]


def test(t, r, c):
    labels, parts = orbits(r)
    old = words(t, c)
    rows = [
        (1 << labels[i]) ^ (1 << labels[j]) ^ (1 << labels[k]) ^ (1 << labels[l])
        for i, j, k, l in old
    ]
    comps = orbits(r, c)[1]
    assert len(parts) - rank(rows) == len(comps)
    result = Counter()
    for indices in combinations(range(len(parts)), 3):
        sets = [parts[i] for i in indices]
        if len({len(q) for q in sets}) != 1:
            continue
        k = len(sets[0])
        tag = {i: j for j, q in enumerate(sets) for i in q}

        def split(walks, tag=tag):
            return all(len({tag[i] for i in word if i in tag}) <= 1 for word in walks)

        if not split(old):
            continue
        for offsets in tuples(range(k), repeat=3):
            h = list(range(len(r)))
            for j, q in enumerate(sets):
                for a, i in enumerate(q):
                    h[i] = sets[(j + 1) % 3][(a + offsets[j]) % k]
            assert product(r, h) == product(h, r)
            new = product(inverse(h), c, h)
            if product(t, new, t, new) != list(range(len(t))):
                result["excluded"] += 1
                continue
            assert split(words(t, new))
            assert all(tag.get(i) == tag.get(c[i]) for i in range(len(r)))
            for q in sets:
                assert all(sum(i in q for i in word) % 2 == 0 for word in old)
            result["whole orbits"] += 1
    return result


def main():
    local()
    total = Counter()
    for tri in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
    ):
        for tree in tetrahedron_trees(tri):
            t, _, r, c, _ = residual(tri, tree)
            total.update(test(t, r, c))
    # Rotating a single R cycle of each of three transitive copies is impossible.
    tri = regina.Example3.threeSphere()
    t, _, r, c, _ = residual(tri, next(tetrahedron_trees(tri)))
    n = len(t)
    total.update(test(*([j * n + x for j in range(3) for x in p] for p in (t, r, c))))
    # Three separate R,C orbits, with a single R cycle in each.
    t, r, c = (
        [j * 6 + x for j in range(3) for x in p]
        for p in ([1, 2, 0, 5, 3, 4], [1, 2, 3, 4, 5, 0], [3, 4, 5, 0, 1, 2])
    )
    assert product(t, c, t, c) == list(range(len(t)))
    total.update(test(t, r, c))
    assert total["excluded"] and total["whole orbits"]
    print(dict(total))


if __name__ == "__main__":
    main()
