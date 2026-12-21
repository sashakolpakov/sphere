"""Verify common-word cosets and free alignment in a finite group of labels."""

from collections import Counter, defaultdict
from itertools import permutations

from verify_partial_schreier_quotients import canonical, recover

identity = (0, 1, 2)
symmetric = set(permutations(identity))
r = (1, 0, 2)
s = (0, 2, 1)


def mul(*words):
    g = identity
    for h in words:
        g = tuple(h[i] for i in g)
    return g


def inv(g):
    return tuple(g.index(i) for i in identity)


def generated(words):
    generators = list(words)
    todo = [identity]
    known = {identity}
    for g in todo:
        for h in generators:
            v = mul(g, h)
            if v not in known:
                todo.append(v)
                known.add(v)
    return known


def loop_group(edges, root):
    graph = defaultdict(list)
    for i, j, h in edges:
        graph[i].append((j, h))
        graph[j].append((i, inv(h)))
    paths = {root: identity}
    todo = [root]
    generators = set()
    for i in todo:
        for j, h in graph[i]:
            t = mul(paths[i], h)
            if j not in paths:
                paths[j] = t
                todo.append(j)
            generators.add(mul(t, inv(paths[j])))
    return generated(generators), paths


def check(orientation, laps):
    # Two 3-cycles, each having an order-two transporter round it. Three copies
    # of each orbit upstairs with noninvertible tails and a partial involution.
    g = tuple((x // 3) * 3 + (x + 1) % 3 for x in range(6))
    h = tuple((x + 3) % 6 for x in range(6))
    labels = (identity, identity, r, identity, identity, s)
    pi = []
    shift = []
    start = []
    for block in range(6):
        start.append(len(pi))
        for i in range(3 * laps):
            pi.append(3 * (block % 2) + i % 3)
            shift.append(start[-1] + (i + 1) % (3 * laps))
        pi.append(3 * (block % 2))
        shift.append(start[-1] + 1)
    assert len(set(shift)) < len(pi)
    m = len(pi)
    assert all(pi[j] == g[pi[i]] for i, j in enumerate(shift))

    bridges = {start[0] + k: start[1] + k for k in range(3)}
    bridges.update({start[1] + k: start[0] + k for k in range(3)})
    bridges[start[0] + 3 * laps] = start[3]
    bridges[start[1] + 3 * laps] = start[2]
    bridges[start[4]] = start[5]
    if orientation:
        bridges = {b: a for a, b in bridges.items()}
    assert all(pi[j] == h[pi[i]] for i, j in bridges.items())
    assert {pi[i] for i in bridges} == set(range(6))

    walks = [(i, j, labels[pi[i]]) for i, j in enumerate(shift)]
    arrows = walks + [(i, j, identity) for i, j in bridges.items()]
    paid = [(start[0], start[4])]
    expanded = arrows + [(i, j, identity) for i, j in paid]
    local = []
    corrections = set()
    total, base_paths = loop_group(expanded, 0)
    assert len(base_paths) == m
    needed = 0
    orbit_budget = 0
    for idx in start:
        _, C = loop_group(walks, idx)
        counts = Counter(pi[i] for i in C)
        f = min(counts.values())
        root = next(i for i in C if counts[pi[i]] == f)
        local.extend((i, j) for i in C for j in C if i < j and pi[i] == pi[j])
        H, _ = loop_group(arrows, root)
        K, _ = loop_group([(i, g[i], labels[i]) for i in range(6)], pi[root])
        index = len(K) // len(K & H)
        assert index == len({frozenset(mul(k, g) for k in H) for g in K}) <= f
        state = H
        additions = 0
        while K - state:
            word = min(K - state)
            state = generated(state | {word})
            additions += 1
            t = base_paths[root]
            corrections.add(mul(t, word, inv(t)))
        assert additions <= f.bit_length() - 1
        needed += additions
        orbit_budget += f.bit_length() - 1

    # Two original components, four orbit identifications, only one paid.
    assert len(loop_group(arrows, 0)[1]) < m
    answer, _ = recover([shift], [bridges], m, local + paid)
    assert answer == canonical(pi)
    assert generated(total | corrections) == symmetric
    if laps % 2 == 0:
        assert total == {identity} and needed > 0
    else:
        assert total == symmetric
    return needed, orbit_budget


def check_path_failure(n):
    # If only endpoints lift, the last site can use the same *target* as
    # the start, but the unique reduced connecting paths disagree in Z.
    pi = [i % n for i in range(n + 1)]
    d = [*range(1, n + 1), 1]
    assert all(pi[d[i]] == (pi[i] + 1) % n for i in range(n + 1))
    label = [1] + [0] * (n - 1)
    assert label[0] - (-sum(label[1:])) == 1


def main():
    for laps in (1, 2, 4):
        for direction in (False, True):
            used, budget = check(direction, laps)
            print(laps, direction, used, budget)
    for n in (2, 7, 13):
        check_path_failure(n)


if __name__ == "__main__":
    main()
