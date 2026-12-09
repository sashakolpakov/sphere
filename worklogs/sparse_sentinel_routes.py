"""Audit sparse first-hit anchors first designated on departure from the Y spine."""
import argparse
from collections import defaultdict
import json
from random import Random

from forward_tree_model import Model
from sentinel_owner_routes import nodes


def audit(count, seed=1729, small_degree=8, material=False, dual_rank=False):
    if count < 2 or small_degree < 1:
        raise ValueError('Require at least two keys and a positive degree threshold')
    y = count-1
    order = list(range(y))
    Random(seed).shuffle(order)
    order.append(y)
    model = Model(count)
    model.root.lineage = None
    model.root.incoming_spinal = False
    flags = defaultdict(list)
    spent, forbidden = set(), defaultdict(set)
    visits, frontier_caps = defaultdict(int), {}
    next_lineage, next_flag = 0, 0
    totals = defaultdict(int)
    schedule = []
    for target in order:
        path = model.path(target)
        spine = set(model.path(y))
        common = max(j for j, node in enumerate(path) if node in spine)
        distance = len(path)-1
        anchors = {0, distance, common}
        if common < distance:
            anchors.add(common+1)
        totals['base_marks'] += len(anchors-{0, distance})
        totals['common_depth'] += common
        active = [flag for flag in flags[target] if flag[0] not in spent]
        totals['nested_writes'] += int(len(active) > 1)
        lineage_path = [node.lineage for node in path]
        assert not forbidden[target].intersection(lineage_path)
        for lineage in lineage_path[:-1]:
            if lineage is not None:
                visits[lineage] += 1
        assert sum(node.pending for node in path) == len(active)
        for fid, parent, child, members in active:
            indices = [j for j in range(1, len(path))
                       if lineage_path[j-1:j+1] == [parent, child]]
            assert len(indices) == 1
            j = indices[0]
            assert path[j].pending
            path[j].pending = False
            assert set(members) == {key for key in range(path[j].lo, path[j].hi+1)
                                    if model.gaps[key] is not None}
            anchors.add(j)
            spent.add(fid)
            for key in members:
                forbidden[key].add(parent)
        snapshot = {}
        for nid, node in enumerate(nodes(model.root)):
            node.token = nid
            snapshot[nid] = (node in spine, node.lineage)
        spinal_edges = {(node.token, child.token) for node in spine
                        for child in node.children if child in spine}
        ever_spinal = {(node.token, child.token) for node in nodes(model.root)
                       for child in node.children if child.incoming_spinal}
        assert spinal_edges <= ever_spinal
        chosen = sorted(anchors-{0, distance})
        schedule.append(chosen)
        q, s = model.write(target, depths=chosen)
        totals['fan'] += q
        totals['chords'] += s
        model.audit()
        if target == y:
            continue
        remaining = list(nodes(model.root))
        new_spine = set(model.path(y))
        assert len(new_spine) == len(spine)-common+4
        assert all(not hub.mass or hub in new_spine for hub in model.last_births)
        model.root.incoming_spinal = False
        for node in remaining:
            for c in node.children:
                c.incoming_spinal = (node in new_spine and c in new_spine
                                     or (node.token, c.token) in ever_spinal)
        demoted = []
        for node in remaining:
            if node in new_spine:
                node.lineage = None
            elif snapshot[node.token][0]:
                assert node.hi < target
                node.lineage = next_lineage
                next_lineage += 1
                demoted.append(node)
            else:
                node.lineage = snapshot[node.token][1]
                assert node.lineage is not None
        new_lineages = set(demoted)
        for parent in reversed(remaining):
            if parent not in new_lineages:
                parent.refresh()
                continue
            inherited = [c for c in parent.children if c.incoming_spinal]
            side = [c for c in parent.children if not c.incoming_spinal]
            totals['delayed_spine_flags'] += sum((parent.token, c.token) not in spinal_edges
                                                for c in inherited)
            side.sort(key=lambda c: (-c.mass, c.lo))
            d = len(side)
            if dual_rank and d > small_degree:
                per_order = 1+d//16
                largest = set(side[:per_order])
                frontier_order = sorted(side, key=lambda c: (-c.frontier, c.lo))
                selected = largest | set(frontier_order[:per_order])
                totals['additional_frontier_choices'] += len(selected-largest)
                chosen_side = [c for c in side if c in selected]
                assert 16*sum(c.mass for c in chosen_side) >= sum(c.mass for c in side)
                assert 16*sum(c.frontier for c in chosen_side) >= sum(c.frontier for c in side)
            else:
                limit = d if d <= small_degree else 1+d//8
                chosen_side = side[:limit]
            n = len(chosen_side)
            totals['old_spine_flags'] += len(inherited)
            totals['side_slots'] += d
            totals['side_flags'] += n
            totals['unflagged_side_slots'] += d-n
            for c in inherited+chosen_side:
                members = tuple(key for key in range(c.lo, c.hi+1) if model.gaps[key] is not None)
                assert len(members) == c.mass and c.lineage is not None
                assert not c.pending
                c.pending = True
                flag = next_flag, parent.lineage, c.lineage, members
                for key in members:
                    assert parent.lineage not in forbidden[key]
                    flags[key].append(flag)
                next_flag += 1
            parent.refresh()
            frontier_caps[parent.lineage] = parent.frontier-int(parent.gap is not None)
        for key, gap in enumerate(model.gaps):
            if gap is not None:
                assert forbidden[key].isdisjoint(v.lineage for v in model.path(key))
    totals['frozen_lineages'] = next_lineage
    totals['flags_hit'] = len(spent)
    totals['structural_frontier_budget'] = sum(frontier_caps.values())
    totals['frozen_structural_visits'] = sum(visits.values())
    assert all(visits[l] <= cap for l, cap in frontier_caps.items())
    assert len(spent) == next_flag
    assert totals['common_depth'] == 4*(count-1)
    assert next_lineage <= 10*count and totals['base_marks'] <= 2*count
    assert totals['old_spine_flags'] <= 8*count
    assert totals['side_slots'] <= 2*totals['chords']+12*count
    assert totals['chords'] <= totals['base_marks']+next_flag
    assert totals['chords'] <= (16*small_degree+(48 if dual_rank else 32))*count
    if material:
        from maintained_owner_routes import check
        exact = check(count, model_check=True, anchor_schedule=schedule, target_order=order)
        assert exact['total_length'] == totals['fan'] and exact['total_chords'] == totals['chords']
        totals['material_max_multiplicity'] = exact['max_multiplicity']
    return dict(order=order, schedule=schedule, totals=dict(totals))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=16)
    parser.add_argument('--seed', type=int, default=1729)
    parser.add_argument('--small-degree', type=int, default=8)
    parser.add_argument('--material', action='store_true')
    parser.add_argument('--dual-rank', action='store_true')
    args = parser.parse_args()
    print(json.dumps(audit(args.count, args.seed, args.small_degree, args.material,
                           args.dual_rank), indent=2))
