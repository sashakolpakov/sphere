"""Read native coloured traces before and after removing adjacent idle switches."""

from itertools import permutations, product
from random import Random


def native_table(phases):
    period, m = len(phases), len(phases[0])
    assert period >= 2 and period % 2 == 0
    table = {(t, i): [None] * 4 for t in range(period) for i in range(m)}
    for t, perm in enumerate(phases):
        zero = 2 * (t % 2)
        assert sorted(perm) == list(range(m))
        for i, dest in enumerate(perm):
            start = (t, i)
            for edge, target in ((zero, i), (zero + 1, dest)):
                end = ((t + 1) % period, target)
                table[start][edge] = end
                table[end][edge] = start
    return table


def least_rotation(items):
    return min((items[i:] + items[:i] for i in range(len(items))), default=())


def read_trace(table):
    # The original sheet number is only used to compare isomorphic readings.
    wires = {}
    incoming = set(table)
    while incoming:
        start = min(incoming)
        cur = start
        events = []
        while cur in incoming:
            incoming.remove(cur)
            bank = 2 * (cur[0] % 2)
            dest = table[cur][bank]
            assert dest[1] == cur[1]
            if table[cur][bank + 1] != dest:
                points = []
                seat = cur
                while not points or seat != cur:
                    points.append(seat[1])
                    seat = table[table[seat][bank + 1]][bank]
                assert len(set(points)) == len(points)
                events.append((bank, least_rotation(tuple(points))))
            cur = dest
        assert cur == start and start[1] not in wires
        wires[start[1]] = least_rotation(tuple(events))
    return wires


def compress(table):
    while True:
        for source, neighbours in table.items():
            bank = 2 * (source[0] % 2)
            middle = neighbours[bank]
            other = 2 - bank
            end = table[middle][other]
            if neighbours[bank + 1] != middle or table[middle][other + 1] != end:
                continue
            if end == source:
                continue
            # The opposite residue at middle has exactly two vertices,
            # neither of them source, making this a proper two-dipole.
            assert table[end][other] == middle == table[end][other + 1]
            for colour in (other, other + 1):
                prev = neighbours[colour]
                table[prev][colour] = end
                table[end][colour] = prev
            del table[source], table[middle]
            break
        else:
            return


def verify(phases):
    m = len(phases[0])
    support = sum(i != x for p in phases for i, x in enumerate(p))
    table = native_table(phases)
    before = read_trace(table)
    compress(table)
    assert read_trace(table) == before
    assert len(table) <= 2 * support + 2 * sum(not seq for seq in before.values())
    for x, neighbours in table.items():
        for c, y in enumerate(neighbours):
            assert table[y][c] == x and y[0] % 2 != x[0] % 2


def main():
    checked = 0
    for m, period in ((2, 8), (3, 4)):
        for phases in product(permutations(range(m)), repeat=period):
            verify(phases)
            checked += 1
    rng = Random(62837)
    for _ in range(300):
        m = rng.randrange(2, 20)
        phases = []
        for _ in range(2 * rng.randint(2, 18)):
            phase = list(range(m))
            for _ in range(rng.randrange(4)):
                i, j = rng.sample(range(m), 2)
                phase[i], phase[j] = phase[j], phase[i]
            phases.append(phase)
        verify(phases)
        checked += 1
    print(f"Verified support bound and exact circular switch traces on {checked} tables.")


if __name__ == "__main__":
    main()
