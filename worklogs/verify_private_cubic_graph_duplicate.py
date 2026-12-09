"""Copy every trivalent red graph vertex, then every red edge, into guarded private cells."""
import regina as R
from verify_guarded_matching_chord_export import chord_sphere
from verify_doubled_fan_pair_merger import replace_patch, labels_after_identifications, edge_inventory


def duplicate(pairs):
    tri,cells,roles=chord_sphere(pairs,guard=False)
    n=2*len(pairs)
    targets=[(f'u{i}', f'u{(i+1)%n}') for i in range(n)]
    targets.extend((x,y) for _,_,_,_,x,y in roles)
    assert len({frozenset(t) for t in targets})==len(targets)
    initial=tri.size()
    for d,a,b,e,x,y in roles:
        for u,mate,hub in ((x,y,d),(y,x,e)):
            j=int(u[1:]);ne=[f'u{(j-1)%n}',f'u{(j+1)%n}']
            patch=[i for i,c in enumerate(cells) if u in c and hub in c and (a in c or b in c)]
            assert len(patch)==4
            sock='s'+u
            # The four base triangles have the third common tip hub,
            # and their opposite sides form the simple L-to-R path.
            steps=[]
            for i in patch:
                steps.append([v for v in cells[i] if v not in (u,hub)])
            neighbours={}
            for p,q in steps:
                neighbours.setdefault(p,[]).append(q)
                neighbours.setdefault(q,[]).append(p)
            assert set(v for v,ns in neighbours.items() if len(ns)==1)==set(ne)
            path=[ne[0]]
            while path[-1]!=ne[1]:
                vec=[v for v in neighbours[path[-1]] if len(path)==1 or v!=path[-2]]
                nxt,=vec;path.append(nxt)
            assert len(path)==5 and path[2]==mate and set(path[1::2])=={a,b}
            boundary=[hub]+path
            repl=[[sock,hub,p,q] for p,q in steps]
            repl += [[u,sock,p,q] for p,q in zip(boundary,boundary[1:]+boundary[:1])]
            tri,cells,_=replace_patch(tri,cells,patch,repl)

    def page(u,v,h):
        faces=set()
        for i,c in enumerate(cells):
            if {u,v,h}<=set(c):
                f=next(j for j,w in enumerate(c) if w not in (u,v,h))
                faces.add(tri.tetrahedron(i).triangle(f).index())
        only,=faces
        return tri.triangle(only)

    for j,(u,v) in enumerate(targets):
        su,sv='s'+u,'s'+v
        f,h=page(u,v,su),page(u,v,sv)
        ed,=edge_inventory(tri,cells,u,v);ax=tri.edge(ed)
        fi,=[p for p in range(3) if f.edge(p)==ax]
        hi,=[p for p in range(3) if h.edge(p)==ax]
        before=tri.size()
        assert tri.zeroTwoMove(f,fi,h,hi)
        lab,members=labels_after_identifications(tri,cells)
        assert len(set(members.values()))==len(members)
        rev={val:key for key,val in members.items()}
        cells.extend([[rev[vv] for vv in row] for row in lab[before:]])
        ew,=edge_inventory(tri,cells,su,sv)
        assert tri.edge(ew).degree()==2
        ix=before;original=cells[ix];z=f'private.{j}'
        guard=[[z]+[w for l,w in enumerate(original) if l!=k] for k in range(4)]
        tri,cells,_=replace_patch(tri,cells,[ix],guard)
    assert tri.size()==initial+6*n+5*len(targets) and tri.isSphere()

    def verify_protection():
        _,members=labels_after_identifications(tri,cells)
        assert len({members['su'+str(i)] for i in range(n)})==n
        for j,(u,v) in enumerate(targets):
            su,sv='s'+u,'s'+v;z=f'private.{j}'
            witnesses=[(i,c) for i,c in enumerate(cells) if {su,sv,z}<=set(c)]
            assert len(witnesses)==2 and all(sum(w.startswith('u') for w in c)==1 for _,c in witnesses)
            assert all(not any(w.startswith(('d','r')) for w in c) for _,c in witnesses)
            found={tri.tetrahedron(i).edge(R.Edge3.edgeNumber[c.index(su)][c.index(sv)]).index()
                   for i,c in witnesses}
            assert len(found)==1
    verify_protection()
    return tri,cells,targets


if __name__=='__main__':
    tri,_,targets=duplicate([(0,5),(1,7),(2,4),(3,6)])
    print(dict(tetrahedra=tri.size(),source_cycle=8,private_edges=len(targets)))
