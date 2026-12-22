"""Contract a column complement without using the hidden forest matching."""

from collections import Counter
from random import Random

import verify_three_crossings as old
from verify_bank_exchange import cycles
from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import cyc, mul


def shortened(f, slots):
    result = {}
    for i in slots:
        y = f[i]
        while y not in slots:
            y = f[y]
        result[i] = y
    return result


def sums(blocks, col):
    return [col.get(x, 0) ^ col.get(y, 0) ^ col.get(z, 0) for x, y, z in blocks]


def ports(f, j, blocks, stats):
    """Read every oriented crossing through doubled ports."""
    perm = {}
    for i, x in f.items():
        perm[2 * i] = 2 * x + 1
        perm[2 * i + 1] = 2 * j[i]
    seen = set()
    vertex = {}
    for start in sorted(perm):
        if start in seen:
            continue
        z = start
        while z not in seen:
            seen.add(z)
            if z % 2:
                vertex[z // 2] = start
            z = perm[z]
        assert z == start
    assert len(seen) == 2 * len(f)
    names = {x: j for j, x in enumerate(sorted(set(vertex.values())))}
    a = {i: 1 << names[z] for i, z in vertex.items()}
    col = {x: a[x] ^ a[j[x]] for x in vertex}
    assert rank(sums(blocks, col)) == len(blocks)
    assert all(len(set(b) & set(f)) >= 1 for b in blocks)
    stats["port systems"] += 1


def check(f, j, stats):
    if not original(f, j, stats):
        return False
    blocks = [(i, i + 1, i + 2) for i in range(0, len(j), 3) if i < j[i]]
    k = len(blocks)
    v = mul(f, j)
    name = {i: t for t, z in enumerate(cycles(v)) for i in z}
    col = {i: (1 << name[i]) ^ (1 << name[j[i]]) for i in j}
    ports(dict(enumerate(f)), j, blocks, stats)
    keep = list(blocks)
    for b in blocks:
        smaller = [a for a in keep if a != b]
        if rank([col[i] for a in smaller for i in a]) == k:
            keep = smaller
    s = k - len(keep)
    base = sums(keep, col)
    forest = []
    for b in keep:
        for i in b:
            if rank(base + [col[i]]) > len(base):
                forest.append(i)
                base.append(col[i])
    assert len(base) == k and len(forest) == s
    stats["forest edges"] += s
    removed = {i for b in blocks if b not in keep for x in b for i in (x, j[x])}
    first = old.restricted(f, {i: j[i] for i in removed})
    merged = list(range(k + 1))
    for i in forest:
        a, b = merged[name[i]], merged[name[j[i]]]
        assert a != b
        merged = [a if h == b else h for h in merged]
    slots = set(first) - set(forest) - {j[i] for i in forest}
    actual = shortened(first, slots)
    assert len(slots) == 6 * k - 8 * s
    shadow = {i: merged[name[i]] for i in slots}
    found = set()
    while shadow:
        start = min(shadow)
        u = start
        part = shadow[start]
        assert part not in found
        found.add(part)
        while u in shadow:
            assert shadow.pop(u) == part
            u = actual[j[u]]
        assert u == start
    cols = {i: (1 << merged[name[i]]) ^ (1 << merged[name[j[i]]]) for i in slots}
    assert rank(sums(keep, cols)) == k - s
    ports(actual, j, keep, stats)
    excess = 0
    for b in keep:
        p = len(slots & set(b))
        assert 1 <= p <= 3
        stats[f"width {p}"] += 1
        excess += 2 * p - 2
    assert s + excess // 5 == (4 * k - s) // 5
    assert min(2 * s, s + excess // 5) <= 8 * k // 11
    return True


original = old.test


def main():
    stats = Counter()
    rng = Random(610)
    old.test = check
    try:
        for n in (6, 12, 18, 24, 30):
            z = cyc(n, *(list(range(i, i + 3)) for i in range(0, n, 3)))
            for _ in range(400):
                p = rng.sample(range(n), n)
                b = cyc(n, *(p[i : i + 2] for i in range(0, n, 2)))
                old.modular(b, z, stats)
        for k in range(2, 14):
            for _ in range(100):
                old.generic(k, rng, stats, False)
            for _ in range(5):
                old.generic(k, rng, stats, True)
    finally:
        old.test = original
    assert all(stats[k] for k in ("modular", "full t", "width 1", "width 2", "width 3"))
    print(stats)


if __name__ == "__main__":
    main()
