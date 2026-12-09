"""Audit synchronized fan chunks and their relative ball replacements.

This tests the proposed strip compression on actual tetrahedral face maps.
It does not establish a uniform bound on routing lengths or multiplicities.
Fan cells retain the constructor's corner convention: 0,1 red; 2,3 blue.
"""
from collections import Counter, defaultdict
from random import Random

import regina as R

from fan_archive_compression import Certificate, fan_cells, recone_certificate
from slit_boundary_tools import extract


def inventory(tri):
    archive = fan_cells(tri)
    rows, row_of, edge_of = defaultdict(list), {}, {}
    poles = set()
    for i in sorted(archive):
        tet = tri.tetrahedron(i)
        poles.add(tet.vertex(0).index())
        assert tet.vertex(0) == tet.vertex(1)
        assert len({tet.vertex(j).index() for j in (0, 2, 3)}) == 3
        row = tet.edge(R.Edge3.edgeNumber[0][1]).index()
        edge = tet.edge(R.Edge3.edgeNumber[2][3]).index()
        rows[row].append(i)
        row_of[i], edge_of[i] = row, edge
        for face in (2, 3):
            other, gl = tet.adjacentTetrahedron(face), tet.adjacentGluing(face)
            assert other.index() in archive and gl[0] == 0 and gl[1] == 1
    assert len(poles) <= 1
    for cells in rows.values():
        for red in (0, 1):
            rim = {tri.tetrahedron(i).edge(R.Edge3.edgeNumber[red][2]).index()
                   for i in cells}
            assert len(rim) == len(cells), 'A row end has a nonsimple rim'
    multiplicities = [Counter(edge_of[i] for i in cells) for cells in rows.values()]
    maximum, total = defaultdict(int), Counter(edge_of.values())
    for e in total:
        assert any(emb.simplex().index() not in archive for emb in tri.edge(e).embeddings())
    for counts in multiplicities:
        for e, value in counts.items():
            maximum[e] = max(maximum[e], value)
    return archive, rows, row_of, edge_of, maximum, total


