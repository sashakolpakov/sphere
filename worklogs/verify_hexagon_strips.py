"""Flag packets with full return generation and linearly many unavoidable full nodes."""

from collections import Counter, defaultdict
from itertools import combinations, product

SIDE = 4
GRID = list(product(range(SIDE), repeat=2))
A, B = (1, 0), (0, 1)


def add(x, y):
    return ((x[0] + y[0]) % SIDE, (x[1] + y[1]) % SIDE)


def caps():
    # sign, ordered packet, side, level
    for s in (0, 1):
        for i, j in GRID:
            a, b = (s, j), (s, (j + 1) % SIDE)
            x = (i, j) if not s else (j, i)
            y = add(x, A if not s else B)
            z = add(x, B if not s else A)
            w = add(y, B if not s else A)
            for k, t in enumerate(((a, b, z, w), (a, x, z, w), (a, x, y, w))):
                # Distinguish private centre symbols from grid coordinates.
                values = tuple(
                    (c[0] + SIDE, c[1]) if pos < (2 if k == 0 else 1) else c
                    for pos, c in enumerate(t)
                )
                yield ((-1) ** k, values, s, -1)


def edges(t):
    return frozenset(t)


def diagram(length):
    packets = list(caps())
    mates = {}

    def pair(i, j):
        assert i != j and i not in mates and j not in mates
        mates[i], mates[j] = j, i

    def groups(i):
        _, v, _, _ = packets[i]
        return [edges(v[:j] + v[j + 1 :]) for j in range(4)]

    seen = {}
    interface = {}
    for i, (_, _, s, _) in enumerate(packets):
        for f in groups(i):
            if f in seen:
                j = seen.pop(f)
                pair((j, f), (i, f))
                if packets[j][2] != s:
                    interface[f] = (j, i)
            else:
                seen[f] = i
    assert not seen and len(interface) == 2 * len(GRID)
    u, v = A, B
    for level in range(length):
        nxt = {}
        for x in GRID:
            t = (x, add(x, v), add(x, add(u, v)), add(add(x, v), add(u, v)))
            l = len(packets)
            for s in (0, 1):
                packets.append(((-1) ** (level + 1 + s), t, s, level))
            for j, f in enumerate(groups(l)):
                if j in (0, 3):
                    y, z = interface.pop(f)
                    assert mates.pop((y, f)) == (z, f)
                    assert mates.pop((z, f)) == (y, f)
                    pair((y, f), (l, f))
                    pair((z, f), (l + 1, f))
                else:
                    pair((l, f), (l + 1, f))
                    assert f not in nxt
                    nxt[f] = (l, l + 1)
        assert not interface
        interface = nxt
        u, v = v, add(u, v)
    return packets, mates


def flags(packets, mates):
    # Flag (packet, face, edge). The directed a order comes from the
    # oriented face. A v crossing keeps the shared edge name.
    a, u, v = {}, {}, {}
    for i, (s, t, _, _) in enumerate(packets):
        for j in range(4):
            f = t[:j] + t[j + 1 :]
            if s * (-1) ** j < 0:
                f = f[::-1]
            h = edges(f)
            triple = [edges((f[k], f[(k + 1) % 3])) for k in range(3)]
            for k, e in enumerate(triple):
                x = (i, h, e)
                a[x] = (i, h, triple[(k + 1) % 3])
                other = next(iter(edges(t) - h))
                u[x] = (i, e | {other}, e)
                v[x] = (*mates[i, h], e)
    for x, ax in a.items():
        assert a[a[ax]] == x and ax != x
        assert u[u[x]] == x and u[x] != x
        assert v[v[x]] == x and v[x][0] != x[0]
        assert v[a[v[ax]]] == x
    b = {x: a[a[u[x]]] for x in a}
    assert all(b[b[b[x]]] == x and b[x] != x for x in a)

    # Check the regular packet and the free S3 orbits directly.
    def orbit_sizes(g, h):
        todo = set(g)
        while todo:
            frontier = [todo.pop()]
            for x in frontier:
                for y in (g[x], h[x]):
                    if y in todo:
                        frontier.append(y)
                        todo.remove(y)
            yield len(frontier)

    assert set(orbit_sizes(a, u)) == {12} and set(orbit_sizes(a, v)) == {6}
    assert len(a) == 12 * len(packets)
    return u, v


