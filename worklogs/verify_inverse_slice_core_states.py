"""Enumerate exact terminal matchings for pruned inverse-conjugate face-pair graphs."""

from collections import Counter
from heapq import heappop, heappush
from itertools import product

from regina import engine as regina

from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import cycles


def matching_edges(matching, sites):
    return [(sites[i], sites[j]) for i, j in enumerate(matching) if i < j]


def trace(node_count, edges, terminals):
    parents = list(range(node_count))
    degrees = [0] * node_count

    def root(i):
        while parents[i] != i:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i

    for a, b in edges:
        degrees[a] += 1
        degrees[b] += 1
        parents[root(a)] = root(b)
    assert max(degrees) <= 2 and all(degrees[i] <= 1 for i in terminals)
    groups = {}
    for i, site in enumerate(terminals):
        groups.setdefault(root(site), []).append(i)
    state = [-1] * len(terminals)
    for hits in groups.values():
        assert len(hits) <= 2
        if len(hits) == 2:
            i, j = hits
            state[i], state[j] = j, i
    return tuple(state)


def face_frame():
    v, u, _ = flag_matchings(regina.Example3.threeSphere())
    return list(cycles(v)), [(i, j) for i, j in enumerate(u) if i < j]


def cap_costs(faces, turns):
    # One bare fold contributes one pair of its three ports and no tetrahedron.
    costs = {tuple(-1 if (p-i) % 3 == i else (p-i) % 3 for i in range(3)): 0 for p in range(3)}
    while True:
        old = costs.copy()
        for caps in product(old, repeat=3):
            edges = turns.copy()
            for cap, face in zip(caps, faces[1:]):
                edges.extend(matching_edges(cap, face))
            for p in range(3):
                incoming = [faces[0][(p-i) % 3] for i in range(3)]
                state = trace(12, edges, incoming)
                cost = 1 + sum(old[cap] for cap in caps)
                costs[state] = min(cost, costs.get(state, cost))
        if old == costs:
            return costs


def local_transitions(faces, turns, costs):
    local = {}
    for a, b in product(costs, repeat=2):
        edges = turns + matching_edges(a, faces[2]) + matching_edges(b, faces[3])
        for phase in range(3):
            # The entry is at the left face; the new exit is read across a face gluing.
            opposite = [faces[1][(phase-i) % 3] for i in range(3)]
            state = trace(12, edges, list(faces[0]) + opposite)
            cost = 1 + costs[a] + costs[b]
            local[state] = min(cost, local.get(state, cost))
    return local


def concatenate(first, second):
    edges = matching_edges(first, range(6)) + matching_edges(second, range(3, 9))
    return trace(9, edges, (0, 1, 2, 6, 7, 8))


def wires(faces, turns, caps):
    costs = {}
    queue = []
    for phase in range(3):
        state = tuple([3 + (phase-i) % 3 for i in range(3)] + [(phase-i) % 3 for i in range(3)])
        costs[state] = 0
        heappush(queue, (0, state))
    local = local_transitions(faces, turns, caps)
    while queue:
        cost, state = heappop(queue)
        if cost != costs[state]:
            continue
        for transition, extra in local.items():
            new = concatenate(state, transition)
            if new not in costs or cost + extra < costs[new]:
                costs[new] = cost + extra
                heappush(queue, (costs[new], new))
    return costs


if __name__ == '__main__':
    faces, turns = face_frame()
    caps = cap_costs(faces, turns)
    costs = wires(faces, turns, caps)
    print('Caps and minimum costs:', caps)
    print('States by number of through strands and minimum cost:', sorted(Counter(
        (sum(value >= 3 for value in state[:3]), cost) for state, cost in costs.items()).items()))


def loop_witness(faces, turns):
    """Read each left-to-right strand with the paired inner faces as one generator."""
    switch = dict(turns + [(b, a) for a, b in turns])
    exterior = faces[0] + faces[1]
    stock = []
    for phase in range(3):
        forward = [(j, faces[3][(phase-i) % 3]) for i, j in enumerate(faces[2])]
        inner = {a: (b, 1) for a, b in forward}
        inner.update({b: (a, -1) for a, b in forward})
        traces = []
        for start in faces[0]:
            site = switch[start]
            exponent = 0
            while site in inner:
                dest, sign = inner[site]
                exponent += sign
                site = switch[dest]
            traces.append((exterior.index(site), exponent))
        stock.append(tuple(traces))
    return stock


if __name__ == '__main__':
    expected = {(0, 2): 15, (0, 3): 1, (1, 1): 18, (1, 2): 18,
                (2, 1): 18, (3, 0): 3}
    assert Counter((sum(value >= 3 for value in state[:3]), cost)
                   for state, cost in costs.items()) == expected
    assert sorted(caps.values()) == [0, 0, 0, 1]
    twist = loop_witness(faces, turns)
    assert twist == [((5, 1), (3, 0), (4, -2)), ((5, 2), (3, 0), (4, -1)),
                     ((2, 1), (3, 0), (0, -1))]
    print('One-loop through targets and signed exponents:', twist)