def chunk_certificate(tri, marked_edges, conservative=True):
    """Use closure-dirty chunks for the theorem, or audit a weaker heuristic.

    The optional weaker rule can fail the product assertions; a successful run
    is still an explicit ball certificate, with no claimed uniform search bound.
    """
    archive, rows, row_of, edge_of, maximum, total = inventory(tri)
    marked_edges = set(marked_edges)
    cut = set()
    for i in sorted(archive):
        if edge_of[i] not in marked_edges:
            continue
        tet = tri.tetrahedron(i)
        for f in (2, 3):
            other, gl = tet.adjacentTetrahedron(f), tet.adjacentGluing(f)
            cut.update(((i, f), (other.index(), gl[f])))

    chunks, chunk_of = [], {}
    for initial in sorted(archive):
        if initial in chunk_of:
            continue
        component, stack = set(), [initial]
        while stack:
            i = stack.pop()
            if i in component:
                continue
            component.add(i)
            tet = tri.tetrahedron(i)
            for f in (2, 3):
                if (i, f) not in cut:
                    stack.append(tet.adjacentTetrahedron(f).index())
        ci = len(chunks)
        chunks.append(component)
        for i in component:
            chunk_of[i] = ci

    def domain(i, face):
        tet = tri.tetrahedron(i)
        other, gl = tet.adjacentTetrahedron(face), tet.adjacentGluing(face)
        corner = gl[1-face]
        if other.index() in archive:
            assert corner in (0, 1)
            return 'fan', row_of[other.index()], corner
        return 'hard', other.index(), corner

    dirty, changes = set(), 0
    for ci, chunk in enumerate(chunks):
        if not any((i, f) in cut for i in chunk for f in (2, 3)):
            dirty.add(ci)  # Keep an entire unmarked cyclic row.
        for i in chunk:
            tet = tri.tetrahedron(i)
            # Across face 2, each oriented row junction is examined once.
            other = tet.adjacentTetrahedron(2).index()
            changed = any(domain(i, f) != domain(other, f) for f in (0, 1))
            changes += int(changed)
            if changed:
                if conservative:
                    dirty.add(ci)
                    dirty.add(chunk_of[other])
                elif (i, 2) not in cut:
                    dirty.add(ci)

    clean = set(range(len(chunks))) - dirty
    neighbors = defaultdict(list)
    for ci in clean:
        for face in (0, 1):
            mates = set()
            for i in chunks[ci]:
                other = tri.tetrahedron(i).adjacentTetrahedron(face)
                mates.add(chunk_of[other.index()] if other.index() in archive else None)
            # A clean bank can meet several dirty chunks. If it meets a clean
            # one, synchronization requires a bijective whole-chunk pairing.
            clean_mates = mates & clean
            if clean_mates:
                assert len(mates) == 1 and len(clean_mates) == 1
                cj, = clean_mates
                assert len(chunks[ci]) == len(chunks[cj])
                images = {tri.tetrahedron(i).adjacentTetrahedron(face).index()
                          for i in chunks[ci]}
                assert images == chunks[cj]
                neighbors[ci].append(cj)

    stacks, seen = [], set()
    for initial in sorted(clean):
        if initial in seen:
            continue
        component, pending = set(), [initial]
        while pending:
            ci = pending.pop()
            if ci in component:
                continue
            component.add(ci)
            pending.extend(neighbors[ci])
        seen.update(component)
        assert sum(len(neighbors[c]) for c in component) == 2 * (len(component) - 1)
        assert len({len(chunks[c]) for c in component}) == 1
        stacks.append(component)

    kept_dirty = {i for ci in dirty for i in chunks[ci]}
    clean_cells = archive - kept_dirty
    clean_cut = {(i, f) for i, f in cut if i in clean_cells
                 and tri.tetrahedron(i).adjacentTetrahedron(f).index() in clean_cells}
    before, _ = extract(tri, clean_cells, set())
    after, _ = extract(tri, clean_cells, clean_cut)
    pieces = after.triangulateComponents()
    assert len(pieces) == len(stacks)
    assert all(piece.isBall() for piece in pieces)
    expected_boundary = sum(2 * len(chunks[next(iter(s))]) + 2 * len(s) for s in stacks)
    assert after.countBoundaryTriangles() == expected_boundary
    all_piece, _ = extract(tri, archive, set())
    boundary_faces = all_piece.countBoundaryTriangles()
    assert expected_boundary <= boundary_faces + 2 * len(kept_dirty) + 2 * len(clean)
    cert = Certificate(clean_cells, clean_cut, [], True, 'clean product stacks are balls',
                       before.countBoundaryTriangles(), after.countBoundaryTriangles())
    stats = {'rows': len(rows), 'fan_cells': len(archive), 'physical_blue_edges': len(total),
             'max_multiplicity': max(maximum.values(), default=0),
             'weighted_length': sum(total[e] * maximum[e] for e in total),
             'bank_change_points': changes, 'marked_edges': len(marked_edges),
             'conservative': conservative,
             'marked_occurrences': sum(total[e] for e in marked_edges),
             'dirty_cells': len(kept_dirty), 'clean_chunks': len(clean),
             'stacks': len(stacks), 'replacement_cells': expected_boundary,
             'archive_boundary': boundary_faces}
    return cert, stats


def sampled_certificate(tri, scale, seed=0, weighted=False, conservative=True):
    if scale <= 0:
        raise ValueError('The sampling scale must be positive')
    archive, rows, row_of, edge_of, maximum, total = inventory(tri)
    rng = Random(seed)
    selected = {e for e in sorted(total)
                if rng.random() < min(1, (maximum[e] if weighted else 1) / scale)}
    return chunk_certificate(tri, selected, conservative)


def check_schedule(count=20, seed=1729, samples=12, conservative=True):
    from iterated_owner_resets import Carrier, advance
    order = list(range(count))
    Random(seed).shuffle(order)
    carrier = Carrier.initial(count)
    for pair in zip(order[::2], order[1::2]):
        carrier, _ = advance(carrier, *pair)
    results = []
    for trial in range(samples):
        cert, stats = sampled_certificate(carrier.tri, 3, trial,
                                          weighted=bool(trial % 2),
                                          conservative=conservative)
        if cert.archive:
            result, kept = recone_certificate(carrier.tri, cert)
            carrier.transport(result, lambda t: kept[t.index()]).audit()
        results.append(stats)
    return results


if __name__ == '__main__':
    import json
    print(json.dumps(check_schedule(), indent=2))
