"""Exhaust two anchored 0–2 gate blocks and compare labelled Regina sphere tables."""

from itertools import product
from regina import engine as R

from verify_two_address_four_connected_join import formal_site


def join_cycles(d):
    tri = R.Triangulation3()
    cells = tri.newTetrahedra(3 * d)
    for i, j in product(range(3), range(d)):
        cell = cells[i * d + j]
        cell.join(0, cells[((i + 1) % 3) * d + j], R.Perm4(1, 0, 2, 3))
        cell.join(2, cells[i * d + (j + 1) % d], R.Perm4(0, 1, 3, 2))
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    assert cells[0].edge(0, 1).degree() == d
    return tri


def insert(tri, x, y):
    # The original chamber banks survive all the moves. Each face includes side 01.
    a, b = (formal_site(tri, (site, 2, 0, 1)) for site in (x, y))
    assert a[0].edge(a[1]) == b[0].edge(b[1])
    first = tri.size()
    assert tri.move02(*a, *b)
    tet = tri.tetrahedron(first)
    shared = [f for f in range(4) if tet.adjacentTetrahedron(f).index() == first + 1]
    assert len(shared) == 2
    u, v = [f for f in range(4) if f not in shared]
    assert tet.edge(u, v).degree() == 2
    return first, u, v


def flatten(tri, gate):
    i, u, v = gate
    e = tri.tetrahedron(i).edge(u, v)
    assert e.degree() == 2 and tri.move20(e)


def same_with_initial_labels(first, second, n):
    assert first.size() == second.size() and first.isoSig() == second.isoSig()
    identity = R.Perm4()
    assert any(all(iso.simpImage(i) == i and iso.facetPerm(i) == identity for i in range(n))
               for iso in first.findAllIsomorphisms(second))


def check(d):
    tri = join_cycles(d)
    n = tri.size()
    t = d // 2 - 1
    left = [(0, j) for j in range(1, t + 1)]
    right = [(d // 2, d // 2 + j) for j in range(1, t + 1)]
    singles = {}
    for pair in left + right:
        copy = R.Triangulation3(tri)
        gate = insert(copy, *pair)
        assert copy.size() == n + 2 and copy.isSphere()
        opened = {j for j in range(d) if copy.tetrahedron(j).adjacentTetrahedron(2).index() >= n}
        assert opened == set(pair)
        singles[pair] = copy
        restored = R.Triangulation3(copy)
        flatten(restored, gate)
        same_with_initial_labels(restored, tri, n)

    for a, b in product(left, right):
        ab, ba = R.Triangulation3(tri), R.Triangulation3(tri)
        old_a = insert(ab, *a)
        insert(ab, *b)
        old_b = insert(ba, *b)
        insert(ba, *a)
        assert ab.size() == n + 4 and ab.isSphere()
        same_with_initial_labels(ab, ba, n)
        flatten(ab, old_a)
        flatten(ba, old_b)
        same_with_initial_labels(ab, singles[b], n)
        same_with_initial_labels(ba, singles[a], n)
    print(f"d={d}, choices per visit={t}: all {t*t} two-gate placements commuted, "
          f"and both old-gate removals returned the exact opposite single-gate table "
          f"with all {n} original tetrahedra pointwise fixed (peak {n+4}).")


if __name__ == "__main__":
    for d in (12, 17, 24):
        check(d)
