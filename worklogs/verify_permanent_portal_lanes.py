"""Check extreme portal lanes and the components left by a batch of green cuts."""

from collections import defaultdict
from itertools import combinations_with_replacement, permutations

from verify_batched_portal_tree_cuts import batches
from verify_multiband_green_paths import build_insertions, disk_regions, ordered_slots


def regions(natural, outer, strands, chords):
    return [
        disk_regions(order, strands, chords[side], side)
        for side, order in enumerate(ordered_slots(natural, outer))
    ]


def check_extremes(natural, strands, plus, minus):
    predecessor = 0
    for label in natural:
        b, a = 2 * label, 2 * label - 1
        pred_lane = (predecessor, len(strands[predecessor]))
        assert plus[pred_lane] == plus[b, 0]
        assert minus[b, 0] == minus[a, len(strands[a])]
        assert minus[pred_lane] == minus[a, 0]
        predecessor = b


def components(plus, minus, omit):
    graph = defaultdict(set)
    for lane, pos in plus.items():
        if lane[0] not in omit:
            neg = minus[lane]
            graph[pos].add(neg)
            graph[neg].add(pos)
    component = {}
    for region in set(plus.values()) | set(minus.values()):
        if region in component:
            continue
        stack = [region]
        component[region] = region
        while stack:
            for neighbor in graph[stack.pop()]:
                if neighbor not in component:
                    component[neighbor] = region
                    stack.append(neighbor)
    return component


def check_neutrals(natural, strands, plus, minus, fresh, single_gap):
    neutral = {2 * i for i in fresh}
    assert all(not strands[b] for b in neutral)
    component = components(plus, minus, neutral)
    vertex_count = len(set(component.values()))
    assert vertex_count == len(neutral) + 1
    assert len(set(components(plus, minus, set()).values())) == 1
    hubs = {plus[b, 0] for b in neutral}
    if single_gap:
        assert len(hubs) == 1
        assert len({component[minus[b, 0]] for b in neutral}) == len(neutral)
    if natural[-len(fresh) :] == list(fresh):
        hub = plus[2 * natural[-1], 0]
        first = natural.index(fresh[0])
        predecessor = 2 * natural[first - 1] if first else 0
        assert hub == plus[predecessor, len(strands[predecessor])]
        for i in fresh:
            assert plus[2 * i, 0] == hub


def check_batch(state, neg, pos):
    natural, outer, strands, chords = state
    fresh = range(max(natural) + 1, max(natural) + len(neg) + 1)
    new_natural, new_outer, lines, arcs, _ = next(
        batches(natural, outer, strands, chords, neg, pos)
    )
    plus, minus = regions(new_natural, new_outer, lines, arcs)
    check_extremes(new_natural, lines, plus, minus)
    check_neutrals(new_natural, lines, plus, minus, fresh, len(set(neg)) == 1)
    removed = [x for x in new_outer if x not in fresh]
    sites = [p for p, x in enumerate(new_outer) if x in fresh]
    gaps = [j - before for before, j in enumerate(sites)]
    assert removed == list(outer) and gaps == list(pos)
    return new_natural, new_outer, lines, arcs


def check_rooted_paths(state, cohort):
    natural, _, strands, _ = state
    plus, minus = regions(*state)
    hub = plus[2 * natural[-1], len(strands[2 * natural[-1]])]
    # Include the lane to the negative append gap, even when the last b is used.
    last_lane = (2 * natural[-1], len(strands[2 * natural[-1]]))
    edges = {last_lane}
    targets = {minus[last_lane]}
    for i in cohort:
        b, a = 2 * i, 2 * i - 1
        assert hub == plus[b, 0]
        assert minus[b, 0] == minus[a, len(strands[a])]
        edges.update(((b, 0), (a, len(strands[a]))))
        targets.add(plus[a, len(strands[a])])
    assert sum(1 + b % 2 for b, _ in edges) <= 1 + 3 * len(cohort)
    graph = defaultdict(set)
    for lane in edges:
        graph[plus[lane]].add(minus[lane])
        graph[minus[lane]].add(plus[lane])
    reached = {hub}
    stack = [hub]
    while stack:
        for v in graph[stack.pop()] - reached:
            reached.add(v)
            stack.append(v)
    assert targets <= reached


def main():
    placement_checks = 0
    for h in range(1, 4):
        natural = list(range(1, h + 1))
        for outer in permutations(natural):
            strands, chords, _, _ = build_insertions(outer)
            state = (natural, outer, strands, chords)
            for neg in combinations_with_replacement(range(h + 1), 2):
                for pos in combinations_with_replacement(range(h + 1), 2):
                    check_batch(state, neg, pos)
                    placement_checks += 1
    natural = [1, 2, 3]
    outer = [3, 2, 1]
    strands = {b: [b] for b in range(1, 2 * len(natural) + 1)}
    strands[0] = []
    chords = [[(2 * i - 1, 2 * i) for i in natural] for _ in range(2)]
    state = (natural, outer, strands, chords)
    cohort = []
    batch_sizes = [3, 2, 4, 2, 3, 2, 2, 4]
    for k in batch_sizes:
        labels, order, _, _ = state
        h = len(labels)
        if cohort:
            check_rooted_paths(state, cohort)
            choices = sorted(order.index(i) + 1 for i in cohort)
        else:
            choices = list(range(h + 1))
        gaps = sorted(choices[j * len(choices) // k] for j in range(k))
        state = check_batch(state, [h] * k, gaps)
        cohort = list(range(h + 1, h + k + 1))
    check_rooted_paths(state, cohort)
    print(
        f"{placement_checks} mixed placements, {len(batch_sizes)} successive batches,"
        f" {len(state[0])} final handles"
    )


if __name__ == "__main__":
    main()
