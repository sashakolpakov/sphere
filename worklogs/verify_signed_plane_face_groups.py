#!/usr/bin/env python3
"""Compare the signed facial presentation with native 3-manifold invariants."""

from itertools import combinations

from verify_edge_orbit_sphere_registration import (
    components, cycles, dual_edges, flag_rows, is_tree, join_tree,
    regina, relative,
)


def face_presentation(rows):
    _, rotation, reversal, cross = rows
    pairing = relative(reversal, cross)
    labels = [0] * len(pairing)
    rank = 0
    for part in components((reversal, pairing)):
        if any(pairing[dart] == dart for dart in part):
            continue
        rank += 1
        dart = start = min(part)
        while True:
            labels[dart] = rank
            labels[reversal[dart]] = -rank
            dart = cross[dart]
            if dart == start:
                break
        assert all(labels[dart] for dart in part)

    faces = cycles(relative(rotation, reversal))
    group = regina.GroupPresentation(rank)
    for face in faces:
        word = regina.GroupExpression()
        for dart in face:
            value = labels[dart]
            if value:
                word.addTermLast(abs(value) - 1, 1 if value > 0 else -1)
        group.addRelation(word)
    assert group.relatorLength() == sum(bool(label) for label in labels)
    return group


def cover_profile(group):
    group.simplify()
    return [
        sorted(cover.abelianisation().str() for cover in group.enumerateCovers(index))
        for index in (2, 3, 4, 5)
    ]


def main():
    cases = [
        ("sphere", regina.Example3.threeSphere()),
        ("Bing sphere", regina.Example3.bingsHouse()),
        ("lens", regina.Example3.lens(5, 2)),
        ("sphere bundle", regina.Example3.sphereBundle()),
        ("Poincare", regina.Example3.poincare()),
    ]
    for name, source in cases:
        edges = dual_edges(source)
        n = source.size()
        tree = next(ids for ids in combinations(edges, n - 1) if is_tree(ids, edges, n))
        expected = cover_profile(regina.GroupPresentation(source.group()))
        for seed in range(3):
            rows, by_face = flag_rows(source, seed)
            joined = join_tree(rows, [by_face[f][(i + seed) % 3] for i, f in enumerate(tree)])
            group = face_presentation(joined)
            assert group.countGenerators() == n + 1
            assert group.relatorLength() == 6 * (n + 1)
            assert group.abelianisation() == source.homology()
            assert cover_profile(group) == expected
            if source.isSphere():
                assert group.countGenerators() == 0
        if name == "Poincare":
            assert source.homology().isTrivial() and expected[-1]
        print(name, "H1 =", source.homology(), "index 2..5 cover homologies =", expected)


if __name__ == "__main__":
    main()
