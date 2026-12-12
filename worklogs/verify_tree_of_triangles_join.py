"""Round-trip multiway sphere insertions from one chamber of the relabelled table."""

from collections import Counter, defaultdict, deque
from itertools import combinations
from random import Random

from verify_binary_sphere_template_catalogue import has_four_connected_dual
from verify_pillow_slit_words import Example3, IDENTITY, Perm4, Triangulation3
from verify_three_pillow_face_join_geometry import alignment, bank_order


def template_examples(arity):
    tri = Example3.simplicialSphere()
    for _ in range(2 * arity - 4):
        assert tri.pachner(tri.tetrahedron(0))
    assert tri.countVertices() == 2 * arity + 1 and has_four_connected_dual(tri)
    faces = {face.index(): {face.vertex(j).index() for j in range(3)} for face in tri.triangles()}
    shapes = {'star': [], 'chain': []}
    for face_ids in combinations(faces, arity):
        vertices = [faces[i] for i in face_ids]
        if len(set.union(*vertices)) != 2 * arity + 1:
            continue
        if any(len(a & b) > 1 for a, b in combinations(vertices, 2)):
            continue
        if set.intersection(*vertices):
            shapes['star'].append(face_ids)
        else:
            degrees = sorted(sum(bool(a & b) for j, b in enumerate(vertices) if j != i)
                             for i, a in enumerate(vertices))
            if degrees == [1, 1] + [2] * (arity - 2):
                shapes['chain'].append(face_ids)
    assert all(shapes.values())
    return tri, shapes


def donor_examples():
    examples = [Example3.threeSphere(), Example3.bingsHouse()]
    for _ in range(3):
        previous = examples[-1]
        for i in range(previous.countTriangles()):
            trial = Triangulation3(previous)
            if trial.pachner(trial.triangle(i)):
                assert trial.isSphere() and trial.countVertices() == 1
                examples.append(trial)
                break
        else:
            raise AssertionError('The test donor had no legal 2-3 move')
    return examples


def bank(tri, site):
    chamber, facet = site
    tet = tri.tetrahedron(chamber)
    return tet.adjacentTetrahedron(facet).index(), tet.adjacentGluing(facet)


def remember_pair(maps, left, right_chamber, permutation):
    right = right_chamber, permutation[left[1]]
    maps[left] = right, tuple(permutation[i] for i in IDENTITY)
    inverse = permutation.inverse()
    maps[right] = left, tuple(inverse[i] for i in IDENTITY)


def attach(tri, core_site, donor, donor_site, corner_map):
    """Cross-connect the two opened physical faces by an arbitrary first-bank alignment."""
    donor_offset = tri.size()
    tri.insertTriangulation(donor)
    first = donor_offset + donor_site[0], donor_site[1]
    core_other, old_core = bank(tri, core_site)
    donor_other, old_donor = bank(tri, first)
    tri.tetrahedron(core_site[0]).unjoin(core_site[1])
    tri.tetrahedron(first[0]).unjoin(first[1])
    tri.tetrahedron(core_site[0]).join(core_site[1], tri.tetrahedron(first[0]), corner_map)
    tri.tetrahedron(core_other).join(old_core[core_site[1]], tri.tetrahedron(donor_other),
                                     old_donor * corner_map * old_core.inverse())
    maps = {}
    remember_pair(maps, core_site, core_other, old_core)
    remember_pair(maps, first, donor_other, old_donor)
    return maps


def inseparability_class(tri, root):
    """Apply the edge version of Menger's theorem, with three augmentations per target."""
    adjacency = [Counter() for _ in tri.tetrahedra()]
    for face in tri.triangles():
        a, b = (emb.simplex().index() for emb in face.embeddings())
        if a != b:
            adjacency[a][b] += 1
            adjacency[b][a] += 1

    def has_three_paths(target):
        remaining = [dict(row) for row in adjacency]
        for _ in range(3):
            previous = {root: None}
            queue = deque([root])
            while queue and target not in previous:
                here = queue.popleft()
                for neighbour, capacity in remaining[here].items():
                    if capacity and neighbour not in previous:
                        previous[neighbour] = here
                        queue.append(neighbour)
            if target not in previous:
                return False
            here = target
            while here != root:
                before = previous[here]
                remaining[before][here] -= 1
                remaining[here][before] += 1
                here = before
        return True

    return {i for i in range(tri.size()) if i == root or has_three_paths(i)}


