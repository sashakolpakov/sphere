"""Check the based seam arcs and cut-component permutations in the quartic action."""

from fractions import Fraction
from itertools import permutations
from random import Random

from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct
from verify_three_residue_quartic import exposed, mul


def rational_rank(rows):
    pivots = {}
    for entries in rows:
        v = list(map(Fraction, entries))
        for i in range(len(v)):
            if i in pivots and v[i]:
                coeff = v[i]
                v = [a - coeff * b for a, b in zip(v, pivots[i])]
            if v[i]:
                pivots[i] = [a / v[i] for a in v]
                break
    return len(pivots)


class Partition:
    def __init__(self, n):
        self.parent = list(range(n))

    def rep(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.rep(self.parent[i])
        return self.parent[i]

    def join(self, i, j):
        self.parent[self.rep(i)] = self.rep(j)

    def count(self):
        return len({self.rep(i) for i in range(len(self.parent))})


def check(p, a):
    d = len(p)
    r = list(range(1, d)) + [0]
    if ct(mul(r, p, p)) > 1 or ct(a) + ct(mul(r, a)) != d + 1:
        return
    k = mul(inv(a), p, p)
    last = mul(r, p, k)
    s = last.index(0)
    b = mul(p, last)
    if ct(b) + ct(mul(r, b)) != d + 1:
        return

    edges = [list(range(d)), inv(a), r, inv(b)]
    back = [inv(q) for q in edges]
    rows = [(i, p[i], k[i], last[i]) for i in range(d)]
    for row in rows:
        for c in range(4):
            assert edges[c][p[row[c]]] == row[(c + 1) % 4]

    # A corner (v,c) lies between colour c and the following colour.
    # Black order increases, white order decreases.
    def corner(v, c):
        return 4 * v + c

    cells = Partition(8 * d)
    for v in range(2 * d):
        z, black = divmod(v, 2)
        for c in range(4):
            outgoing = (c + (1 if black else -1)) % 4
            other = 2 * edges[outgoing][z] if black else 2 * back[outgoing][z] + 1
            cells.join(corner(v, c), corner(other, outgoing))
    assert cells.count() == 2 * d + 2
    white = corner(0, 3)
    black = corner(2 * p[0] + 1, 2)
    assert (cells.rep(white) == cells.rep(black)) == exposed(b, p[0])
    if not exposed(b, p[0]):
        return

    # The seam arc from incoming colour 2 at white 0 starts y.
    # Only this one strip passage is used in the x0 loop.
    y = (0,) + rows[s][:3]
    index, c = 0, 2
    reading = []
    for _ in range(4):
        reading.append(index)
        c = (c + 1) % 4
        index = edges[c][p[index]]
    assert index == 0 and c == 2 and tuple(reading) == y

    # Glue corresponding sectors of the two poles along the side of each
    # strip, keeping all d curve walks cut. Then rejoin the two seam sides.
    for j in range(d):
        for c in range(4):
            cells.join(corner(2 * j, c), corner(2 * p[j] + 1, c))
    cells.join(corner(0, 2), corner(0, 3))
    abelian = [[word.count(i) for i in range(d)] for j, word in enumerate(rows) if j != s]
    if rational_rank(abelian) == d - 1:
        assert cells.count() == 1
        return True
    return False


if __name__ == "__main__":
    cases = set()
    for d in range(1, 6):
        for p in permutations(range(d)):
            for a in permutations(range(d)):
                cases.add(check(p, a))
    assert {True, False}.issubset(cases)
    rng = Random(20261218)
    for d in (9, 15, 21, 35):
        step = pow(-4, -1, d)
        p = [(i + step) % d for i in range(d)]
        for _ in range(12):
            a = list(range(d))
            for i in range(0, d - 1, 2):
                if rng.randrange(2):
                    a[i], a[i + 1] = a[i + 1], a[i]
            check(p, a)
    print("Verified the four pole rotations, exposed return arc, based seam word and rank-one cut connectivity.")
