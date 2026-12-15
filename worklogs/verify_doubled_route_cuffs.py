"""Check all cuff transitions and native boundary words in doubled partner tables."""

from argparse import ArgumentParser
from itertools import permutations
from random import Random

from verify_doubled_partner_genus_halving import packet_addresses
from verify_fixed_boundary_guarded_fillings import filling_data
from verify_second_guarded_filling import invert, multiply
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def returns(permutation, addresses):
    result = {}
    for site, name in addresses.items():
        next_site = permutation[site]
        while next_site not in addresses:
            next_site = permutation[next_site]
        result[name] = addresses[next_site]
    return result


def verify(order):
    m = len(order)
    remote = inverse(order)
    doubled = tuple(2*destination+offset for destination in order for offset in (0, 1))
    rows, labels, reference = filling_data(doubled)
    size = len(reference)
    addresses = packet_addresses(order, size//2)
    sites = {name: site for site, name in addresses.items()}
    switch = list(range(size))
    for i in range(m):
        for a, b in ((0, 2), (4, 6)):
            left, right = sites[i, a], sites[i, b]
            switch[left], switch[right] = right, left

    old = compose(rows[1], inverse(reference))
    outer = compose(old, switch)
    packet = compose(compose(rows[0], inverse(reference)), switch)
    numerical = tuple(range(m))
    full_sweep = ([(i, t) for i in numerical for t in (0, 3)]
                  + [(i, t) for i in remote for t in (4, 7)]
                  + [(i, t) for i in remote[::-1] for t in (8, 9, 10, 11)]
                  + [(i, t) for i in numerical[::-1] for t in (12, 13, 14, 15)])
    packet_classes = ((0, 9, 6, 15), (1, 14, 5, 10), (2, 11, 4, 13), (3, 12, 7, 8))
    outer_classes = [[(i, t) for t in part] for i in numerical for part in ((1, 2), (5, 6))]
    outer_classes.append(full_sweep)

    def next_in(parts):
        return {a: b for part in parts for a, b in zip(part, part[1:]+part[:1])}

    outer_return = returns(outer, addresses)
    packet_return = returns(packet, addresses)
    assert outer_return == next_in(outer_classes)
    assert packet_return == next_in([[(i, t) for t in part] for i in numerical for part in packet_classes])

    face = {target: outer_return[source] for source, target in packet_return.items()}
    private = ((1, 11), (2, 14), (3, 9), (5, 15), (6, 10), (7, 13))
    faces = [[(i, t) for t in part] for i in numerical for part in private]
    faces.extend([[(0, 0)], [(remote[-1], 8)], [(m-1, 12), (remote[0], 4)]])
    faces.extend([[(i, 12), (j, 0)] for i, j in zip(numerical, numerical[1:])])
    faces.extend([[(i, 8), (j, 4)] for i, j in zip(remote, remote[1:])])
    assert face == next_in(faces)
    assert len(outer_classes) + 4*m - len(addresses) + len(faces) == 2-2*m

    def scalar(letter):
        if not letter:
            return []
        generator = (abs(letter)+1)//2
        return [generator if letter > 0 else -generator]

    row_words = [scalar(x) for x in labels[1]]
    reference_words = [[] if z < size//2 else word for z, word in enumerate(row_words)]
    prefixes = {}
    for orbit in cycles(old):
        word = []
        for z in orbit:
            prefixes[z] = word
            word = multiply(word, invert(reference_words[z])+row_words[old[z]])
        assert not word
    folded = [multiply(reference_words[s], invert(prefixes[s])+prefixes[z]) for z, s in enumerate(switch)]

    def expected_potential(site):
        i, slot = addresses[site]
        return [i+1] if 4 <= slot < 12 else []

    disk_potentials = {}
    for orbit in cycles(packet):
        root = next((j for j, z in enumerate(orbit) if z in addresses), 0)
        orbit = orbit[root:]+orbit[:root]
        z = orbit[0]
        start = multiply(expected_potential(z), prefixes[z]) if z in addresses else []
        word = start
        for z in orbit:
            disk_potentials[z] = word
            word = multiply(word, invert(folded[z]))
        assert word == start
    for z in addresses:
        y = z
        actual = []
        while True:
            target = outer[y]
            actual = multiply(actual, disk_potentials[y]+invert(folded[y])+row_words[target]+invert(disk_potentials[target]))
            y = target
            if y in addresses:
                break
        assert actual == multiply(expected_potential(z), invert(expected_potential(y)))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--through', default=5, type=int)
    args = parser.parse_args()
    for m in range(1, args.through+1):
        for order in permutations(range(m)):
            verify(order)
        print('Every doubled order at size', m, 'passed.', flush=True)
    rng = Random(20261215)
    for m in (11, 29, 53):
        verify(rng.sample(range(m), m))
        print('Independent larger order at size', m, 'passed.', flush=True)
