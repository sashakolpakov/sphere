"""Recover mixed-size leaf joins from ranked shores after chamber relabelling."""

from itertools import pairwise
from random import Random

from verify_activating_old_fold_pairs import collared
from verify_independent_face_port_geometry import face_choices, join_ports, new_port
from verify_mixed_size_arch_stars import (
    ORDERS,
    Example3,
    Triangulation3,
    arch_ports,
    make_star,
    plant_arch,
)


def assemble(centre, children, rng, twist):
    whole = Triangulation3(centre)
    exits = [
        new_port(whole, flag) for flag in face_choices(centre, rng)[: len(children)]
    ]
    parent_depths = {}
    if len(exits) == 1:
        inner, _ = exits[0]
        cuts = collared(whole, inner)
        parent_depths = {
            i: sum(i in shore for shore in cuts.values()) for i in range(centre.size())
        }
    local_data = []
    for child, exit_port in zip(children, exits, strict=True):
        prepared = Triangulation3(child)
        inner, frame = new_port(prepared, face_choices(child, rng)[0])
        shores = collared(prepared, inner)
        ranks = [
            sum(i in shore for shore in shores.values()) for i in range(prepared.size())
        ]
        assert ranks[-4:] == [0] * 4
        offset = whole.size()
        whole.insertTriangulation(prepared)
        seam = join_ports(whole, exit_port, (offset + inner, frame), twist)
        local_data.append((offset, ranks, seam))

    pending = [
        (offset, ranks, arch_ports(whole, seam, rng))
        for offset, ranks, seam in local_data
    ]
    truth = {}
    for offset, ranks, sites in pending:
        pair = frozenset(plant_arch(whole, bank, edge) for bank, edge in sites)
        truth[pair] = {offset + i: rank for i, rank in enumerate(ranks)}
    assert whole.countVertices() == 1 and whole.isSphere()
    return whole, truth, parent_depths


def main():
    rng = Random(4067)
    small = Example3.threeSphere()
    two = Example3.bingsHouse()
    inner, _, _ = make_star(two, [small, two], rng, ORDERS[1], "any")
    nested, _, _ = make_star(inner, [inner, small], rng, ORDERS[3], "any")
    checks = above_zero = largest = 0
    for twist in ORDERS:
        tri, truth, _ = assemble(inner, [small, nested, two], rng, twist)
        rename = tri.randomiseLabelling(False)
        for root in (0, inner.size() - 1):
            cuts = collared(tri, rename.simpImage(root))
            for old_pair, marks in truth.items():
                pair = frozenset(rename.simpImage(i) for i in old_pair)
                for old_mark, rank in marks.items():
                    mark = rename.simpImage(old_mark)
                    chain = sorted(
                        ((shore, cut) for cut, shore in cuts.items() if mark in shore),
                        key=lambda item: len(item[0]),
                    )
                    assert all(a[0] < b[0] for a, b in pairwise(chain))
                    assert chain[rank][1] == pair
                    checks += 1
                    above_zero += rank > 0
                    largest = max(largest, rank)
    middle = total_marks = 0
    for twist in ORDERS:
        tri, truth, parent_depths = assemble(inner, [nested], rng, twist)
        ((pair, marked_ranks),) = truth.items()
        rename = tri.randomiseLabelling(False)
        expected = frozenset(rename.simpImage(i) for i in pair)
        for root, i in parent_depths.items():
            cuts = collared(tri, rename.simpImage(root))
            for old_mark, j in marked_ranks.items():
                mark = rename.simpImage(old_mark)
                chain = sorted(
                    (shore for shore in cuts.values() if mark in shore), key=len
                )
                assert len(chain) == i + j + 1 and cuts[expected] == chain[j]
                total_marks += 1
                middle += i == j and i > 0
    assert middle
    print(
        f"{total_marks} two-sided chain lengths verified, including {middle} positive-depth median recoveries."
    )
    assert above_zero and largest >= 2
    print(
        f"{checks} marked chambers decoded, including {above_zero} at positive depth and ranks through {largest}."
    )


if __name__ == "__main__":
    main()
