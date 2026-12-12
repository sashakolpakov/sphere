"""Recover two-pillow guests from their uncoloured, relabelled one-vertex spheres.

Run with Regina's Python bindings installed. The inverse receives only the
host tetrahedron flag and the common guest size. The test parents are smaller
than one guest, so no additional disjoint guest of that size fits in the parent.
"""

from itertools import combinations, permutations

from verify_pillow_slit_words import (
    IDENTITY,
    ORDERS,
    Example3,
    from_key,
    key,
    original_flag,
    prepare,
)
from verify_three_pillow_face_join_geometry import (
    alignment,
    bank_order,
    canonical_banks,
    check,
    follow,
    sites,
    transport,
)


def attach_stack(tri, site, stack):
    i, f = site
    left = tri.tetrahedron(i)
    right = left.adjacentTetrahedron(f)
    frame = bank_order(f)
    target = transport(left.adjacentGluing(f), frame)
    left.unjoin(f)
    for raw, chart in stack:
        child, q, semantic = prepare(raw)
        near = tri.size() + q
        tri.insertTriangulation(child)
        tet = tri.tetrahedron(near)
        far = tet.adjacentTetrahedron(semantic[3])
        entry = tuple(semantic[chart.index(a)] for a in range(3)) + (semantic[3],)
        outgoing = transport(tet.adjacentGluing(semantic[3]), entry)
        tet.unjoin(semantic[3])
        left.join(frame[3], tet, alignment(frame, entry))
        left, frame = far, outgoing
    left.join(frame[3], right, alignment(frame, target))


def populate(parent, stacks):
    tri = from_key(parent)
    for site, stack in stacks.items():
        attach_stack(tri, site, stack)
    return tri


def guest_candidates(tri, root):
    """Find root-avoiding 2-edge-cut shores whose interior exits have a common twin."""
    candidates = {}
    for tet in tri.tetrahedra():
        i = tet.index()
        for f in IDENTITY:
            remaining = bank_order(f)[:3]
            for u, v in combinations(remaining, 2):
                twin = tet.adjacentTetrahedron(u)
                gluing = tet.adjacentGluing(u)
                if twin == tet or twin != tet.adjacentTetrahedron(v) or gluing != tet.adjacentGluing(v):
                    continue
                j, g = twin.index(), gluing[f]
                if i >= j or (j == tet.adjacentTetrahedron(f).index() and g == tet.adjacentFacet(f)):
                    continue
                exits = {(i, f), (j, g)}
                shore = {i}
                queue = [i]
                for x in queue:
                    node = tri.tetrahedron(x)
                    for y in IDENTITY:
                        if (x, y) not in exits:
                            z = node.adjacentTetrahedron(y).index()
                            if z not in shore:
                                shore.add(z)
                                queue.append(z)
                if root in shore or j not in shore:
                    continue
                if any(tri.tetrahedron(x).adjacentTetrahedron(y).index() in shore for x, y in exits):
                    continue
                candidates[frozenset(shore)] = exits
    for a, b in combinations(candidates, 2):
        check(not a.intersection(b) or a <= b or b <= a, "two root-avoiding guest candidates cross")
    return candidates


