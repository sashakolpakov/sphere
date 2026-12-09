"""Two consecutive genuine transfers, with a temporary spent-owner wrapper for outer cards."""
from forward_tree_model import Model
from maintained_owner_routes import forward_write, gap_audit, port, root_paths
from radial_branch_transfer import peel
from spent_owner_far_merge import RayCarrier, local_merge, tree_ids
from visible_predecessor_routing import frame_depth, groups


def refresh(node):
    while node is not None:
        node.refresh()
        node = node.parent


def promote(parent, wrapper, child):
    wrapper.children.remove(child)
    parent.attach(child)
    wrapper.refresh()
    if not wrapper.mass:
        parent.children.remove(wrapper)
    refresh(parent)


def execute(order, cap_stage=None, ceiling=None, *, cap_limits=None, whole_gates=None):
    count = len(order)
    cap_limits = {cap_stage: ceiling} if cap_limits is None else cap_limits
    whole_gates = {} if whole_gates is None else whole_gates
    carrier = RayCarrier.initial(2*count)
    model = Model(count)
    faces, history, saved = set(), [], None
    comparison = Model(count)
    stats = dict(individually_issued=0, external_in_wrapper=0, whole_wrapper_merges=0,
                 cap_rank_merges=0, intact_chunk_merges=0)
    fan = 0
    for stage, query in enumerate(order):
        future = order[stage+1:]
        targets = [count + t for t in future]
        requested = {p for _,p in groups(history, query)}
        depths = sorted(frame_depth(model, query, p) for p in requested)
        prior_tokens = [v.token for v in model.path(query)]
        expected_tokens = [v.token for v in comparison.path(query)]
        assert prior_tokens == expected_tokens
        expected_depths = sorted(frame_depth(comparison, query, p) for p in requested)
        reference = comparison.write(query,depths=expected_depths,far_only=True,
                                     promote_depths=expected_depths)
        carrier,faces,raw,_,_ = forward_write(
            carrier,faces,stage,count+query,list(range(stage+1,count)),targets,stage,
            depths=depths,far_only=True,raw_aliases=True)
        assert model.write(query,depths=depths,far_only=True)[0] == raw == reference[0]
        fan += raw
        fresh = model.last_births[2]
        lookup = lambda:tree_ids(carrier,faces,model,stage+1,future,count)
        def whole_merge(wrapper):
            ids=lookup()
            _,parents=root_paths(carrier,faces,port(carrier,stage+1)[0])
            assert parents[ids[wrapper]][0] == ids[fresh]
            page=parents[ids[wrapper]][2]
            size=carrier.tri.size()
            newfaces=local_merge(carrier,faces,page,stage+1,targets)
            assert carrier.tri.size()==size+2
            for child in list(wrapper.children):
                promote(fresh,wrapper,child)
            return newfaces
        incoming = [v for v in fresh.children if v.token in {('owner-',p) for p in requested}]
        for wrapper in incoming:
            gate=(order[wrapper.token[1]],query)
            if gate in whole_gates:
                faces=whole_merge(wrapper)
                stats[whole_gates[gate]]+=1
                continue
            ledger = sorted(wrapper.children,key=lambda b:b.lo)
            can_seal=stage in cap_limits and wrapper.token==('owner-',stage-1)
            for child in ledger:
                if can_seal and child.lo>cap_limits[stage]:
                    continue
                ids=lookup()
                faces,_,_ = peel(carrier,faces,stage+1,targets,ids[wrapper],count,
                                 raw_aliases=True,child_radial=ids[child])
                promote(fresh,wrapper,child)
            if can_seal and wrapper.mass:
                assert saved is None
                saved=wrapper
                stats['individually_issued']+=len(ledger)-len(wrapper.children)
                stats['external_in_wrapper']+=len(wrapper.children)
                assert saved.lo>cap_limits[stage]
        if stage-1 in cap_limits and saved is not None:
            # The previous owner is a retained off-path child, and the preceding loop
            # has just peeled it, as one actual owner child, onto the new recipient.
            assert saved is not None and saved in fresh.children
            faces=whole_merge(saved)
            stats['whole_wrapper_merges']+=1
            saved=None
        if future:
            lookup()
            gap_audit(carrier,faces)
            for y in future:
                tokens=[v.token for v in model.path(y)]
                standard=[v.token for v in comparison.path(y)]
                if stage in cap_limits and saved in model.path(y):
                    i=model.path(y).index(saved)
                    tokens=tokens[:i]+tokens[i+1:]
                    assert y>cap_limits[stage]
                assert tokens==standard,(stage,y,tokens,standard)
        carrier.audit()
        history.append(query)
    assert carrier.read_pairs()=={frozenset((j,count+y)) for j,y in enumerate(order)}
    assert carrier.tri.isValid()
    assert all(comp.isSphere() for comp in carrier.tri.triangulateComponents())
    if cap_stage is not None:
        assert stats['individually_issued']>=1 and stats['external_in_wrapper']>=2
    return dict(**stats,queries=count,unchanged_fan_sectors=fan,tetrahedra=carrier.tri.size())


def check_full_cap_word(height=3, seed=4):
    from random import Random
    from verify_balanced_priority_heavy_cycle import build_active

    random=Random(seed)
    labels=[random.sample(range(1,height+1),height) for _ in range(2**height)]
    order,ranks=build_active(height,height,labels,lambda *args:None)
    stages={query:j for j,query in enumerate(order)}
    caps={}
    whole_gates={}
    for token,q in ranks.items():
        kind,leaf,level,offset=token
        if kind=='C':
            caps[stages[q]]=ranks['D',leaf+2**level-1,height,1]
            if offset:
                whole_gates[q-1,q]='cap_rank_merges'
        elif offset:
            whole_gates[q-1,q]='intact_chunk_merges'
    return execute(order,cap_limits=caps,whole_gates=whole_gates)


if __name__=='__main__':
    import sys
    # Standardized subword of the h=3, seed 4 independent-leaf cap word. The
    # triple has (left,cap,right) ranks 2,4,6. Its two external targets are 8,10.
    if '--full' in sys.argv:
        print(check_full_cap_word())
    else:
        print(execute([3,5,0,7,1,9,2,4,6,8,10],7,6))
