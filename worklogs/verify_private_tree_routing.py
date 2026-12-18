"""Erase private pairs, reconstruct a path closure using only local plane turns."""

from collections import defaultdict
from random import Random

from verify_fixed_paired_prefix_transfer import fixed_prefixes, from_cycles
from verify_quartet_tree_path_equations import random_tree
from verify_permutation_cycle_splits import planar
from verify_tree_shore_positive_cycles import compose, cycles
from verify_two_packet_clock_trees import orbit_names


def double_tree(q, r, t0):
    if not planar(q, r):
        return
    owner = orbit_names(q)
    grouped = defaultdict(list)
    for v, vertex in enumerate(cycles(q)):
        for d in vertex:
            colour = int(d % 4 in (0, 3))
            key = (colour, v, owner[r[d]])
            grouped[key].append(d)
    by_dart = {d: key for key, slot in grouped.items() for d in slot}
    seen = set()
    count = 0
    for seed in range(len(q)):
        if t0[seed] == seed or seed in seen:
            continue
        source = [seed]
        count += 1
        while source:
            d = source.pop()
            if d in seen:
                continue
            key = by_dart[d]
            block = grouped[key]
            opposite = grouped[by_dart[r[d]]]
            if key[1] != key[2]:
                si = block.index(d)
                di = opposite.index(r[d])
                for k in range(len(block)):
                    assert r[block[(si+k) % len(block)]] == opposite[(di-k) % len(opposite)]
            for a in block:
                assert r[t0[a]] == 4*(r[a]//4) + (3 if r[a]%4 == 0 else 0)
                seen.add(a)
            source.extend(t0[a] for a in block if t0[a] not in seen)
    private_classes = sum(key[0] == 0 for key in grouped)
    assert count == 1 + private_classes - len(cycles(q))


def check(contour, seeded):
    n = len(contour)//4
    f = from_cycles([contour], 4*n)
    r, _ = fixed_prefixes(n)
    t0 = from_cycles([[4*i+1, 4*i+2] for i in range(n)], 4*n)
    q = compose(t0, f)
    double_tree(q, r, t0)
    owner = orbit_names(q)
    graph = defaultdict(list)
    for d in range(4*n):
        if t0[d] != d:
            graph[owner[d]].append((owner[t0[d]], d))
    turns = {}
    positions = {}
    dependency = {}
    for i in range(n):
        h, k = 4*i+3, 4*i
        start, end = owner[h], owner[k]
        stack, visited = [start], {start: None}
        while end not in visited:
            v = stack.pop()
            for w, d in graph[v]:
                if w not in visited:
                    visited[w] = v, d
                    stack.append(w)
        path = []
        while end != start:
            end, d = visited[end]
            path.append(d)
        path.reverse()
        dependency[i] = {d//4 for d in path}
        before, after = [(h, 0)], []
        for d in path:
            after.append((d, 1))
            before.append((t0[d], -1))
            positions[(d, 1)] = k
            positions[(t0[d], -1)] = h
        after.append((k, 0))
        for a, b in zip(before, after):
            assert a not in turns and b not in turns and owner[a[0]] == owner[b[0]]
            turns[a], turns[b] = b, a
    numerical = {d: j for j, d in enumerate(contour)}
    for vertex in cycles(q):
        expanded = []
        for d in vertex:
            if t0[d] == d:
                expanded.append((d, 0))
                continue
            local = [(d,s) for s in (-1,1) if (d,s) in turns]
            expanded += sorted(local, key=lambda x: (numerical[positions[x]] - numerical[t0[d]]) % (4*n))
        index = {x: j for j, x in enumerate(expanded)}
        chords = [(index[x], index[turns[x]]) for x in expanded if index[x] < index[turns[x]]]
        assert not any(a < c < b < d for a,b in chords for c,d in chords)
    old_closure = set(seeded)
    while True:
        extra = {i for i, needs in dependency.items() if needs <= old_closure} - old_closure
        if not extra:
            break
        old_closure.update(extra)
    pairs = {}
    for i in seeded:
        a, b = 4*i+1, 4*i+2
        pairs[a], pairs[b] = b, a
    while True:
        size = len(pairs)
        for h in range(3, 4*n, 4):
            current = (h, 0)
            while True:
                d, direction = turns[current]
                if direction == 0:
                    a, b = r[h], r[d]
                    assert t0[a] == b
                    pairs[a], pairs[b] = b, a
                    break
                if d not in pairs:
                    break
                current = (pairs[d], -direction)
        if size == len(pairs):
            break
    assert {d//4 for d in pairs} == old_closure
    return len(old_closure) == n


if __name__ == "__main__":
    rng = Random(457455)
    decoded = 0
    for n in range(1, 14):
        for _ in range(100):
            contour = random_tree(rng, n)
            decoded += check(contour, [i for i in range(n) if rng.randrange(5) == 0])
    print("1300 local noncrossing routing and closure checks;", decoded, "complete decodings.")
