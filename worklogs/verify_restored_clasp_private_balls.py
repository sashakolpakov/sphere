"""Check native private chambers and push the measuring germs off the closed live-edge star."""

from verify_collapsed_clasp_gate import gate
from verify_green_gap_limb_linking import boundary_vertices, is_closed, linking_cochain, signed_edge
from verify_local_meridian_fan_edits import R


def subcomplex(mesh, selected):
    part = R.Triangulation3()
    copies = {i:part.newTetrahedron() for i in sorted(selected)}
    for i,cell in copies.items():
        source = mesh.tetrahedron(i)
        for k in range(4):
            j = source.adjacentTetrahedron(k).index()
            p = source.adjacentGluing(k)
            if j in copies and (i,k)<(j,p[k]):
                cell.join(k,copies[j],p)
    supports = {}
    for name,n in (('vertex',4),('edge',6),('triangle',4)):
        pairs = {(getattr(t,name)(k).index(),getattr(mesh.tetrahedron(i),name)(k).index())
                 for i,t in copies.items() for k in range(n)}
        assert len(pairs)==len({a for a,_ in pairs})==len({b for _,b in pairs})
        supports[name] = {b for _,b in pairs}
    assert part.isValid() and part.isBall()
    return part,copies,supports


def halves(mesh,ring,w,m):
    i, = [i for i,(a,b) in enumerate(boundary_vertices(mesh,ring)) if a==w]
    ring = ring[i:]+ring[:i]
    j, = [j for j,(a,b) in enumerate(boundary_vertices(mesh,ring)) if a==m]
    return ring[:j],ring[j:]


def slide_germs(mesh,rings,m,w):
    """Move one copy of each distinct measured M germ through its own non-w 1–4 cell."""
    old_measurements = [list(boundary_vertices(mesh,line)) for line in rings]
    pending = {i for line,pairs in zip(rings,old_measurements,strict=True)
               for (i,s),(a,b) in zip(line,pairs,strict=True) if m in (a,b)}
    used = set()
    poses = []
    for index in sorted(pending):
        edge = mesh.edge(index)
        assert edge.degree()==4
        choices = []
        for emb in edge.embeddings():
            te = emb.tetrahedron()
            corners = {te.vertex(j).index() for j in range(4)}
            if te.index() not in used and len(corners)==4 and w not in corners:
                a,b = emb.vertices()[0],emb.vertices()[1]
                if te.vertex(a).index()!=m:a,b=b,a
                choices.append((te.index(),a,b))
        assert len(choices)==2
        k,a,b=min(choices)
        used.add(k)
        poses.append((index,mesh.tetrahedron(k),a,b))
    # Old edge occurrences outside all stellar cells persist with corner numbering.
    def keep(index,sign):
        ep = next(ep for ep in mesh.edge(index).embeddings() if ep.tetrahedron().index() not in used)
        p=ep.vertices()
        return ep.tetrahedron(),p[int(sign<0)],p[int(sign>0)]
    before = {(i,s):keep(i,s) for line in rings for i,s in line}
    moved = {}
    for i,te,a,b in poses:
        side = te.adjacentTetrahedron(a)
        perm = te.adjacentGluing(a)
        source,witness,omit=side,perm[b],perm[a]
        assert mesh.pachner(te)
        inner = source.adjacentTetrahedron(omit)
        gl = source.adjacentGluing(omit)
        fresh = inner.vertex(gl[omit]).index()
        old,lo,hi=before[i,1] if (i,1) in before else before[i,-1]
        old_edge=old.edge(R.Edge3.edgeNumber[lo][hi])
        end=source.vertex(witness).index()
        m_now,=[old_edge.vertex(j).index() for j in (0,1) if old_edge.vertex(j).index()!=end]
        refs=[]
        for u,v in ((m_now,fresh),(fresh,end)):
            for t in mesh.tetrahedra():
                ids=[t.vertex(k).index() for k in range(4)]
                if u in ids and v in ids:
                    refs.append((t,ids.index(u),ids.index(v)));break
        assert len(refs)==2
        moved[i]=refs

    out=[]
    for line,pairs in zip(rings,old_measurements,strict=True):
        expanded=[]
        for (i,s),(u,v) in zip(line,pairs,strict=True):
            if i not in moved:expanded.append(signed_edge(*before[i,s]));continue
            refs=moved[i]
            if u!=m:refs=[(t,b,a) for t,a,b in refs[::-1]]
            expanded.extend(signed_edge(*rec) for rec in refs)
        nodes=boundary_vertices(mesh,expanded)
        assert is_closed(nodes) and len({a for a,b in nodes})==len(nodes)
        out.append(expanded)
    return out,moved


