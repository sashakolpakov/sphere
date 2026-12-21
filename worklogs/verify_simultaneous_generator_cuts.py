"""Test simultaneous generator cuts against literal directed turns and signed columns."""

from collections import Counter
from random import Random

from verify_opposite_return_cuts import difference, matrix, no_k4
from verify_residue_complements import cycles, inv
from verify_signed_parallel_turns import rank
from verify_three_active_roles import ids

rng = Random(96116)
stats = Counter()


def split_types(owners, chosen, ends):
    # 0 means p channels and q predecessor/successor. 1 exchanges the roles.
    graph = {owner: set() for owner in owners if owner not in chosen}
    touched = {}
    for owner, neighbors in graph.items():
        for i in owners[owner]:
            if i in touched:
                other = touched[i]
                neighbors.add(other)
                graph[other].add(owner)
            touched[i] = owner
    kinds = {}
    while graph:
        start = next(iter(graph))
        todo, part, forced = [start], set(), set()
        while todo:
            here = todo.pop()
            if here in part:
                continue
            part.add(here)
            todo.extend(graph.pop(here))
            if len(owners[here] - ends) >= 3:
                forced.add(1 - here[0])
        if len(forced) > 1:
            return None
        choice = forced.pop() if forced else rng.randrange(2)
        for h in part:
            for i in owners[h] - ends:
                kinds[i] = choice
    return kinds


def cycle_rank(edges):
    parent = {i: i for e in edges for i in e}

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    extra = 0
    for a, b in edges:
        x, y = root(a), root(b)
        extra += x == y
        parent[x] = y
    return extra


def potentials(adj, faces, m, b):
    p, q, a, z = adj
    n = len(p)
    k = tuple(z[a[q[p[i]]]] for i in range(n))
    reps = [c[0] for c in cycles(k)]
    assert all(faces[i] == j for j, i in enumerate(reps))
    orbits = [ids(p, k), ids(q, k)]
    basis = []
    for side, classes in enumerate(orbits):
        assert 2 * len(cycles(adj[side])) + len(reps) <= n + 2 * len(set(classes))
        for r in sorted(set(classes)):
            val = Counter({j: int(classes[i] == r) for j, i in enumerate(reps)})
            h = [val[faces[i]] - val[faces[z[i]]] for i in range(n)]
            assert all(h[i] == h[a[i]] and (side == 0 or h[i] == 0) for i in range(n))
            assert not any(sum(v * val[j] for j, v in row.items()) for row in m)
            basis.append(val)
    size = rank(basis)
    assert size == sum(len(set(c)) for c in orbits) - 1
    assert size <= len(reps) - rank(m) <= size + b
    return orbits


def check_orbits(orbits, adj, faces, chosen, b, d):
    coarse, fine = [], []
    for (s, _), i in chosen.items():
        j = adj[3 - s][i]
        a = orbits[s]
        coarse.append(((s, a[i]), (s, a[j])))
        fine.append((faces[i], faces[j]))
    charge = cycle_rank(coarse) - cycle_rank(fine)
    assert b <= d <= b + charge
    if not b:
        assert charge == d
        stats["full mixed"] += len({x[0] for x in chosen}) == 2
        stats["nonzero charge"] += charge > 0


def sample(p, q):
    if len(set(ids(p, q))) > 1:
        return
    n = len(p)
    adj = (p, q, inv(p), inv(q))
    owners = {(s, j): set(c) for s in range(2) for j, c in enumerate(cycles(adj[s]))}
    beta = n - len(owners) + 1
    faces, _, m = matrix(p, q)
    b = beta - rank(m)
    orbits = potentials(adj, faces, m, b)
    for _ in range(6):
        chosen = {}
        ends = set()
        for owner in rng.sample(list(owners), len(owners)):
            r = adj[owner[0]]
            choices = [
                i
                for i in sorted(owners[owner] - ends)
                if r[i] != i and r[i] not in ends
            ]
            if choices and rng.randrange(5):
                i = rng.choice(choices)
                chosen[owner] = i
                ends.update((i, r[i]))
        kinds = split_types(owners, chosen, ends)
        if kinds is None:
            continue
        for i in set(range(n)) - ends:
            kinds.setdefault(i, rng.randrange(2))
        stats["mixed"] += len({x[0] for x in chosen}) == 2
        stats["shortened"] += any(
            len(c) >= 3 > len(c - ends)
            for owner, c in owners.items()
            if owner not in chosen
        )
        H = []
        # Remove t and its reverse t+2. At its start skip the incoming
        # strand t-1 on the other generator, and at its end strand t+1.
        removed = set()
        skip = {}
        for (s, _), i in chosen.items():
            j = adj[s][i]
            H.append(difference(faces[i], faces[adj[3 - s][i]]))
            removed.update(((i, s), (j, s + 2)))
            skip[i] = (s - 1) % 4
            skip[j] = s + 1
        assert set(skip) == ends
        d = beta - rank(m + H) + rank(H)
        assert b <= d <= b + rank(H)
        check_orbits(orbits, adj, faces, chosen, b, d)

        def half(i, t, skip=skip, kinds=kinds):
            if i in skip:
                return i, 0
            return i, 1 if (t - kinds[i]) % 4 in (0, 1) else -1

        links = []
        successor = {}
        for i in range(n):
            for t, r in enumerate(adj):
                if (i, t) in removed or skip.get(i) == t:
                    continue
                j = r[i]
                while skip.get(j) == t:
                    j = r[j]
                u = (t + 1) % 4
                successor[i, t] = (j, u)
                links.append(((t % 2, *half(i, t)), (t % 2, *half(j, u))))
        assert successor.keys() == set(successor.values())
        unseen = set(successor)
        columns = []
        while unseen:
            source = i, t = next(iter(unseen))
            col = Counter()
            while (i, t) in unseen:
                unseen.remove((i, t))
                col[half(i, t)] += 1 if t % 2 else -1
                i, t = successor[i, t]
            assert (i, t) == source
            columns.append(col)
        for i in kinds:
            for side in range(2):
                links.append(((side, i, 1), (side, i, -1)))
            columns.append(difference((i, 1), (i, -1)))
        no_k4(links)
        deg = Counter(i for edge in links for i in edge)
        assert len(deg) == 2 * (n + len(kinds))
        assert all(x == (2 if i in ends else 3) for (_, i, _), x in deg.items())
        actual = beta + len(kinds) - rank(columns)
        assert 0 <= actual <= d
        stats["strict gain"] += actual < d
        stats["passes"] += b == 0
        stats["tests"] += 1


def main():
    for n in range(1, 25):
        for _ in range(20):
            p, q = (tuple(rng.sample(range(n), n)) for _ in (0, 1))
            sample(p, q)
    assert min(stats.values()) > 0
    print(stats)


if __name__ == "__main__":
    main()
