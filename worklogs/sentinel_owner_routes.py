"""Audit a permanent off-spine sweep with the maximum key queried last."""
import argparse
import json
from random import Random

from forward_tree_model import Model


def nodes(root):
    work = [root]
    while work:
        node = work.pop()
        yield node
        work.extend(node.children)


def audit(count, seed=1729, material=False):
    if count < 2:
        raise ValueError('At least two keys are needed')
    sentinel = count - 1
    order = list(range(sentinel))
    Random(seed).shuffle(order)
    order.append(sentinel)
    model = Model(count)
    rows, schedule = [], []
    for target in order:
        path = model.path(target)
        spine = set(model.path(sentinel))
        # Old occurrence IDs distinguish the two true-b banks in the audit.
        for j, node in enumerate(nodes(model.root)):
            node.token = j
        spine_ids = {node.token for node in spine}
        old_forest = {(node.token, c.token) for node in nodes(model.root)
                      if node not in spine for c in node.children}
        common = max(j for j, node in enumerate(path) if node in spine)
        distance = len(path) - 1
        off = path[common+1:]
        spent = {(a.token, b.token) for a, b in zip(off, off[1:])}
        branching = sum(len(node.children) >= 2 for node in off)
        anchors = {common, distance}
        if off:
            anchors.add(common+1)
            anchors.update(j for j in range(common+1, distance)
                           if path[j].gap is not None or len(path[j].children) >= 2)
        chosen = sorted(anchors - {0, distance})
        schedule.append(chosen)
        q, s = model.write(target, depths=chosen)
        model.audit()
        if target == sentinel:
            new_spine = set()
            new_nodes = []
        else:
            new_spine = set(model.path(sentinel))
            new_nodes = list(nodes(model.root))
            assert len(new_spine)-1 == len(spine)-1-common+4
            for hub in model.last_births:
                assert not hub.mass or hub in new_spine
                if hub.mass:
                    assert hub.hi == sentinel
                    assert hub.mass == sum(model.gaps[j] is not None
                                           for j in range(hub.lo, sentinel+1))
        surviving, inflow = set(), 0
        for node in new_nodes:
            if node in new_spine:
                assert node.token in spine_ids or node in model.last_births
            elif node.token in spine_ids:
                inflow += len(node.children)
            else:
                assert isinstance(node.token, int)
                for child in node.children:
                    edge = (node.token, child.token)
                    assert edge not in surviving
                    surviving.add(edge)
        assert surviving == old_forest-spent
        new_forest = sum(len(node.children) for node in new_nodes if node not in new_spine)
        assert new_forest == len(old_forest)-len(spent)+inflow
        new_slots = sum(len(hub.children) for hub in model.last_births)
        rows.append(dict(fan=q, chords=s, shared_depth=common, off_entry=int(bool(off)),
                         off_edges=len(spent), spine_slot_inflow=inflow,
                         new_connector_slots=new_slots, off_branch_visits=branching))
    totals = {field: sum(row[field] for row in rows) for field in rows[0]}
    assert totals['shared_depth'] == 4*(count-1)
    assert totals['off_edges'] == totals['spine_slot_inflow']
    assert totals['fan'] == (2*count + totals['shared_depth'] + totals['off_entry']
                             + totals['spine_slot_inflow'])
    if material:
        from maintained_owner_routes import check
        result = check(count, model_check=True, anchor_schedule=schedule, target_order=order)
        assert result['total_length'] == totals['fan']
        assert result['total_chords'] == totals['chords']
        totals['material_max_multiplicity'] = result['max_multiplicity']
    return dict(order=order, totals=totals, rows=rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=15)
    parser.add_argument('--seed', type=int, default=1729)
    parser.add_argument('--material', action='store_true')
    args = parser.parse_args()
    print(json.dumps(audit(args.count, args.seed, args.material), indent=2))
