"""Close the six-pole matched handlebody using one digon per handle and two six-face fans per repair."""

import argparse
from collections import Counter
from itertools import permutations, product

from verify_folding_an_embedded_bigon import fold_bigon
from verify_four_join_splits_and_mergers import glue_page_boundaries
from verify_native_permutation_path_fillings import cap, ends, face_flag, reverse
from verify_single_cone_slit import insert_cone
from verify_synchronized_temporal_writes import seed
from verify_two_sweep_lens_collision import unique_face, vertex


def corners(tetrahedron):
    return [tetrahedron.vertex(i).index() for i in range(4)]


def compact_source(permutation):
    count = len(permutation)
    assert count >= 2 and sorted(permutation) == list(range(count))
    width = 10
    sites = 2 * width * count + 2
    tri = seed(6, sites)
    book = {(row, col): row * sites + col for row in range(6) for col in range(sites)}
    # Every retained packet except the last receives a following source slit.
    left_order = list(range(1, count)) + [0]
    guards = 0, width * count + 1
    mouths = []
    for left, right in zip(left_order, permutation):
        start = 1 + width * left
        first, second = guards
        l, r = start + 4, 6 + width * (count + right)
        panel, flags = [], []
        for row in range(3):
            assert tri.tetrahedron(book[row, first]).edge(0, 1) == tri.tetrahedron(
                book[row, second]
            ).edge(0, 1)
            for shore, guard in enumerate(guards):
                local = (0, 1, 2) if shore == 0 else (1, 0, 2)
                pair = (row, row + 1) if shore == 0 else (row + 1, row)
                panel.append((*pair, -guard - 1))
                flags.append((book[row, guard], 3, local))
        marker = insert_cone(tri, panel, flags, check_closed=False)
        h = vertex(tri, marker)
        k, a = (corners(tri.tetrahedron(book[5, first]))[i] for i in (1, 2))
        b = corners(tri.tetrahedron(book[5, second]))[2]
        alpha = [
            unique_face(tri, [k, a, h]),
            unique_face(tri, [k, h, b]),
            (book[5, second], 3, (1, 2, 0)),
            (book[5, first], 3, (1, 0, 2)),
        ]
        book, renumber = glue_page_boundaries(tri, book, (l, r))
        cap(tri, [(renumber(i), f, c) for i, f, c in alpha], False, False)
        assert tri.isValid()
        mouths.append((start, l, r))
        guards = start, start + 9
    old_pole = corners(tri.tetrahedron(book[3, 0]))[0]
    removed = [tet.index() for tet in tri.tetrahedra() if old_pole in corners(tet)]
    rem = set(removed)
    book = {
        tag: cell - sum(h < cell for h in removed)
        for tag, cell in book.items()
        if cell not in rem
    }
    for cell in reversed(removed):
        tri.removeSimplexAt(cell)
    assert tri.isValid() and tri.countBoundaryComponents() == 1
    assert tri.boundaryComponent(0).eulerChar() == 2 - 2 * count
    assert tri.finiteToIdeal()
    (ideal,) = [v for v in tri.vertices() if v.isIdeal()]
    germ = ideal.front()
    return tri, book, mouths, (germ.tetrahedron().index(), germ.vertex())


def rim_flags(tri, pole, representatives):
    paths = []
    for tet_id, a, b in representatives:
        e = tri.tetrahedron(tet_id).edge(a, b)
        tail, head = (e.vertex(j).index() for j in (0, 1))
        choices = []
        for face in tri.triangles():
            materials = [face.vertex(j).index() for j in range(3)]
            if pole in materials and face.edge(materials.index(pole)) == e:
                choices.append(face_flag(tri, face.index(), (pole, tail, head)))
        paths.append(choices)
    for a, b in product(*paths):
        for tail in (b, reverse(b)):
            if ends(tri, a) == tuple(reversed(ends(tri, tail))):
                return [a, tail]
    raise AssertionError("No closed two-face lift of the matched spokes")


def pages(tri, ring, tip):
    by_row = [[] for _ in ring]
    for face in tri.triangles():
        names = [face.vertex(j).index() for j in range(3)]
        if tip not in names:
            continue
        for j, left in enumerate(ring):
            right = ring[(j + 1) % len(ring)]
            if set(names) != {left, right, tip}:
                continue
            incoming = face.edge(names.index(right)).index()
            outgoing = face.edge(names.index(left)).index()
            rail = face.edge(names.index(tip)).index()
            by_row[j].append((incoming, outgoing, rail, face.index()))
    for choices in product(*by_row):
        if all(it[1] == choices[(j + 1) % 6][0] for j, it in enumerate(choices)):
            yield [it[2] for it in choices], [it[3] for it in choices]


def complete(permutation):
    tri, book, mouths, q = compact_source(permutation)
    for j, (start, l, r) in enumerate(mouths):
        Q = vertex(tri, q)
        cap(
            tri,
            rim_flags(tri, Q, [(book[4, l], 0, 2), (book[4, r + 1], 0, 2)]),
            False,
            False,
        )
        expect = len(permutation) - j - 1
        assert tri.vertex(vertex(tri, q)).linkEulerChar() == 2 - 2 * expect
        if expect == 0:
            break
        T, U = corners(tri.tetrahedron(book[1, start + 1]))[:2]
        V, W = corners(tri.tetrahedron(book[4, start + 1]))[:2]
        K = corners(tri.tetrahedron(book[5, start + 2]))[1]
        ring = [K, T, U, vertex(tri, q), V, W]
        a, b = [corners(tri.tetrahedron(book[5, start + h]))[2] for h in (2, 6)]
        disk = None
        for (er, fs), (fr, gs) in product(pages(tri, ring, a), pages(tri, ring, b)):
            if [h for h in range(6) if er[h] != fr[h]] == [3]:
                disk = fs + gs
                break
        assert disk is not None
        fold_bigon(tri, disk, ring[3], ring[4])
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    return tri


def census(width):
    signatures = Counter()
    for order in permutations(range(width)):
        sphere = complete(order)
        signatures[sphere.isoSig()] += 1
    print(
        f"{sum(signatures.values())} permutations, {len(signatures)} unmarked sphere signatures."
    )
    print(f"Multiplicities: {sorted(signatures.values())}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "permutation",
        type=int,
        nargs="*",
        help="zero-based right mouth slots, in write order",
    )
    cli.add_argument("--recognise", action="store_true")
    cli.add_argument(
        "--all-width", type=int, help="compare every right permutation for this width"
    )
    args = cli.parse_args()
    if args.all_width is not None:
        if args.permutation or args.recognise or args.all_width < 2:
            cli.error(
                "--all-width requires a width of at least two and runs on its own"
            )
        census(args.all_width)
        raise SystemExit
    if len(args.permutation) < 2 or sorted(args.permutation) != list(
        range(len(args.permutation))
    ):
        cli.error("supply a permutation of at least two zero-based slots")
    tri = complete(args.permutation)
    print(f"{len(args.permutation)} handles, {tri.size()} tetrahedra")
    if args.recognise:
        tri.simplify()
        assert tri.isSphere()
        print(f"Recognized S^3 with {tri.size()} tetrahedra after simplification.")
