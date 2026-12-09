"""Track A, C, the AC circles, D spokes and parallel time directions in a full pass."""
from collections import defaultdict
from verify_forced_switch_port_order import actual, switch_at
from verify_open_pair_bridge import initial, physical_edge
from verify_opposite_marked_register import mark_opposite
from verify_protected_passive_rails import separate
from verify_refined_passive_bridge import install_pages


def audit(tri, rows):
    corners = actual(tri)

    def vertices(z):
        return {row[names.index(z)] for names, row in zip(rows, corners) if z in names}

    trunks = defaultdict(set)
    data_edges = defaultdict(set)
    time_edges = set()
    for i, names in enumerate(rows):
        if 'A' not in names:
            continue
        if 'C' in names:
            edge = physical_edge(tri, rows, i, 'A', 'C').index()
            trunks[edge].update(z for z in names if z.startswith('D'))
        if 'T+' in names:
            time_edges.add(physical_edge(tri, rows, i, 'A', 'T+').index())
        for z in names:
            if z.startswith('D'):
                data_edges[z].add(physical_edge(tri, rows, i, 'A', z).index())
    assert all(len(v) == 1 for v in data_edges.values())
    assert len(set.union(*map(set, trunks.values()))) == sum(map(len, trunks.values()))
    assert len(vertices('T+')) == 1
    return dict(A=len(vertices('A')), C=len(vertices('C')),
                trunk_sizes=sorted(map(len, trunks.values())),
                data_spokes=len(data_edges), time_degrees=sorted(tri.edge(e).degree()
                                                                 for e in time_edges))


def check():
    widths = [3,7,4,5,11,8,5,9]
    tri, rows, paths = initial(widths)
    tri, rows = install_pages(tri, rows, paths)
    snapshots = [audit(tri, rows)]
    for gap in (1,3,5):
        tri, rows = switch_at(tri, rows, paths, gap, marked=True)
        snapshots.append(audit(tri, rows))
    for gap in (2,4,6):
        tri, rows, _ = mark_opposite(tri, rows, paths, gap, shield=True)
        snapshots.append(audit(tri, rows))
    separate(tri, rows, paths)
    snapshots.append(audit(tri, rows))
    assert [s['A'] for s in snapshots] == [1,2,3,4,3,2,1,1]
    assert all(s['A'] == s['C'] and s['data_spokes'] == 52 for s in snapshots)
    assert [s['trunk_sizes'] for s in snapshots] == [
        [52],[7,45],[5,7,40],[5,7,8,32],[8,12,32],[20,32],[52],[0,23,29]]
    assert snapshots[-1]['time_degrees'] == [3,3,3,3] and tri.isSphere()
    return snapshots


if __name__ == '__main__':
    print(check())