def inverse(tri, root):
    support = inseparability_class(tri, root)
    cut = Triangulation3(tri)
    seams = []
    for i in support:
        for f in IDENTITY:
            j, outward = bank(tri, (i, f))
            if j not in support:
                seams.append(((i, f), (j, outward[f]), outward))
                cut.tetrahedron(i).unjoin(f)

    groups = defaultdict(list)
    for seam in seams:
        outside = cut.tetrahedron(seam[1][0]).component().index()
        groups[outside].append(seam)
    assert cut.countComponents() == 1 + len(groups)
    core = cut.tetrahedron(root).component()
    assert core.size() == len(support) and core.countVertices() == 2 * len(groups) + 1

    def named_frame(site):
        i, f = site
        tet = cut.tetrahedron(i)
        labelled = sorted((tet.vertex(c).index(), c) for c in IDENTITY if c != f)
        names = tuple(label for label, _ in labelled)
        assert len(set(names)) == 3
        return names, tuple(c for _, c in labelled) + (f,)

    # Save all local names before the first join changes the vertex indices.
    joins = []
    maps = {}
    for sides in groups.values():
        (a, da, outward_a), (b, db, outward_b) = sides
        names_a, frame_a = named_frame(a)
        names_b, frame_b = named_frame(b)
        assert names_a == names_b
        core_map = alignment(frame_a, frame_b)
        donor_map = outward_b * core_map * outward_a.inverse()
        for src, dst, mapping in ((a, b, core_map), (da, db, donor_map)):
            assert mapping[src[1]] == dst[1]
            joins.append((src, dst, mapping))
            remember_pair(maps, src, dst[0], mapping)
    for src, dst, mapping in joins:
        cut.tetrahedron(src[0]).join(src[1], cut.tetrahedron(dst[0]), mapping)
    pieces = cut.triangulateComponents()
    assert all(piece.isValid() and piece.isClosed() and piece.isSphere() for piece in pieces)
    return support, maps, sorted(piece.isoSig() for piece in pieces)


def relabel_maps(maps, iso):
    result = {}
    for (chamber, facet), ((target, _), old) in maps.items():
        src_change = iso.facetPerm(chamber)
        dst_change = iso.facetPerm(target)
        corrected = dst_change * Perm4(*old) * src_change.inverse()
        site = iso.simpImage(chamber), src_change[facet]
        result[site] = ((iso.simpImage(target), corrected[site[1]]), tuple(corrected[j] for j in IDENTITY))
    return result


def trial(template, faces, donors, rng, statistics):
    tri = Triangulation3(template)
    expected_maps = {}
    attachments = []
    for face_id, donor in zip(faces, donors, strict=True):
        emb = template.triangle(face_id).embedding(rng.randrange(2))
        core_site = emb.simplex().index(), emb.face()
        donor_site = rng.randrange(donor.size()), rng.randrange(4)
        donor_face = donor.tetrahedron(donor_site[0]).triangle(donor_site[1])
        assert len({donor_face.vertex(i).index() for i in range(3)}) == 1
        if bank(donor, donor_site)[0] == donor_site[0]:
            statistics['same-chamber banks'] += 1
        if len({donor_face.edge(i).index() for i in range(3)}) == 1:
            statistics['one-edge rims'] += 1
        order = list(bank_order(donor_site[1])[:3])
        rng.shuffle(order)
        mapping = alignment(bank_order(core_site[1]), tuple(order) + (donor_site[1],))
        attachments.append((core_site, donor, donor_site, mapping))
    rng.shuffle(attachments)
    for count, data in enumerate(attachments, 1):
        expected_maps.update(attach(tri, *data))
        assert tri.isValid() and tri.isClosed() and tri.countVertices() == template.countVertices() - 2 * count
    assert tri.isSphere()
    root = rng.randrange(template.size())
    iso = tri.randomiseLabelling(False)
    support, maps, signatures = inverse(tri, iso.simpImage(root))
    assert support == {iso.simpImage(t) for t in range(template.size())}
    assert maps == relabel_maps(expected_maps, iso)
    assert signatures == sorted(piece.isoSig() for piece in (template, *donors))
    statistics['oriented bank maps'] += len(maps)
    return tri


if __name__ == '__main__':
    rng = Random(601711)
    examples = donor_examples()
    statistics = Counter()
    for arity in (3, 4):
        template, shapes = template_examples(arity)
        for name, sites in shapes.items():
            nested = None
            for i, face_ids in enumerate(sites):
                donors = [rng.choice(examples) for _ in range(arity)]
                if i == len(sites) - 1:
                    donors[-1] = nested
                output = trial(template, face_ids, donors, rng, statistics)
                if i == 0:
                    nested = Triangulation3.fromIsoSig(output.isoSig())
            print(f'Arity {arity} {name}: all {len(sites)} site sets round-tripped, including a composite donor.')
    assert statistics['same-chamber banks'] and statistics['one-edge rims']
    print(', '.join(f'{count} {kind}' for kind, count in statistics.items()))
