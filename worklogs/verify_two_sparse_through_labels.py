"""Read the two independently ordered banks from integral links with the through paths."""

from collections import defaultdict

from verify_green_gap_limb_linking import boundary_vertices, is_closed, linking_cochain, signed_edge
from verify_paired_hole_closed_meridian_exchange import edge_ref
from verify_sparse_rear_hub_reset import mark_vertices
from verify_two_sparse_private_handle_exchanges import first_detached, second_detached, second_fold


def read_throughs(mesh, rows, bank_pairs, path_tables):
    def row(family, i):
        return mesh.tetrahedron(rows[f'{family} {i}'])

    paths = [[edge_ref((mesh.tetrahedron(i),a,b)) for i,a,b in refs] for refs in path_tables]
    trails = [mark_vertices(p) for p in paths]
    cuffs = [
        [signed_edge(row(side,j),2,3) for j in range(red+1,red+5)]
        for red,_ in bank_pairs for side in ('front','rear')
    ]
    cuff_walks = [boundary_vertices(mesh, edges) for edges in cuffs]
    assert all(is_closed(walk) for walk in cuff_walks)
    cc = [{v for pair in walk for v in pair} for walk in cuff_walks]
    assert all(len(c) == 4 for c in cc)
    assert sum(map(len,cc)) == len(set.union(*cc))

    # Identify each cuff from its true public station, without using its partner.
    for i,(red,green) in enumerate(bank_pairs):
        for column,station,expected_degree in (
            (2*i+1,row('mount',red-1).vertex(3),11),
            (2*i,row('front',green).vertex(2),7),
        ):
            hits = []
            for e in mesh.edges():
                endpoints = {e.vertex(k).index() for k in (0,1)}
                if station.index() in endpoints:
                    hits.extend((j,e.degree()) for j,cuff in enumerate(cc) if endpoints & cuff)
            assert hits == [(column,expected_degree)]

    front = row('front',bank_pairs[-1][1]+1)
    apex = front.adjacentTetrahedron(1).vertex(front.adjacentGluing(1)[1]).index()
    avoid = {
        mesh.tetrahedron(i).vertex(k).index() for label,i in rows.items()
        if label.startswith(('front ','rear ','mount ')) for k in range(4)
    } | set.union(*(set(p) for p in trails))
    graph = defaultdict(list)
    for e in mesh.edges():
        u,v = [e.vertex(k).index() for k in (0,1)]
        graph[u].append((v,(e.index(),1)))
        graph[v].append((u,(e.index(),-1)))

    def exterior(end):
        options = [(a,b) for u,a in graph[end] if u not in avoid
                   for v,b in graph[u] if v == apex]
        assert options
        return min(options)

    returns = []
    answer = []
    for p,trail in zip(paths,trails,strict=True):
        signed = [(e.index(), 1 if e.vertex(0).index()==v else -1) for e,v in zip(p,trail)]
        a,b = exterior(trail[0]), exterior(trail[-1])
        measure = signed + list(b) + [(i,-s) for i,s in reversed(a)]
        walk = boundary_vertices(mesh, measure)
        assert is_closed(walk)
        occupied = {v for pair in walk for v in pair}
        assert len(occupied) == len(walk) and occupied.isdisjoint(set.union(*cc))
        returns.append(occupied)
        q = linking_cochain(mesh, measure)
        answer.append(tuple(int(sum(s*q.get(i,0) for i,s in cuff)) for cuff in cuffs))
    for i,c in enumerate(returns):
        assert all(c & d == {apex} for d in returns[:i])
    return answer


def check(n,green1,red2,green2):
    mesh, rows, strand, corners = first_detached(n,green1,red2)
    parts, carry, _ = second_fold(mesh,rows,strand,corners,red2,green2)
    result, rows, old, new, dormant = second_detached(
        n,green2,red2,{*range(1,7),green1-1,green1},parts,carry,
    )
    matrix = read_throughs(result,rows,[(1,green1),(red2,green2)],[old,new])
    assert [tuple(map(abs,line)) for line in matrix] == [(1,1,0,0),(0,0,1,1)]
    return result.size(), matrix


if __name__ == '__main__':
    for data in ((36,23,10,30),(36,30,10,23),(48,17,23,37)):
        print(*data,*check(*data),flush=True)
