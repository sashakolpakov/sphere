"""One uniform routing phase, with optional linear odd-key initialization.

This checks the routing reduction, not an asymptotic cost estimate. Optional
first-visit retirement selects sole, largest, or a fraction of birth cohorts.
"""
from random import Random

from forward_tree_model import Model, geometric_depths


def run(count=8, seed=1729, denominator=1, retire_single_cohort=False,
        retire_birth_heavy=False, retire_fraction=False, small_degree=8,
        direct=False, no_geometric=False, rank_frontier=False,
        audit_components=False, retire_frontier_above=None):
    assert count >= 2
    assert sum((retire_single_cohort, retire_birth_heavy, retire_fraction,
                retire_frontier_above is not None)) <= 1
    assert small_degree >= 1
    assert retire_frontier_above is None or retire_frontier_above >= 1
    if audit_components:
        assert direct and no_geometric, 'Component debt is checked for the direct policy'
        from frontier_component_potential import ComponentAudit
        component_audit = ComponentAudit()
    model = Model(count if direct else 2 * count - 1)
    initial, suffixes = [], {}
    for target in (() if direct else range(1, 2 * count - 1, 2)):
        initial.append(model.write(target))
        if count <= 32:
            model.audit_birth_suffixes(suffixes)
    if initial:
        assert initial[0] == (2, 0)
        assert all(row == (6, 2) for row in initial[1:])
    edges = model.audit() - 1
    assert edges <= 8 * (count - 1)
    targets = list(range(count) if direct else range(0, 2 * count - 1, 2))
    if not direct:
        assert all(model.gaps[x].lo == model.gaps[x].hi == x for x in targets)
    Random(seed).shuffle(targets)
    model.freeze()
    candidates, retired = {}, {}
    birth_frontiers, visits = {}, {}
    rows, anchors, fresh, retirements = [], [], 0, 0
    base_chords = birth_slots = selected_slots = 0
    max_pending = 0
    for target in targets:
        if audit_components:
            component_audit.before(model, target)
            selected_before = selected_slots
        path = model.path(target)
        for node in path:
            if node.name[0] != 'b':
                visits[node.token] = visits.get(node.token, 0) + 1
                if node.token in birth_frontiers:
                    assert visits[node.token] <= birth_frontiers[node.token]
        distance = len(path) - 1
        first_old = next((j for j, v in enumerate(path) if v.frozen), len(path))
        depths = (set() if no_geometric else
                  set(geometric_depths(min(first_old, distance), denominator)))
        base_marks = depths | {0, distance}
        if first_old < len(path):
            base_marks.add(first_old)
            base_marks.update(j for j in range(first_old, len(path))
                              if path[j].gap is not None or len(path[j].children) >= 2)
        base_chords += len(base_marks - {0, distance})
        assert all(not any(lo <= target <= hi for lo, hi in retired.get(v.token, ()))
                   for v in path)
        for j, node in enumerate(path):
            for child, lo, hi in candidates.get(node.token, ())[:]:
                if not lo <= target <= hi:
                    continue
                assert node.gap is None
                assert j + 1 < len(path) and path[j + 1] is child
                assert child.pending
                child.pending = False
                depths.add(j + 1)
                candidates[node.token].remove((child, lo, hi))
                retired.setdefault(node.token, []).append((lo, hi))
                retirements += 1
        rows.append(model.write(target, sweep=True, depths=depths))
        anchors.append(model.last_anchors[:])
        fresh += model.last_fresh_length
        for node in reversed(model.last_births):
            degree = len(node.children)
            birth_slots += degree
            number = 0
            if retire_fraction:
                number = degree if degree <= small_degree else min(degree, 1 + degree // 8)
            elif retire_birth_heavy or (retire_single_cohort and degree == 1):
                number = min(1, degree)
            if retire_frontier_above is not None:
                children = [child for child in node.children
                            if child.frontier > retire_frontier_above]
                number = len(children)
            else:
                children = sorted(node.children, key=lambda v: (
                    -(v.frontier if rank_frontier else v.mass), v.lo))[:number]
            selected_slots += number
            candidates[node.token] = [(child, child.lo, child.hi) for child in children]
            for child in children:
                assert not child.pending
                child.pending = True
            node.refresh()
            birth_frontiers[node.token] = node.frontier
            if retire_frontier_above is not None:
                assert node.frontier <= retire_frontier_above * degree
        model.root.refresh()
        if audit_components:
            component_audit.after(model, selected_slots - selected_before)
        if count <= 32:
            model.audit()
            model.audit_birth_suffixes(suffixes)
            if retire_frontier_above is not None:
                stack, component_roots = [model.root], [model.root]
                gap_count = pending_count = 0
                while stack:
                    current = stack.pop()
                    gap_count += int(current.gap is not None)
                    for child in current.children:
                        if child.pending:
                            assert child.frontier > retire_frontier_above
                            component_roots.append(child)
                            pending_count += 1
                    stack.extend(current.children)
                assert sum(root.frontier - 1 for root in component_roots) == gap_count - 1
                assert retire_frontier_above * pending_count <= max(0, gap_count - 1)
                max_pending = max(max_pending, pending_count)
    cost = sum(row[0] for row in rows)
    chords = sum(row[1] for row in rows)
    assert cost <= fresh + edges + 3 * count
    assert chords <= base_chords + retirements <= base_chords + selected_slots
    assert birth_slots <= 2 * chords + 5 * count
    if retire_fraction:
        assert 8 * selected_slots <= birth_slots + 24 * (small_degree + 1) * count
        assert 6 * chords <= 8 * base_chords + (24 * small_degree + 29) * count
    elif retire_frontier_above is None:
        assert retirements <= 3 * count
    if retire_frontier_above is not None:
        assert sum(birth_frontiers.values()) <= retire_frontier_above * birth_slots
    if direct:
        assert cost == fresh + 2 * count and edges == 0
        assert cost <= 2 * sum(visits.values()) + 2 * count
        assert sum(visits.values()) <= sum(birth_frontiers.values())
    assert model.audit() == 1 and model.root.mass == 0
    return dict(count=count, seed=seed, denominator=denominator,
                retire_single_cohort=retire_single_cohort,
                retire_birth_heavy=retire_birth_heavy, retire_fraction=retire_fraction,
                small_degree=small_degree, direct=direct, no_geometric=no_geometric,
                rank_frontier=rank_frontier,
                retire_frontier_above=retire_frontier_above,
                max_pending=(max_pending if retire_frontier_above is not None
                             and count <= 32 else None),
                targets=targets,
                initial_edges=edges, initial_length=sum(r[0] for r in initial),
                initial_chords=sum(r[1] for r in initial), phase_length=cost,
                phase_chords=chords, base_chords=base_chords,
                birth_slots=birth_slots, selected_slots=selected_slots, fresh=fresh,
                non_b_visits=sum(visits.values()),
                birth_frontier_total=sum(birth_frontiers.values()),
                max_birth_frontier=max(birth_frontiers.values(), default=0),
                component_audit=(component_audit.report(selected_slots, count)
                                 if audit_components else None),
                retired_birth_cohorts=retirements, rows=rows, anchors=anchors)


if __name__ == '__main__':
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=8, help='number of final random keys')
    parser.add_argument('--seed', type=int, default=1729)
    parser.add_argument('--denominator', type=int, default=1)
    retirement = parser.add_mutually_exclusive_group()
    retirement.add_argument('--retire-single-cohort', action='store_true')
    retirement.add_argument('--retire-birth-heavy', action='store_true')
    retirement.add_argument('--retire-fraction', action='store_true')
    retirement.add_argument('--retire-frontier-above', type=int, metavar='B',
                            help='retire children with more than B visible ports')
    parser.add_argument('--small-degree', type=int, default=8)
    parser.add_argument('--direct', action='store_true')
    parser.add_argument('--no-geometric', action='store_true')
    parser.add_argument('--rank-frontier', action='store_true')
    parser.add_argument('--audit-components', action='store_true',
                        help='exact rational component-potential checks (small runs)')
    args = parser.parse_args()
    print(json.dumps(run(args.count, args.seed, args.denominator,
                         args.retire_single_cohort, args.retire_birth_heavy,
                         args.retire_fraction, args.small_degree, args.direct,
                         args.no_geometric, args.rank_frontier,
                         args.audit_components, args.retire_frontier_above), indent=2))
