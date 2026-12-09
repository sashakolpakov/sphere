"""Exhaust the local types for a gluing of two faces in a cubic multigraph."""
from collections import Counter
from itertools import combinations, permutations

PORTS = tuple(range(6))
MAPS = tuple(permutations(range(3, 6)))


def partial_matching(ports):
    """The unmatched ports lead to external faces."""
    if not ports:
        yield [], []
        return
    x, *others = ports
    for edges, outside in partial_matching(others):
        yield edges, [x] + outside
    for j, y in enumerate(others):
        for edges, outside in partial_matching(others[:j] + others[j+1:]):
            yield [(x, y)] + edges, outside


def neighbor_partitions(k, sizes=()):
    """Restricted growth strings enumerate unlabeled external neighbors."""
    if k == 0:
        yield ()
        return
    for i in range(len(sizes) + 1):
        if i == len(sizes):
            updated = sizes + (1,)
        elif sizes[i] < 3:
            updated = sizes[:i] + (sizes[i] + 1,) + sizes[i+1:]
        else:
            continue
        for suffix in neighbor_partitions(k-1, updated):
            yield (i,) + suffix


def exterior_graphs(pairs, capacities, j=0):
    if j == len(pairs):
        yield ()
        return
    a, b = pairs[j]
    for m in range(1 + min(capacities[a], capacities[b])):
        capacities[a] -= m
        capacities[b] -= m
        for tail in exterior_graphs(pairs, capacities, j+1):
            yield (m,) + tail
        capacities[a] += m
        capacities[b] += m


def visible_change(internal, outside, destination, face_map):
    # Trace the components of the graph of six ports. Every component
    # alternates old tracks with new face-map arcs.
    adjacent = [[] for _ in PORTS]
    for u, v in internal + list(zip(PORTS[:3], face_map)):
        adjacent[u].append(v)
        adjacent[v].append(u)
    seen = set()
    closed, new_edges = 0, []
    for initial in PORTS:
        if initial in seen:
            continue
        todo, ends = [initial], []
        seen.add(initial)
        while todo:
            u = todo.pop()
            if u in outside:
                ends.append(destination[u])
            for v in adjacent[u]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        if not ends:
            closed += 1
        else:
            assert len(ends) == 2
            new_edges.append(tuple(sorted(ends)))
    return closed, new_edges


def credit(edges):
    pairs = Counter(tuple(sorted(e)) for e in edges)
    return sum(m if u == v else m-1 for (u, v), m in pairs.items())


def run():
    seen_counts = Counter()
    maxima = {}
    for internal, outside in partial_matching(PORTS):
        for pattern in neighbor_partitions(len(outside)):
            q = max(pattern, default=-1) + 1
            external = dict(zip(outside, pattern))
            # Focal face nodes have labels -2 and -1.
            old_edges = [(a//3-2, b//3-2) for a,b in internal]
            old_edges += [(p//3-2, x) for p,x in external.items()]
            lost = credit(old_edges)
            left = {x for p,x in external.items() if p < 3}
            right = {x for p,x in external.items() if p >= 3}
            near2 = (-2,-1) in old_edges or bool(left & right)
            pairs = list(combinations(range(q),2))
            capacity = [3-pattern.count(i) for i in range(q)]
            transitions = [visible_change(internal, outside, external, m) for m in MAPS]
            for multiplicities in exterior_graphs(pairs, capacity):
                old_external = {uv for uv,m in zip(pairs,multiplicities) if m}
                near = near2 or any(((u in left and v in right) or
                                     (v in left and u in right))
                                    for u,v in old_external)
                for c, paths in transitions:
                    additional = Counter(paths)
                    earned = sum(m if u == v or (u,v) in old_external else m-1
                                 for (u,v),m in additional.items())
                    delta2 = 2*c + earned - lost
                    assert delta2 <= (4 if near else 0), (old_edges, paths)
                    key = ('near' if near else 'far', c)
                    seen_counts[key] += 1
                    maxima[key] = max(delta2,maxima.get(key,delta2))
    for key in sorted(seen_counts):
        print(key, seen_counts[key], maxima[key])
    print('Total',sum(seen_counts.values()))


if __name__ == '__main__':
    run()
