"""Physical-degree audit for opposite-star slits and ear archives."""
import json
from collections import defaultdict
from verify_interleaved_two_hub_reset import R, attach, ed, occurrence_split, point
from verify_material_chord_reset import cycle_join, named_edges
from verify_stellar_router_pooling import pick_edge
from verify_moving_bracketed_pockets import single

def archive_with_ears(t, u, w, v, mixed=None):
    """Replace the parameter (Uw)*cycle by U*polygon + w*polygon.

    Every old boundary face map is copied, including pairings between
    two boundary occurrences of the removed star itself.
    """
    axis = pick_edge(t, point(t, *u), point(t, *w))
    edge = ed(t, *axis)
    first = edge.embedding(0)
    i = first.simplex().index()
    u_corner = next(j for j in range(4) if point(t, i, j) == point(t, *u))
    w_corner = next(j for j in range(4) if point(t, i, j) == point(t, *w))
    a, b = [j for j in range(4) if j not in (u_corner, w_corner)]
    cycle = []
    while True:
        cycle.append((i, (u_corner, w_corner, a, b)))
        tet = t.tetrahedron(i)
        perm = tet.adjacentGluing(a)
        i = tet.adjacentTetrahedron(a).index()
        u_corner, w_corner, a, b = perm[u_corner], perm[w_corner], perm[b], perm[a]
        if i == cycle[0][0]:
            assert (u_corner, w_corner, a, b) == cycle[0][1]
            break
    n = len(cycle)
    assert n == edge.degree() and n >= 3
    removed = {i for i, frame in cycle}
    assert len(removed) == n
    out = R.Triangulation3()
    survivors = {}
    for tet in t.tetrahedra():
        if tet.index() not in removed:
            survivors[tet.index()] = out.size()
            out.newTetrahedron()
    vertex_ids = [point(t, old, frame[2]) for old, frame in cycle]
    vp = point(t, *v)
    positions = [j for j, name in enumerate(vertex_ids) if name == vp]
    assert len(positions)*2 == n
    triangles = []
    for j in range(n):
        if vertex_ids[j] != vp:
            assert vertex_ids[(j-1)%n] == vp == vertex_ids[(j+1)%n]
            triangles.append(((j-1)%n, j, (j+1)%n))
    triangles += [(positions[0], positions[j], positions[j+1])
                  for j in range(1, len(positions)-1)]
    if mixed is not None:
        sacrifice,target=(point(t,*ref) for ref in mixed[:2])
        i,=[j for j,name in enumerate(vertex_ids) if name==sacrifice]
        q,=[j for j,name in enumerate(vertex_ids) if name==target]
        ears=([j for j,name in enumerate(vertex_ids) if name!=vp and j!=q]
              if len(mixed)>2 and mixed[2] else [i])
        remaining=[(q+j)%n for j in range(n) if (q+j)%n not in ears]
        assert remaining[0]==q
        triangles=[((j-1)%n,j,(j+1)%n) for j in ears]
        triangles += [(q,remaining[j],remaining[j+1]) for j in range(1,len(remaining)-1)]
        assert len(triangles)==n-2
    new = {}
    for side in (0, 1):
        for j, tri in enumerate(triangles):
            new[side, j] = out.size()
            out.newTetrahedron()
    # The two cones share their actual polygon disks.
    for j in range(len(triangles)):
        attach(out, (new[0, j], 0), (new[1, j], 0), range(4))
    occurrences = defaultdict(list)
    for j, tri in enumerate(triangles):
        for pos in range(3):
            endpoints = tuple(sorted(tri[h] for h in range(3) if h != pos))
            occurrences[endpoints].append((j, pos+1))
    for endpoints, incident in occurrences.items():
        if len(incident) == 2:
            (j, f), (k, g) = incident
            for side in (0, 1):
                perm = {0: 0, f: g}
                for endpoint in endpoints:
                    perm[triangles[j].index(endpoint)+1] = triangles[k].index(endpoint)+1
                attach(out, (new[side, j], f), (new[side, k], g),
                       [perm[x] for x in range(4)])
    boundary = {}
    for p, (old, frame) in enumerate(cycle):
        endpoints = tuple(sorted((p, (p+1) % n)))
        ((j, facet),) = occurrences[endpoints]
        for side in (0, 1):
            old_facet = frame[1-side]
            perm = {frame[side]: 0, old_facet: facet,
                    frame[2]: triangles[j].index(p)+1,
                    frame[3]: triangles[j].index((p+1) % n)+1}
            boundary[old, old_facet] = (new[side, j], facet, perm)

    def mapped(old, facet):
        if old in survivors:
            return survivors[old], facet, dict(enumerate(range(4)))
        return boundary.get((old, facet))

    for tet in t.tetrahedra():
        old = tet.index()
        for facet in range(4):
            target = tet.adjacentTetrahedron(facet).index()
            perm = tet.adjacentGluing(facet)
            other_facet = perm[facet]
            if (old, facet) > (target, other_facet):
                continue
            left, right = mapped(old, facet), mapped(target, other_facet)
            if left is None:
                assert right is None
                continue
            assert right is not None
            i, f, a_map = left
            j, g, b_map = right
            inverse = {value: key for key, value in a_map.items()}
            attach(out, (i, f), (j, g),
                   [b_map[perm[inverse[x]]] for x in range(4)])
    assert out.isValid() and out.isSphere()
    assert out.size() == t.size() + n-4
    return out, (new[0, 0], 0), (new[1, 0], 0), survivors



