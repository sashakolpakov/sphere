"""Check cyclic sheet displacements, gate surgery and phase decoding."""

from itertools import product

from verify_sparse_incidence_surgery_products import inverse


def winding(point, polygon):
    """Signed crossings of the positive horizontal ray through point."""
    x, y = point
    count = 0
    for (a, b), (c, d) in zip(polygon, polygon[1:]):
        turn = (c - a) * (y - b) - (d - b) * (x - a)
        if b <= y < d and turn > 0:
            count += 1
        if d <= y < b and turn < 0:
            count -= 1
    return count


def clock_displacement(u):
    loop = [(-1, -1), (2, -1), (2, 2), (-1, 2), (-1, -1)]
    inside = (0, 0)
    outside = (3, 0)
    path = loop[:1] + loop[1:] * u
    assert winding(inside, path + path[::-1]) == 0
    return winding(inside, path) - winding(outside, path)


def clock_circuit(phases):
    # Each entry lists (parent, sheet shift) in topological order.
    parents = [[]]
    powers = [0]
    for _ in phases[1:]:
        left, right, value = range(len(parents), len(parents) + 3)
        parents.extend([[(powers[-1], 0)], [(powers[-1], 0)], [(left, 0), (right, 0)]])
        powers.append(value)
    collected = []
    for power, phase in zip(powers, phases):
        collected.append(len(parents))
        parents.append([(power, clock_displacement(phase))])
    accumulator = collected[0]
    for value in collected[1:]:
        parents.append([(accumulator, 0), (value, 0)])
        accumulator = len(parents) - 1
    return parents, accumulator


def cyclic_counts(parents, target, sheets):
    counts = [[0] * sheets for _ in parents]
    counts[0][0] = 1
    for gate, incoming in enumerate(parents):
        for parent, delta in incoming:
            for base, multiplicity in enumerate(counts[parent]):
                counts[gate][(base + delta) % sheets] += multiplicity
    return counts[target]


def via_surgery_matrix(parents, target, sheets):
    total = len(parents) * sheets
    form = [[0] * (2 * total) for _ in range(2 * total)]
    for b, parents_b in enumerate(parents):
        for t in range(sheets):
            own = b * sheets + t
            form[own][total + own] = form[total + own][own] = 1
            for a, delta in parents_b:
                source = a * sheets + (t - delta) % sheets
                form[source][total + own] -= 1
                form[total + own][source] -= 1
    inv = inverse(form)
    return inv[total][target * sheets:(target + 1) * sheets]


def direct_readout(word, sheets):
    coefficients = [0] * sheets
    for position, phase in enumerate(word):
        coefficients[phase % sheets] |= 1 << position
    return coefficients


def run():
    count = matrix_count = 0
    for size in range(1, 6):
        for word in product(range(4), repeat=size):
            parents, target = clock_circuit(word)
            for sheets in (1, 2, 3, 5):
                expected = direct_readout(word, sheets)
                assert expected == cyclic_counts(parents, target, sheets)
                if size <= 2 and sheets <= 3:
                    assert expected == via_surgery_matrix(parents, target, sheets)
                    matrix_count += 1
                count += 1
            recovered = [next(i for i, mask in enumerate(expected) if mask >> p & 1)
                         for p in range(size)]
            assert tuple(recovered) == word
    print(f"{count} finite-cover readings and {matrix_count} full surgery inversions passed.")


if __name__ == "__main__":
    run()
