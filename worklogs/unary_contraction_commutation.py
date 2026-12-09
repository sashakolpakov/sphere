"""Check that unary contraction commutes with one forward write.

Tree compatibility only: this does not certify a physical rectangle, cap
availability, or absence of future anchors inside a contracted string.
"""
from copy import deepcopy
from forward_tree_model import Model
from sentinel_owner_routes import nodes
from sparse_sentinel_routes import audit as sparse_schedule


def contract(model, interiors):
    for node in reversed(list(nodes(model.root))):
        if node.token not in interiors:
            continue
        assert node.parent is not None and node.gap is None
        assert len(node.children) == 1
        child, parent = node.children[0], node.parent
        parent.children[parent.children.index(node)] = child
        child.parent = parent
        node.children, node.parent = [], None
    for node in reversed(list(nodes(model.root))):
        node.refresh()
    model.audit()


def canonical(model):
    def subtree(node):
        return (node.name, node.token,
                None if node.gap is None else (node.gap.lo, node.gap.hi),
                tuple(subtree(c) for c in sorted(node.children, key=lambda c: c.lo)))
    return subtree(model.root)


def verify_step(model, target, sentinel, anchors):
    path = model.path(target)
    spine = set(model.path(sentinel))
    protected = {path[j] for j in anchors} | {path[0], path[-1]}
    for token, node in enumerate(nodes(model.root)):
        node.token = token
    interiors, strings = set(), []
    for start in nodes(model.root):
        if start in spine or start.token in interiors or start.name[0] != 'owner':
            continue
        for first in start.children:
            current, run = first, []
            while (current not in spine and current not in protected
                   and current.token not in interiors and current.gap is None
                   and len(current.children) == 1):
                run.append(current.token)
                current = current.children[0]
            if run and current.token not in interiors and current.name != start.name:
                interiors.update(run)
                strings.append((start.token, tuple(run), current.token))
    shortened = deepcopy(model)
    contract(shortened, interiors)
    positions = {node.token: j for j, node in enumerate(shortened.path(target))}
    projected = sorted(positions[path[j].token] for j in anchors)
    removed_on_path = sum(node.token in interiors for node in path)
    q, s = model.write(target, depths=anchors)
    q_short, s_short = shortened.write(target, depths=projected)
    comparison = deepcopy(model)
    contract(comparison, interiors)
    assert canonical(comparison) == canonical(shortened)
    assert q_short == q - removed_on_path and s_short == s
    return dict(strings=len(strings), removed=len(interiors),
                removed_on_path=removed_on_path,
                contracted_away_from_path=len(interiors)-removed_on_path)


def check(count=30, seed=23, small_degree=1):
    plan = sparse_schedule(count, seed, small_degree)
    model = Model(count)
    totals = dict(steps=0, strings=0, removed=0, removed_on_path=0,
                  contracted_away_from_path=0)
    for target, anchors in zip(plan['order'], plan['schedule']):
        row = verify_step(model, target, count-1, anchors)
        totals['steps'] += 1
        for key, value in row.items():
            totals[key] += value
    assert model.root.mass == 0
    return totals


if __name__ == '__main__':
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=30)
    parser.add_argument('--seed', type=int, default=23)
    parser.add_argument('--small-degree', type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(check(args.count, args.seed, args.small_degree), indent=2))
