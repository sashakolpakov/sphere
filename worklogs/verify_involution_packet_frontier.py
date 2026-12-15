"""Check the three transpositions and the four exposed packet returns."""

from verify_doubled_partner_genus_halving import FIRST_RETURN, packet_addresses
from verify_fixed_boundary_guarded_fillings import filling_data
from verify_second_guarded_filling import multiply, presentation
from verify_tree_shore_positive_cycles import compose, cycles, inverse


LETTERS = (1, 0, 2, 0, -1, 0, -2, 0, -2, 0, -1, 0, 2, 0, 1, 0)
EXPOSED = (4, 7, 12, 15)


def matchings(sites):
    if not sites:
        yield {}
        return
    first, *rest = sites
    for other in rest:
        for matching in matchings([v for v in rest if v != other]):
            yield {first: other, other: first, **matching}


def gates(mu):
    for i, j in enumerate(mu):
        yield (i, 3), (j, 8)
        yield (i, 5), (i, 6)
        yield (i, 13), (i, 14)


def check_ports(mu):
    size = len(mu)
    sites = [(i, k) for i in range(size) for k in range(16)]
    swap = {site: site for site in sites}
    for x, y in gates(mu):
        swap[x], swap[y] = y, x
    step = {(i, k): swap[i, FIRST_RETURN[k]] for i, k in sites}
    letter = {(i, k): LETTERS[k] for i, k in sites}
    generator = [min(i, j)+1 if i < j else -(min(i, j)+1) for i, j in enumerate(mu)]
    exposed = {(i, k) for i, k in sites if k in EXPOSED}
    seen = set()
    for x in exposed:
        i, k = x
        y = x
        word = []
        while True:
            seen.add(y)
            j, _ = y
            if letter[y]:
                word = multiply(word, [generator[j] * (1 if letter[y] > 0 else -1)])
            y = step[y]
            if y in exposed:
                break
        expected = {4: ((i, 15), [-generator[i]]), 7: ((mu[i], 12), []),
                    12: ((i, 7), [generator[i]]), 15: ((i, 4), [generator[i]])}
        assert (y, word) == expected[k]
    for x in sites:
        if x in seen:
            continue
        y = x
        orbit = []
        while y not in seen:
            seen.add(y)
            orbit.append(y)
            y = step[y]
        assert y == x
        i = x[0]
        slots = {k for _, k in orbit}
        expected = {frozenset((1, 13, 2, 9, 5, 10)), frozenset((6, 14)), frozenset((8,))}
        assert frozenset(slots) in expected
        if slots == {8}:
            assert len(orbit) == 2 and {j for j, _ in orbit} == {i, mu[i]}
        else:
            assert {j for j, _ in orbit} == {i}
    assert len(seen) == 16*size


def check_material(mu):
    size = len(mu)
    pi = tuple(2*j+k for j in mu for k in (0, 1))
    _, _, row = filling_data(pi)
    lookup = {pair: x for x, pair in packet_addresses(mu, len(row)//2).items()}

    def gate(step, _words, _reference_words):
        s = list(range(len(step)))
        for left, right in gates(mu):
            x, y = lookup[left], lookup[right]
            s[x], s[y] = y, x
        return s

    group, rows, first, second = presentation(pi, gate)
    assert group.countGenerators() == size//2 and group.countRelations() == 0
    # Compute connectivity and Euler characteristic directly on the material link.
    old = compose(rows[1], inverse(first))
    new = compose(rows[1], inverse(second))
    assert len(cycles(new)) == len(cycles(old))+3*size
    old0 = compose(rows[0], inverse(first))
    new0 = compose(rows[0], inverse(second))
    assert len(cycles(old0)) == len(cycles(new0))
    pending = [0]
    reached = set()
    while pending:
        x = pending.pop()
        if x not in reached:
            reached.add(x)
            pending.extend((new[x], new0[x]))
    assert len(reached) == len(first)
    euler = len(cycles(compose(rows[0], inverse(rows[1])))) + len(cycles(new)) + len(cycles(new0)) - len(first)
    assert euler == 2-size


if __name__ == '__main__':
    for size in (2, 4, 6, 8):
        total = 0
        for matching in matchings(list(range(size))):
            mu = tuple(matching[i] for i in range(size))
            check_ports(mu)
            if size <= 6 or total in (0, 43, 104):
                check_material(mu)
            total += 1
        print(f'{size} packets: {total} matchings', flush=True)
