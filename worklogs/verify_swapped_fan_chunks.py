"""Certify the blue-interval version of the fan-archive replacement on real face tables."""
from collections import defaultdict
from random import Random

import regina as R

from fan_archive_chunks import inventory
from fan_archive_compression import Certificate, recone_certificate
from iterated_owner_resets import Carrier, advance, shuffled_pairs
from slit_boundary_tools import extract


def endpoint_corner(tet, u):
    return 2 if tet.vertex(2).index() == u else 3


def link_intervals(tri, active):
    """Read every parameter BB-edge link interval with its incoming face."""
    seen = set()
    rows = []
    for cell in sorted(active):
        t = tri.tetrahedron(cell)
        for incoming in (0, 1):
            if cell in seen or t.adjacentTetrahedron(incoming).index() in active:
                continue
            row, tet, entry = [], t, incoming
            while tet.index() in active:
                i = tet.index()
                assert i not in seen
                seen.add(i)
                row.append((i, entry))
                exit_face = 1-entry
                entry = tet.adjacentGluing(exit_face)[exit_face]
                tet = tet.adjacentTetrahedron(exit_face)
                if tet.index() in active:
                    assert entry in (0, 1)
            rows.append(row)
    assert seen == active, 'Closed unprotected parameter BB-edge link'
    return rows


def unique_minimum(word):
    pending = [word]
    while pending:
        seq = pending.pop()
        if len(seq) < 2:
            continue
        low = min(seq)
        assert seq.count(low) == 1, ('duplicate minimum', seq)
        index = seq.index(low)
        pending.extend([seq[:index], seq[index+1:]])


def verify_forests(tri, archive):
    """Check each original blue-link graph of red directions, counting parallel edges."""
    edges = R.Edge3.edgeNumber
    parent = {}
    def root(v):
        parent.setdefault(v, v)
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    seen_faces = set()
    for i in sorted(archive):
        t = tri.tetrahedron(i)
        for u in (2, 3):
            f = t.triangle(5-u).index()  # Face containing both red corners and u.
            if f in seen_faces:
                continue
            seen_faces.add(f)
            v = t.vertex(u).index()
            r, s = (root((v, t.edge(edges[k][u]).index())) for k in (0, 1))
            assert r != s, 'Cycle in a blue-link red graph'
            parent[r] = s


def validate_intervals(tri, rows, stage):
    for row in rows:
        t, _ = row[0]
        head = tri.tetrahedron(t)
        pair = [head.vertex(c).index() for c in (2, 3)]
        assert pair[0] != pair[1]
        physical = head.edge(R.Edge3.edgeNumber[2][3]).index()
        unique_minimum([stage[i] for i, _ in row])
        for u in pair:
            radial = []
            for i, entry in row:
                tet = tri.tetrahedron(i)
                assert tet.edge(R.Edge3.edgeNumber[2][3]).index() == physical
                corner = endpoint_corner(tet, u)
                assert tet.vertex(corner).index() == u
                ends = [tet.edge(R.Edge3.edgeNumber[k][corner]).index() for k in (1-entry, entry)]
                if radial:
                    assert radial[-1] == ends[0]
                else:
                    radial.append(ends[0])
                radial.append(ends[1])
            assert len(set(radial)) == len(radial), 'Interval doubles back in a blue link'


