"""Verify the tree of odd cuts and the incremental pairing decoder."""

from collections import Counter, deque
from itertools import combinations, product
from random import Random

from verify_bank_exchange import cycles
from verify_binary_four_return_rank import rank
from verify_deleting_cubic_blocks import read_pairs
from verify_two_hub_rotations import c, cyc, inv, mul, o


def restricted(f, known):
    g = mul(f, tuple(known.get(i, i) for i in range(len(f))))
    ret = {}
    for i, j in enumerate(g):
        if i not in known:
            while j in known:
                j = g[j]
            ret[i] = j
    return ret


def recover(f, j, sent, bridges, stats):
    known = {}

    def pair(u, v):
        a, b = u // 3, v // 3
        assert a != b
        for h in range(3):
            assert 3 * a + h not in known and 3 * b + h not in known
            known[3 * a + h] = 3 * b + h
            known[3 * b + h] = 3 * a + h

    for a, b in sent:
        pair(a, b)
    mask = {v for e in bridges for v in e}
    decoded = read_pairs(f, known, mask, j)
    for a, b in decoded.items():
        if a < b:
            pair(a, b)
    g = restricted(f, known)
    todo = deque(g.items())
    stats["bridge"] += len(bridges)
    count = len(todo)
    while todo:
        i, h = todo.popleft()
        if g.get(i) != h:
            continue
        bit = j[i] // 3 == h // 3
        if not bit:
            continue
        pair(i, h)
        ng = restricted(f, known)
        new = [(u, v) for u, v in ng.items() if g[u] != v]
        assert len(new) <= 6
        todo.extend(new)
        count += len(new)
        stats["new arrows"] += len(new)
        stats["triple"] += 1
        g = ng
    assert count <= 2 * len(j)
    assert known == dict(enumerate(j))


def test(f, j, stats):
    k = len(j) // 6
    v = mul(f, j)
    assert c(v) == k + 1
    name = {x: t for t, z in enumerate(cycles(v)) for x in z}
    blocks = [(i, i + 1, i + 2) for i in range(0, len(j), 3) if i < j[i]]
    col = {i: (1 << name[i]) ^ (1 << name[j[i]]) for b in blocks for i in b}
    if rank([col[x] ^ col[y] ^ col[z] for x, y, z in blocks]) < k:
        return False
    stats["tables"] += 1
    edges = [i for b in blocks for i in b]
    sent = []
    cuts = {}
    for b in blocks:
        other = [i for i in edges if i not in b]
        if rank([col[i] for i in other]) == k:
            edges = other
            sent.append(b)
    s = len(sent)
    for b in blocks:
        if b in sent:
            continue
        other = [col[i] for i in edges if i not in b]
        for d in range(1, 4):
            for cut in combinations(b, d):
                extra = [col[i] for i in b if i not in cut]
                extra.extend(col[i] ^ col[cut[0]] for i in cut[1:])
                total = other + extra
                if rank(total + [col[cut[0]]]) > rank(total):
                    cuts[b] = cut
                    break
            if b in cuts:
                break
        assert b in cuts
    reps = [cut[0] for cut in cuts.values()]
    even = [b for b, cut in cuts.items() if len(cut) == 2]
    stats["even"] += len(even)
    for add in product(*even):
        tree = reps + list(add)
        if rank([col[i] for i in tree]) == len(tree):
            break
    else:
        raise AssertionError
    for i in edges:
        if rank([col[j] for j in tree] + [col[i]]) > len(tree):
            tree.append(i)
    assert len(tree) == k
    bridges = []
    for b, cut in cuts.items():
        if len(set(b) & set(tree)) >= 2:
            sent.append(b)
            continue
        assert len(cut) != 2
        if len(cut) == 1:
            bridges.append((cut[0], j[cut[0]]))
    assert len(sent) <= 2 * s
    assert min(len(sent), k - (s + 1) // 2) <= 4 * k // 5
    recover(f, j, [(b[0], j[b[0]]) for b in sent], bridges, stats)
    return True


def modular(b, z, stats):
    n = len(z)
    k = n // 6 + 1
    t = mul(b, z)
    w = mul(t, t, t, z)
    if c(w) != k + 1 or o(b, z) > 1:
        return
    partial = list(range(n))
    for i, h in enumerate(b):
        if i < h:
            count = o(tuple(partial), z)
            partial[i], partial[h] = h, i
            if o(tuple(partial), z) == count:
                partial[i], partial[h] = i, h
    free = [i for i in range(n) if partial[i] == i]
    idx = {x: d for d, x in enumerate(free)}
    assert len(free) == 2 * k
    perm = tuple(3 * idx[b[x]] + a for x in free for a in range(3))
    turns = [z, z, inv(z)]

    def advance(x, a, tree):
        y = turns[a][x]
        while tree[y] != y:
            a = (a + 1) % 3
            y = turns[a][tree[y]]
        return 3 * idx[y] + (a + 1) % 3

    f = tuple(advance(x, a, partial) for x in free for a in range(3))
    assert sorted(f) == list(range(6 * k))
    if c(mul(f, perm)) < k + 1:
        stats["empty row"] += 1
        return
    if test(f, perm, stats):
        stats["modular"] += 1
        stats["full t"] += c(t) == 1


def generic(k, rng, stats, parallel):
    j = tuple(i + 3 if i % 6 < 3 else i - 3 for i in range(6 * k))
    # Generate a return graph first. Use arbitrary rotations at its vertices.
    verts = [[] for i in range(k + 1)]
    if parallel:
        for i in range(k):
            x, y = i + 1, rng.randrange(i + 1)
            for a in range(3):
                if rng.randrange(2):
                    x, y = y, x
                verts[x].append(6 * i + a)
                verts[y].append(6 * i + 3 + a)
        for z in verts:
            rng.shuffle(z)
    else:
        slots = rng.sample(range(6 * k), 6 * k)
        for i, x in enumerate(slots):
            verts[i if i <= k else rng.randrange(k + 1)].append(x)
    v = cyc(6 * k, *verts)
    ok = test(mul(v, j), j, stats)
    if parallel:
        assert ok


def main():
    stats = Counter()
    rng = Random(4151)
    for n in (6, 12, 18, 24, 30):
        z = cyc(n, *(list(range(i, i + 3)) for i in range(0, n, 3)))
        for _ in range(800):
            order = rng.sample(range(n), n)
            b = cyc(n, *(order[i : i + 2] for i in range(0, n, 2)))
            modular(b, z, stats)
    for k in range(2, 12):
        for _ in range(250):
            generic(k, rng, stats, False)
        for _ in range(35):
            generic(k, rng, stats, True)
    for key in ("modular", "full t", "even", "bridge", "triple", "new arrows"):
        assert stats[key]
    print(stats)


if __name__ == "__main__":
    main()
