"""Compare the four positive lists with triangle words and D,W periods in S3."""

from collections import Counter
from itertools import combinations, permutations, product

from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, mul
from verify_two_hub_rotations import c, o, plane


def inverse(z):
    return [-k for k in reversed(z)]


def test(u, v, w, stats):
    n = len(u)
    if c(u) + c(v) + c(w) != n + 2 or not all(
        plane(x, y) and o(x, y) == 1 for x, y in combinations((u, v, w), 2)
    ):
        return
    d = mul(v, inv(u))
    lists = u, v, mul(inv(w), u), mul(inv(w), v)
    lhs = hom(n, [[j + 1 for j in z] for p in lists for z in cycles(p)], {})
    letters = []
    k = 0
    for p in (u, w, v):
        h = [0] * n
        for z in cycles(p):
            k += 1
            for i in z:
                h[i] = k
        letters.append(h)
    a, _, b = letters
    records = [list(r) for r in zip(*letters, strict=True)] + [[a[0]], [b[0]]]
    before = hom(k, records, {})
    paths = {}
    for i in range(n):
        if i in paths:
            continue
        queue = [i]
        paths[i] = []
        for j in queue:
            for y, z in ((d[j], []), (w[j], [a[w[j]], -a[j]])):
                word = z + paths[j]
                if y in paths:
                    records.append(word + inverse(paths[y]))
                else:
                    paths[y] = word
                    queue.append(y)
    reduced = hom(k, records, {})
    assert lhs == 6 ** (o(d, w) - 1) * reduced
    stats["tests"] += 1
    stats["free factor"] += o(d, w) > 1
    stats["nontrivial before"] += before > 1
    stats["nontrivial period"] += before > reduced
    stats["nontrivial after"] += reduced > 1


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 5):
        for u, v, w in product(permutations(range(n)), repeat=3):
            test(u, v, w, stats)
    print(dict(stats))