def presentation(packets, mates):
    u, v = flags(packets, mates)
    numbered = {}
    adj = defaultdict(list)
    for x, y in mates.items():
        if x in numbered:
            continue
        j = len(numbered) // 2 + 1
        numbered[x], numbered[y] = j, -j
        adj[x[0]].append((y[0], j))
        adj[y[0]].append((x[0], -j))
    todo = [0]
    seen = {0}
    chords = set(range(1, len(numbered) // 2 + 1))
    for i in todo:
        for j, h in adj[i]:
            if j not in seen:
                chords.remove(abs(h))
                seen.add(j)
                todo.append(j)
    assert len(todo) == len(packets)
    unseen = set(u)
    rel = []
    while unseen:
        x = start = min(unseen, key=lambda a: (a[0], sorted(a[1]), sorted(a[2])))
        row = []
        while x in unseen:
            unseen.remove(x)
            unseen.remove(v[x])
            j = numbered[x[:2]]
            if abs(j) in chords:
                row.append(j)
            x = u[v[x]]
        assert x == start
        rel.append(row)
    return adj, chords, rel


def freely(word):
    stack = []
    for t in word:
        if stack and stack[-1] == -t:
            stack.pop()
        else:
            stack.append(t)
    i, j = 0, len(stack)
    while i < j and stack[i] == -stack[j - 1]:
        i += 1
        j -= 1
    return tuple(stack[i:j])


def eliminate(gens, rel):
    words = [freely(w) for w in rel]
    while gens:
        # If a generator occurs only once in some relator, solve for it.
        for w in words:
            if len(w) == 1:
                hit = 0
                break
        else:
            for w in sorted(words, key=len):
                count = Counter(map(abs, w))
                hit = next((i for i, t in enumerate(w) if count[abs(t)] == 1), None)
                if hit is not None:
                    break
            else:
                # Multiply two distinct relators after cyclic rotation and
                # inversion, replacing one by the shorter product.
                # Short consequences expose new single occurrences.
                def variants(row):
                    for r in (row, tuple(-x for x in reversed(row))):
                        for j in range(len(r)):
                            yield r[j:] + r[:j]

                best = None
                for i, left in enumerate(words):
                    for j, right in enumerate(words[:i]):
                        if not left or not right:
                            continue
                        for v in variants(left):
                            for z in variants(right):
                                if v[-1] != -z[0]:
                                    continue
                                cand = freely(v + z)
                                if not cand or len(cand) >= max(len(v), len(z)):
                                    continue
                                if best is None or len(cand) < len(best[1]):
                                    best = (i if len(v) >= len(z) else j, cand)
                if best is None:
                    raise AssertionError((len(gens), len(words)))
                words[best[0]] = best[1]
                continue
        x = w[hit]
        tail = w[hit + 1 :] + w[:hit]
        repl = {-x: tail, x: tuple(-t for t in reversed(tail))}
        gens.remove(abs(x))
        words = [
            freely(z for t in row for z in repl.get(t, (t,))) for row in words if row
        ]
    assert not any(words)


def check(length):
    packets, mates = diagram(length)
    n = len(packets)
    adj, gens, rel = presentation(packets, mates)
    assert len(gens) == n + 1
    eliminate(gens, rel)
    # Check short cycles separately on each side of the middle junction.
    short = set()

    def trace(seq):
        i = seq[-1]
        for j, _ in adj[i]:
            if packets[j][3] < 0 or packets[j][2] != packets[i][2]:
                continue
            if j == seq[0] and len(seq) > 2:
                assert len(seq) == 6
                short.add(min(tuple(seq), tuple(seq[:1] + seq[:0:-1])))
            if len(seq) < 6 and j > seq[0] and j not in seq:
                trace(seq + [j])

    for i, (_, _, _, level) in enumerate(packets):
        if level >= 0:
            trace([i])
    assert len(short) == 2 * max(0, length - 3) * len(GRID)
    turns = Counter()
    for w in short:
        for j, i in enumerate(w):
            turns[i, edges((w[j - 1], w[(j + 1) % 6]))] += 1
    assert all(t == 1 for t in turns.values())
    for i, (_, _, _, level) in enumerate(packets):
        if 3 <= level < length - 3:
            assert all(
                turns[i, edges(pair)] == 1
                for pair in combinations([j for j, _ in adj[i]], 2)
            )
    print(n, len(rel), len(short))


if __name__ == "__main__":
    for step in (0, 1, 4, 6, 7, 8):
        check(step)
