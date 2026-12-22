"""Check the two compressed pole types and full rank in the folded action."""

from collections import Counter
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def assign(mapping, a, b):
    assert a not in mapping and b not in mapping and a != b
    mapping[a] = b
    mapping[b] = a


def check(b, stats):
    m = len(b)
    p = cyc(m, tuple(range(m)))
    s = mul(inv(p), b)
    v = mul(p, p, s, inv(p), inv(p))
    ell = mul(inv(v), s)
    y = mul(b, s, b)
    assert mul(b, ell, b) == inv(ell)
    assert mul(y, v) == mul(s, y)
    assert mul(b, y) == mul(s, b)
    crossings = {}
    turns = {}
    unregistered = {}
    ycol = {}
    r = 0
    covered = set()
    own = 0
    for cycle in orbs(ell):
        if cycle[0] in covered:
            continue
        other = [b[j] for j in cycle]
        assert all(ell[i] == j for i, j in zip(other[1:] + other[:1], other))
        covered.update(cycle)
        if other[0] in cycle:
            own += 1
            continue
        assert not covered.intersection(other)
        covered.update(other)
        for i, j in zip(cycle, other):
            unregistered[i] = unregistered[j] = 1 << r
        r += 1
    assert own == 1 and len(covered) == m
    assert 0 not in unregistered
    for cycle in orbs(v):
        images = [y[j] for j in cycle]
        assert all(s[i] == j for i, j in zip(images, images[1:] + images[:1]))
        for i, j in zip(cycle, images):
            assign(crossings, ("V", i), ("S", j))
            ycol[i] = 1 << r
        r += 1
    assert 2 * r == 2 * c(s) + c(ell) - 1
    for i in range(m):
        assign(crossings, ("U", i), ("F", b[i]))
        assign(crossings, ("G", b[i]), ("D", i))
        assign(turns, ("V", i), ("U", i))
        assign(turns, ("F", i), ("G", s[i]))
        assign(turns, ("D", i), ("S", i))
    seen = set()
    rows = []
    for i in range(m):
        a = ("V", i)
        w = 0
        for _ in range(3):
            t = turns[a]
            assert t not in seen and a not in seen
            seen.update([a, t])
            w ^= ycol[i] if t[0] == "S" else unregistered.get(t[1], 0)
            a = crossings[t]
        assert a == ("V", i)
        assert w == ycol[i] ^ unregistered.get(i, 0) ^ unregistered.get(y[i], 0)
        rows.append(w)
    assert len(seen) == 6 * m
    stats["total"] += 1
    if (
        rank(
            [1]
            + [
                (1 << i) ^ (1 << p[i]) ^ (1 << inv(p)[i]) ^ (1 << b[i])
                for i in range(m)
            ]
        )
        == m
    ):
        assert rank(rows) == r
        stats["binary"] += 1
        if 2 * c(s) + c(ell) == m + 2:
            assert 2 * r == m + 1
            stats["both"] += 1


def main():
    rng = Random(99388)
    stats = Counter()
    for m in range(1, 50, 2):
        for _ in range(100):
            tail = rng.sample(range(1, m), m - 1)
            check(cyc(m, *zip(tail[::2], tail[1::2])), stats)
    print(stats)


if __name__ == "__main__":
    main()
