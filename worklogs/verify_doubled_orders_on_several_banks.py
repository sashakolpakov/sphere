"""Trace the directed block graph and its tree gauges in the multi-contour chart."""

from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_doubled_order_pair_cancellations import opening_path
from verify_reversing_cycle_registrations import compose, cycles, group_from_words, inverse
from verify_root_broken_secondary_rim_pivots import assemble_root_broken_prism


def multibank_chart(d, h, blocks):
    if sorted(blocks) != list(range(d*h)):
        raise ValueError('The blocks must permute all nonroot pairs')
    size = 2*d+1
    k = size*h
    rho = tuple(size*(i//size) + (i+1) % size for i in range(2*k)) + tuple(range(2*k, 3*k))
    partner = list(range(k))
    for source, dest in enumerate(blocks):
        i = size*(source//d) + 2*(source % d)+1
        j = size*(dest//d) + 2*(dest % d)+1
        partner[i:i+2] = (j, j+1)
    tau = list(range(3*k))
    triples = []
    for i, dest in enumerate(partner):
        j, dummy = k+dest, 2*k+i
        triples.append((i, j, dummy))
        tau[i], tau[j], tau[dummy] = j, dummy, i
    return assemble_root_broken_prism(size, h, rho, tuple(tau), triples)


def block_tree(d, h, blocks):
    roots = list(range(h))
    def root(i):
        while roots[i] != i:
            i = roots[i]
        return i
    tree = []
    for source, dest in enumerate(blocks):
        a, b = root(source//d), root(dest//d)
        if a != b:
            tree.append(source)
            roots[b] = a
    return tree


def forced_connected_orders(d, h, seed):
    fixed = {d*a: d*((a+1) % h) for a in range(h)}
    free = [a for a in range(d*h) if a % d]
    order = free.copy()
    Random(seed).shuffle(order)
    fixed.update(zip(free, order))
    return tuple(fixed[i] for i in range(d*h))


def verify(d, h, seed):
    blocks = forced_connected_orders(d, h, seed)
    data = multibank_chart(d, h, blocks)
    rho, tau, triples, perimeter = data[:4]
    labels = tuple(data[8])*2
    rotation, ordinary, reversal, old_words = data[9:13]
    k = len(triples)
    size = 2*d+1
    faces = compose(ordinary, rotation)
    partner = compose(inverse(rotation), reversal)
    owner = {s:i for i, rc in enumerate(cycles(perimeter)) for s in rc}
    assert len(list(cycles(compose(rho, tau)))) == h
    # Representatives D_root in the main component of each matched pair of roots.
    hub = [owner[9*k + size*a] for a in range(h)]
    assert len(set(hub)) == h
    words, curves = [], []
    for source, dest in enumerate(blocks):
        i = size*(source//d)+2*(source % d)+1
        j = triples[i][1]
        assert j//size-h == dest//d
        # The generator z_i is the D_(dummy i) -> D_i transport.
        assert owner[9*k+2*k+i] == hub[dest//d]
        assert owner[9*k+i] == hub[source//d]
        assert owner[9*k+2*k+i+1] == hub[source//d]
        assert owner[9*k+i+1] == hub[dest//d]
        c = opening_path(k, i) + opening_path(k, i+1)
        curves.append(c)
        words.append([labels[s] for s in c])
    cut_normal_ribbon(faces, partner, labels, curves)
    tree = block_tree(d, h, blocks)
    assert len(tree) == h-1
    gauges = []
    for edge in tree:
        i = size*(edge//d)+2*(edge % d)+1
        gauges.append([11*k+i+1])
    group = group_from_words(len(perimeter), [*old_words, *words, *gauges])
    assert group.countRelations() == 0
    assert group.countGenerators() == d*h+2*h+1


if __name__ == '__main__':
    for case in ((1, 3, 0), (2, 3, 14), (3, 3, 22), (3, 5, 673)):
        verify(*case)
    print('Verified the six-band block transports and the complete native tree gauges.')
