"""Finite, verifiable short-disk certificates for a filling archive.

This is a heuristic certificate search, not a bound on its success or cost.
Only embedded proper disks of one or two existing triangles are considered.
Every resulting component is recognized as a ball before any reconing.
"""
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations

from slit_boundary_tools import extract, boundary, sphere_boundary, reassemble


@dataclass
class Certificate:
    archive: set
    cut: set
    steps: list
    complete: bool
    reason: str
    original_boundary: int
    final_boundary: int

    @property
    def face_pairs(self):
        return len(self.cut) // 2


def fan_cells(tri):
    return {t.index() for t in tri.tetrahedra() if t.description() == 'fill-fan'}


def short_disk_certificate(old, archive=None, initial_cut=()):
    """Greedily cut proper triangular or quadrilateral disks.

    Cuts are recorded in ORIGINAL tetrahedron/facet addresses. Nonseparating
    disks take priority. A failed search leaves an honest partial certificate.
    """
    archive = fan_cells(old) if archive is None else set(archive)
    cut, steps = set(initial_cut), []
    for oi, facet in cut:
        assert oi in archive
        tet = old.tetrahedron(oi)
        mate, gl = tet.adjacentTetrahedron(facet), tet.adjacentGluing(facet)
        assert mate is not None and mate.index() in archive
        assert (mate.index(), gl[facet]) in cut
    block, _ = extract(old, archive, set())
    initial_boundary = block.countBoundaryTriangles()
    while True:
        block, cells = extract(old, archive, cut)
        if not block.isValid():
            complete, reason = False, 'archive has invalid vertex or edge links'
            break
        pieces = block.triangulateComponents()
        bad = {i for i, c in enumerate(pieces) if not c.isBall()}
        if not bad:
            complete, reason = True, 'all components are balls'
            break
        back = {t.index(): i for i, t in cells.items()}
        faces = {f.index(): f for f in block.triangles()
                 if not f.isBoundary() and f.component().index() in bad}
        choices = []

        def consider(ids):
            more = set()
            for fid in ids:
                emb = faces[fid].embedding(0)
                oi, facet = back[emb.simplex().index()], emb.face()
                ot = old.tetrahedron(oi)
                mate, gl = ot.adjacentTetrahedron(facet), ot.adjacentGluing(facet)
                more.update(((oi, facet), (mate.index(), gl[facet])))
            trial, _ = extract(old, archive, cut | more)
            if trial.isValid():
                score = (trial.countComponents(), trial.homology().rank(), len(ids), ids)
                choices.append((score, more))

        for fid, face in faces.items():
            if (len({face.vertex(j).index() for j in range(3)}) == 3
                    and all(face.edge(j).isBoundary() for j in range(3))):
                consider((fid,))

        # A nonseparating single triangle is already a cheapest useful disk.
        if not any(score[0] == block.countComponents() for score, _ in choices):
            incident = defaultdict(set)
            for fid, face in faces.items():
                for j in range(3):
                    incident[face.edge(j).index()].add(fid)
            for ei, ids in incident.items():
                if block.edge(ei).isBoundary():
                    continue
                for ai, bi in combinations(sorted(ids), 2):
                    a, b = faces[ai], faces[bi]
                    ae = {a.edge(j).index() for j in range(3)}
                    be = {b.edge(j).index() for j in range(3)}
                    if ae & be != {ei}:
                        continue
                    if not all(block.edge(e).isBoundary() for e in (ae | be) - {ei}):
                        continue
                    vertices = {a.vertex(j).index() for j in range(3)}
                    vertices.update(b.vertex(j).index() for j in range(3))
                    if len(vertices) == 4:
                        consider((ai, bi))
        if not choices:
            complete, reason = False, 'no proper disk of at most two existing triangles'
            break
        score, more = min(choices, key=lambda row: row[0])
        cut.update(more)
        steps.append({'faces': sorted(more), 'components': score[0],
                      'homology_rank': score[1], 'disk_triangles': score[2]})

    return Certificate(archive, cut, steps, complete, reason, initial_boundary,
                       block.countBoundaryTriangles())


def recone_certificate(old, certificate):
    """Replace certified balls, retaining all exterior maps and cut pairings."""
    if not certificate.complete:
        raise ValueError(certificate.reason)
    piece, mapping = extract(old, certificate.archive, certificate.cut)
    assert all(c.isBall() for c in piece.triangulateComponents())
    labels = {t.index(): [str(t.vertex(k).index()) for k in range(4)]
              for t in old.tetrahedra()}
    faces, edges, rails = boundary(piece, mapping, labels)
    assert not rails
    surface = sphere_boundary(faces, edges, rails, 0)
    assert all(c.eulerChar() == 2 for c in surface.triangulateComponents())
    result, kept, cones = reassemble(old, mapping, faces, surface)
    for oi, tet in kept.items():
        tet.setDescription(old.tetrahedron(oi).description())
    for tet in cones:
        tet.setDescription('reconed-archive')
    assert result.isValid() and result.isClosed() and result.isOrientable()
    assert len(cones) == certificate.original_boundary + 2 * certificate.face_pairs
    assert result.size() == old.size() - len(certificate.archive) + len(cones)

    # Check the full exterior equivalence relations, not only sphere topology.
    for dimension, corners in ((0, 4), (1, 6)):
        forward, backward = defaultdict(set), defaultdict(set)
        for oi, new_tet in kept.items():
            old_tet = old.tetrahedron(oi)
            for j in range(corners):
                before = (old_tet.vertex(j) if dimension == 0 else old_tet.edge(j)).index()
                after = (new_tet.vertex(j) if dimension == 0 else new_tet.edge(j)).index()
                forward[before].add(after)
                backward[after].add(before)
        assert all(len(s) == 1 for s in forward.values())
        assert all(len(s) == 1 for s in backward.values())
    return result, kept


def check_ten_pair_certificate():
    from iterated_owner_resets import Carrier, advance
    schedule = [(0, 13), (2, 16), (5, 18), (1, 14), (3, 15),
                (6, 17), (4, 12), (7, 19), (8, 10), (9, 11)]
    carrier, lengths = Carrier.initial(20), []
    for pair in schedule:
        carrier, cycle = advance(carrier, *pair)
        lengths.append(len(cycle))
    cert = short_disk_certificate(carrier.tri)
    assert cert.complete, cert.reason
    replacement, kept = recone_certificate(carrier.tri, cert)
    transported = carrier.transport(replacement, lambda t: kept[t.index()])
    transported.audit()
    return {'pairs': schedule, 'fan_lengths': lengths,
            'archive_tetrahedra': len(cert.archive), 'boundary': cert.original_boundary,
            'face_pair_cuts': cert.face_pairs, 'disks': cert.steps,
            'old_tetrahedra': carrier.tri.size(), 'new_tetrahedra': replacement.size()}


if __name__ == '__main__':
    import json
    print(json.dumps(check_ten_pair_certificate(), indent=2))
