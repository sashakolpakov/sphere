"""Check arbitrary paths, cycles and singleton guard pairs in native coordinates."""

from verify_ribbon_obstruction_for_one_short_return import compose, inverse, native_betti, orbits


def check(s, c, matching):
    n = len(s)
    m = 2 * n
    assert len(set(matching.values())) == len(matching)
    completed = list(range(n))
    for tail, head in matching.items():
        completed[tail] = head
    for start in matching.keys() - matching.values():
        end = start
        while end in matching:
            end = matching[end]
        completed[end] = start
    x = compose(s, compose(completed, inverse(s)))
    y = compose(inverse(x), compose(s, c))
    assert len(orbits(range(n), s, x, y)) == 1
    z = list(range(m))
    for tail, head in matching.items():
        z[n + tail], z[head] = head, n + tail
    r = tuple(range(n, m)) + tuple(c)
    aa = tuple(z) + tuple(range(2*m, 3*m)) + tuple(range(m, 2*m))
    aa += tuple(3*m + i for i in tuple(s) + tuple(range(n, m)))
    tt = tuple(range(m, 4*m)) + r
    assert len(orbits(range(4*m), aa, tt)) == 1
    total_cycles = sum(len(orbits(range(n), p)) for p in (s, x, y))
    rank = 2*n + 1 - total_cycles
    assert native_betti(aa, tt) == rank
    return rank


if __name__ == "__main__":
    for k in (3, 9, 17):
        n = 3*k
        s = tuple(3*(i // 3) + (i + 1) % 3 for i in range(n))
        q = tuple((i + 3) % n if i % 3 == 1 else i for i in range(n))
        c = compose(inverse(s), q)
        assert check(s, c, {0: 3, 3: 6, 6: 0}) == 0
        assert check(s, c, {0: 3, 3: 6}) == 0
        assert check(s, c, {1: 3, 3: 5, 2: 7, 7: 2, 8: 8}) > 0
    print("Native first returns agree for complete cycles, open paths and mixed matchings.")
