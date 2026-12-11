"""Repeated native four-cell lookups at arbitrary slots with the same angular beacon."""

from itertools import pairwise
from random import Random

from verify_folded_rear_meridian_seam import triangulation
from verify_local_meridian_fan_edits import R, join


def check(n, order):
    f,z,t='front','beacon','owner'
    base=[(t,i,(i+1)%n) for i in range(n)]
    base[0:1]=[(z,t,0),(z,0,1),(z,1,t)]
    cells=[[f,*triangle] for triangle in base]
    tri,_=triangulation(cells)
    for i,te in enumerate(tri.tetrahedra()):
        te.setDescription(f'base {i}')
    coords={v:(f'base {j}',k) for j,cell in enumerate(cells) for k,v in enumerate(cell)}
    def vertex(mesh, lab):
        d,k=coords[lab]
        return next(q for q in mesh.tetrahedra() if q.description()==d).vertex(k).index()
    def tri_ids(e):
        return {e.vertex(j).index() for j in range(3)}
    def edge_ids(e):
        return {e.vertex(j).index() for j in range(2)}
    def signature(mesh):
        inv={vertex(mesh,label):label for label in coords}
        return {frozenset(inv[j] for j in tri_ids(e)) for e in mesh.triangles() if e.isBoundary()}
    initial=signature(tri)
    for time,x in enumerate(order,1):
        vids={s:vertex(tri,s) for s in (f,z,t,x)}
        current=next(e for e in tri.triangles() if tri_ids(e)=={vids[f],vids[t],vids[x]})
        vowner=next(current.edge(j) for j in range(3) if edge_ids(current.edge(j))=={vids[f],vids[t]})
        gate=None
        for emb in vowner.embeddings():
            for i in (2,3):
                face=emb.tetrahedron().triangle(emb.vertices()[i])
                if tri_ids(face)=={vids[f],vids[t],vids[z]}:
                    gate=face
        assert gate is not None
        g=gate.embedding(0)
        left=g.tetrahedron(); oi=g.vertices()[3]
        gl=left.adjacentGluing(oi); right=left.adjacentTetrahedron(oi)
        src=[left.vertex(i).index() for i in range(4)]
        dst=[None]*4
        for j,v in enumerate(src): dst[gl[j]]=v
        left.unjoin(oi)
        p=tri.newTetrahedron(); q=tri.newTetrahedron(); labels=[vids[f],vids[t],vids[z],-1]
        for i in range(3): join((p,labels,i),(q,labels,i))
        join((p,labels,3),(left,src,oi))
        join((q,labels,3),(right,dst,gl[oi]))
        vq=p.edge(R.Edge3.edgeNumber[0][3])
        new_id=p.vertex(3).index()
        vids={s:vertex(tri,s) for s in (f,t,x)}
        # Query face remains connected to one specific surviving owner direction.
        current=next(e for e in tri.triangles() if tri_ids(e)=={vids[f],vids[t],vids[x]})
        vowner=next(current.edge(j) for j in range(3) if edge_ids(current.edge(j))=={vids[f],vids[t]})
        a=b=None
        for emb in vowner.embeddings():
            for i in (2,3):
                face=emb.tetrahedron().triangle(emb.vertices()[i])
                if face==current: b=(emb,i)
                if tri_ids(face)=={vids[f],vids[t],new_id}: a=(emb,i)
        assert a and b and tri.move02(*a,*b)
        vq=p.edge(R.Edge3.edgeNumber[0][3])
        assert vq.degree()==4
        for axis in (0,1):
            trial=R.Triangulation3(tri)
            if not trial.move44(trial.edge(vq.index()),axis):
                continue
            target={vertex(trial,s) for s in (f,z,x)}
            if any(tri_ids(face)==target for face in trial.triangles()):
                tri=trial
                break
        else:
            raise AssertionError('neither native 4-4 gave the beacon shortcut')
        assert tri.isValid() and tri.isOrientable() and tri.isBall() and signature(tri)==initial
        assert tri.size()==len(cells)+4*time
        vf,vz,vt=(vertex(tri,s) for s in (f,z,t))
        beacons=[e for e in tri.edges() if edge_ids(e)=={vf,vz}]
        owners=[e for e in tri.edges() if edge_ids(e)=={vf,vt}]
        assert len(beacons)==1 and len(owners)==time+1
        for e in owners:
            assert any(vz in (b.tetrahedron().vertex(b.vertices()[2]).index(),
                              b.tetrahedron().vertex(b.vertices()[3]).index()) for b in e.embeddings())
    return len(order)


if __name__=='__main__':
    rng=Random(616)
    count=0
    for n in (6,12,18,24):
        order=list(range(2,n));rng.shuffle(order)
        count+=check(n,order)
    print(f'{count} successive one-owner lookups at arbitrary physical positions')
