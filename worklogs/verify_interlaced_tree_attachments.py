"""Direct Cayley tree checks for interlaced-rows-and-transposed-gap-products.md."""

from itertools import combinations
from itertools import product as pairs
from random import Random

from verify_interlaced_gap_products import array, inverse, product


def distance(a, b):
    return len(product((inverse(a), b)))


def terminals(sites, labels):
    words = [()]
    for k in sites:
        words.append(product((words[-1], labels[k])))
    assert len(set(words)) == len(words)
    return words


def hull(points):
    # The first point is the root of the trie.
    assert points[0] == ()
    return {p[:i] for p in points for i in range(len(p) + 1)}


def attach(points, rng, outside, earlier):
    vertex = rng.choice(sorted(hull(points)))
    if outside and earlier:
        word = tuple(rng.choice(earlier) * rng.choice([-1, 1]) for _ in range(3))
        vertex = product((vertex, word))
    return vertex


def project(original, modified, vertex):
    for i, j in combinations(range(len(original)), 2):
        assert distance(modified[i], modified[j]) <= distance(original[i], original[j])
    radii = [distance(v, vertex) for v in original]
    return next(
        a
        for a in sorted(hull(modified))
        if all(
            distance(a, v) <= radius for v, radius in zip(modified, radii, strict=True)
        )
    )


def join(left, right, a, b, name):
    label = product((inverse(left[-1]), a, (name,), inverse(b)))
    shifted = [product((left[-1], label, t)) for t in right]
    result = left + shifted
    for i, j in pairs(range(len(left)), range(len(right))):
        assert distance(left[i], shifted[j]) == distance(left[i], a) + 1 + distance(
            b, right[j]
        )
    excess = 0
    for x, v in ((left, a), (right, b)):
        d = distance(x[0], x[-1])
        h = min(distance(v, x[-1][:i]) for i in range(d + 1))
        assert distance(x[0], v) + distance(x[-1], v) == d + 2 * h
        excess += 2 * h
    assert len(label) + len(result[-1]) == 2 + len(left[-1]) + len(right[-1]) + excess
    return label, result, excess


def check(height, width, rng):
    x = array(height, width, rng)
    raw, modified, earlier = {}, {}, []
    actual = 0
    predicted = 2 * len(x) - width
    extras = discarded = 0
    for r in range(1, height + 1):
        row = []
        for j in range(1, width + 1):
            k = x[r, j]
            row.append(k)
            if r == height:
                modified[k] = raw[k] = (k,)
                continue
            lo = x.get((r + 1, j - 1), 0)
            hi = x[r + 1, j]
            older = sorted(i for i in earlier if lo < i < hi)
            prefix = [i for i in older if i < k]
            suffix = [i for i in older if i > k]
            old_l, old_r = terminals(prefix, raw), terminals(suffix, raw)
            new_l, new_r = terminals(prefix, modified), terminals(suffix, modified)
            a = attach(old_l, rng, rng.randrange(2), earlier)
            b = attach(old_r, rng, rng.randrange(2), earlier)
            discarded += int(a not in hull(old_l)) + int(b not in hull(old_r))
            c, d = project(old_l, new_l, a), project(old_r, new_r, b)
            raw[k], before, _ = join(old_l, old_r, a, b, k)
            modified[k], after, extra = join(new_l, new_r, c, d, k)
            assert len(modified[k]) <= len(raw[k])
            for l, u in combinations(range(len(before)), 2):
                assert distance(after[l], after[u]) <= distance(before[l], before[u])
            predicted += len(new_l[-1]) + len(new_r[-1]) + extra
            extras += extra
        earlier.extend(row)

    # Recompute the actual letter inventory and all row gaps from the array.
    actual += sum(map(len, modified.values()))
    for r in range(1, height + 1):
        for j in range(width + 1):
            start = x.get((r, j), 0)
            end = x.get((r, j + 1), len(x) + 1)
            sites = sorted(i for (s, _), i in x.items() if s < r and start < i < end)
            actual += len(product(modified[i] for i in sites))
    assert actual == predicted
    return extras, discarded


def main():
    rng = Random(42)
    checks = [
        check(h, w, rng)
        for h, w in [(1, 3), (6, 1), (5, 4), (7, 7), (9, 5)]
        for _ in range(12)
    ]
    extra = sum(x for x, _ in checks)
    outside = sum(y for _, y in checks)
    assert extra and outside
    print(
        f"{len(checks)} schedules, {outside} outside attachments, {extra} extra letters"
    )


if __name__ == "__main__":
    main()
