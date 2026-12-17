"""Trace the full square-root batch through the physical two-band prism paths."""

from collections import defaultdict
from itertools import product

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_primitive_ribbon_fillings import inverse_word
from verify_reversing_cycle_registrations import inverse
from verify_two_matching_batches_on_paired_prisms import disk_index, first_matching, reduce_word


def square_root(pairing, length, phases):
    if length < 3:
        raise ValueError("The two directions of an interval step must be distinguishable")
    permutation = []
    for bank, partner in enumerate(pairing):
        assert bank != partner and pairing[partner] == bank
        phase = phases[min(bank, partner)] % length
        offset = phase if bank < partner else 1-phase
        permutation.extend(partner*length + (j+offset) % length for j in range(length))
    return permutation


def interval_rows(pairing, length, phases):
    p = square_root(pairing, length, phases)
    previous = inverse(p)
    h = len(p)
    f, q, words, paths, history = first_matching(p)
    copies = defaultdict(list)
    for x, original in enumerate(history):
        copies[original].append(x)
    owner = disk_index(f)
    directed, zero = defaultdict(list), {}
    for (role, block), path in paths.items():
        for x, y in product(*(copies[t] for t in path)):
            if owner[q[x]] != owner[y]:
                continue
            u, v = owner[x], owner[q[y]]
            weight = reduce_word((*words[x], *words[y]))
            directed[role, u, v, weight].append((x, y))
            directed[role, v, u, inverse_word(weight)].append((q[y], q[x]))
            if role == 'O':
                zero[block] = u, v
    upper = [zero[2*i][0] for i in range(h)] + [zero[2*h-1][0]]
    lower = [zero[2*i][1] for i in range(h)]
    curves = []
    for i in range(h):
        a, b = p[i], previous[i]
        step = 1 if b > a else -1
        incoming, outgoing = ('c', 'O') if step < 0 else ('C', 'C')
        path = [('b', upper[i], lower[a], (-4*i-2,))]
        for j in range(a, b, step):
            u = max(j, j+step)
            path.extend(((incoming, lower[j], upper[u], ()),
                         (outgoing, upper[u], lower[j+step], ())))
        path.append(('A', lower[b], upper[i], (-4*b-2,)))
        curve = tuple(x for key in path for x in directed[key][0])
        assert reduce_word(v for x in curve for v in words[x]) == (-4*i-2, -4*b-2)
        curves.append(curve)
    signs = [1 if x < y else -1 for x, y in enumerate(q)]
    cut_normal_ribbon(f, q, signs, curves)
    total = sum(map(len, curves))
    assert total == 4*h + 8*len(pairing)*(length-1)
    return total


if __name__ == '__main__':
    for pairs, length, phases in (
        ((1, 0), 3, (0, 0)),
        ((1, 0), 4, (2, 0)),
        ((3, 2, 1, 0), 3, (0, 0, 0, 0)),
        ((2, 3, 0, 1), 3, (1, 2, 0, 0)),
    ):
        print(pairs, length, interval_rows(pairs, length, phases), flush=True)
