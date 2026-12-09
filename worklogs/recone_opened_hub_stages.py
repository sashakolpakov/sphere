"""Recone the actual slit stages of a completed, unrefunded one-sided hub archive."""
from collections import Counter, defaultdict
from random import Random
import regina as R
from fan_archive_compression import Certificate, recone_certificate
from iterated_owner_resets import Carrier, vertex
from one_sided_hub_refunds import write
from slit_boundary_tools import extract


def inspect_stages(count=10, seed=23):
    carrier = Carrier.initial(2*count)
    order = list(range(count, 2*count))
    Random(seed).shuffle(order)
    tree, lengths = set(), []
    for i, target in enumerate(order):
        carrier, tree, length, _, _ = write(carrier, tree, i, target,
                                            list(range(i+1, count)), order[i+1:])
        lengths.append(length)
    tri = carrier.tri
    tags = {t.index(): tuple(map(int, t.description().split('|')[1:]))
            for t in tri.tetrahedra() if t.description().startswith('one-side|')}
    cells = set(tags)
    cut, boundary = set(), []
    opened = Counter()
    for i in sorted(cells):
        stage, bank, near, _ = tags[i]
        t = tri.tetrahedron(i)
        for f in range(4):
            other = t.adjacentTetrahedron(f).index()
            other_tag = tags.get(other)
            if other_tag is not None and other_tag[0] == stage:
                continue
            if other_tag is not None:
                cut.add((i, f))
            if f in (2, 3):
                assert bank != near
                opened[stage] += 1
            else:
                assert f == 1-bank
            boundary.append((i, f))
    assert all(v % 2 == 0 for v in opened.values())
    old, _ = extract(tri, cells, set())
    pieces, _ = extract(tri, cells, cut)
    parts = pieces.triangulateComponents()
    assert len(parts) == count and all(p.isBall() for p in parts)
    assert len(boundary) == pieces.countBoundaryTriangles() == 2*sum(lengths)+sum(opened.values())
    cert = Certificate(cells, cut, [], True, 'slit-stage cones',
                       old.countBoundaryTriangles(), len(boundary))
    new, kept = recone_certificate(tri, cert)
    # The temporary routing hubs are no longer used. Every matching record is transported.
    carrier.hubs = []
    carried = carrier.transport(new, lambda t: kept[t.index()])
    carried.audit()
    red = {vertex(carried.v)}
    active, caps, fixed_blue = set(), set(), set()
    for j, (_, f) in enumerate(boundary):
        t = new.tetrahedron(len(kept)+j)
        red.add(t.vertex(0).index())
        (caps if f >= 2 else active).add(t.index())
    assert len(red) == count+1
    all_active_labels = set()
    core_labels = defaultdict(Counter)
    for t in new.tetrahedra():
        rc = [j for j in range(4) if t.vertex(j).index() in red]
        bc = [j for j in range(4) if j not in rc]
        if t.index() in active:
            assert len(rc) == len(bc) == 2
            core = t.edge(R.Edge3.edgeNumber[rc[0]][rc[1]]).index()
            blue = t.edge(R.Edge3.edgeNumber[bc[0]][bc[1]]).index()
            core_labels[core][blue] += 1
            all_active_labels.add(blue)
        else:
            for a in bc:
                for b in bc:
                    if a < b:
                        fixed_blue.add(t.edge(R.Edge3.edgeNumber[a][b]).index())
    assert all_active_labels <= fixed_blue
    multiplicity = max(max(row.values()) for row in core_labels.values())
    assert multiplicity <= 4
    return dict(births=count, original_sectors=sum(lengths),
                opened_spokes=sum(opened.values())//2, parameter_balls=len(parts),
                active_mixed_cells=len(active), retained_caps=len(caps),
                active_red_cores=len(core_labels), max_core_label_use=multiplicity)


if __name__ == '__main__':
    print(inspect_stages())