def check():
    mesh,rings,p,rows,big,small=gate(return_chart=True)
    w,m=p['w'],p['m']
    axis,=[e for e in mesh.edges() if {e.vertex(k).index() for k in range(2)}=={w,m}]
    for selected,size in ((big,360),(small,78)):
        part,copies,supports=subcomplex(mesh,selected)
        em=next(ep for ep in axis.embeddings() if ep.tetrahedron().index() in selected)
        assert copies[em.tetrahedron().index()].edge(em.edge()).isBoundary()
        for green in rings[1:]:
            spatial,variable=halves(mesh,green,w,m)
            assert len(spatial)==66 and len(variable) in (11,14)
            assert sum(i in supports['edge'] for i,s in spatial)==(63 if size==360 else 0)
            assert sum(i in supports['edge'] for i,s in variable)==(0 if size==360 else len(variable))
    old_size=mesh.size()
    # Keep the physical rear/mount vertices by a tetrahedron avoiding every chosen subdivision.
    witness=mesh.tetrahedron(rows['mount 0'])
    after,moved=slide_germs(mesh,rings,m,w)
    w,m=witness.vertex(1).index(),witness.vertex(0).index()
    assert mesh.size()==old_size+6 and len(moved)==2
    assert mesh.isValid() and mesh.isSphere()
    reach={e.index() for e in mesh.edges() if any(e.vertex(k).index()==m for k in (0,1)) and
           any(w in {ep.tetrahedron().vertex(j).index() for j in range(4)} for ep in e.embeddings())}
    for line in after[1:]:
        for (i,s),(u,v) in zip(line,boundary_vertices(mesh,line),strict=True):
            if m in (u,v):assert i not in reach
    cochain=linking_cochain(mesh,after[0])
    readings=[int(sum(s*cochain.get(i,0) for i,s in line)) for line in after[1:]]
    assert sorted(map(abs,readings))==[0,1]
    return [len(big),len(small)],len(moved),readings


def all_chambers():
    from verify_collapsed_clasp_gate import tag_gate_chambers
    from verify_repeated_registered_rear_clasps import repeated_clasps
    mesh,p,rows,rings,_,_,expected=repeated_clasps(
        52,(1,10,19),(38,45,32),detach_mount=False,tag_chambers=tag_gate_chambers,
    )
    m,w=p['m'],p['w']
    axis,=[e for e in mesh.edges() if {e.vertex(k).index() for k in (0,1)}=={m,w}]
    stocks=[]
    for i in range(3):
        fixed,red0=halves(mesh,rings[3*i+1],w,m)
        other,red1=halves(mesh,rings[3*i+2],w,m)
        assert fixed==other and (len(fixed),len(red0),len(red1))==(66,11,14)
        stocks.append((fixed,red0,red1))
    earlier_cells=set()
    for j in range(3):
        cells={v for k,v in rows.items() if k.startswith(f'chamber {j} 1 ')}
        assert len(cells)==78 and cells.isdisjoint(earlier_cells)
        earlier_cells.update(cells)
        ball,images,table=subcomplex(mesh,cells)
        ep=next(x for x in axis.embeddings() if x.tetrahedron().index() in cells)
        assert images[ep.tetrahedron().index()].edge(ep.edge()).isBoundary()
        for i,(green,r0,r1) in enumerate(stocks):
            assert all(e not in table['edge'] for e,s in green)
            for curve in (r0,r1):
                assert all((e in table['edge'])==(i==j) for e,s in curve)
        assert {v for i,(curve,_,_) in enumerate(stocks) for edge,s in curve
                for v in (mesh.edge(edge).vertex(0).index(),mesh.edge(edge).vertex(1).index())} & table['vertex'] == {w,m}
    before=mesh.size()
    witness=mesh.tetrahedron(rows['mount 0'])
    after,moved=slide_germs(mesh,rings,m,w)
    assert mesh.isSphere() and mesh.size()==before+18 and len(moved)==6
    w,m=witness.vertex(1).index(),witness.vertex(0).index()
    live={
        e.index() for e in mesh.edges() if any(e.vertex(k).index()==m for k in (0,1))
        and any(w in {x.tetrahedron().vertex(j).index() for j in range(4)} for x in e.embeddings())
    }
    for ring in after:
        for (edge,s),(a,b) in zip(ring,boundary_vertices(mesh,ring),strict=True):
            if m in (a,b):assert edge not in live
    matrix=[]
    for red in after[::3]:
        q=linking_cochain(mesh,red)
        matrix.append(tuple(int(sum(s*q.get(e,0) for e,s in ring)) for j,ring in enumerate(after) if j%3))
    assert matrix==expected
    return mesh.size(),len(moved),matrix


if __name__=='__main__':
    print(check(),flush=True)
    print(all_chambers(),flush=True)
