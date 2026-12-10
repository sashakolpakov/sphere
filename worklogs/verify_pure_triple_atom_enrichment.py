"""Count new six-sheet sphere atoms in the one-contour pure-triple sample."""

from collections import Counter
from itertools import combinations
from math import factorial

from verify_all_colour_sphere_atom_series import atom
from verify_edge_orbit_sphere_registration import cycles, relative, triangulation
from verify_johansson_cube_fillings import regina
from verify_lossless_origami_mergers import (
    colour_matchings,
    cyclic_orbit_size,
    phase_tables,
)


def new_atom_counts():
    n = 6
    signatures = set()
    total = 0
    for y in phase_tables(n):
        # Rotating the contour only changes the cyclic choice of nonreference
        # colours and the index names, so one orbit representative suffices.
        orbit = cyclic_orbit_size(y)
        if not orbit:
            continue
        total += orbit
        x = [0] * (3 * n)
        for s, target in enumerate(y):
            x[target] = (s + 1) % (3 * n)
        rows = colour_matchings(x, y)
        if any(len(cycles(relative(a, b))) == 1 for a, b in combinations(rows, 2)):
            continue
        if not atom(rows):
            continue
        tri = triangulation(rows)
        if tri.isValid() and tri.isClosed() and tri.isSphere():
            signatures.add(tri.isoSig())
    assert total == factorial(n) ** 2
    orders = Counter()
    for signature in signatures:
        tri = regina.Triangulation3.fromIsoSig(signature)
        group_order = len(tri.findAllIsomorphisms(tri))
        assert 48 * n % group_order == 0
        orders[group_order] += 1
    rooted = sum(count * (48 * n // order) for order, count in orders.items())
    return orders, rooted


if __name__ == "__main__":
    orders, rooted = new_atom_counts()
    assert orders == {1: 38, 2: 8, 4: 1, 8: 1} and rooted == 12204
    print(
        "Unmarked sphere atoms without a Hamiltonian colour pair:", sum(orders.values())
    )
    print("By automorphism group order:", sorted(orders.items()))
    print("Additional rooted colour-named six-sheet atoms:", rooted)
