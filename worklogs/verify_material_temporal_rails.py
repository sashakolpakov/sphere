"""Materialize the actual temporal closure graph, retaining ports on its physical AC rails."""
from verify_doubled_fan_pair_merger import replace_patch
from verify_dummy_chain_disk import star_edge
from verify_forced_switch_port_order import exact
from verify_open_pair_bridge import physical_edge
from verify_open_passive_tail import check


def material_tree():
    mesh, rows, tree_edges = check(return_chart=True)
    initial_size = mesh.size()
    ids = sorted(set.union(*(set(edge) for edge in tree_edges)))
    reps = {rail: mesh.edge(rail).embedding(0).simplex().index() for rail in ids}
    costs = [mesh.edge(rail).degree() for rail in ids]
    names = {rail: 'time.'+str(rail) for rail in ids}
    for rail in ids:
        rep = reps.pop(rail)
        axis = physical_edge(mesh,rows,rep,'A','C')
        support = {emb.simplex().index() for emb in axis.embeddings()}
        keep = {old: new for new, old in enumerate(i for i in range(mesh.size()) if i not in support)}
        reps = {key: keep[value] for key, value in reps.items()}
        mesh, rows = star_edge(mesh,rows,axis)
        for row in rows:
            if 'green' in row:
                row[row.index('green')] = names[rail]
    assert mesh.size() == initial_size+sum(costs)
    branches=[]
    for pair, tips in zip(tree_edges, [('x1','s11.1'),('s3.1','x0'),('x1','s9.3'),('s9.3','s11.1')]):
        a,b = sorted(names[v] for v in pair)
        x,y = ('H'+s for s in tips)
        first,second = (exact(rows,('A',t,x,y)) for t in (a,b))
        facet = rows[first].index(a)
        assert mesh.tetrahedron(first).adjacentTetrahedron(facet).index() == second
        mesh,rows,_ = replace_patch(mesh,rows,[first,second],
                                     [[a,b,'A',x],[a,b,'A',y],[a,b,x,y]])
        branches.append((a,b,x,y))
    pole_ids=set()
    time_ids={}
    for a,b,x,y in branches:
        i = exact(rows,('A',a,b,x))
        j = exact(rows,('A',a,b,y))
        edge = physical_edge(mesh,rows,i,a,b)
        assert edge == physical_edge(mesh,rows,j,a,b) and edge.degree() == 3
        assert mesh.tetrahedron(i).adjacentTetrahedron(rows[i].index(x)).index() == j
        pole_ids.add(mesh.tetrahedron(i).vertex(rows[i].index('A')).index())
        for t in (a,b):
            index=mesh.tetrahedron(i).vertex(rows[i].index(t)).index()
            assert time_ids.setdefault(t,index) == index
            back=exact(rows,('C',t,x,y))
            for tet,witness in ((i,x),(j,y)):
                assert physical_edge(mesh,rows,tet,t,witness) == physical_edge(mesh,rows,back,t,witness)
    assert len(pole_ids)==1 and len(set(time_ids.values()))==len(ids)
    assert mesh.isSphere() and mesh.size() == initial_size + sum(costs)+len(tree_edges)
    return dict(initial=initial_size, degrees=costs, temporal_edges=len(branches), final=mesh.size())


if __name__=='__main__':
    print(material_tree())
