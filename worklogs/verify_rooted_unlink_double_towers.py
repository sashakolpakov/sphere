"""Enumerate rooted sphere-cover actions from iterated one-point disk doubles."""

from itertools import product
from math import gcd, prod


def cycles(p):
    unseen = set(range(len(p)))
    while unseen:
        orbit = []
        x = min(unseen)
        while x in unseen:
            orbit.append(x)
            unseen.remove(x)
            x = p[x]
        yield orbit


def boundary_numbering(rows):
    """Number sheets by the fixed disk boundary word, starting at root 0."""
    d = len(rows[0])
    boundary = tuple(range(d))
    for row in rows:
        boundary = tuple(row[x] for x in boundary)
    (order,) = cycles(boundary)
    assert order[0] == 0 and len(order) == d
    label = {x: i for i, x in enumerate(order)}
    return tuple(tuple(label[row[x]] for x in order) for row in rows)


def extensions(parent):
    d = len(parent[0])
    for selected, row in enumerate(parent):
        for orbit in cycles(row):
            # Across one lift of the access cut exchange the two sheets.
            # This merges exactly the selected cycle's two lifts.
            crossing = orbit[0]
            lifted = tuple(
                tuple(
                    p[x] + d * (level ^ (j == selected and x == crossing))
                    for level in range(2)
                    for x in range(d)
                )
                for j, p in enumerate(parent)
            )
            child = boundary_numbering(lifted)
            # Residues modulo d give the unique intermediate block system.
            assert all(
                q[i] % d == p[i % d]
                for p, q in zip(parent, child, strict=True)
                for i in range(2 * d)
            )
            yield child


def run(m, height):
    layer = {((0,),) * m}
    for h in range(height):
        d = 2**h
        count = 1 + (m - 1) * d
        following = set()
        for parent in layer:
            children = set(extensions(parent))
            assert len(children) == count
            assert children.isdisjoint(following)
            following.update(children)
        layer = following
    exact = prod(1 + (m - 1) * 2**i for i in range(height))
    assert len(layer) == exact
    print(f"{m} original circles, degree {2**height}, {exact} rooted actions")


def graph_gate_check(k):
    """The common-path meridian flips both sheets above every cyclic station."""
    shift = tuple((i + 1) % k + level * k for level in range(2) for i in range(k))
    flip = tuple((x + k) % (2 * k) for x in range(2 * k))
    necklaces = set()
    for bits in product(range(2), repeat=k):
        bypass = tuple((x + bits[x % k] * k) % (2 * k) for x in range(2 * k))
        assert tuple(bypass[x] == flip[x] for x in range(k)) == bits
        # The two peripheral permutations generate a regular action. Its
        # centralizer is their product group and acts on masks by shifts.
        assert set(range(k)) | {flip[x] for x in range(k)} == set(range(2 * k))
        assert all(shift[flip[x]] == flip[shift[x]] for x in range(2 * k))
        necklaces.add(min(bits[i:] + bits[:i] for i in range(k)))
    assert len(necklaces) == sum(2 ** gcd(i, k) for i in range(k)) // k
    print(f"{k} graph gates, degree {2 * k}, {len(necklaces)} cyclic mask classes")


if __name__ == "__main__":
    run(2, 5)
    run(3, 4)
    graph_gate_check(10)
