"""Round-trip the three-pillow ball and independent stacks on arbitrary parent faces.

Run with Regina's Python bindings installed. Only the parent flag and a red vertex
colouring are passed to the inverse after the output is randomly relabelled.
Pass --mass to additionally check the two- and three-piece one-tetrahedron counts.
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb

from verify_pillow_slit_words import (
    IDENTITY,
    ORDERS,
    Example3,
    Perm4,
    Triangulation3,
    from_key,
    key,
    pillow,
    unpillow,
)

BOUNDARY = (1, 2, 3, 0)  # r, q, p, A in the newly constructed near tetrahedron


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def transport(mapping, frame):
    return tuple(mapping[a] for a in frame)


def alignment(source, target):
    return Perm4(*(target[source.index(a)] for a in IDENTITY))


def bank_order(face):
    return tuple(a for a in IDENTITY if a != face) + (face,)


def sites(raw):
    result = []
    for index, (other, gluing) in enumerate(raw):
        i, f = divmod(index, 4)
        if (i, f) < (other, gluing[f]):
            result.append((i, f))
    return result


def prepared_child(raw):
    tri = from_key(raw)
    p = pillow(tri, 0, 3)
    q = pillow(tri, p, 2)
    r = pillow(tri, q, 1)
    return tri, r


def populate(parent, stacks):
    tri = from_key(parent)
    for (i, f), stack in stacks.items():
        left = tri.tetrahedron(i)
        right = left.adjacentTetrahedron(f)
        frame = bank_order(f)
        target = transport(left.adjacentGluing(f), frame)
        left.unjoin(f)
        for raw, order in stack:
            child, r = prepared_child(raw)
            near_index = tri.size() + r
            tri.insertTriangulation(child)
            near = tri.tetrahedron(near_index)
            far = near.adjacentTetrahedron(BOUNDARY[3])
            entry = tuple(BOUNDARY[order.index(a)] for a in range(3)) + (BOUNDARY[3],)
            exit_frame = transport(near.adjacentGluing(BOUNDARY[3]), entry)
            near.unjoin(BOUNDARY[3])
            left.join(frame[3], near, alignment(frame, entry))
            left, frame = far, exit_frame
        left.join(frame[3], right, alignment(frame, target))
    return tri


def canonical_banks(tri, root, root_order):
    """Actual tetrahedra and local frames in the same traversal order as key()."""
    queue = [(root, root_order)]
    seen = {root}
    for i, order in queue:
        tet = tri.tetrahedron(i)
        for f in order:
            j = tet.adjacentTetrahedron(f).index()
            if j not in seen:
                seen.add(j)
                queue.append((j, transport(tet.adjacentGluing(f), order)))
    return queue


def owners(tri, red):
    neighbours = {v.index(): set() for v in tri.vertices() if v.index() not in red}
    for edge in tri.edges():
        a, b = (edge.vertex(i).index() for i in range(2))
        if a in neighbours and b in neighbours:
            neighbours[a].add(b)
            neighbours[b].add(a)
    component = {}
    for v in neighbours:
        if v in component:
            continue
        stack = [v]
        component[v] = v
        while stack:
            for w in neighbours[stack.pop()]:
                if w not in component:
                    component[w] = v
                    stack.append(w)
    result = []
    for tet in tri.tetrahedra():
        blue = {component[tet.vertex(i).index()] for i in IDENTITY if tet.vertex(i).index() not in red}
        check(len(blue) <= 1, "two children own one tetrahedron")
        result.append(next(iter(blue), None))
    return result


def split_interfaces(tri, owner):
    cross = {}
    ports = defaultdict(list)
    for tet in tri.tetrahedra():
        i = tet.index()
        for f in IDENTITY:
            j = tet.adjacentTetrahedron(f).index()
            if owner[i] == owner[j]:
                continue
            side = i, f
            gluing = tet.adjacentGluing(f)
            cross[side] = (j, gluing[f]), gluing
            if owner[i] is not None:
                ports[owner[i]].append(side)
    for side, (mate, _) in cross.items():
        if side < mate:
            tri.tetrahedron(side[0]).unjoin(side[1])

    bridge, semantic = {}, {}
    for pair in ports.values():
        check(len(pair) == 2, "child has other than two outer banks")
        for i, f in pair:
            tet = tri.tetrahedron(i)
            corners = sorted(bank_order(f)[:3], key=lambda a: tet.vertex(a).degree())
            check([tet.vertex(a).degree() for a in corners] == [2, 4, 6],
                  "boundary corners do not distinguish the three pillow centres")
            semantic[i, f] = tuple(corners) + (f,)
        a, b = pair
        for x, y in zip(semantic[a][:3], semantic[b][:3], strict=True):
            check(tri.tetrahedron(a[0]).vertex(x) == tri.tetrahedron(b[0]).vertex(y),
                  "two boundary frames name different vertices")
        gluing = alignment(semantic[a], semantic[b])
        bridge[a] = b, gluing
        bridge[b] = a, gluing.inverse()
    return cross, bridge, semantic


def follow(start, frame, cross, bridge):
    records = []
    side = start
    while True:
        entry, gluing = cross[side]
        frame = transport(gluing, frame)
        if entry not in bridge:
            return entry, frame, records
        records.append((entry, frame))
        side, across = bridge[entry]
        frame = transport(across, frame)


def recover_child(tri, entry, semantic, bridge):
    tet = tri.tetrahedron(entry[0])
    mate, gluing = bridge[entry]
    tet.join(entry[1], tri.tetrahedron(mate[0]), gluing)
    frame = semantic
    for index in range(3):
        tet, mapping = unpillow(tri, tet, frame[index])
        frame = transport(mapping, frame)
    # Crossing opposite r revealed B, opposite q revealed C, opposite p revealed D.
    return key(tri, tet.index(), (frame[3], frame[0], frame[1], frame[2]))


def decode(tri, root, root_order, red):
    owner = owners(tri, red)
    cross, bridge, semantic = split_interfaces(tri, owner)
    for side in cross:
        if owner[side[0]] is not None:
            continue
        frame = bank_order(side[1])
        mate, target, _ = follow(side, frame, cross, bridge)
        if side < mate:
            tri.tetrahedron(side[0]).join(side[1], tri.tetrahedron(mate[0]), alignment(frame, target))
    parent = key(tri, root, root_order)
    canonical = canonical_banks(tri, root, root_order)
    stacks = {}
    for i, f in sites(parent):
        actual, order = canonical[i]
        side = actual, order[f]
        if side not in cross:
            continue
        frame = tuple(order[a] for a in bank_order(f))
        _, _, records = follow(side, frame, cross, bridge)
        stack = []
        for entry, arrival in records:
            intrinsic = semantic[entry]
            chart = tuple(arrival.index(a) for a in intrinsic[:3])
            stack.append((recover_child(tri, entry, intrinsic, bridge), chart))
        stacks[i, f] = stack
    return parent, stacks


def sphere_tests():
    sources = [Example3.threeSphere(), Example3.bingsHouse(), Example3.sphere(),
               Example3.simplicialSphere()]
    # One fresh vertex on a folded face also supplies two-vertex triangular banks.
    mixed = Triangulation3(sources[0])
    pillow(mixed, 0, 3)
    sources.append(mixed)
    parents = [key(source, 0, IDENTITY) for source in sources]
    children = [key(source, source.size() - 1, (2, 0, 3, 1)) for source in sources]
    for i, parent in enumerate(parents):
        faces = sites(parent)
        for j, face in enumerate(faces):
            for k, chart in enumerate(ORDERS):
                yield parent, {face: [(children[(i+j+k) % len(children)], chart)]}
        yield parent, {face: [(children[(i+j+k) % len(children)], ORDERS[(j+k) % 6])
                               for k in range(1 + j % 4)] for j, face in enumerate(faces)}


def one_tetrahedron_stacks(parent, flags, pieces):
    left_face, right_face = sites(parent)
    letters = list(product(flags, ORDERS))
    if pieces == 2:
        for face, letter in product((left_face, right_face), letters):
            yield {face: [letter]}
        return
    # A three-vertex tree has one centre. The two leaves occupy different
    # physical faces or two positions in a linear stack on the same face.
    for left, right in product(letters, repeat=2):
        yield {left_face: [left], right_face: [right]}
        yield {left_face: [left, right]}
        yield {right_face: [left, right]}


def mass_audit():
    source = Example3.threeSphere()
    parent = key(source, 0, IDENTITY)
    flags = sorted({key(source, 0, order) for order in permutations(IDENTITY)})
    check(len(flags) == 12, "unexpected a_1 for the one-vertex sphere")
    for pieces in (2, 3):
        volume = pieces + 6 * (pieces - 1)
        signatures = set()
        stabilizers = Counter()
        constructions = 0
        for stacks in one_tetrahedron_stacks(parent, flags, pieces):
            output = populate(parent, stacks)
            constructions += 1
            signature = output.isoSig()
            if signature in signatures:
                continue
            signatures.add(signature)
            recovered = Triangulation3.fromIsoSig(signature)
            check(recovered.size() == volume and recovered.countVertices() == pieces,
                  "incorrect volume or piece count in the unmarked output")
            automorphisms = len(recovered.findAllIsomorphisms(recovered))
            check(automorphisms > 0 and (24 * volume) % automorphisms == 0,
                  "automorphism count does not divide the flag count")
            stabilizers[automorphisms] += 1
        observed = sum(count * (24 * volume // aut) for aut, count in stabilizers.items())
        # Formula (1) with s=k: the coefficient of z^k in A(z)^k is a_1^k.
        numerator = (2**pieces * 3**(pieces - 1) * volume
                     * comb(4 * pieces - 3, pieces - 2) * 12**pieces)
        prediction, remainder = divmod(numerator, pieces * (pieces - 1))
        check(remainder == 0 and observed == prediction,
              f"flag mass differs for k={pieces}: observed {observed}, predicted {prediction}")
        print(f"k={pieces}, {constructions} chart choices, {len(signatures)} distinct isoSigs, "
              f"automorphism orders {dict(sorted(stabilizers.items()))}, "
              f"flag mass {observed} = formula (1)")


def main():
    cases = attachments = 0
    widths, frame_sets = set(), defaultdict(set)
    for parent, stacks in sphere_tests():
        baseline = from_key(parent)
        for (i, f), stack in stacks.items():
            tet = baseline.tetrahedron(i)
            vertices = {tet.vertex(a).index() for a in bank_order(f)[:3]}
            edges = {tet.edge(a, b).index() for a, b in combinations(bank_order(f)[:3], 2)}
            widths.add(len(vertices))
            kind = len(vertices), len(edges), tet.adjacentTetrahedron(f) == tet
            frame_sets[kind].update(order for _, order in stack)
        tri = populate(parent, stacks)
        letters = [raw for stack in stacks.values() for raw, _ in stack]
        check(tri.size() == baseline.size() + sum(len(raw)//4 + 6 for raw in letters),
              "incorrect tetrahedron count")
        check(tri.countVertices() == baseline.countVertices() + sum(from_key(raw).countVertices() for raw in letters),
              "incorrect vertex count")
        check(tri.isValid() and tri.isClosed() and tri.isSphere(), "output is not a sphere")
        relabel = tri.randomiseLabelling(False)
        root = relabel.simpImage(0)
        order = transport(relabel.facetPerm(0), IDENTITY)
        red = {tri.tetrahedron(relabel.simpImage(i)).vertex(a).index()
               for i in range(baseline.size()) for a in IDENTITY}
        check(decode(tri, root, order, red) == (parent, stacks), "framed round trip failed")
        cases += 1
        attachments += len(letters)
    check(widths == {1, 2, 3}, "some vertex identification pattern was missed")
    check(all(orders == set(ORDERS) for orders in frame_sets.values()), "missing frame permutations")
    check((1, 1, True) in frame_sets and (1, 2, True) in frame_sets, "missing self-paired folded site")
    print(f"{cases} relabelled spheres, {attachments} independently decoded attachments, "
          f"all six frames for {len(frame_sets)} vertex/edge/self-pairing patterns")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mass", action="store_true", help="also enumerate the two- and three-piece flag masses")
    options = parser.parse_args()
    main()
    if options.mass:
        mass_audit()
