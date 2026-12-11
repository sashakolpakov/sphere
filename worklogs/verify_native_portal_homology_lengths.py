"""Compare the native tree oracle with all rooted voltages in independent finite covers."""
from heapq import heappop, heappush
from itertools import permutations
from random import Random

from native_portal_homology_lengths import independent, native_graph, profile, telescoping
from verify_mixed_band_cut_spines import corner_cycles
from verify_multiband_green_paths import ordered_slots
from verify_telescoping_donor_band_lanes import check as assembled_chart
from verify_two_face_portal_word_certificates import dynamic_certificate, fill_faces


def cover_prices(graph):
    size, edges, root = graph
    adjacent = [[] for _ in range(size)]
    for u, v, w, tag in edges:
        adjacent[u].append((v, w, tag))
        adjacent[v].append((u, w, tag))
    queue = [(0, root, 0)]
    shortest = {(root, 0): 0}
    while queue:
        d, v, parity = heappop(queue)
        if d != shortest[v, parity]:
            continue
        for u, w, tag in adjacent[v]:
            key = u, parity ^ tag
            if (d+w) < shortest.get(key, float('inf')):
                shortest[key] = d+w
                heappush(queue, (d+w, *key))
    ordered = sorted((d, z) for (u, z), d in shortest.items() if u == root)
    pivots = {}
    return [d for d, z in ordered if independent(pivots, z)]


def physical_pairs(rows, chords):
    slots = {port:(b,k) for b,row in rows.items() for k,port in enumerate(row)}
    return [{frozenset((slots[a],slots[b])) for a,b in face} for face in chords]


def high_bank(m, k, timing):
    high = list(range(m + 1, m + k + 1))
    pi = []
    for j in high:
        pi.append(j)
        pi.extend(i+1 for i, t in enumerate(timing) if t == j)
    orders = ordered_slots(tuple(range(1, m+k+1)), pi)
    (rim,) = corner_cycles(orders)
    tags = {}
    voltage = 0
    for i, corner in enumerate(rim):
        tags[corner] = voltage
        voltage ^= 1 << rim[(i+1) % len(rim)][1]
    assert voltage == 0
    words = dynamic_certificate(pi)
    pivots = {}
    for j in high[:-1]:
        slot = orders[0].index(2*j)
        physical = tags[0, 2*j] ^ tags[0, orders[0][slot-1]]
        inside = {i+1 for i, t in enumerate(timing) if t == j}
        expected = (1 << (2*j-1)) ^ (1 << (2*j+1))
        for i in range(m+1):
            if (i in inside) != (i+1 in inside):
                expected ^= 1 << (2*i)
        green = sum(1 << b for b, w in words.items() if sum(abs(z) == j for z in w) % 2)
        assert expected == physical == green and not words[2*j]
        assert independent(pivots, physical)


def main():
    native = generic = long = 0
    for n in range(1,6):
        for p in permutations(range(n)):
            orders, rows, chords, marks, lanes, labels = telescoping(p)
            rotations, slow_rows, slow_chords = assembled_chart(p)
            assert tuple(map(tuple,rotations)) == tuple(map(tuple,orders))
            assert physical_pairs(rows,chords) == physical_pairs(slow_rows,slow_chords)
            graph = native_graph(orders, rows, chords, marks, lanes, labels)
            basis, predecessor = profile(graph)
            assert [w for w, _, _ in basis] == cover_prices(graph)
            for cost, vector, index in basis:
                support = [index]
                for u in graph[1][index][:2]:
                    while predecessor[u] >= 0:
                        edge = predecessor[u]
                        support.append(edge)
                        a,b,_,_ = graph[1][edge]
                        u = a ^ b ^ u
                direct = price = 0
                for edge in support:
                    _,_,w,delta = graph[1][edge]
                    direct ^= delta
                    price += w
                assert price == cost and direct == vector
            assert len(basis) == n
            native += 1
    rng = Random(273)
    for h in range(1,6):
        ids = tuple(range(1,h+1))
        for pi in permutations(ids):
            orders = ordered_slots(ids, pi)
            rows, chords = fill_faces(orders, dynamic_certificate(pi))
            options = list(rows)
            for labels in ({b:1<<j for j,b in enumerate(rng.sample(options,min(5,len(options))))},
                           {b:rng.randrange(8) for b in options}):
                graph = native_graph(orders, rows, chords, band_labels=labels)
                basis,_ = profile(graph)
                assert [w for w,_,_ in basis] == cover_prices(graph)
                long += any(v.bit_count()>2 for _,v,_ in basis)
                generic += 1
    banks = 0
    for m, k in ((2,3),(4,3),(8,5),(17,8)):
        for _ in range(12):
            high_bank(m, k, [rng.randrange(m+1,m+k) for _ in range(m)])
            banks += 1
    print(f'{banks} ordered high banks verified directly on the single rim and green strands')
    print(f'{native} assembled donor charts and {generic} generic voltage covers agreed; {long} generic bases used a row with at least three bits')


if __name__ == '__main__':
    main()
