"""Check connecting both projections while keeping the matching fixed."""

from collections import Counter
from itertools import combinations, product

from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rows
from verify_three_forests import bits, det
from verify_tight_chains import swap


def cycle_count(p):
    return len(cycles(p))


def length(p):
    return len(p) - cycle_count(p)


def components(a, b):
    return len(set(orbits(a, b)))


def redundancy(s, q, i):
    # Keep i's vertex first. Repeated substitution uses the equation
    # at a neighboring vertex to eliminate a tree edge in both words.
    def letter(j):
        return min(j, q[j]) + 1 if j < q[j] else -min(j, q[j]) - 1

    ids = orbits(s, q)
    words = [list(map(letter, z)) for z in cycles(s) if ids[z[0]] == ids[i]]
    h = next(k for k, w in enumerate(words) if letter(i) in w)
    words[0], words[h] = words[h], words[0]
    root = words.pop(0)
    while words:
        j, b = next((j, b) for j, b in enumerate(root) if any(-b in w for w in words))
        w = words.pop(next(k for k, w in enumerate(words) if -b in w))
        h = w.index(-b)
        root[j : j + 1] = w[h + 1 :] + w[:h]
    stack = []
    for j in root:
        if stack and stack[-1] == -j:
            stack.pop()
        else:
            stack.append(j)
    assert not stack


def differences(p, r, q):
    out = []
    for mask in product(range(2), repeat=cycle_count(q)):
        t = list(range(len(q)))
        for use, (i, j) in zip(mask, cycles(q), strict=True):
            if use:
                t[i], t[j] = j, i
        out.append(
            cycle_count(comp(p, t))
            + cycle_count(comp(r, t))
            - cycle_count(p)
            - cycle_count(r)
        )
    return out


def check(a, b, q, stats):
    expected = differences(a, b, q)
    assert expected[0] == expected[-1] == 0 and all(x < 0 for x in expected[1:-1])
    d0 = comp(inv(a), b)
    p, r = a, b
    stats["initial triples"] += 1
    stats["both disconnected"] += components(a, q) > 1 and components(b, q) > 1
    for side in (0, 1):
        while True:
            assert components(p, r) == 1 and all(
                plane(x, y) for x, y in ((p, r), (p, q), (r, q))
            )
            assert differences(p, r, q) == expected
            stats["subset checks"] += len(expected)
            s = (p, r)[side]
            if components(s, q) == 1:
                break
            d = comp(inv(p), r)
            ids = orbits(s, q)
            i, j = next(
                (i, j)
                for z in cycles(d)
                for i, j in combinations(z, 2)
                if ids[i] != ids[j]
            )
            for k in i, j:
                redundancy(s, q, k)
            ss = swap(s, (i, j))
            assert components(ss, q) == components(s, q) - 1
            if not side:
                p = ss
            else:
                r = ss
            stats["joins"] += 1
            assert length(comp(inv(p), r)) == length(d) - 1
    h, k = comp(inv(a), p), comp(inv(b), r)
    d = comp(inv(p), r)
    assert length(d0) == length(h) + length(d) + length(k)
    assert comp(h, comp(d, inv(k))) == d0
    for x, y, z in (
        (h, comp(d, inv(k)), d0),
        (comp(h, d), inv(k), d0),
        (a, h, p),
        (b, k, r),
    ):
        assert comp(x, y) == z and length(x) + length(y) == length(z)
    return p, r


def passing_example(stats):
    a = (2, 3, 0, 1, 6, 7, 4, 5)
    b = (4, 2, 5, 7, 6, 1, 0, 3)
    q = (1, 0, 3, 2, 5, 4, 7, 6)
    for u, v in (a, b), (b, a):
        p, r = check(u, v, q, stats)
        assert abs(det(bits(rows(p)[1:] + rows(r)[1:] + rows(q), 8))) == 1
    # A contracted source with Q followed by just one transposition.
    c = inv(swap(q, (0, 7)))
    x, y = comp(inv(a), c), comp(inv(b), c)
    assert all(
        components(p, r) == 1 and plane(p, r)
        for p, r in ((a, b), (a, c), (b, c), (x, y))
    )
    assert abs(det(bits(rows(a)[1:] + rows(b)[1:] + rows(c), 8))) == 1


def even_cycle(m, stats):
    n = 2 * m
    p = tuple(i ^ 1 for i in range(n))
    r = tuple(((((i + 1) % n) ^ 1) - 1) % n for i in range(n))
    q = tuple((i + m) % n for i in range(n))
    check(p, r, q, stats)


if __name__ == "__main__":
    stats = Counter()
    passing_example(stats)
    for m in range(2, 11, 2):
        even_cycle(m, stats)
    print(dict(stats))