def run(r):
    t=cycle_join(r+2)
    base=t.size()
    original={(tet.index(),f):(tet.adjacentTetrahedron(f).index(),
                               tuple(tet.adjacentGluing(f)[j] for j in range(4)))
              for tet in t.tetrahedra() for f in range(4)}
    u,v=(0,0),(0,1)
    sites=[(j,2) for j in range(r)]
    a=single(t,u,v,sites[0])
    for y in sites[1:]:
        aid,yid=point(t,*a),point(t,*y)
        for axis in named_edges(t,u,v):
            tips=[em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
            if aid in tips and yid in tips:
                assert t.zeroTwoMove(axis,tips.index(aid),tips.index(yid))
                break
        else:raise AssertionError('Missing target')
    ua,=named_edges(t,u,a)
    assert ua.degree()==2*r
    av,=named_edges(t,a,v)
    frames=[]
    for y in sites:
        yid=point(t,*y)
        for em in av.embeddings():
            tet=em.simplex();f=em.vertices()[3]
            if tet.vertex(em.vertices()[2]).index()==yid:
                abc=tuple(next(j for j in range(4) if j!=f and tet.vertex(j).index()==point(t,*z))
                          for z in (a,y,v))
                frames.append((tet.index(),f,abc));break
        else:raise AssertionError('Missing star leaf')
    w=occurrence_split(t,[],v,face_frames=frames)
    assert len(named_edges(t,a,v))==r
    t,u,a,surv=archive_with_ears(t,u,a,v)
    v=(surv[v[0]],v[1]);w=(surv[w[0]],w[1])
    sites=[(surv[y[0]],y[1]) for y in sites]
    before=[(e.degree(),t.hasPachner(e)) for y in sites for e in named_edges(t,a,y)]
    assert before==[(3,True)]*r,before
    refs=[u,a,v,w]+sites
    for j in range(r):
        ae,=named_edges(t,refs[1],refs[4+j])
        removed={em.simplex().index() for em in ae.embeddings()}
        ids=[point(t,*z) for z in refs]
        fixed=[next((tet,k) for tet in t.tetrahedra() if tet.index() not in removed
                    for k in range(4) if tet.vertex(k).index()==name) for name in ids]
        assert ae.degree()==3 and t.pachner(ae)
        refs=[(tet.index(),corner) for tet,corner in fixed]
    u,a,v,w=refs[:4];sites=refs[4:]
    wy=[e.degree() for y in sites for e in named_edges(t,w,y)]
    loop_degrees=sorted(e.degree() for e in t.edges()
                        if e.vertex(0).index()==e.vertex(1).index()==point(t,*v))
    assert t.isValid() and t.isSphere()
    output=dict(r=r,tetrahedra=t.size(),aV_directions=len(named_edges(t,a,v)),
                ay_degrees_before=before,wy_degrees_after=wy,
                V_loop_degrees_after=loop_degrees,UV_directions=len(named_edges(t,u,v)),
                native_sphere=True)
    fold=[]
    for j in range(r):
        u,a,v,w=refs[:4];sites=refs[4:]
        e,=named_edges(t,w,sites[j])
        assert e.degree()==1
        end=next(k for k in (0,1) if e.vertex(k).index()==point(t,*w))
        allowed=t.has21(e,end)
        if j==r-1:
            assert not allowed
            fold.append(dict(final_cycle_fold_allowed=False))
            break
        assert allowed
        em=e.embedding(0);old=em.simplex();f=em.vertices()[end]
        removed={old.index(),old.adjacentTetrahedron(f).index()}
        ids=[point(t,*z) for z in refs]
        fixed=[next((tet,k) for tet in t.tetrahedra() if tet.index() not in removed
                    for k in range(4) if tet.vertex(k).index()==name) for name in ids]
        assert t.move21(e,end)
        refs=[(tet.index(),corner) for tet,corner in fixed]
        u,a,v,w=refs[:4];sites=refs[4:]
        fold.append(dict(UV_directions=len(named_edges(t,u,v)),
                         current_data_edge_survives=bool(named_edges(t,w,sites[j])),
                         remaining_data_edges=sum(bool(named_edges(t,w,y)) for y in sites)))
        assert len(named_edges(t,u,v))==r-j-1
        assert not named_edges(t,w,sites[j])
        yid=point(t,*sites[j])
        for i in range(base):
            tet=t.tetrahedron(i)
            for f in range(4):
                if any(k!=f and tet.vertex(k).index()==yid for k in range(4)):
                    assert (tet.adjacentTetrahedron(f).index(),
                            tuple(tet.adjacentGluing(f)[k] for k in range(4)))==original[i,f]
        assert not any(any(tet.vertex(k).index()==yid for k in range(4))
                       for tet in list(t.tetrahedra())[base:])
    assert t.isValid() and t.isSphere()
    output['fold_sequence']=fold
    output['folded_tetrahedra']=t.size()
    output['full_uv_restored_with_one_data_edge']=len(named_edges(t,u,v))==1
    output['folded_targets_have_exact_original_face_tables']=True
    return output


def run_proxies(r, old=False):
    t=cycle_join(r+2)
    u,v=(0,0),(0,1)
    sites=[(2*j if old else j,2) for j in range(r)]
    a=single(t,u,v,sites[0])
    for y in sites[1:]:
        aid,yid=point(t,*a),point(t,*y)
        for axis in named_edges(t,u,v):
            tips=[em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
            if aid in tips and yid in tips:
                assert t.zeroTwoMove(axis,tips.index(aid),tips.index(yid));break
        else:raise AssertionError('Missing target')
    if old:
        hs=[(2*j+1,2) for j in range(r)]
        for y,h in zip(sites,hs):
            axis,=named_edges(t,v,y)
            tips=[em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
            assert t.zeroTwoMove(axis,tips.index(point(t,*a)),tips.index(point(t,*h)))
    else:
        hs=[single(t,v,a,y) for y in sites]
    av,=named_edges(t,a,v)
    frames=[]
    for y in hs if old else [z for pair in zip(sites,hs) for z in pair]:
        yid=point(t,*y)
        for em in av.embeddings():
            tet=em.simplex();f=em.vertices()[3]
            if tet.vertex(em.vertices()[2]).index()==yid:
                abc=tuple(next(j for j in range(4) if j!=f and tet.vertex(j).index()==point(t,*z))
                          for z in (a,y,v))
                frames.append((tet.index(),f,abc));break
        else:raise AssertionError('Missing star leaf')
    w=occurrence_split(t,[],v,face_frames=frames)
    assert len(named_edges(t,a,v))==(r if old else 2*r)
    t,u,a,surv=archive_with_ears(t,u,a,v)
    refs=[u,a,(surv[v[0]],v[1]),(surv[w[0]],w[1])]
    refs += [(surv[z[0]],z[1]) for z in sites+hs]

    def flip(edge):
        nonlocal refs
        assert edge.degree()==3 and t.hasPachner(edge)
        removed={em.simplex().index() for em in edge.embeddings()}
        ids=[point(t,*z) for z in refs]
        fixed={}
        absent=[]
        for vertex in t.vertices():
            name=vertex.index()
            anchor=next(((tet,k) for tet in t.tetrahedra() if tet.index() not in removed
                         for k in range(4) if tet.vertex(k).index()==name),None)
            if anchor is None:absent.append(name)
            else:fixed[name]=anchor
        assert len(absent)<=1
        assert t.pachner(edge)
        mapped={name:(tet.index(),corner) for name,(tet,corner) in fixed.items()}
        if absent:
            known={point(t,*z) for z in mapped.values()}
            unknown,=[vertex for vertex in t.vertices() if vertex.index() not in known]
            em=unknown.embedding(0)
            mapped[absent[0]]=(em.simplex().index(),em.vertex())
        refs=[mapped[name] for name in ids]

    initial_ay=[e.degree() for j in range(r) for e in named_edges(t,refs[1],refs[4+j])]
    initial_ah=[e.degree() for j in range(r) for e in named_edges(t,refs[1],refs[4+r+j])]
    if old:
        assert initial_ay==[3]*r and initial_ah==[4]*r
        for j in range(r):
            edge,=named_edges(t,refs[1],refs[4+j]);flip(edge)
        for j in range(r):
            edge,=named_edges(t,refs[1],refs[4+r+j]);flip(edge)
        wh=[e.degree() for j in range(r) for e in named_edges(t,refs[3],refs[4+r+j])]
        hy=[e.degree() for j in range(r) for e in named_edges(t,refs[4+r+j],refs[4+j])]
        assert wh==[1]*r
        first=[]
        for j in range(r):
            edge,=named_edges(t,refs[3],refs[4+r+j])
            end=next(k for k in (0,1) if edge.vertex(k).index()==point(t,*refs[3]))
            assert t.has21(edge,end)
            em=edge.embedding(0);tet=em.simplex();f=em.vertices()[end]
            removed={tet.index(),tet.adjacentTetrahedron(f).index()}
            ids=[point(t,*z) for z in refs]
            fixed=[next((tet,k) for tet in t.tetrahedra() if tet.index() not in removed
                        for k in range(4) if tet.vertex(k).index()==name) for name in ids]
            assert t.move21(edge,end)
            refs=[(tet.index(),corner) for tet,corner in fixed]
            assert not named_edges(t,refs[3],refs[4+r+j])
            wy,=named_edges(t,refs[3],refs[4+j])
            assert wy.degree()==1
            assert len(named_edges(t,refs[0],refs[2]))==r
            first.append(dict(Vy_directions=len(named_edges(t,refs[2],refs[4+j])),
                              UV_directions=r,wh_retained=False,wy_degree=1))
        assert t.isValid() and t.isSphere()
        return dict(old_indexed_proxy_leaves=r,initial_ay=initial_ay,initial_ah=initial_ah,
                    wh_after_flips=wh,hy_after_flips=hy,first_folds=first,
                    UV_directions=len(named_edges(t,refs[0],refs[2])),native_sphere=True)
    for j in range(r):
        empty=[e for e in named_edges(t,refs[1],refs[2]) if e.degree()==3]
        assert len(empty)==r-j
        flip(empty[0])
    after_empty_ah=[e.degree() for j in range(r) for e in named_edges(t,refs[1],refs[4+r+j])]
    for j in range(r):
        edge,=named_edges(t,refs[1],refs[4+r+j]);flip(edge)
    after_ah_ay=[e.degree() for j in range(r) for e in named_edges(t,refs[1],refs[4+j])]
    for j in range(r):
        edge,=named_edges(t,refs[1],refs[4+j]);flip(edge)
    after_ay_wy=[e.degree() for j in range(r) for e in named_edges(t,refs[3],refs[4+j])]
    for j in range(r):
        assert named_edges(t,refs[3],refs[4+r+j]) and named_edges(t,refs[4+r+j],refs[4+j])
        edge,=named_edges(t,refs[3],refs[4+j]);flip(edge)
    wh=[e.degree() for j in range(r) for e in named_edges(t,refs[3],refs[4+r+j])]
    hy=[e.degree() for j in range(r) for e in named_edges(t,refs[4+r+j],refs[4+j])]
    assert wh==hy==[1]*r
    assert t.isValid() and t.isSphere()
    return dict(proxy_leaves=r,tetrahedra=t.size(),initial_ay=initial_ay,initial_ah=initial_ah,
                after_empty_ah=after_empty_ah,after_ah_ay=after_ah_ay,after_ay_wy=after_ay_wy,
                final_wh=wh,final_hy=hy,proxy_paths_retained=True,
                UV_directions=len(named_edges(t,refs[0],refs[2])),native_sphere=True)


def run_mixed(r, return_state=False, all_other_ears=False, stride=1):
    assert r >= 3 and stride >= 1
    t=cycle_join(stride*r+2)
    base=t.size()
    u,v=(0,0),(0,1)
    sites=[(stride*j,2) for j in range(r)]
    a=single(t,u,v,sites[0])
    for y in sites[1:]:
        aid,yid=point(t,*a),point(t,*y)
        for axis in named_edges(t,u,v):
            tips=[em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
            if aid in tips and yid in tips:
                assert t.zeroTwoMove(axis,tips.index(aid),tips.index(yid));break
        else:raise AssertionError('Missing target')
    av,=named_edges(t,a,v)
    frames=[]
    for y in sites:
        for em in av.embeddings():
            tet=em.simplex();f=em.vertices()[3]
            if tet.vertex(em.vertices()[2]).index()==point(t,*y):
                abc=tuple(next(j for j in range(4) if j!=f and tet.vertex(j).index()==point(t,*z))
                          for z in (a,y,v))
                frames.append((tet.index(),f,abc));break
    w=occurrence_split(t,[],v,face_frames=frames)
    t,u,a,surv=archive_with_ears(t,u,a,v,mixed=(sites[0],sites[1],all_other_ears))
    refs=[u,a,(surv[v[0]],v[1]),(surv[w[0]],w[1])]
    refs += [(surv[z[0]],z[1]) for z in sites]

    def mutate(removed,action):
        nonlocal refs
        ids=[point(t,*z) for z in refs]
        fixed=[next((tet,k) for tet in t.tetrahedra() if tet.index() not in removed
                    for k in range(4) if tet.vertex(k).index()==name) for name in ids]
        assert action()
        refs=[(tet.index(),corner) for tet,corner in fixed]

    # The U ear is outside all the first two moves and fixes the actual loop.
    uid,vid,yid=(point(t,*refs[j]) for j in (0,2,4))
    uear=next(tet for tet in t.tetrahedra()
              if sorted(tet.vertex(k).index() for k in range(4))==sorted([uid,vid,vid,yid]))
    vv=[k for k in range(4) if uear.vertex(k).index()==vid]
    loop_ref=(uear,*vv)
    ay,=named_edges(t,refs[1],refs[4])
    assert ay.degree()==3 and t.hasPachner(ay)
    mutate({em.simplex().index() for em in ay.embeddings()},lambda:t.pachner(ay))
    wy,=named_edges(t,refs[3],refs[4]);assert wy.degree()==1
    old_copies=len(named_edges(t,refs[3],refs[5]))
    loop=ed(t,loop_ref[0].index(),loop_ref[1],loop_ref[2])
    aid,wid,jid=(point(t,*refs[j]) for j in (1,3,5))
    candidate=[]
    for face in t.triangles():
        if sorted(face.vertex(k).index() for k in range(3))!=sorted([aid,vid,vid]):continue
        if not any(face.edge(k).index()==loop.index() for k in range(3)):continue
        opp={em.simplex().vertex(em.face()).index() for em in face.embeddings()}
        if opp=={wid,jid}:candidate.append(face)
    face,=candidate
    assert t.hasPachner(face)
    mutate({em.simplex().index() for em in face.embeddings()},lambda:t.pachner(face))
    assert len(named_edges(t,refs[3],refs[5]))==old_copies+1
    wy,=named_edges(t,refs[3],refs[4]);assert wy.degree()==1
    end=next(k for k in(0,1) if wy.vertex(k).index()==point(t,*refs[3]))
    assert t.has21(wy,end)
    em=wy.embedding(0);tet=em.simplex();f=em.vertices()[end]
    mutate({tet.index(),tet.adjacentTetrahedron(f).index()},lambda:t.move21(wy,end))
    assert not named_edges(t,refs[3],refs[4])
    assert len(named_edges(t,refs[3],refs[5]))==old_copies+1
    assert len(named_edges(t,refs[0],refs[2]))==r-1
    assert t.isValid() and t.isSphere()
    if return_state:return t,refs,base
    return dict(mixed_leaves=r,sacrificial_site=0,off_interval_target=1,
                target_copies_before=old_copies,target_copies_after=old_copies+1,
                sacrificial_edge_deleted=True,UV_directions=r-1,
                new_target_copy_survives_fusion=True,native_sphere=True,tetrahedra=t.size(),
                all_other_sites_are_ears=all_other_ears,stride=stride,initial_tetrahedra=base)


if __name__=='__main__':
    print(json.dumps(dict(plain=[run(r) for r in (3,4,6)],
                          proxies=[run_proxies(r) for r in (3,4,6)],
                          old_indexed_proxies=[run_proxies(r,True) for r in (3,4,6)],
                          mixed=[run_mixed(r) for r in (3,4,6)],
                          mixed_with_other_ears=[run_mixed(r,all_other_ears=True) for r in (3,4,6)],
                          mixed_separated=[run_mixed(3,all_other_ears=flag,stride=3)
                                           for flag in (False,True)]),indent=2))
