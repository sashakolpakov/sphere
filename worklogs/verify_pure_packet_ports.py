"""Check the reduced packet words against the native C_infty*S3 table."""

from itertools import combinations
from random import Random

from verify_folded_comparison_returns import Components, cycles, inverse, product
from verify_parity_wreath_sphere_reduction import block_pair
from verify_universal_involutive_comparison import first_betti_mod_two, rank


def from_cycles(size, lists):
    perm = list(range(size))
    for orbit in lists:
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            perm[x] = y
    return tuple(perm)


def stack(rows):
    n = len(rows[0])
    return tuple(j*n + image for j, row in enumerate(rows) for image in row)


def triple_roles(size):
    return tuple((j+size) % (3*size) for j in range(3*size))


def charts(m, s, order, phases):
    width = 2*s
    n = width*m
    ident = tuple(range(n))
    q = tuple((i ^ 1) for i in ident)
    p = tuple(i//width*width + (i%width + (1 if i%2 else -1)) % width for i in ident)
    t = ident[1:] + ident[:1]
    seq = []
    expected = []
    for j in order:
        first = (2*phases[j] - 1) % width
        seq.extend(width*j + (first+x) % width for x in range(width))
        expected.extend(width*j + 2*((phases[j]+x) % s) for x in range(s))
    u = from_cycles(n, [seq])
    exposed = list(range(0, n, 2))
    assert product(t, q) == from_cycles(n, [exposed])
    assert product(p, u) == from_cycles(n, [expected])
    for clock, inv in ((t, p), (t, q), (u, p), (u, q)):
        assert len(cycles(product(inverse(clock), inv))) == n//2+1
    return t, p, q, u, exposed, expected


def orbit_count(*perms):
    groups = Components(len(perms[0]))
    for row in perms:
        for i, j in enumerate(row):
            groups.join(i, j)
    return len({groups.root(i) for i in range(len(perms[0]))})


def test(m, s, order, phases, l, h):
    t, p, q, u, exposed, expected = charts(m, s, order, phases)
    n = len(t)
    k = triple_roles(n)
    first = stack((t, q, l))
    second = stack((p, u, h))
    undoubled = (tuple(range(3*n)), k, first, second)
    for row in (first, second):
        assert orbit_count(k, row) == 1
        assert len(cycles(k)) + len(cycles(row)) + len(cycles(product(inverse(k), row))) == 3*n+2
    rels = []
    for orbit in cycles(product(inverse(h), l)):
        row = 0
        for i in orbit:
            row ^= (1 << (i//(2*s))) ^ (1 << (l[i]//(2*s)))
        rels.append(row)
    beta = m - 1 - rank(rels)
    assert first_betti_mod_two(undoubled) == beta
    sheet_count = 3*n
    flip = tuple(range(sheet_count, 2*sheet_count)) + tuple(range(sheet_count))
    a = product(flip, block_pair(first, inverse(second)))
    b = product(flip, block_pair(k, inverse(k)))
    c = flip
    native = (tuple(range(6*n)), a, b, c)
    assert first_betti_mod_two(native) == beta
    assert orbit_count(product(inverse(a), c), product(c, b)) == 2
    assert orbit_count(b, c) == n and orbit_count(a, b, c) == 1
    assert max(cycles(first), key=len) == list(range(n))
    assert [next(x for x in seq if x//(2*s) == j) for j in order
            for seq in [expected]] == [2*s*j + 2*phases[j] for j in order]
    return beta


def noncrossing(size, seq, rng):
    stops = sorted({0, len(seq)} | {i for i in range(len(seq)) if rng.random() < 0.22})
    lists = []
    for a, b in zip(stops, stops[1:]):
        block = [i for i in seq[a:b] if rng.random() < 0.8]
        if block:
            lists.append(block[::-1])
    return from_cycles(size, lists)


def path_phases(order):
    m = len(order)
    pos = {j: i for i, j in enumerate(order)}
    phases = [0]*m
    # The first port attaches towards j-1 and the second towards j+1.
    # Around j the attachments must be in reverse order of the two targets.
    for j in range(1, m-1):
        earlier = (pos[j-1]-pos[j]) % m < (pos[j+1]-pos[j]) % m
        phases[j] = int(earlier)
    return phases


def main():
    good = 0
    for m in range(2, 8):
        remaining = list(range(1, m-1))
        l = from_cycles(4*m, [[4*j+2, 4*j+4] for j in range(m-1)])
        for count in range(len(remaining)+1):
            for middle in combinations(remaining, count):
                order = [0, *middle, m-1, *(j for j in reversed(remaining) if j not in middle)]
                assert test(m, 2, order, path_phases(order), l, l) == 0
                good += 1
    rng = Random(41618)
    arbitrary = 0
    for s in range(1, 6):
        for m in range(3, 7):
            order = rng.sample(range(m), m)
            phases = [rng.randrange(s) for _ in range(m)]
            _, _, _, _, first, second = charts(m, s, order, phases)
            for _ in range(3):
                n = 2*s*m
                l, h = noncrossing(n, first, rng), noncrossing(n, second, rng)
                test(m, s, order, phases, l, h)
                arbitrary += 1
    print(f"Verified both full packet orders, exact two components and native binary "
          f"rank on {good} bitonic successes and {arbitrary} other assignments.")


if __name__ == '__main__':
    main()
