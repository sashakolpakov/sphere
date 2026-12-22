"""Decode layers with only the exposed slot lists and marked split records."""

from collections import Counter, defaultdict
from itertools import product
from random import Random

from verify_residue_complements import cycles
from verify_tight_chains import describe, path, recover
from verify_tree_return_bijection import paths
from verify_two_hub_rotations import inv, mul, o, plane


def vertices(p):
    return {i: j for j, z in enumerate(cycles(p)) for i in z}


def layers(P, R, Q, special, tree):
    n = len(P)
    rot = [dict(enumerate(P)), dict(enumerate(R, n))]
    rot[1] = {i: n + j for i, j in rot[1].items()}
    S = {**rot[0], **{j: i for i, j in rot[1].items()}}
    vert = {**vertices(P), **{n + i: n + j for i, j in vertices(R).items()}}
    forests = [[], [], []]
    todo = set(tree)
    levels = defaultdict(list)
    tags = {}

    def add(e, f, first):
        slots = e, f, n + e, n + f
        edges = [(2, e, n + e), (2, f, n + f), (0, e, f), (1, n + e, n + f)]
        parts = [(r, x, y, path(forests[r], vert[x], vert[y])) for r, x, y in edges]
        if first:
            h = 0
        else:
            if parts[0][3] is None:
                return False
            assert parts[0][3] and parts[1][3] is None
            h = max(t for r, x, y, p in parts if p for t in p) + 1
        # Each slot knows whether it is e or f and whether its bank splits.
        for r, x, y, p in parts:
            if p is None:
                forests[r].append((vert[x], vert[y], h))
            if r != 2:
                tags[x], tags[y] = (0, p is not None), (1, p is not None)
        start = next(((r, x, y) for r, x, y, p in parts if p and h - 1 in p), None)
        assert not h or start
        levels[h].append(
            (slots, start, [(r, x, y) for r, x, y, p in parts if p is not None])
        )
        return True

    add(*special, True)
    while todo:
        chosen = next(e for e in todo if add(e, Q[e], False))
        todo.remove(chosen)
    return levels, tags, [*rot, S]


def circuit(perm, i):
    z = [i]
    while perm[z[-1]] != i:
        z.append(perm[z[-1]])
    return z


def components(slots, links):
    live = set(slots)
    while live:
        group = {min(live)}
        while True:
            more = group | {
                j for _, x, y in links if x in group or y in group for j in (x, y)
            }
            if more == group:
                break
            group = more
        live -= group
        yield group


