"""Bypass each requested far frame by native child-by-child radial 0-to-2 moves."""
from dyadic_owner_routing import audit_unspent_target_blocks
from forward_tree_model import Model
from iterated_owner_resets import Carrier
from maintained_owner_routes import forward_write
from radial_branch_transfer import peel
from visible_predecessor_routing import compare_paths, frame_depth, groups, stack


def run(order, archive_check=None):
    n=len(order)
    assert sorted(order)==list(range(n))
    car, faces, model = Carrier.initial(2*n),set(),Model(n)
    history=[]
    traffic=ordinary_chords=bypasses=max_degree=max_gap=0
    for j,q in enumerate(order):
        before=model.path(q)
        requested={p for _,p in groups(history,q)}
        depths=[frame_depth(model,q,p) for p in requested]
        assert all(0<d<len(before)-1 for d in depths)
        future=order[j+1:]
        near_words={y:[v.token for v in model.path(y)] for y in future if y<q}
        car,faces,length,chords,_=forward_write(car,faces,j,n+q,list(range(j+1,n)),
                            [n+y for y in future],j,depths=sorted(depths),far_only=True)
        assert (length,chords)==model.write(q,depths=sorted(depths),far_only=True)
        traffic+=length
        ordinary_chords+=chords
        parent=model.last_births[2]
        wanted=[v for v in parent.children if v.token in {('owner-',p) for p in requested}]
        for v in wanted:
            assert v.gap is None and v.children
            ids=compare_paths(car,faces,model,j+1,future,n)
            mid=ids[v]
            max_degree=max(max_degree,len(v.children))
            for _ in v.children:
                faces,mid,_=peel(car,faces,j+1,[n+y for y in future],mid,n)
                bypasses+=1
                for k in (-2,-1):
                    car.tri.tetrahedron(car.tri.size()+k).setDescription(f"fork|{bypasses}|{j}|{v.token[1]}")
            assert mid is None
            parent.children.remove(v)
            for child in v.children:
                parent.attach(child)
            v.children=[]
            node=parent
            while node is not None:
                node.refresh()
                node=node.parent
        history.append(q)
        if future:
            compare_paths(car,faces,model,j+1,future,n)
            for y in future:
                if y in near_words:
                    assert [v.token for v in model.path(y)]==near_words[y]
                frames=stack(history,y)
                if not frames:
                    assert len(model.path(y))==1
                    continue
                depths=[len(model.path(y))-1,*[frame_depth(model,y,p) for p in frames]]
                max_gap=max(max_gap,*(a-b for a,b in zip(depths,depths[1:])))
                assert depths[-1]==3
            audit_unspent_target_blocks(car,n)
    car.audit()
    result = dict(writes=n,fan_sectors=traffic,frame_chords=ordinary_chords,
                child_peels=bypasses,max_far_frame_children=max_degree,max_stack_gap=max_gap)
    if archive_check is not None:
        result.update(archive_check(car))
    return result


if __name__=='__main__':
    print(run((10,0,7,2,9,5,1,8,3,11,4,6)))
