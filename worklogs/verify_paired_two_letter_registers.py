"""Check the station rank, its literal double, and the two-clock inverse."""

from collections import defaultdict
from itertools import permutations, product

from invert_plane_pairing_presentation import planar_realizations
from verify_odd_central_pairing_certificate import binary_rank, quartet_rows
from verify_plane_edge_pairing_commutator_transfer import edge_pairings, small_plane_maps


def components(adjacency):
    unseen = set(adjacency)
    out = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        todo = [start]
        for u in todo:
            for v in adjacency[u]:
                if v in unseen:
                    unseen.remove(v)
                    todo.append(v)
        out.append(set(todo))
    return out


def check(rows):
    occurrences = []
    bins = defaultdict(list)
    positions = []
    for row in rows:
        ids = []
        for a, b in row:
            ids.append(len(occurrences))
            bins[tuple(sorted((-a, b)))].append(len(occurrences))
            occurrences.append((a, b))
        positions.append(ids)
    m = len(occurrences) // 2
    indexed = {}
    stations = []
    r = 0
    for same in bins.values():
        r += len(same) % 2
        for i in range(0, len(same), 2):
            j = len(stations)
            a, b = occurrences[same[i]]
            stations.append((a, -b))
            for t in same[i:i+2]:
                u, v = occurrences[t]
                if (u, v) == (a, b):
                    indexed[t] = (2*j, 2*j+1)
                else:
                    assert (u, v) == (-b, -a)
                    indexed[t] = (2*j+1, 2*j)
    assert len(stations) == m+r//2
    graph = {i: [] for i in range(len(stations))}
    cover = {i: [] for i in range(2*len(stations))}
    pin = set()
    rank_rows = []
    for ids in positions:
        vector = 0
        for t in ids:
            for x in occurrences[t]:
                vector ^= 1 << (abs(x) - 1)
        rank_rows.append(vector)
        t, *extra = ids
        a, b = indexed[t]
        if extra:
            u, = extra
            c, d = indexed[u]
            graph[a//2].append(c//2)
            graph[c//2].append(a//2)
            for i, j in ((b, c), (d, a)):
                cover[i].append(j)
                cover[j].append(i)
        else:
            pin.add(a//2)
    bands = components(cover)
    base = components(graph)
    free = sum(part.isdisjoint(pin) for part in base)
    rank = binary_rank(rank_rows)
    assert rank <= len(stations)-free
    for part in base:
        lifts = [band for band in bands if min(band)//2 in part]
        assert len(lifts) in (1, 2)
        if not part.isdisjoint(pin):
            assert len(lifts) == 2
        assert {i//2 for i in lifts[0]} == part
        assert {i^1 for i in lifts[0]} == lifts[-1]
    signed = {x: [] for x in range(-m, m+1) if x}
    for a, b in stations:
        for u, v in ((a, b), (-a, -b)):
            signed[u].append(v)
            signed[v].append(u)
    assert max(map(len, signed.values())) <= 4
    if rank == m-1:
        assert len(components(signed)) <= 2 and free <= 1+r//2
    return r


def clock_rows(p, sx, sy, d):
    n = len(p)
    banks = [[(i+1, n+i+1) for i in range(n)],
             [(sx[i]*(n+i+1), sy[i]*(p[i]+1)) for i in range(n)]]
    rows = []
    for bank, order in zip(banks, (range(n), d)):
        order = tuple(order)
        for t, u in enumerate(order):
            a, b = bank[order[(t+1) % n]]
            if t:
                rows.append((bank[u], (-b, -a)))
            else:
                rows.extend(((bank[u],), ((-b, -a),)))
    return tuple(rows)


if __name__ == '__main__':
    count = 0
    for n, shapes in small_plane_maps(4):
        c = tuple(i^1 for i in range(n))
        for a in shapes:
            for h in edge_pairings(c):
                words = list(quartet_rows(a, c, h))
                if all(len(w) <= 4 for w in words):
                    check([list(zip(w[::2], w[1::2])) for w in words])
                    count += 1
    print(f'{count} bounded actual plane pairings checked')
    for n in (2, 3, 4):
        total = realized = 0
        for tail in permutations(range(1, n)):
            cycle = (0, *tail)
            p = [0]*n
            for t, i in enumerate(cycle):
                p[i] = cycle[(t+1) % n]
            for order in permutations(range(1, n)):
                for signs in product((-1, 1), repeat=2*n):
                    if signs.count(-1) % 2 == 0:
                        continue
                    rows = clock_rows(p, signs[:n], signs[n:], (0, *order))
                    assert check(rows) == 0
                    realized += bool(planar_realizations(rows)[0])
                    total += 1
        print(f'k={n} realizable={realized}/{total} signed full-cycle clock inputs')
