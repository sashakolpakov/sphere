"""Verify the 16-site presentation and the genus-halving row of a doubled partner order."""

from argparse import ArgumentParser
from itertools import permutations
from random import Random

from verify_fixed_boundary_guarded_fillings import filling_data
from verify_second_guarded_filling import invert, multiply
from verify_tree_shore_positive_cycles import compose, cycles, inverse

FIRST_RETURN = (11, 14, 9, 12, 15, 10, 13, 8, 3, 6, 1, 4, 7, 2, 5, 0)
# Which of the two triples, which entry in (u,v,w), left/right, and physical guard?
ADDRESSES = (
    (0, 0, 0, False), (0, 1, 1, True), (1, 2, 0, False), (1, 0, 1, True),
    (0, 2, 0, False), (0, 0, 1, True), (1, 0, 0, False), (1, 1, 1, True),
    (1, 2, 1, False), (1, 1, 0, True), (0, 1, 1, False), (0, 0, 0, True),
    (1, 1, 1, False), (1, 0, 0, True), (0, 2, 1, False), (0, 1, 0, True),
)


def packet_addresses(order, p):
    lookup = {}
    for i, remote in enumerate(order):
        for slot, (j, entry, right, guard) in enumerate(ADDRESSES):
            token = 2*i + j
            position = (2*token, 2*token+1, 4*len(order)+2*remote+j)[entry]
            site = 4*position + 2 + right
            if guard:
                site = 1 + ((site-1) ^ 1)
            lookup[p+site] = (i, slot)
    assert len(lookup) == 16*len(order)
    return lookup


def verify(order):
    m = len(order)
    pi = tuple(2*i+j for i in order for j in (0, 1))
    chord = tuple(2*m+j for j in pi) + inverse(pi)
    assert len(cycles(tuple(chord[i-1] for i in range(4*m)))) == 1
    rows, labels, reference = filling_data(pi)
    p = len(reference)//2
    d = compose(rows[1], inverse(reference))
    d0 = compose(rows[0], inverse(reference))
    addresses = packet_addresses(order, p)
    long_face = max(cycles(d), key=len)
    numerical = tuple(range(m))
    remote = inverse(order)
    sweeps = (numerical, remote, remote[::-1], numerical[::-1])
    expected = [(i, 4*q+j) for q, sweep in enumerate(sweeps) for i in sweep for j in range(4)]
    assert [addresses[x] for x in long_face if x in addresses] == expected
    assert [x-p for x in long_face if x >= p and x not in addresses] == [p-1, 0]

    b = labels[1]
    c = (0,)*p + b[p:]
    prefix = {}
    for orbit in cycles(d):
        word = []
        for x in orbit:
            prefix[x] = word
            word = multiply(word, [v for v in (-c[x], b[d[x]]) if v])
        assert not word

    before_p, before_q = {}, {}
    word = []
    for i in numerical:
        before_p[i] = word
        word = multiply(word, [2*i+1, -2*i-2])
    for i in remote:
        before_q[i] = word
        word = multiply(word, [-2*i-1, 2*i+2])

    for orbit in cycles(d0):
        selected = [x for x in orbit if x in addresses]
        if not selected:
            assert not multiply([], [-c[x] for x in orbit if c[x]])
            continue
        for x in selected:
            i, t = addresses[x]
            a, b_inv = 2*i+1, -2*i-2
            xy = [multiply(before_p[i], middle+invert(before_q[i]))
                  for middle in ([a], [a, b_inv, a])]
            letter = (xy[0], [], xy[1], [], invert(xy[0]), [], invert(xy[1]), [],
                      invert(xy[1]), [], invert(xy[0]), [], xy[1], [], xy[0], [])[t]
            z = x
            segment = []
            while True:
                if c[z]:
                    segment.append(-c[z])
                z = d0[z]
                if z in addresses:
                    break
            assert addresses[z] == (i, FIRST_RETURN[t])
            assert multiply(prefix[x], segment+invert(prefix[z])) == letter

    sites = {v: k for k, v in addresses.items()}
    switch = list(range(2*p))
    for i in range(m):
        for u, v in ((0, 2), (4, 6)):
            left, right = sites[i, u], sites[i, v]
            switch[left], switch[right] = right, left
    revised = compose(d, switch)
    revised0 = compose(d0, switch)
    assert len(cycles(revised)) == len(cycles(d)) + 2*m
    assert len(cycles(revised0)) == len(cycles(d0))
    reached, pending = set(), [0]
    while pending:
        x = pending.pop()
        if x not in reached:
            reached.add(x)
            pending.extend((revised[x], revised0[x]))
    assert len(reached) == 2*p
    c01 = len(cycles(compose(rows[0], inverse(rows[1]))))
    assert c01 + len(cycles(revised0)) + len(cycles(revised)) - 2*p == 2-2*m


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=5)
    args = parser.parse_args()
    for size in range(1, args.through+1):
        for order in permutations(range(size)):
            verify(order)
        print("all doubled partner orders on", size, "pairs", flush=True)
    rng = Random(20261215)
    for size in (11, 29, 53):
        verify(tuple(rng.sample(range(size), size)))
        print("independent long order on", size, "pairs", flush=True)
