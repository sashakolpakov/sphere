"""Local column weights, activation costs, and nonexceptional block prefixes."""

from fractions import Fraction
from itertools import product


def local_weights():
    # At an isolated high incidence, b=0 means uncharged, otherwise
    # b counts foreign high incidences on its three-owner-count contact.
    cases = 0
    for isolated in range(5):
        for active in range(5 - isolated):
            low = 4 - isolated
            if active and low > 2:
                continue  # C
            for bs in product(range(5), repeat=isolated):
                weight = sum(Fraction(1, b) for b in bs if b)
                cases += 1
                if active and low == 2 and weight:
                    # The contributing contact is on a disjoint q=3 edge.
                    assert low + 1 >= 3
                    continue
                if active and low == 1 and weight >= 2:
                    # Activate an owner contributing a light contact.
                    assert 1 in bs and sum(bool(b) for b in bs) >= 2
                    assert 4 - min(b for b in bs if b) >= 3
                    continue
                capacity = isolated - active
                assert weight <= capacity
                if active and low == 1:
                    assert weight < capacity
                if weight == capacity:
                    if active:
                        assert active == low == isolated == 2
                    else:
                        assert all(b == 1 for b in bs)
                # Spare isolated positions at which a new low row can
                # meet a surviving high without immediately causing C.
                spare = bs.count(0) if not active or low == 1 else 0
                assert spare <= 2 * (capacity - weight)
    return cases


def edge_budget():
    # Check the local slot counts on both sides of 2B−4a.
    for q in (1, 2, 3):
        assert (q - (4 - q)) == 2 * (int(q == 3) - int(q == 1))
        for blockers in product(range(5), repeat=q):
            for b in blockers:
                assert sum(Fraction(1, b) for _ in range(b)) == int(b > 0)
            if q == 3 and blockers.count(0) < 2:
                assert sum(b > 0 for b in blockers) >= 2


def long_cycle(length):
    # Edges numbered in cyclic order. The old joins become contacts
    # when one endpoint is removed. Count both joins at length two.
    if length == 1:
        return [2, 3, 3]  # includes the new edge from the high loop
    remaining = set(range(length))
    gains = []
    for i in range(min(4, length)):
        previous = [(i - 1) % length, (i + 1) % length]
        q = 2 + sum(j not in remaining for j in previous)
        gains.append(q - 1)
        gains.extend([3] * q)
        remaining.remove(i)
    return gains


def stretch():
    complete = [[3], [2, 3, 3], [2, 3, 2, 3, 3, 3]]
    complete += [long_cycle(n) for n in range(1, 6)]
    terminal = [[1], [2], [2, 2]]
    assert max(map(len, complete)) == 16
    deficits = []
    for block in complete:
        assert 3 * sum(block) >= 8 * len(block)
    for block in complete + terminal:
        for j in range(1, len(block) + 1):
            deficits.append(8 * j - 3 * sum(block[:j]))
    assert max(deficits) == 5
    print("complete gains", [(len(b), sum(b)) for b in complete])
    print("maximum prefix deficit", Fraction(max(deficits), 3))


if __name__ == "__main__":
    print("local high profiles", local_weights())
    edge_budget()
    stretch()
