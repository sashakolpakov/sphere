"""Recover a signed walk record cut once per query, from unpaired components."""

from random import Random

from verify_gap_tree_coset_intervals import random_tree
from verify_single_group_walks import single


def example(intervals, rng):
    k = len(intervals)
    # Each port pair has an unsigned name. The defining token of a new
    # variable has the opposite sign to its use on the query.
    var = {}
    orders = [[] for _ in range(k)]
    queries = []
    definitions = []
    for a, b in intervals:
        z = []
        for j in range(a, b + 1):
            t = len(var) + 1
            var[t] = j
            orders[j - 1].append(t)
            z.append(t)
        while len(z) > 1 and rng.randrange(8):
            j = rng.randrange(len(z) - 1)
            t = len(var) + 1
            var[t] = var[t + 1] = len(orders) + 1
            orders.append([t, t + 1])
            definitions.append(z[j : j + 2] + [-(t + 1)])
            z[j : j + 2] = [t]
        queries.append(z)
    return orders, var, queries, definitions


def verify(k, data, rng):
    orders, var, queries, definitions = data
    words = queries + definitions
    relative = {}
    order_index = {abs(t): i for i, t in enumerate(t for w in words for t in w)}
    for z in orders:
        for j, t in enumerate(sorted(z, key=order_index.get)):
            relative[t] = j
    single(
        [[var[abs(t)] if t > 0 else -var[-t] for t in w] for w in words],
        [[relative[t] for t in z] for z in orders],
    )
    ports = list(range(2 * len(var)))
    rng.shuffle(ports)
    start = {t: ports[2 * (t - 1)] for t in var}
    end = {t: ports[2 * (t - 1) + 1] for t in var}

    def first(t):
        return start[t] if t > 0 else end[-t]

    def last(t):
        return end[t] if t > 0 else start[-t]

    rotation = {}
    pairing = {}
    for z in orders:
        for j, t in enumerate(z):
            rotation[start[t]] = start[z[(j + 1) % len(z)]]
            rotation[end[t]] = end[z[j - 1]]
            pairing[start[t]] = end[t]
            pairing[end[t]] = start[t]
    turn = {}
    uncut = {}
    for j, w in enumerate(words):
        for i, a in enumerate(w):
            b = w[(i + 1) % len(w)]
            turn[last(a)] = first(b)
            if j >= k or i < len(w) - 1:
                uncut[last(a)] = first(b)
    # One known mate at each supplied pole, now attached by rooted tree order.
    nodes = [[] for _ in range(k + 1)]
    for j, z in enumerate(orders[:k]):
        nodes[j].append(start[z[0]])
        nodes[j + 1].append(end[z[0]])
    parts = {}
    reverse = {b: a for a, b in uncut.items()}
    for j, node in enumerate(nodes):
        queue = node[:1]
        for a in queue:
            if a in parts:
                assert parts[a] == j
                continue
            parts[a] = j
            queue.extend([rotation[a], uncut.get(a, reverse.get(a, a))])
        assert all(parts[a] == j for a in node)
    assert len(parts) == len(ports)
    known = {}

    def install(u, v):
        while u not in known:
            known[u] = v
            known[v] = u
            u = rotation[u]
            v = back[v]
        assert known[u] == v

    back = {b: a for a, b in rotation.items()}
    for j in range(k):
        install(nodes[j][-1], nodes[j + 1][0])
    starts = {last(w[-1]) for w in definitions}
    stops = {first(w[-1]) for w in definitions}
    while starts:
        pending = set()
        for a in starts:
            b = uncut[a]
            while b not in stops and b in known:
                b = uncut[known[b]]
            if b in stops:
                install(a, b)
            else:
                pending.add(a)
        assert len(pending) < len(starts)
        starts = pending
    assert known == pairing
    restored = uncut.copy()
    for a in set(ports) - set(uncut) - set(reverse):
        # The direction at the dangling port identifies a start.
        if a not in turn:
            b = known[a]
            while b in uncut:
                b = known[uncut[b]]
            restored[b] = a
    assert restored == turn


def main():
    rng = Random(5239)
    for k in range(5, 20):
        for _ in range(5):
            intervals = random_tree(k, (k + 1) // 2, rng)
            verify(k, example(intervals, rng), rng)
    print(
        "Recovered gap components, signed pairs and removed turns from the compressed walks."
    )


if __name__ == "__main__":
    main()
