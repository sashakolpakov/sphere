"""Check the two bypass decoders after a maximal deletion of triples."""

from collections import Counter, defaultdict, deque
from random import Random

import verify_three_crossings as old
from verify_bank_exchange import cycles
from verify_binary_four_return_rank import rank
from verify_modular_forest import shortened, sums
from verify_two_hub_rotations import cyc, mul


def read_arrows(a, j, marks, stats):
    active = set(marks)
    f = shortened(a, active)
    todo = deque(f.items())
    entries = len(todo)
    pairs = set()
    while todo:
        i, t = todo.popleft()
        if f.get(i) != t:
            continue
        # The decision bit is sent by the encoder.
        if j[i] // 3 != t // 3:
            continue
        x, y = sorted((i // 3, t // 3))
        assert (x, y) not in pairs
        pairs.add((x, y))
        active = {z for z in active if z // 3 not in (x, y)}
        g = shortened(f, active)
        new = [(z, h) for z, h in g.items() if f[z] != h]
        assert len(new) <= len(f) - len(g)
        stats["changed arrows"] += len(new)
        todo.extend(new)
        entries += len(new)
        f = g
    assert not active and entries <= 2 * len(marks)
    return pairs


def read_ports(a, j, colour, stats):
    # Outgoing 2i at i crosses to incoming 2j[i]+1, then to 2a[j[i]].
    by_colour = defaultdict(list)
    turn = {}
    for i, v in a.items():
        turn[2 * i + 1] = 2 * v
        turn[2 * v] = 2 * i + 1
        by_colour[i // 3, colour[i]].append(2 * i)
        by_colour[i // 3, colour[j[i]]].append(2 * i + 1)
    local = {}
    free = defaultdict(list)
    for (pole, _), ports in by_colour.items():
        if len(ports) % 2:
            free[pole].append(ports.pop())
        while ports:
            x, y = ports.pop(), ports.pop()
            local[x], local[y] = y, x
            stats["local pairs"] += 1
    assert all(len(w) == 2 for w in free.values())
    assert set(turn) == set(local) | {p for w in free.values() for p in w}

    def paths():
        result = {}
        for w in free.values():
            for x in w:
                y = turn[x]
                while y in local:
                    y = turn[local[y]]
                result[x] = y
        assert all(result[y] == x for x, y in result.items())
        return result

    pairs = set()
    f = paths()
    todo = deque(f.items())
    while todo:
        x, y = todo.popleft()
        if f.get(x) != y or j[x // 2] // 3 != y // 6:
            continue
        pairs.add(tuple(sorted((x // 6, y // 6))))
        for e in (x // 6, y // 6):
            u, v = free.pop(e)
            local[u], local[v] = v, u
        g = paths()
        todo.extend((z, h) for z, h in g.items() if f[z] != h)
        f = g
    assert not free
    return pairs


def cut_test(f, j, stats):
    k = len(j) // 6
    v = mul(f, j)
    name = {i: d for d, part in enumerate(cycles(v)) for i in part}
    blocks = [(x, x + 1, x + 2) for x in range(0, len(j), 3) if x < j[x]]
    col = {i: (1 << name[i]) ^ (1 << name[j[i]]) for i in j}
    if rank(sums(blocks, col)) < k:
        return False
    keep = list(blocks)
    for b in blocks:
        rest = [a for a in keep if a != b]
        if rank([col[i] for a in rest for i in a]) == k:
            keep = rest
    s = k - len(keep)
    basis = sums(keep, col)
    forest = []
    for b in keep:
        for i in b:
            if rank(basis + [col[i]]) > len(basis):
                forest.append(i)
                basis.append(col[i])
    assert len(forest) == s
    known = {x: j[x] for b in blocks if b not in keep for i in b for x in (i, j[i])}
    short = old.restricted(f, known)
    slots = set(short) - set(forest) - {j[i] for i in forest}
    a = shortened(short, slots)
    verts = {}
    for i in slots:
        if i not in verts:
            d = len(set(verts.values()))
            x = i
            while x not in verts:
                verts[x] = d
                x = a[j[x]]
            assert x == i
    assert len(set(verts.values())) == len(keep) + 1
    cols = {i: (1 << verts[i]) ^ (1 << verts[j[i]]) for i in slots}
    assert rank(sums(keep, cols)) == len(keep)
    marks = set()
    selected = set()
    colour = {x: 0 for x in slots}
    for b in keep:
        z = [x for x in b if x in slots]
        edges = [x for x in slots if x not in z and j[x] not in z]
        part = {0}
        while True:
            more = {verts[j[x]] for x in edges if verts[x] in part}
            if more <= part:
                break
            part |= more
        if len(part) == len(keep) + 1:
            assert len(z) < 3
            continue
        cut = [x for x in z if (verts[x] in part) != (verts[j[x]] in part)]
        assert len(cut) % 2
        stats["cut size " + str(len(cut))] += 1
        selected.add((b[0] // 3, j[b[0]] // 3))
        marks.update(x for i in cut for x in (i, j[i]))
        colour = {x: 2 * p + int(verts[x] in part) for x, p in colour.items()}
    assert len(set(colour.values())) == len(selected) + 1
    assert read_arrows(a, j, marks, stats) == selected
    assert read_ports(a, j, colour, stats) == selected
    u = sum(len(slots & set(b)) == 2 for b in keep)
    assert u <= min(s, 2 * k - 3 * s)
    assert s + 2 * u // 5 <= 7 * k // 10
    stats["mixed"] += 0 < len(selected) < len(keep)
    stats["tables"] += 1
    return True


def main():
    rng = Random(1806)
    stats = Counter()
    save = old.test
    old.test = cut_test
    try:
        for n in (6, 12, 18, 24, 30):
            z = cyc(n, *(list(range(i, i + 3)) for i in range(0, n, 3)))
            for _ in range(900):
                p = rng.sample(range(n), n)
                b = cyc(n, *(p[i : i + 2] for i in range(0, n, 2)))
                old.modular(b, z, stats)
        for k in range(2, 14):
            for _ in range(250):
                old.generic(k, rng, stats, False)
            for _ in range(15):
                old.generic(k, rng, stats, True)
    finally:
        old.test = save
    assert all(
        stats[k]
        for k in ("mixed", "cut size 3", "cut size 1", "full t", "changed arrows")
    )
    print(stats)


if __name__ == "__main__":
    main()
