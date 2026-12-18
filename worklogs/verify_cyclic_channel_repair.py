"""Check the phase-clock repair in the wheel's actual first-return group."""

from itertools import permutations
from math import factorial

from verify_wheel_registration_counts import compose, cycles, inverse
from verify_wheel_peripheral_quotient import wheel_group
from verify_complementary_positive_systems import below


def on_cycle(size, sites):
    sites = list(sites)
    row = list(range(size))
    for i, j in zip(sites, sites[1:] + sites[:1]):
        row[i] = j
    return tuple(row)


def common_clock(a, c):
    row = a
    size = len(a)
    for orbit in cycles(compose(inverse(a), c)):
        for j in reversed(orbit[1:]):
            if any(orbit[0] in z and j in z for z in cycles(row)):
                continue
            row = compose(row, on_cycle(size, [orbit[0], j]))
    assert len(cycles(row)) == 1 and below(row, a) and below(row, c)
    return row


def case(order, depth, chunk_of):
    k = len(order)
    h = k * depth
    size = 2 * h

    def root(i, phase):
        return i * depth + phase % depth

    def private(i, phase):
        return h + root(i, phase)

    clock_root = on_cycle(size, range(h))
    for i in range(k):
        clock_root = compose(clock_root, on_cycle(size, reversed(range(private(i, 0), private(i, 0) + depth))))
    numerical = [0] + list(reversed(range(1, k)))
    g = on_cycle(size, (root(i, 0) for i in numerical))
    diagonal = tuple((i + h) % size for i in range(size))
    a = compose(diagonal, g)
    c = compose(clock_root, a)
    clock = common_clock(a, c)

    s = list(range(size))
    for pos, i in enumerate(order):
        j = order[(pos + 1) % k]
        shift = chunk_of[i] - chunk_of[j] + (pos == k - 1)
        for z in range(depth):
            u, v = root(i, z), private(j, z + shift)
            s[u], s[v] = v, u
    s = tuple(s)
    b = compose(inverse(a), s)
    old = wheel_group(clock, a, b, c)
    assert old.abelianisation().countInvariantFactors() == 1
    assert int(str(old.abelianisation().invariantFactor(0))) == depth

    for i in {0, k - 1}:
        u = root(i, 0)
        mate = s[u]
        v = clock_root[mate]
        fixed = compose(s, on_cycle(size, [u, v, mate]))
        b2 = compose(inverse(a), fixed)
        before = sum(len(cycles(row)) for row in (s, compose(clock_root, s)))
        after = sum(len(cycles(row)) for row in (fixed, compose(clock_root, fixed)))
        assert before == after
        repaired = wheel_group(clock, a, b2, c)
        assert repaired.countGenerators() == 0
        core = next(z for z in cycles(b2) if v in z)
        assert len(core) == k and all(x >= h for x in core)
        assert {((x-h)//depth) for x in core} == set(range(k))


def check():
    checked = 0
    for k, depth in ((3, 2), (4, 2), (5, 3), (6, 3), (4, 4)):
        target = [0] + list(reversed(range(1, k)))
        chunks = [target[j*k//depth:(j+1)*k//depth] for j in range(depth)]
        chunk_of = {i:j for j,chunk in enumerate(chunks) for i in chunk}
        seen = 0
        for tail in permutations(range(1, k)):
            order = (0, *tail)
            if any([i for i in order if i in chunk] != chunk for chunk in chunks):
                continue
            case(order, depth, chunk_of)
            seen += 1
        expected = factorial(k-1) // factorial(len(chunks[0])-1)
        for chunk in chunks[1:]:
            expected //= factorial(len(chunk))
        assert seen == expected
        checked += seen
    print(f'{checked} full packet orders checked before and after the repair at both ends.')


if __name__ == '__main__':
    check()
