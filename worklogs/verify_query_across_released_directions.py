"""Look up a different angular copy of the same true owner after a genuine seam fold."""

from verify_folded_rear_meridian_seam import fixture, refill
from verify_short_middle_meridian_pillow import short_middle
from verify_local_meridian_fan_edits import R, join


def face_edge(t, a, b):
    return t.edge(R.Edge3.edgeNumber[a][b])


def incident_pair(edge, left, right):
    a=b=None
    for emb in edge.embeddings():
        for j in (2,3):
            tri=emb.tetrahedron().triangle(emb.vertices()[j])
            if tri==left: a=emb,j
            if tri==right: b=emb,j
    assert a and b
    return a,b


def attach_beacon(mesh, fixed):
    # Keep refill's native solid torus intact for its own size assertion.
    tri=R.Triangulation3(mesh)
    fixed=tri.tetrahedron(fixed.index())
    if tri.size()<=110:
        loop=face_edge(fixed,1,2)
        chain=R.VectorInt(tri.countEdges())
        chain[loop.index()]=1
        coords=tri.markedHomology().snfRep(chain)
        assert coords.size()==1 and abs(coords[0].longValue())==1
    name=fixed.description()
    f,ta,tb=3,1,2
    old_owner=face_edge(fixed,f,ta)
    target_owner=face_edge(fixed,f,tb)
    assert old_owner!=target_owner and fixed.vertex(ta)==fixed.vertex(tb)
    mate=fixed.adjacentTetrahedron(0)
    perm=fixed.adjacentGluing(0)
    assert mate and mate!=fixed
    other=mate.description(),perm[f],perm[ta],perm[tb]

    def adjacent(edge):
        return {emb.tetrahedron().vertex(emb.vertices()[j]).index()
                for emb in edge.embeddings() for j in (2,3)}
    # Use a genuine off-slit beacon already joined to the first owner direction,
    # preferably at a vertex currently missing on the second one.
    options=[]
    for e in old_owner.embeddings():
        row=e.tetrahedron()
        ind=[e.vertices()[j] for j in range(4)]
        vi=next(k for k in ind[:2] if row.vertex(k)==fixed.vertex(f))
        ti=next(k for k in ind[:2] if k!=vi)
        for gi in ind[2:]:
            if row.vertex(gi) in (fixed.vertex(f),fixed.vertex(ta)): continue
            off=6-vi-ti-gi
            if row.adjacentTetrahedron(off) is None: continue
            options.append((row.vertex(gi).index() in adjacent(target_owner),row.index(),vi,ti,gi,off))
    already,j,vi,ti,gi,off=min(options)
    left=tri.tetrahedron(j); other_side=left.adjacentTetrahedron(off); gl=left.adjacentGluing(off)
    gmark=left.description(),vi,gi
    initial=tri.size()
    left.unjoin(off)
    p,pp=tri.newTetrahedron(),tri.newTetrahedron()
    cap=[vi,ti,gi,'new']; right=[None]*4
    for k in range(4): right[gl[k]]=k
    for k in range(3): join((p,cap,k),(pp,cap,k))
    join((p,cap,3),(left,list(range(4)),off))
    join((pp,cap,3),(other_side,right,gl[off]))
    qname=p.vertex(3).index()
    owner=face_edge(fixed,f,ta)
    anchor=next(face for emb in owner.embeddings() for k in (2,3)
                for face in [emb.tetrahedron().triangle(emb.vertices()[k])]
                if qname in {face.vertex(i).index() for i in range(3)})
    a,b=incident_pair(owner,anchor,fixed.triangle(0))
    assert tri.move02(*a,*b)
    vq=face_edge(p,0,3)
    assert vq.degree()==4
    def locate(mesh,name):
        return next(t for t in mesh.tetrahedra() if t.description()==name)
    def adjacent_edges(s,u):
        return any(s==e.tetrahedron().edge(R.Edge3.edgeNumber[e.vertices()[a]][e.vertices()[b]])
                   for e in u.embeddings() for a in (0,1) for b in (2,3))

    for axis in (0,1):
        trial=R.Triangulation3(tri)
        if not trial.move44(trial.edge(vq.index()),axis):continue
        bank=locate(trial,name); opposite=locate(trial,other[0]); gm=locate(trial,gmark[0])
        beacon=face_edge(gm,gmark[1],gmark[2])
        used=(face_edge(bank,f,ta),face_edge(opposite,other[1],other[2]),face_edge(bank,f,tb))
        if len({u.index() for u in used})!=3 or not all(adjacent_edges(beacon,u) for u in used):
            continue
        assert trial.isValid() and trial.isOrientable() and trial.isSolidTorus()
        assert trial.size()==initial+4
        # The two material sides of the original query still see the same target direction.
        assert face_edge(opposite,other[1],other[3])==used[-1]
        return
    raise AssertionError('no 4–4 axis reconnected all three owner directions')


if __name__=='__main__':
    for h,k in ((1,0),(2,5),(3,20),(5,50)):
        tri,edge=fixture(h,archive_depth=k)
        e=short_middle(tri,edge,h+1)
        refill(tri,e,h,check_rear_copies=attach_beacon)
    print('4 native seam folds with their released directions reconnected to one physical beacon in four cells')
