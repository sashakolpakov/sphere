"""Compare the shuffle criterion with direct recognition and decode the decorations."""

from itertools import combinations, pairwise, permutations, product
from math import comb

from verify_forest_enrichment_of_return_orders import first_return
from verify_full_wreath_native_doubling import triangulation
from verify_incidence_path_splices import cycles
from verify_mixed_face_port_maps import compose, inverse
from verify_sector_interval_splices import components
from verify_splicing_crossing_sphere_orders import rim, rows


def cycle_count(perm):
    return len(cycles(perm))


def native(r, left, q):
    a, b = compose(r, inverse(left)), compose(q, inverse(r))
    return triangulation(rows(a, b, r)).isSphere()


def reduced_word(indices):
    word = []
    for index, sign in zip(indices, (1, -1, 1, -1)):
        if word and word[-1] == (index, -sign):
            word.pop()
        else:
            word.append((index, sign))
    return word


def check_packet_closing(r, left, q, sites, a, b, h):
    size = len(sites)
    d, k = compose(b, a), compose(inverse(a), h)
    packets, count = components(d, k)
    marked = set(sites)
    # Close each individual gap back to its beginning to compute its undirected component.
    gap = list(r)
    for s in sites:
        i = s
        while r[i] not in marked:
            i = r[i]
        gap[i] = s
    full_packets, count_full = components(left, q, gap)
    assert count_full == count == 1 + cycle_count(d) - components(a, b)[1]
    assert all((full_packets[i] == full_packets[j]) == (packets[x] == packets[y])
               for x, i in enumerate(sites) for y, j in enumerate(sites))

    labels = list(range(size))
    for cycle in cycles(k):
        for i in cycle:
            labels[i] = cycle[0]
    p = tuple(range(size))
    for cycle in cycles(d):
        for u, v in pairwise(cycle):
            if labels[u] != labels[v]:
                old, new = labels[v], labels[u]
                labels = [new if i == old else i for i in labels]
                swap = list(range(size))
                swap[u], swap[v] = v, u
                p = compose(p, swap)
    assert cycle_count(compose(p, k)) == count
    assert cycle_count(p) + cycle_count(compose(d, inverse(p))) == size + cycle_count(d)
    t = list(range(len(r)))
    for i, j in enumerate(compose(p, inverse(a))):
        t[sites[i]] = sites[j]
    new_r = compose(t, r)
    assert cycle_count(new_r) == count
    for packet in cycles(new_r):
        inside = set(packet)
        assert all(left[i] in inside and q[i] in inside for i in packet)
        assert native(*(first_return(row, packet) for row in (new_r, left, q)))


def check_shuffles(degree):
    r = rim(degree)
    stock = list(permutations(range(degree)))
    cases = candidates = passing = 0
    for left, q in product(stock, repeat=2):
        fixed = tuple(i for i in range(degree) if q[i] == i)
        if not fixed or not native(r, left, q):
            continue
        a, b = compose(r, inverse(left)), compose(q, inverse(r))
        for size in range(1, len(fixed) + 1):
            for sites in combinations(fixed, size):
                cases += 1
                ar, br, hr = (first_return(p, sites) for p in (a, b, r))
                check_packet_closing(r, left, q, sites, ar, br, hr)
                for perm in permutations(range(size)):
                    t = list(range(degree))
                    for j, s in enumerate(sites):
                        t[s] = sites[perm[j]]
                    it = inverse(t)
                    new_r, new_a = compose(t, r), compose(t, a)
                    for i in range(degree):
                        square = (a[i], i, q[i], r[i])
                        moved = (new_a[i], i, q[i], new_r[i])
                        assert reduced_word(square) == reduced_word(it[j] for j in moved)
                    assert (cycle_count(new_r) == 1) == (cycle_count(compose(perm, hr)) == 1)
                    if cycle_count(new_r) != 1:
                        continue
                    found = cycle_count(compose(perm, ar)) + cycle_count(compose(br, inverse(perm)))
                    expected = cycle_count(ar) + cycle_count(br)
                    assert found <= expected
                    accepted = native(new_r, left, q)
                    assert accepted == (found == expected)
                    candidates += 1
                    passing += int(accepted)
    return cases, candidates, passing


def catalan(n):
    return comb(2*n, n) // (n+1)


def insert(left, q, counts):
    base = []
    blocks = []
    for i, count in enumerate(counts):
        for _ in range(count):
            j = len(base)
            blocks.append((j, j+1, j+2))
            base.extend((None,) * 3)
        base.append(i)
    positions = {i: j for j, i in enumerate(base) if i is not None}
    output = [[None] * len(base) for _ in range(2)]
    for j, i in enumerate(base):
        if i is not None:
            output[0][j], output[1][j] = positions[left[i]], positions[q[i]]
    for x, y, z in blocks:
        output[0][x:z+1] = z, x, y
        output[1][x:z+1] = x, z, y
    return tuple(map(tuple, output))


def decode(left, q):
    deleted = set()
    for cycle in cycles(left):
        if len(cycle) == 3:
            x, y, z = sorted(cycle)
            if left[x] == z:
                assert z == x + 2 and q[x] == x and q[y] == z
                deleted.update(cycle)
    order = tuple(i for i in range(len(left)) if i not in deleted)
    counts = tuple((order[j] - (order[j-1] if j else -1) - 1) // 3 for j in range(len(order)))
    return first_return(left, order), first_return(q, order), counts


def check_markings():
    tested = 0
    for m in range(1, 6):
        r = rim(m)
        nc = [p for p in permutations(range(m))
              if cycle_count(p) + cycle_count(compose(inverse(p), r)) == m+1]
        for q in nc:
            if q[0] != 0:
                continue
            sites = [i for i in range(1, m) if q[i] == i]
            for choices in product(range(3), repeat=len(sites)):
                counts = [0] * m
                for i, count in zip(sites, choices):
                    counts[i] = count
                for left in nc:
                    new_l, new_q = insert(left, q, counts)
                    assert decode(new_l, new_q) == (left, q, tuple(counts))
                    if m <= 3:
                        assert native(rim(len(new_l)), new_l, new_q)
                    tested += 1
        for j in range(m):
            marked = sum(comb(sum(q[i] == i for i in range(1, m)), j) for q in nc if q[0] == 0)
            assert marked == comb(m-1, j) * catalan(m-1-j)
    return tested


if __name__ == '__main__':
    results = [check_shuffles(n) for n in range(1, 5)]
    print("Fixed subsets, full rims and recognized spheres:", *map(sum, zip(*results)))
    print("Decoded positive decorations:", check_markings())