def decode(tri, root, root_order, volume):
    candidates = guest_candidates(tri, root)
    guests = [shore for shore in candidates if len(shore) == volume]
    owner = {i: k for k, shore in enumerate(guests) for i in shore}
    check(len(owner) == volume * len(guests), "equal-size guests intersect")
    cross = {}
    for tet in tri.tetrahedra():
        i = tet.index()
        for f in IDENTITY:
            j = tet.adjacentTetrahedron(f).index()
            if owner.get(i) != owner.get(j):
                gluing = tet.adjacentGluing(f)
                cross[i, f] = (j, gluing[f]), gluing
    for side, (mate, _) in cross.items():
        if side < mate:
            tri.tetrahedron(side[0]).unjoin(side[1])
    bridge, semantic = {}, {}
    for shore in guests:
        a, b = sorted(candidates[shore])
        for x, f in (a, b):
            tet = tri.tetrahedron(x)
            corners = sorted(bank_order(f)[:3], key=lambda v: tet.vertex(v).degree())
            expected = [2, 4, 4 * (volume - 4) + 10]
            check([tet.vertex(v).degree() for v in corners] == expected, "wrong isolated boundary degrees")
            semantic[x, f] = tuple(corners) + (f,)
        for x, y in zip(semantic[a][:3], semantic[b][:3], strict=True):
            check(tri.tetrahedron(a[0]).vertex(x) == tri.tetrahedron(b[0]).vertex(y),
                  "inconsistent boundary frames")
        mapping = alignment(semantic[a], semantic[b])
        bridge[a] = b, mapping
        bridge[b] = a, mapping.inverse()
    for side in cross:
        if side[0] in owner:
            continue
        frame = bank_order(side[1])
        mate, result, _ = follow(side, frame, cross, bridge)
        if side < mate:
            tri.tetrahedron(side[0]).join(side[1], tri.tetrahedron(mate[0]), alignment(frame, result))
    parent = key(tri, root, root_order)
    numbering = canonical_banks(tri, root, root_order)
    stacks = {}
    for i, f in sites(parent):
        actual, order = numbering[i]
        side = actual, order[f]
        if side not in cross:
            continue
        _, _, records = follow(side, tuple(order[a] for a in bank_order(f)), cross, bridge)
        stack = []
        for entry, arrival in records:
            intrinsic = semantic[entry]
            mate, mapping = bridge[entry]
            tri.tetrahedron(entry[0]).join(entry[1], tri.tetrahedron(mate[0]), mapping)
            child_flag = original_flag(key(tri, entry[0], intrinsic))
            stack.append((child_flag, tuple(arrival.index(a) for a in intrinsic[:3])))
        stacks[i, f] = stack
    return parent, stacks


def check_output(tri, count):
    check(tri.size() == count and tri.countVertices() == 1, "wrong one-vertex output size")
    check(tri.isValid() and tri.isClosed() and tri.isSphere(), "wrong output topology")


def tests():
    one, bing = Example3.threeSphere(), Example3.bingsHouse()
    for parent_source in (one, bing):
        parent = key(parent_source, 0, IDENTITY)
        faces = sites(parent)
        for source in (one, bing):
            flags = sorted({key(source, tet.index(), p) for tet in source.tetrahedra()
                            for p in permutations(IDENTITY)})
            for i, flag in enumerate(flags):
                for j, chart in enumerate(ORDERS):
                    yield parent, {faces[(i+j) % len(faces)]: [(flag, chart)]}
            stacks = {face: [(flags[(i+j) % len(flags)], ORDERS[(i+2*j) % 6])
                             for j in range(1+i % 3)] for i, face in enumerate(faces)}
            yield parent, stacks


def nested_check(parent):
    face = sites(parent)[0]
    letter = (parent, ORDERS[-1])
    tri = populate(parent, {face: [letter]})
    # The original guest tetrahedron survives inside the first cut. Across
    # its face 3 is the first pillow, also strictly inside this cut.
    old_size = len(parent) // 4
    attach_stack(tri, (old_size, 3), [(parent, ORDERS[1])])
    check_output(tri, 3 * old_size + 8)
    relabel = tri.randomiseLabelling(False)
    shores = guest_candidates(tri, relabel.simpImage(0))
    check(any(a < b for a in shores for b in shores), "nested guest cuts missing")


def main():
    cases = letters = 0
    for parent, stacks in tests():
        tri = populate(parent, stacks)
        children = [raw for stack in stacks.values() for raw, _ in stack]
        volume = len(children[0]) // 4 + 4
        check_output(tri, len(parent) // 4 + len(children) * volume)
        relabel = tri.randomiseLabelling(False)
        recovered = decode(tri, relabel.simpImage(0), transport(relabel.facetPerm(0), IDENTITY), volume)
        check(recovered == (parent, stacks), "failed to recover the parent, original flags, or alignments")
        cases += 1
        letters += len(children)
    nested_check(key(Example3.threeSphere(), 0, IDENTITY))
    print(f"{cases} relabelled one-vertex spheres, {letters} four-tetrahedron joins, "
          "six frame permutations, equal-size disjointness and nested guest cuts verified")


if __name__ == "__main__":
    main()