def swapped_certificate(tri, stage, marked):
    all_cells, old_rows, _, _, _, _ = inventory(tri)
    assert set(stage) == all_cells
    assert len(old_rows) == len(set(stage.values()))
    assert all(len({stage[i] for i in row}) == 1 for row in old_rows.values())
    verify_forests(tri, all_cells)
    whole = link_intervals(tri, all_cells)
    validate_intervals(tri, whole, stage)

    interval_length = {i: len(interval) for interval in whole for i, _ in interval}
    protected = {min(row, key=lambda i: (interval_length[i], i)) for row in old_rows.values()}
    active = all_cells - protected
    rows = link_intervals(tri, active)
    validate_intervals(tri, rows, stage)
    row_of = {i: j for j, row in enumerate(rows) for i, _ in row}
    chunks, chunk_of = [], {}
    dirty = set()
    cut = set()

    def domain(i, u):
        t = tri.tetrahedron(i)
        corner = endpoint_corner(t, u)
        face = 5-corner
        other = t.adjacentTetrahedron(face)
        if other.index() in active:
            return 'row', row_of[other.index()], u
        return 'fixed', other.index(), t.adjacentGluing(face)[corner]

    changes = 0
    for row in rows:
        ids = [i for i, _ in row]
        first = tri.tetrahedron(ids[0])
        blue = [first.vertex(k).index() for k in (2, 3)]
        stops = {0, len(row)}
        for j, i in enumerate(ids):
            if stage[i] in marked:
                stops.update((j, j+1))
        stops = sorted(stops)
        for lo, hi in zip(stops, stops[1:]):
            h = len(chunks)
            chunks.append((ids[lo:hi], blue))
            for i in ids[lo:hi]:
                chunk_of[i] = h
            if lo > 0:
                i, f = row[lo]
                t = tri.tetrahedron(i)
                cut.update(((i, f), (t.adjacentTetrahedron(f).index(), t.adjacentGluing(f)[f])))
        dirty.update((chunk_of[ids[0]], chunk_of[ids[-1]]))
        for l, r in zip(ids, ids[1:]):
            if any(domain(l, u) != domain(r, u) for u in blue):
                changes += 1
                dirty.update((chunk_of[l], chunk_of[r]))

    clean = set(range(len(chunks))) - dirty
    neighbors = defaultdict(list)
    for h in clean:
        ids, blue = chunks[h]
        for u in blue:
            mates = [tri.tetrahedron(i).adjacentTetrahedron(5-endpoint_corner(tri.tetrahedron(i), u)).index()
                     for i in ids]
            clean_mates = {chunk_of[j] for j in mates if j in active and chunk_of[j] in clean}
            if clean_mates:
                assert len(clean_mates) == 1
                k, = clean_mates
                assert len(ids) == len(chunks[k][0]) and set(mates) == set(chunks[k][0])
                neighbors[h].append(k)

    seen, stacks = set(), []
    for h in sorted(clean):
        if h in seen:
            continue
        stack, pending = set(), [h]
        while pending:
            k = pending.pop()
            if k not in stack:
                stack.add(k)
                pending.extend(neighbors[k])
        seen.update(stack)
        assert sum(len(neighbors[k]) for k in stack) == 2*(len(stack)-1)
        stacks.append(stack)
    cells = {i for h in clean for i in chunks[h][0]}
    clean_cut = {(i, f) for i, f in cut if i in cells and tri.tetrahedron(i).adjacentTetrahedron(f).index() in cells}
    original, _ = extract(tri, cells, set())
    opened, _ = extract(tri, cells, clean_cut)
    pieces = opened.triangulateComponents()
    assert len(pieces) == len(stacks) and all(c.isBall() for c in pieces)
    boundary_cells = sum(2*(len(stack)+len(chunks[next(iter(stack))][0])) for stack in stacks)
    assert opened.countBoundaryTriangles() == boundary_cells
    cert = Certificate(cells, clean_cut, [], True, 'blue-interval path joins',
                       original.countBoundaryTriangles(), boundary_cells)
    stats = dict(protected=len(protected), original_intervals=len(whole), residual_intervals=len(rows),
                 longest_interval=max((len(row) for row in whole), default=0),
                 closures_changed=changes, open_chunks=len(clean), clean_cells=len(cells),
                 stacks=len(stacks), largest_stack=max((len(s) for s in stacks), default=0),
                 boundary_after_cuts=boundary_cells)
    return cert, stats


def check(count, seed, limit=None, strict=False, passes=6):
    carrier, stage = Carrier.initial(count), {}
    pairs = shuffled_pairs(count, seed)[:limit]
    for j, (i, k) in enumerate(pairs):
        carrier, _ = advance(carrier, i, k, owner_only=strict)
        # Carry birth stage through the next rebuilding of tetrahedron indices.
        for t in carrier.tri.tetrahedra():
            if t.description() == 'fill-fan':
                t.setDescription(f'swapped-stage|{j}')
    for t in carrier.tri.tetrahedra():
        if t.description().startswith('swapped-stage|'):
            stage[t.index()] = int(t.description().split('|')[1])
            t.setDescription('fill-fan')
    rows = []
    for trial in range(passes):
        rng = Random(trial)
        marked = {j for j in range(len(pairs)) if rng.random() < (trial+1)/(passes+1)}
        cert, stats = swapped_certificate(carrier.tri, stage, marked)
        if cert.archive:
            replacement, kept = recone_certificate(carrier.tri, cert)
            carrier.transport(replacement, lambda t: kept[t.index()]).audit()
        rows.append(dict(stats, marks=sorted(marked)))
    return rows


if __name__ == '__main__':
    import argparse, json
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--owners', type=int, default=32)
    p.add_argument('--seed', type=int, default=1729)
    p.add_argument('--limit', type=int)
    p.add_argument('--strict', action='store_true')
    p.add_argument('--passes', type=int, default=6)
    a = p.parse_args()
    print(json.dumps(check(a.owners, a.seed, a.limit, a.strict, a.passes), indent=2))
