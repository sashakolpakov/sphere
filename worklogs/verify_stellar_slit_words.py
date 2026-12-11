"""Check the flagged sphere word construction and decode after relabelling."""

from itertools import permutations, product

try:
    from regina import Example3, Perm4, Triangulation3
except ImportError:
    from regina.engine import Example3, Perm4, Triangulation3


IDENTITY = (0, 1, 2, 3)
U, V, W = 4, 5, 6


def template():
    cells = [IDENTITY]
    for old, new in [(IDENTITY, U), ((U, 1, 2, 3), V), ((U, V, 2, 3), W)]:
        cells.remove(old)
        for omitted in range(4):
            cells.append(old[:omitted] + (new,) + old[omitted + 1 :])
    return cells


def ordered_face(tet, face, names):
    return tuple(tet.vertex(corner).index() for corner in names if corner != face)


def key(tri, index, frame):
    """Canonical full face table from an ordered tetrahedron, including self-pairings."""
    queue = [(index, frame)]
    seen = {index: (0, frame)}
    result = []
    for current, order in queue:
        tet = tri.tetrahedron(current)
        for face in order:
            other = tet.adjacentTetrahedron(face).index()
            gluing = tet.adjacentGluing(face)
            transported = tuple(gluing[v] for v in order)
            if other not in seen:
                seen[other] = len(seen), transported
                queue.append((other, transported))
            neighbour, reference = seen[other]
            result.append((neighbour, tuple(reference.index(v) for v in transported)))
    return tuple(result)


def prepare(rooted):
    # The canonical table has its selected tetrahedron first and in flag order.
    cells = template()
    outer = {}
    pending = {}
    tri = Triangulation3()
    for _ in range(len(cells) + len(rooted) // 4 - 1):
        tri.newTetrahedron()
    for i, cell in enumerate(cells):
        for face in range(4):
            names = cell[:face] + cell[face + 1 :]
            face_key = tuple(sorted(names))
            if max(names) < U:
                original_face = next(v for v in IDENTITY if v not in names)
                outer[original_face] = i, face
            elif face_key in pending:
                j, g = pending.pop(face_key)
                perm = tuple(
                    g if a == face else cells[j].index(cell[a]) for a in IDENTITY
                )
                tri.tetrahedron(i).join(face, tri.tetrahedron(j), Perm4(*perm))
            else:
                pending[face_key] = i, face
    assert not pending and len(outer) == 4

    def port(i, f):
        if i:
            return i + len(cells) - 1, f, IDENTITY
        j, g = outer[f]
        lift = tuple(f if a == g else cells[j][a] for a in IDENTITY)
        return j, g, lift

    for occurrence, (other, mapping) in enumerate(rooted):
        i, f = divmod(occurrence, 4)
        g = mapping[f]
        if (i, f) > (other, g):
            continue
        a, af, lift = port(i, f)
        b, _, target = port(other, g)
        p = Perm4(*(target.index(mapping[lift[v]]) for v in IDENTITY))
        tri.tetrahedron(a).join(af, tri.tetrahedron(b), p)
    inside = next(i for i, cell in enumerate(cells) if set(cell) == {U, V, W, 2})
    frame = tuple(cells[inside].index(v) for v in (U, V, W, 2))
    return tri, inside, frame


def word(letters):
    tri = Triangulation3()
    entries = []
    exits = []
    for piece, local, order in letters:
        i = tri.size() + local
        tri.insertTriangulation(piece)
        tet = tri.tetrahedron(i)
        p = tet.adjacentGluing(order[3])
        exits.append(
            (tet.adjacentTetrahedron(order[3]).index(), tuple(p[a] for a in order))
        )
        entries.append((i, order))
        tet.unjoin(order[3])
    for (j, right), (i, left) in zip(exits, entries[1:] + entries[:1]):
        p = Perm4(*(left[right.index(a)] for a in IDENTITY))
        tri.tetrahedron(j).join(right[3], tri.tetrahedron(i), p)
    return tri, entries[0]


def decode(tri, root):
    i, frame = root
    tet = tri.tetrahedron(i)
    binding = ordered_face(tet, frame[3], frame)
    exits = {}
    for tet in tri.tetrahedra():
        for f in IDENTITY:
            if set(ordered_face(tet, f, IDENTITY)) == set(binding):
                ids = [tet.vertex(a).index() for a in IDENTITY]
                order = tuple(ids.index(v) for v in binding) + (f,)
                exits[tet.index(), f] = order
    across = {}
    for i, f in exits:
        tet = tri.tetrahedron(i)
        across[i, f] = tet.adjacentTetrahedron(f).index(), tet.adjacentFacet(f)
    for i, f in exits:
        if (i, f) < across[i, f]:
            tri.tetrahedron(i).unjoin(f)
    first = root[0], frame[3]
    entry = first
    decoded = []
    while True:
        i, f = entry
        comp = tri.tetrahedron(i).component().index()
        (end,) = [
            port
            for port in exits
            if port != entry and tri.tetrahedron(port[0]).component().index() == comp
        ]
        j = end[0]
        left, right = exits[entry], exits[end]
        p = Perm4(*(right[left.index(a)] for a in IDENTITY))
        tri.tetrahedron(i).join(f, tri.tetrahedron(j), p)
        decoded.append(key(tri, i, left))
        entry = across[end]
        if entry == first:
            return decoded


def main():
    inventory = {}
    for source in (
        Example3.threeSphere(),
        Example3.bingsHouse(),
        Example3.sphere(),
        Example3.simplicialSphere(),
    ):
        for tet in source.tetrahedra():
            for order in permutations(IDENTITY):
                raw = key(source, tet.index(), order)
                if raw not in inventory:
                    inventory[raw] = prepare(raw)
    library = list(inventory.values())
    prepared_keys = [key(*letter) for letter in library]
    assert len(set(prepared_keys)) == len(inventory)
    trials = (
        [(i,) for i in range(len(library))]
        + list(product(range(len(library)), repeat=2))
        + [(0, len(library) - 1, 0), (1, 2, 1, 0, 3)]
    )
    for indices in trials:
        tri, (i, order) = word([library[j] for j in indices])
        assert (
            tri.isValid()
            and tri.isSphere()
            and tri.size() == sum(library[j][0].size() for j in indices)
        )
        relabel = tri.randomiseLabelling(False)
        mapping = relabel.facetPerm(i)
        root = relabel.simpImage(i), tuple(mapping[a] for a in order)
        assert decode(tri, root) == [prepared_keys[j] for j in indices]
    print(
        f"{len(library)} distinct flagged inputs; {len(trials)} relabelled words recognized as spheres and decoded"
    )


if __name__ == "__main__":
    main()
