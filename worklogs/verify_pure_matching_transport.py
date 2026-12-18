"""Test pure numerical matching readout using free labels, one per site."""

from dataclasses import dataclass
from itertools import permutations


def reduce_words(left, right):
    result = list(left)
    for letter in right:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


@dataclass(frozen=True)
class Lift:
    perm: tuple[int, ...]
    labels: tuple[tuple[int, ...], ...]

    def __mul__(self, other):
        return Lift(
            tuple(self.perm[i] for i in other.perm),
            tuple(reduce_words(label, self.labels[i])
                  for label, i in zip(other.labels, other.perm)),
        )

    def inverse(self):
        inverse = [0] * len(self.perm)
        labels = [()] * len(self.perm)
        for i, image in enumerate(self.perm):
            inverse[image] = i
            labels[image] = tuple(-letter for letter in reversed(self.labels[i]))
        return Lift(tuple(inverse), tuple(labels))


def pure(size, *cycles):
    perm = list(range(size))
    used = set()
    for cycle in cycles:
        if used.intersection(cycle) or len(cycle) != len(set(cycle)):
            raise ValueError("Expected disjoint cycles")
        used.update(cycle)
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            perm[i] = j
    return Lift(tuple(perm), ((),) * size)


def relabel(size, source, target):
    rest = set(range(size))
    table = dict(zip(source, target))
    table.update(zip(sorted(rest - set(source)), sorted(rest - set(target))))
    return Lift(tuple(table[i] for i in range(size)), ((),) * size)


def conjugate(g, h):
    return g * h * g.inverse()


def commutator(g, h):
    return conjugate(g, h) * h.inverse()


def gate(marker, u, v):
    return commutator(u, v) * commutator(conjugate(marker, u), v).inverse()


def check(order):
    q = len(order)
    size = 7 * q + 2
    a_bank, b_bank, gamma, a, b, c, d = [
        list(range(k * q, (k + 1) * q)) for k in range(7)
    ]
    e, f = size - 2, size - 1
    matching = pure(size, *((a_bank[j], b_bank[i]) for j, i in enumerate(order)))
    lifted = Lift(matching.perm, tuple((j + 1,) for j in range(size)))
    reconstructed = pure(size, (e, f)) if q % 2 else pure(size)
    for j in range(q):
        marker = conjugate(lifted, pure(size, (a_bank[j], gamma[j])))
        for i in range(q):
            u = pure(size, (b_bank[i], a[i], b[i]))
            v = pure(size, (b_bank[i], c[i], d[i]))
            test = gate(marker, u, v)
            source = (b_bank[i], a[i], c[i])
            expected = pure(size, source) if order[j] == i else pure(size)
            assert test == expected
            dest1 = (a_bank[j], e, b_bank[i])
            dest2 = (a_bank[j], e, f)
            update = conjugate(relabel(size, source, dest1), test)
            update = update * conjugate(relabel(size, source, dest2), test)
            reconstructed = update * reconstructed
    assert reconstructed == matching
    u = pure(size, *((b_bank[i], a[i], b[i]) for i in range(q)))
    v = pure(size, *((b_bank[i], c[i], d[i]) for i in range(q)))
    for mask in range(1 << q):
        chosen = [j for j in range(q) if mask >> j & 1]
        marker = conjugate(lifted, pure(size, *((a_bank[j], gamma[j]) for j in chosen)))
        expected = pure(size, *((b_bank[i], a[i], c[i]) for i in map(order.__getitem__, chosen)))
        assert gate(marker, u, v) == expected


if __name__ == "__main__":
    count = 0
    for q in range(1, 6):
        for order in permutations(range(q)):
            check(order)
            count += 1
    print(f"Checked free sheet labels, entry and subset tests for {count} matchings.")