def decode(P, R, Q, special, tree, stats):
    levels, tags, rotations = layers(P, R, Q, special, tree)
    n = len(P)
    # addr and raw are an encoder / verification dictionary. The decoder
    # works entirely on local slot numbers in live, kind and the records.
    addr, raw, kind = {}, {}, {}
    live = [{}, {}, {}]
    reserved = set()
    bank = {}

    def introduce(slot):
        assert slot not in addr
        r = int(slot >= n)
        z = circuit(rotations[r], slot)
        start = len(addr)
        for j, x in enumerate(z):
            assert x not in addr
            i = start + j
            addr[x] = i
            raw[i] = x
            kind[i] = tags[x]
            bank[i] = r
            live[r][i] = start + (j + 1) % len(z)
            live[2][i] = start + (j + (1 if not r else -1)) % len(z)
        return start

    def apply(r, x, y):
        assert (r, x) not in reserved and (r, y) not in reserved
        assert x != y
        reserved.update(((r, x), (r, y)))
        a, b = raw[x], raw[y]
        assert (a % n == b % n) if r == 2 else Q[a % n] == b % n
        p = live[r]
        p[x], p[y] = p[y], p[x]

    for slot in levels[0][0][0]:
        if slot not in addr:
            introduce(slot)
    e, f, g, h = [addr[s] for s in levels[0][0][0]]
    for edge in ((2, e, g), (2, f, h), (0, e, f), (1, g, h)):
        apply(*edge)
    marks = set(raw)
    stats["layers"] = max(stats["layers"], len(levels) - 1)
    for t in range(1, len(levels)):
        current = levels[t]
        stats["width"] = max(stats["width"], len(current))
        chosen = [start for _, start, _ in current]
        splits = [edge for _, _, es in current for edge in es]
        reached = set()
        links = []
        for j in range(3):
            if j:
                marks = set(reached)
                chosen = [
                    edge
                    for edge in splits
                    if edge[1] in {raw[i] for i in reached}
                    or edge[2] in {raw[i] for i in reached}
                ]
            got = []
            for r, p in enumerate(live):
                es = [(addr[x], addr[y]) for a, x, y in chosen if a == r]
                todo = set(p) & marks
                while todo:
                    z = circuit(p, min(todo))
                    todo.difference_update(z)
                    use = [edge for edge in es if edge[0] in z]
                    assert all(y in z for _, y in use)
                    record = describe(z, use, marks, stats)
                    got.extend((r, x, y) for x, y in recover(z, record))
            assert len(got) == len(chosen)
            stats["round" + str(j)] += len(got)
            for edge in chosen:
                splits.remove(edge)
            for r, x, y in got:
                apply(r, x, y)
                reached.update((x, y))
            links += got
        assert not splits
        marks = set()
        groups = list(components(reached, links))
        assert len(groups) == len(current)
        for group in groups:
            old = {bank[i]: i for i in group if not kind[i][0]}
            side = {bank[i]: i for i in group if kind[i][0]}
            assert len(old) == 2 and len(group) == len(side) + 2
            for r, i in old.items():
                assert (r in side) == kind[i][1]
                if r not in side:
                    # Only the encoder uses raw names to emit the new list.
                    side[r] = introduce(r * n + Q[raw[i] % n])
                    apply(r, i, side[r])
            apply(2, side[0], side[1])
            marks.update([*old.values(), *side.values()])
    assert len(addr) == 2 * n and len(reserved) == 4 * n
    stats["decoded"] += 1


def check(P, R, Q, stats):
    n, m = len(P), len(P) // 2
    assert all(plane(u, v) and o(u, v) == 1 for u, v in ((P, R), (P, Q), (R, Q)))
    ids = vertices(mul(R, inv(P)))
    edges = [(ids[i], ids[P[i]]) for i in range(n)]
    pairs = cycles(Q)
    for j, pair in enumerate(pairs):
        trees = [
            t for t in product(*(pairs[:j] + pairs[j + 1 :])) if paths(m, edges, t)
        ]
        if len(trees) == 1:
            decode(P, R, Q, pair, trees[0], stats)


def chain(m):
    # The first two edges give a path of length two. Each square
    # doubles the last edge and extends the path by one edge.
    n = 2 * m
    verts = [[0], [0, 1], [1]]
    for i in range(2, n, 2):
        verts[-2].append(i)
        verts[-1].extend((i, i + 1))
        verts.append([i + 1])
    P, R = [None] * n, [None] * n
    for j, z in enumerate(verts):
        p = [P, R][j % 2]
        for a, b in zip(z, z[1:] + z[:1]):
            p[a] = b
    Q = [i ^ 1 for i in range(n)]
    return tuple(P), tuple(R), tuple(Q)


def main():
    rng = Random(704637)
    stats = Counter()
    for m in range(1, 9):
        n = 2 * m
        check(*chain(m), stats)
        for _ in range(600):
            P = list(range(1, n)) + [0]
            R = P.copy()
            free = list(range(n))
            for _ in range(m):
                j = rng.randrange(len(free) - 1)
                a, b = free[j : j + 2]
                del free[j : j + 2]
                p = rng.choice([P, R])
                p[a], p[b] = p[b], p[a]
            P, R = tuple(P), tuple(R)
            order = rng.sample(range(n), n)
            q = list(range(n))
            for a, b in zip(order[::2], order[1::2]):
                q[a], q[b] = b, a
            Q = tuple(q)
            if all(plane(p, Q) and o(p, Q) == 1 for p in (P, R)):
                check(P, R, Q, stats)
    P, R, Q = chain(64)
    decode(P, R, Q, (0, 1), tuple(range(2, 128, 2)), stats)
    assert stats["width"] >= 2 and stats["layers"] >= 63 and stats["round2"]
    print("Acyclic tree decoding", stats)


if __name__ == "__main__":
    main()
