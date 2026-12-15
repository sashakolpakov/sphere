"""Compare permutation cycles with the full group and the new material link."""

from itertools import permutations
from random import Random

from verify_doubled_partner_genus_halving import packet_addresses
from verify_fixed_boundary_guarded_fillings import filling_data
from verify_involution_packet_frontier import gates
from verify_second_guarded_filling import presentation
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def verify(order):
    m = len(order)
    q = inverse(order)
    doubled = tuple(2*j+k for j in order for k in (0, 1))
    _, _, first = filling_data(doubled)
    lookup = {pair: x for x, pair in packet_addresses(order, len(first)//2).items()}

    def reroute(step, _words, _ref):
        swap = list(range(len(step)))
        for left, right in gates(q):
            x, y = lookup[left], lookup[right]
            swap[x], swap[y] = y, x
        return swap

    group, rows, _, second = presentation(doubled, reroute)
    expected = m-len(cycles(order))
    assert group.countGenerators() == expected and group.countRelations() == 0
    rotation = compose(rows[1], inverse(second))
    zero = compose(rows[0], inverse(second))
    seen = {0}
    queue = [0]
    for i in queue:
        for j in (rotation[i], zero[i]):
            if j not in seen:
                seen.add(j)
                queue.append(j)
    assert len(seen) == len(second)
    euler = (len(cycles(compose(rows[0], inverse(rows[1]))))
             + len(cycles(rotation)) + len(cycles(zero)) - len(second))
    assert euler == 2-2*expected
    return expected


if __name__ == "__main__":
    for size in range(1, 6):
        counts = [0]*size
        for order in permutations(range(size)):
            counts[verify(order)] += 1
        print(size, "orders by residual genus", counts, flush=True)
    rng = Random(291)
    for size in (11, 18):
        order = rng.sample(range(size), size)
        print(size, "sample residual genus", verify(order), flush=True)
