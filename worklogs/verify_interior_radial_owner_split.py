"""Literal two-bank interior radial peel, followed by two spent-owner mergers."""
from copy import copy
from spent_owner_far_merge import RayCarrier, local_merge, tree_ids
from maintained_owner_routes import face_addresses, forward_write, port, root_paths, gap_audit
from radial_branch_transfer import peel
from visible_predecessor_routing import frame_depth, groups
from forward_tree_model import Model
from verify_external_cap_wrapper import promote, refresh


def interior_split(car, faces, model, source, future, n, wrapper, cut):
    tri=car.tri
    root=port(car,source)[0]
    ids=tree_ids(car,faces,model,source,future,n)
    _,parents=root_paths(car,faces,root)
    mid=ids[wrapper]
    parent_page=parents[mid][2]
    cut_page=parents[ids[cut]][2]
    addresses=face_addresses(tri,faces)
    retained={idx:(tri.tetrahedron(i),f) for idx,((i,f),_) in addresses.items()
              if idx not in (parent_page,cut_page)}
    parent_banks=[(tri.tetrahedron(i),f) for i,f in addresses[parent_page]]
    active={child:parents[ids[child]][2] for child in wrapper.children if child is not cut}
    a,b=map(tri.triangle,(parent_page,cut_page))
    side=lambda f:next(i for i in range(3) if f.edge(i).index()==mid)
    size=tri.size()
    assert tri.move02(a,side(a),b,side(b))
    p=tri.tetrahedron(size)
    pole=car.v[0].vertex(car.v[1])
    shortcut,=(p.triangle(i) for i in range(4)
               if p.adjacentTetrahedron(i)==tri.tetrahedron(size+1)
               and any(p.vertex(j)==pole for j in range(4) if j!=i))
    newfaces={t.triangle(f).index() for t,f in retained.values()}
    banks=[t.triangle(f) for t,f in parent_banks]
    newfaces.update([shortcut.index(),*(f.index() for f in banks)])
    assert len(newfaces)==len(faces)+1
    fresh=wrapper.parent
    low,high=([child for child in active if child.hi<cut.lo],
              [child for child in active if child.lo>cut.hi])
    assert low and high and len(low)+len(high)==len(active)
    second=copy(wrapper)
    wrapper.children=[]
    second.children=[]
    for child in low: wrapper.attach(child)
    for child in high: second.attach(child)
    wrapper.refresh(); second.refresh()
    fresh.attach(second); fresh.attach(cut)
    refresh(fresh)
    updated=tree_ids(car,newfaces,model,source,future,n)
    assert updated[wrapper]!=updated[second]
    edges=lambda f:{f.edge(j).index() for j in range(3)}
    assert all(len({updated[wrapper],updated[second]} & edges(f))==1 for f in banks)
    for child,face_id in active.items():
        tt,ff=retained[face_id]
        assert updated[child.parent] in edges(tt.triangle(ff))
    gap_audit(car,newfaces)
    return newfaces,second


def check():
    order=[3,5,0,7,1,9,2,4,6,8,10]
    n=len(order)
    car=RayCarrier.initial(2*n)
    faces,model,baseline,history=set(),Model(n),Model(n),[]
    saved=None
    counts={}
    for j,q in enumerate(order):
        future=order[j+1:]; targets=[n+t for t in future]
        req={p for _,p in groups(history,q)}
        depths=sorted(frame_depth(model,q,p) for p in req)
        base_depth=sorted(frame_depth(baseline,q,p) for p in req)
        assert [v.token for v in model.path(q)]==[v.token for v in baseline.path(q)]
        baseline.write(q,depths=base_depth,promote_depths=base_depth,far_only=True)
        car,faces,*_=forward_write(car,faces,j,n+q,list(range(j+1,n)),targets,j,
                                    depths=depths,far_only=True,raw_aliases=True)
        model.write(q,depths=depths,far_only=True)
        fresh=model.last_births[2]
        ids=lambda:tree_ids(car,faces,model,j+1,future,n)
        def merge(v):
            rad=ids(); _,par=root_paths(car,faces,port(car,j+1)[0])
            ff=local_merge(car,faces,par[rad[v]][2],j+1,targets)
            for ch in list(v.children): promote(fresh,v,ch)
            return ff
        for w in list(fresh.children):
            if w.token not in {('owner-',p) for p in req}: continue
            if j==7 and w.token==('owner-',6):
                block=sorted(w.children,key=lambda z:z.lo)
                assert [v.lo for v in block]==[6,8,10]
                faces,saved=interior_split(car,faces,model,j+1,future,n,w,block[1])
                faces=merge(w)
                counts['two_active_daughters']=2
                ids()
                continue
            for ch in sorted(w.children,key=lambda z:z.lo):
                d=ids()
                if ch is saved:
                    pole=car.v[0].vertex(car.v[1]).index()
                    def tip(v):
                        e=car.tri.edge(d[v])
                        return next(e.vertex(i).index() for i in range(2) if e.vertex(i).index()!=pole)
                    assert tip(w)==tip(ch) and tip(fresh)!=tip(w)
                    counts['same_true_middle_and_child']=True
                faces,_,_=peel(car,faces,j+1,targets,d[w],n,raw_aliases=True,child_radial=d[ch])
                promote(fresh,w,ch)
        if j==8:
            assert saved in fresh.children
            faces=merge(saved); saved=None
        if future:
            ids()
            for y in future:
                current=model.path(y)
                assert [v.token for v in current if v is not saved]==[v.token for v in baseline.path(y)]
        car.audit()
        history.append(q)
    assert car.read_pairs()=={frozenset((i,n+y)) for i,y in enumerate(order)}
    assert all(t.isSphere() for t in car.tri.triangulateComponents())
    return dict(counts,tetrahedra=car.tri.size(),complete_pair_readout=True)


if __name__=='__main__':
    print(check())
