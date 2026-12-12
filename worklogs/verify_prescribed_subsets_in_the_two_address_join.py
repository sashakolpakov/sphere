"""Realize every two- and three-site subset, with two output orientations at every join."""

from collections import Counter
from itertools import combinations, product
from math import comb

from verify_three_pillow_face_join_geometry import bank_order
from verify_two_address_four_connected_join import (
    Example3, ORDERS, Triangulation3, cuts, edge, formal_site, join, key, ordered_remote_sites, remote,
)

RIGHT_ISOSIG = "kLLLLAQkccfffhjiijjaoarrrakcau"
RIGHT_FLAG = (6, (0, 3, 2, 1))
LEFT_FLAG = key(Example3.threeSphere(), 0, (0, 2, 1, 3))


def root_chart(frame):
    """Map the marked right edge with its orientation to outer collar coordinates 03."""
    old = bank_order(frame[3])
    target = dict(zip(frame, (0, 3, 2, 1)))
    semantic = (2, 3, 0, 1)
    return next(chart for chart in ORDERS
                if all(semantic[chart.index(i)] == target[old[i]] for i in range(3)))


def write(right, flag, available, prescribed, orientation):
    flagged_tet, frame = flag
    tri, offset = join(right, (flagged_tet, frame[3]), LEFT_FLAG, root_chart(frame))
    first, opposite = offset, offset + 2
    left_remote = right.size(), 2, 1, 3
    assert tri.move02(*formal_site(tri, (first, 2, 0, 1)), *formal_site(tri, left_remote))
    bank = tri.tetrahedron(opposite)
    copied = bank.adjacentTetrahedron(2)
    p = bank.adjacentGluing(2)
    internal = next(x for x in range(4) if x not in (p[0], p[3], p[2]))
    anchor = copied.index(), internal, p[0], p[3]
    across = copied.adjacentGluing(internal)
    anchor_directions = {copied.index(): (p[0], p[3]),
                         copied.adjacentTetrahedron(internal).index(): (across[p[0]], across[p[3]])}
    assert all(edge(tri.tetrahedron(i), a, b) == edge(copied, p[0], p[3])
               for i, f, a, b in available)
    order = ordered_remote_sites(tri, anchor, available, from_anchor_bank=True)
    position = next(i for i, ref in enumerate(order) if ref in prescribed)
    chosen = order[position]
    suffix = order[position + 1:]
    prefix = order[:position]
    assert prescribed - {chosen} <= set(suffix)
    next_pair = tri.size()
    assert tri.move02(*formal_site(tri, anchor), *formal_site(tri, chosen))
    assert tri.isValid() and tri.isClosed() and tri.countVertices() == 1
    # The marked bank at an old folded face is retained as an actual parameter site.
    def tracked_daughter(ref):
        i, f, a, b = ref
        face, side = formal_site(tri, ref)
        return face.edge(side).index()

    tails = {tracked_daughter(ref) for ref in suffix}
    heads = {tracked_daughter(ref) for ref in prefix}
    assert len(tails) <= 1 and len(heads) <= 1 and not tails.intersection(heads)
    roots = []
    for last_index in (next_pair, next_pair + 1):
        tet = tri.tetrahedron(last_index)
        shared = [f for f in range(4)
                  if tet.adjacentTetrahedron(f).index() in (next_pair, next_pair + 1)]
        assert len(shared) == 2
        current = edge(tet, *shared).index()
        if (tails and current not in tails) or (not tails and current in heads):
            continue
        gate = next(f for f in range(4)
                    if tet.adjacentTetrahedron(f).index() in (next_pair - 2, next_pair - 1))
        # The old anchor transports the oriented 03 edge to both terminal banks.
        mate = tet.adjacentTetrahedron(gate)
        back = tet.adjacentGluing(gate).inverse()
        a, b = (back[x] for x in anchor_directions[mate.index()])
        assert {a, b} == set(shared)
        if orientation:
            a, b = b, a
        z = next(v for v in range(4) if v not in (a, b, gate))
        # In the unique-site/two-empty-sides case choose the ORIGINAL marked bank.
        rank = int(mate.index() != anchor[0])
        roots.append((rank, last_index, (a, b, z, gate)))
    _, i, new_flag = min(roots)
    return tri, (i, new_flag), suffix, chosen


def native_flag_key(tri, flag):
    sig = tri.isoSig()
    canonical = Triangulation3.fromIsoSig(sig)
    i, frame = flag
    images = ((iso.simpImage(i), tuple(iso.facetPerm(i)[v] for v in frame))
              for iso in tri.findAllIsomorphisms(canonical))
    return sig, min(images)


def main():
    right = Triangulation3.fromIsoSig(RIGHT_ISOSIG)
    i, frame = RIGHT_FLAG
    tet = right.tetrahedron(i)
    selected = tet.triangle(frame[3])
    sites = [ref for ref in remote(right, range(right.size()), edge(tet, *frame[:2]))
             if formal_site(right, ref)[0] != selected]
    multiplicities = Counter(formal_site(right, ref)[0].index() for ref in sites)
    assert len(sites) == 5 and sorted(multiplicities.values()) == [1, 1, 1, 2]
    assert right.isSphere()
    for k in (2, 3):
        histories = {}
        tables = set()
        for subset, signs in product(combinations(sites, k), product(range(2), repeat=k)):
            tri, flag, available = right, RIGHT_FLAG, sites
            remaining = set(subset)
            for orient in signs:
                tri, flag, available, chosen = write(tri, flag, available, remaining, orient)
                remaining.remove(chosen)
            assert not remaining and tri.size() == right.size() + 9 * k and tri.isSphere()
            tables.add(key(tri, *flag))
            rooted = native_flag_key(tri, flag)
            assert rooted not in histories, (histories.get(rooted), subset, signs)
            histories[rooted] = subset, signs
        expected = comb(len(sites), k) * 2**k
        assert len(histories) == len(tables) == expected
        signatures = Counter(sig for sig, _ in histories)
        assert set(signatures.values()) == {2}
        assert all(not cuts(Triangulation3.fromIsoSig(sig)) for sig in signatures)
        unrooted = len(signatures)
        print(f"k={k}: {comb(len(sites), k)} subsets, {2**k} independent orientation words, "
              f"{len(histories)} distinct flagged spheres on {right.size()+9*k} tetrahedra, "
              f"{unrooted} unflagged triangulations.")


if __name__ == "__main__":
    main()
