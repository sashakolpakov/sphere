"""Verify owner identifications and the address-free readback of the seed forest."""

from collections import Counter, defaultdict
from random import Random

import verify_parallel_turns as turns

rng = Random(42181)
stats = Counter()


class Components:
    def __init__(self, vertices):
        self.p = {v: v for v in vertices}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def join(self, x, y):
        a, b = self.find(x), self.find(y)
        self.p[a] = b
        return a != b

    def count(self):
        return len({self.find(x) for x in self.p})


def encode_paths(links, cross, cut, sites):
    # Capture the terminal and splice lists from the independent decoder.
    recover, reduce = turns.recover_parallel, turns.reduce_chart
    data = {}

    def capture(*args):
        data["partners"] = recover(*args)
        return data["partners"]

    def save(*args):
        data["output"] = reduce(*args)
        return data["output"]

    try:
        turns.recover_parallel = capture
        turns.reduce_chart = save
        chart = turns.encode(links, cross, cut, sites)
    finally:
        turns.recover_parallel = recover
        turns.reduce_chart = reduce
    return data["partners"], *data["output"], chart


def forest_record(owners, edges, classes):
    # Edge i has endpoint (i,0) on the physical side, (i,1) on the copy.
    # Initially each endpoint uses an arbitrary name local to its owner.
    sets = Components(owners)
    tree = defaultdict(list)
    local = defaultdict(list)
    rest = []
    order = rng.sample(range(len(edges)), len(edges))
    for i in order:
        x, y = edges[i]
        local[x].append((i, 0))
        local[y].append((i, 1))
        if sets.join(x, y):
            tree[x].append(((i, 0), y))
            tree[y].append(((i, 1), x))
        else:
            rest.append(i)
    assert sets.count() == classes
    assert len(edges) - len(rest) == len(owners) - classes
    addresses = {}
    for own in owners:
        rng.shuffle(local[own])
        for j, x in enumerate(local[own]):
            addresses[x] = j

    # Serialize parent and child bits in preorder. No component names occur.
    sequence, records = [], []

    def visit(v, parent):
        sequence.append(v)
        child = sorted(tree[v], key=lambda z: addresses[z[0]])
        flags = []
        for i, side in local[v]:
            code = "extra" if i in rest else ("parent" if i == parent else "child")
            flags.append((code, side))
        records.append(flags)
        for (i, _), w in child:
            if i != parent:
                visit(w, i)

    for v in rng.sample(list(owners), len(owners)):
        if v not in sequence:
            visit(v, None)
    extra = [[], []]
    for v in sequence:
        for i, side in local[v]:
            if i in rest:
                extra[side].append(i)
    perm = [extra[1].index(i) for i in extra[0]]
    decoded = read_records(records, perm)

    # Compare against the input only after reconstructing the matching.
    actual = {
        (sequence.index(v), j): (i, s)
        for v in sequence
        for j, (i, s) in enumerate(local[v])
    }
    assert len(decoded) == len(edges)
    for u, v in decoded:
        i, s = actual[u]
        assert actual[v] == (i, 1 - s)
    return sets, len(rest)


def read_records(records, perm):
    result = []
    pending = []
    other = [[], []]
    for i, flags in enumerate(records):
        parents = [j for j, (role, _) in enumerate(flags) if role == "parent"]
        if pending:
            (j,) = parents
            source = pending.pop()
            assert flags[j][1] != records[source[0]][source[1]][1]
            result.append((source, (i, j)))
        else:
            assert not parents
        pending.extend(
            (i, j) for j in reversed(range(len(flags))) if flags[j][0] == "child"
        )
        for j, (code, side) in enumerate(flags):
            if code == "extra":
                other[side].append((i, j))
    assert not pending and sorted(perm) == list(range(len(other[1])))
    result.extend((other[0][i], other[1][j]) for i, j in enumerate(perm))
    return result


