"""Extract two reversed copies of the block graph and one zero rung in every gap."""

from collections import defaultdict
from itertools import product

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_doubled_order_pair_cancellations import opening_path
from verify_doubled_orders_on_several_banks import forced_connected_orders, multibank_chart
from verify_reversing_cycle_registrations import compose, cycles, inverse
from verify_root_broken_secondary_rim_pivots import free_image, pivot_free_words


def block_coordinates(data, d, h):
    size = 2*d+1
    k = size*h
    positive = []
    for i in range(k):
        a, slot = divmod(i, size)
        if slot:
            x = a*d + (slot+1)//2
            positive.append((x if slot % 2 else -x,))
        else:
            positive.append((d*h+1+a,))
    positive.extend((i,) for i in range(d*h+h+1, d*h+3*h+1))
    return [free_image(w, positive) for w in pivot_free_words(data[0], data[2])]


def mirror_routes(d, h, blocks):
    data = multibank_chart(d, h, blocks)
    rho, triples, perimeter = data[0], data[2], data[3]
    sites = len(perimeter)
    k = len(triples)
    old_labels = tuple(data[8])*2
    rotation, ordinary, reversal = data[9:12]
    face = compose(ordinary, rotation)
    bands = compose(inverse(rotation), reversal)
    odd = [a*(2*d+1)+2*t+1 for a in range(h) for t in range(d)]
    pairings = [opening_path(k, i)+opening_path(k, i+1) for i in odd]
    face, bands, labels, provenance = cut_normal_ribbon(face, bands, old_labels, pairings)
    disks = list(cycles(face))
    disk = {x:r for r, f in enumerate(disks) for x in f}
    copies = defaultdict(list)
    for x, initial in enumerate(provenance):
        copies[initial].append(x)

    def dart(layer, lower, role, site, slot):
        return 6*sites*layer + 3*(sites*lower+3*k*role+site)+slot

    def lift(path):
        choices = [c for c in product(*(copies[x] for x in path)) if all(
            disk[bands[x]] == disk[y] for x, y in zip(c, c[1:])
        )]
        assert len(choices) == 1
        return choices[0]

    lanes = {}
    for edge, i in enumerate(odd):
        j = i+1
        ci, cj = triples[i][1], triples[j][1]
        dummy = 2*k+i
        lanes[edge, 'upper'] = lift((
            dart(0,0,2,i,2), dart(0,1,1,j,1), dart(1,1,2,j,0), dart(1,1,3,j,0)))
        lanes[edge, 'lower'] = lift((
            dart(0,1,3,dummy,2), dart(0,1,3,ci,1), dart(1,0,0,i,0), dart(1,0,3,dummy,0)))
        lanes[edge, 'opening rung'] = lift((dart(0,0,2,j,2), dart(1,0,1,rho[j],0)))
        lanes[edge, 'closing rung'] = lift((dart(0,0,3,j,2), dart(0,0,0,cj,0)))

    # Every internal disk and every used band serves just one path.
    private = [disk[x] for path in lanes.values() for x in path[1:]]
    used = [min(x, bands[x]) for path in lanes.values() for x in path]
    assert len(set(private)) == len(private)
    assert len(set(used)) == len(used)
    hubs = {disk[x] for path in lanes.values() for x in (path[0], bands[path[-1]])}
    assert len(hubs) == 2*h and hubs.isdisjoint(private)

    base = block_coordinates(data, d, h)
    marks = {}
    for (edge, kind), path in lanes.items():
        first, last = path[0], bands[path[-1]]
        if kind in ('upper', 'lower'):
            assert free_image([labels[x] for x in path], base) == (edge+1,)
            marks[first] = (edge, '+', 'port')
            marks[last] = (edge, '-', 'port')
        else:
            assert free_image([labels[x] for x in path], base) == ()
            sign = '-' if kind == 'opening rung' else '+'
            marks[first] = (edge, sign, 'rung')
            marks[last] = (edge, sign, 'rung')
    for bank in range(h):
        ordered_edges = [blocks.index(j) for j in range(bank*d, (bank+1)*d)]
        ordered_edges += list(range(bank*d, (bank+1)*d))
        ports = [(e, '+' if i < d else '-') for i, e in enumerate(ordered_edges)]
        expected = [(e, sign, kind) for e, sign in ports for kind in ('port', 'rung')]
        for kind in ('upper','lower'):
            start = lanes[ordered_edges[0], kind][0]
            contour = [marks[x] for x in disks[disk[start]] if x in marks]
            idx = contour.index(expected[0])
            step = 1 if kind == 'upper' else -1
            assert [contour[(idx+step*j) % len(contour)] for j in range(len(contour))] == expected
    return data, face, bands, labels, provenance, lanes


def seal_bank_roots(d, h, chart):
    data, face, bands, labels, provenance, lanes = chart
    sites = len(data[3])
    k = len(data[2])
    base = block_coordinates(data, d, h)
    disks = list(cycles(face))
    pos = {x:(r, j) for r, f in enumerate(disks) for j, x in enumerate(f)}
    marked = defaultdict(set)
    for path in lanes.values():
        for dart in path:
            for side in (dart, bands[dart]):
                disk, offset = pos[side]
                marked[disk].add(offset)
    copies = defaultdict(list)
    for x, original in enumerate(provenance):
        copies[original].append(x)

    def dart(layer, lower, role, site, slot):
        return 6*sites*layer + 3*(sites*lower+3*k*role+site)+slot

    def same_sector(x, y):
        a, i = pos[x]
        b, j = pos[y]
        if a != b or i in marked[a] or j in marked[a]:
            return False
        i, j = sorted((i, j))
        middle = {s for s in marked[a] if i < s < j}
        return not middle or middle == marked[a]

    seals = []
    for bank in range(h):
        opening = bank*(2*d+1)
        closing = k+opening
        last = closing+2*d
        z = d*h+bank+1
        a, y = z+h, z+2*h
        paths = [
            ((dart(0,0,0,closing,2), dart(0,0,3,opening,0),
              dart(0,1,2,last,2), dart(0,1,3,last,0)), (y,)),
            ((dart(0,1,3,opening,0), dart(0,0,2,opening,2),
              dart(1,1,1,opening,1), dart(1,1,2,opening,0)), (-z,-a)),
        ]
        for path, target in paths:
            choices = [
                ds for ds in product(*(copies[s] for s in path))
                if all(same_sector(bands[ds[j-1]], x) for j, x in enumerate(ds))
            ]
            assert len(choices) == 1
            curve = choices[0]
            assert free_image([labels[s] for s in curve], base) == target
            seals.append(curve)
    cut_normal_ribbon(face, bands, labels, seals)
    return seals


if __name__ == '__main__':
    for d, h, seed in ((1,1,0), (1,3,0), (5,1,17), (2,3,19), (3,5,22), (8,3,458)):
        chart = mirror_routes(d, h, forced_connected_orders(d, h, seed))
        seal_bank_roots(d, h, chart)
    print('Verified both mirrored port orders, every private rung, every signed band word, and all root seals.')
