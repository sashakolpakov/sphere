"""Compare binary six-return homology to Euler characteristic after sparse edits."""

from itertools import combinations, permutations, product
from random import Random


def components(perms, n):
    unseen = set(range(n))
    result = []
    while unseen:
        queue = [unseen.pop()]
        for i in queue:
            for p in perms:
                j = p[i]
                if j in unseen:
                    unseen.remove(j)
                    queue.append(j)
        result.append(queue)
    return result


def rank(columns):
    rows = {}
    for x in columns:
        while x:
            i = x.bit_length() - 1
            if i not in rows:
                rows[i] = x
                break
            x ^= rows[i]
    return len(rows)


def betti(perms, n):
    unit = tuple(range(n))
    slots = (*perms, unit)
    inverses = [tuple(sorted(range(n), key=p.__getitem__)) for p in slots]
    boundaries = []
    for a, b in combinations(range(4), 2):
        step = tuple(inverses[b][slots[a][j]] for j in range(n))
        for cycle in components([step], n):
            word = 0
            for i in cycle:
                word ^= 1 << (a * n + i)
                if b != 3:
                    word ^= 1 << (b * n + step[i])
            boundaries.append(word)
    return 2 * n + len(components(perms, n)) - rank(boundaries)


def check(perms):
    n = len(perms[0])
    altered = [tuple(p[i] if p[p[i]] == i else i for i in range(n)) for p in perms]
    edits = sum(x != y for p, q in zip(perms, altered) for x, y in zip(p, q))
    groups = components(altered, n)
    vertices = sum(len(components([p, q], n)) for p, q in combinations(altered, 2))
    fixed = sum(p[i] == i for p in altered for i in range(n))
    closed = sum(all(p[i] != i for p in altered for i in g) for g in groups)
    chi = vertices - (3 * n + fixed) // 2 + n
    actual = betti(altered, n)
    assert actual == len(groups) + closed - chi
    assert abs(betti(perms, n) - actual) <= 4 * edits


if __name__ == "__main__":
    count = 0
    for n in range(1, 5):
        for ps in product(permutations(range(n)), repeat=3):
            check(ps)
            count += 1
    rng = Random(611)
    for n in (7, 11, 20):
        for _ in range(50):
            ps = []
            for colour in range(3):
                order = rng.sample(range(n), n)
                p = list(range(n))
                for i, j in zip(order[::2], order[1::2]):
                    p[i], p[j] = j, i
                if colour == 2:
                    i, j = rng.sample(range(n), 2)
                    p[i], p[j] = p[j], p[i]
                ps.append(p)
            check(ps)
            count += 1
    print(f"Verified the surface rank and the edit estimate on {count:,} triples.")
