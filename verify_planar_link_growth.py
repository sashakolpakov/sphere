"""Round-trip the four-colour-record encoding on small generalized triangulations."""

from itertools import combinations, product

from face_pairing_census import dual_pairing_reps, gluings, link_perms, triangulation_code


def vertex_ids(table):
    """Find the global vertex of each tetrahedron corner from the face table."""
    neighbors = [set() for _ in table]
    for face, (other, perm) in enumerate(table):
        tet, omitted = divmod(face, 4)
        for corner in range(4):
            if corner != omitted:
                neighbors[4 * tet + corner].add(4 * other + perm[corner])
    ids = [None] * len(table)
    for start in range(len(ids)):
        if ids[start] is not None:
            continue
        stack = [start]
        ids[start] = start
        while stack:
            for neighbor in neighbors[stack.pop()]:
                if ids[neighbor] is None:
                    ids[neighbor] = start
                    stack.append(neighbor)
    return ids


def all_planar(table):
    rot, side = link_perms(table)
    cusp = [rot[i] for i in side]
    ids = vertex_ids(table)
    for vertex in set(ids):
        darts = {d for d in range(len(rot)) if ids[d // 3] == vertex}
        size = len(darts)
        vertices = 0
        while darts:
            vertices += 1
            d = next(iter(darts))
            while d in darts:
                darts.remove(d)
                d = cusp[d]
        if 6 * vertices - size != 12:
            return False
    return True


def refinements(vertices):
    """All set partitions of corner triangles refining the original vertex links."""
    parts = []
    assignment = []

    def visit(index):
        if index == len(vertices):
            yield tuple(assignment)
            return
        owner = vertices[index]
        for group in range(len(parts)):
            if parts[group] == owner:
                assignment.append(group)
                yield from visit(index + 1)
                assignment.pop()
        assignment.append(len(parts))
        parts.append(owner)
        yield from visit(index + 1)
        parts.pop()
        assignment.pop()

    yield from visit(0)


def layout(clusters):
    """Build local corner partitions and the dictionary of actual global slot labels."""
    ordered = []
    slots = []
    face_slots = []
    for start in range(0, len(clusters), 4):
        tet = clusters[start:start + 4]
        parts = tuple(dict.fromkeys(tet))
        partition = tuple(parts.index(group) for group in tet)
        ordered.append(partition)
        slots.append(tuple((group, j) for group in parts for j in range(tet.count(group))))
        for omitted in range(4):
            face = tet[:omitted] + tet[omitted + 1:]
            face_slots.append(frozenset((group, j) for group in face
                                        for j in range(face.count(group))))
    return ordered, slots, face_slots


def predicted_triples(records):
    """Read the triple from each face using only the local tetrahedron records."""
    triples = []
    for partition, colours in records:
        for omitted in range(4):
            chosen = list(colours)
            part = partition[omitted]
            last_index = sum(which <= part for which in partition) - 1
            chosen.pop(last_index)
            triples.append(tuple(sorted(chosen)))
    return triples


def decode(records, exception_faces, exception_matching, compatible_subset, maps):
    """Reconstruct an actual table without access to its original clusters or colour variables."""
    triples = predicted_triples(records)
    compatible = [pair for pair in combinations(range(len(triples)), 2)
                  if triples[pair[0]] == triples[pair[1]]]
    pairs = sorted(list(exception_matching) + [compatible[i] for i in compatible_subset])
    assert sorted(x for pair in exception_matching for x in pair) == exception_faces
    out = [None] * len(triples)
    for (a, b), perm in zip(pairs, maps, strict=True):
        assert perm[a % 4] == b % 4 and out[a] is None and out[b] is None
        out[a] = b // 4, perm
        out[b] = a // 4, tuple(perm.index(i) for i in range(4))
    assert None not in out
    return tuple(out)


def check_table(table, n):
    vertices = vertex_ids(table)
    pairs = [(a, 4 * other + perm[a % 4], perm)
             for a, (other, perm) in enumerate(table) if a < 4 * other + perm[a % 4]]
    relation_checks = roundtrips = 0
    for run, clusters in enumerate(refinements(vertices)):
        partitions, slots, face_slots = layout(clusters)
        keys = tuple(sorted(set(key for labels in slots for key in labels)))
        good, exceptional = [], []
        for a, b, perm in pairs:
            a_tet, face = divmod(a, 4)
            b_tet = b // 4
            agrees = all(clusters[4 * a_tet + i] == clusters[4 * b_tet + perm[i]]
                         for i in range(4) if i != face)
            assert len(face_slots[a]) == len(face_slots[b]) == 3
            if agrees:
                assert face_slots[a] == face_slots[b]
            (good if agrees else exceptional).append((a, b))
            relation_checks += 1
        # Equality of the three actual slot labels proves the match for every colouring.
        # Test the complete codec exhaustively at size one and on selected size-two partitions.
        if n > 1 and run % 251:
            continue
        seen = set()
        for colours in product(range(2), repeat=len(keys)):
            colouring = dict(zip(keys, colours))
            records = tuple((part, tuple(colouring[key] for key in labels))
                            for part, labels in zip(partitions, slots))
            assert records not in seen
            seen.add(records)
            triples = predicted_triples(records)
            assert triples == [tuple(sorted(colouring[key] for key in labels))
                               for labels in face_slots]
            pairs_index = {pair: index for index, pair in enumerate(
                pair for pair in combinations(range(4 * n), 2)
                if triples[pair[0]] == triples[pair[1]])}
            subset = tuple(pairs_index[pair] for pair in good)
            exceptional_faces = sorted(i for pair in exceptional for i in pair)
            maps = [p for _, _, p in pairs]
            assert decode(records, exceptional_faces, exceptional, subset, maps) == table
            roundtrips += 1
    return relation_checks, roundtrips


def main():
    for n in (1, 2):
        seen = set()
        checks = rounds = 0
        for pairing in dual_pairing_reps(n):
            for table in gluings(n, pairing):
                if not all_planar(table):
                    continue
                code = triangulation_code(table, allow_reflection=False)
                if code in seen:
                    continue
                seen.add(code)
                local, full = check_table(tuple(table), n)
                checks += local
                rounds += full
        print(f'N={n}: {len(seen)} oriented tables, {checks} pair-and-partition tests, '
              f'{rounds} binary-colouring round trips')


if __name__ == '__main__':
    main()