def audit(links, cross, cut=(), isolated=()):
    sites = {p: q for (p, _), (q, _) in cross.items()}
    for i, j in isolated:
        turns.pair(sites, i, j)
    comp = Components(sites)
    for (u, _), (v, _) in links.items():
        comp.join(u, v)
    owner = {x: comp.find(x) for x in sites}
    owners = set(owner.values())
    q = Components(owners)
    for x, y in sites.items():
        q.join(owner[x], owner[y])
    cols = turns.circuits(links, cross)
    rank = turns.rank([[u for u, _ in c if u < sites[u]] for c in cols])
    defect = len(sites) // 2 - len(owners) + q.count() - rank
    assert defect >= 0
    parallel, hidden, terminals, events, chart = encode_paths(links, cross, cut, sites)
    wires, initial, local, codes, targets, _, copy, _ = chart

    def side(slot):
        return owner[slot[0] if len(slot) == 2 else slot[1]]

    for x, y in list(parallel.items()) + list(wires.items()) + list(local.items()):
        assert side(x) == side(y)
    edges = []
    for t, u, given in terminals:
        if not given:
            continue
        if (t, 0) in parallel:
            assert owner[t] == owner[u]
        else:
            edges.append((owner[u], owner[t]))
    for tag, p, _, ports in events:
        if tag == "seed":
            assert all(
                u in hidden and side(u) == side(p) and side(copy[u]) == side(copy[p])
                for u in ports
            )
            edges.append((side(p), side(copy[p])))
    for _, ps in list(codes.values()) + list(targets.values()):
        assert len({side(t) for t in ps}) == 1
    assert len(edges) <= len(owners) - q.count() + defect + len(cut)
    forest, extras = forest_record(owners, edges, q.count())
    assert extras <= defect + len(cut)
    for p, c in initial.items():
        assert forest.find(side(p)) == forest.find(side(c))
    for i, j in sites.items():
        assert forest.find(owner[i]) == forest.find(owner[j])
    for p in codes:
        assert forest.find(side(p)) == forest.find(side(copy[p]))
    stats["full span" if not defect else "extra defect"] += 1
    stats["forest"] += len(edges) - extras
    stats["extra"] += extras
    stats["deletions"] += len(cut)
    # Also check the underlying decoder, with a fresh elimination.
    turns.check(links, cross, strip=cut, isolated=isolated)


def main():
    # Dipoles in arbitrary chains and circuits give full cycle span.
    for m in range(1, 26):
        a, c = {}, {}
        for t in range(m):
            for j, k in enumerate(rng.sample(range(3), 3)):
                turns.pair(a, (2 * t, j), (2 * t + 1, j))
                turns.pair(c, (2 * t + 1, j), (2 * ((t + 1) % m), k))
        assert not stats["extra"]
        audit(a, c, isolated=[(2 * m, 2 * m + 1)])
    assert not stats["extra defect"] and not stats["extra"]
    # Mixtures of cubic components, loops, sparse connections and
    # independent port maps. K4 components need one removed link each.
    for _ in range(180):
        a, c, strip = {}, {}, []
        n = 0
        for _ in range(rng.randint(2, 7)):
            if rng.randrange(4) == 0:
                for i in range(4):
                    for j in range(i):
                        turns.pair(a, (n + i, j), (n + j, i - 1))
                strip.append((n + 1, 0))
                n += 4
            else:
                t = 2 * rng.randint(1, 3)
                for i in range(t):
                    turns.pair(a, (n + i, 0), (n + (i + 1) % t, 1))
                    if i % 2 == 0:
                        turns.pair(a, (n + i, 2), (n + i + 1, 2))
                n += t
        sites = rng.sample(range(n), n)
        for u, v in zip(sites[::2], sites[1::2]):
            for j, k in enumerate(rng.sample(range(3), 3)):
                turns.pair(c, (u, j), (v, k))
        audit(a, c, strip)
    assert stats["extra"] and stats["forest"] and stats["deletions"]
    print(stats)


if __name__ == "__main__":
    main()
