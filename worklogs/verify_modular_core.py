"""Compare signed Schreier return words and the bounded chain table."""

import itertools
from collections import Counter, deque
from random import Random

from verify_modular_free_bases import residual_two, two
from verify_nine_k33_returns import cyclic_word
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, perm, transitive

WORDS = residual_two(two())
SUPPORT = {
    i: frozenset(r for r, w in WORDS.items() if i in w or -i in w) for i in range(1, 10)
}


def table():
    paths = {(c, c, s): (c,) for c, s in SUPPORT.items()}
    queue = list(paths)
    for a, b, h in queue:
        for c, support in SUPPORT.items():
            nxt = (a, c, h & support)
            if c != b and nxt not in paths:
                queue.append(nxt)
                paths[nxt] = paths[a, b, h] + (c,)
    assert Counter(map(len, paths.values())) == {1: 9, 2: 72, 3: 219, 4: 31}
    assert len({h for a, b, h in paths}) == 34
    assert all(
        not (p <= q) for i, p in SUPPORT.items() for j, q in SUPPORT.items() if i != j
    )
    return paths


def stars(moves):
    # Positive darts go from a site to a cycle vertex. Match the identifiers
    # of directed Schreier arrows, including those at fixed names.
    d = len(moves[0])
    rot = {v: [d * i + v + 1 for i in range(9)] for v in range(d)}
    for i, p in enumerate(moves):
        seen = set()
        for v in range(d):
            if v in seen:
                continue
            row = []
            while v not in seen:
                seen.add(v)
                row.append(-(d * i + v + 1))
                v = p[v]
            rot[-len(rot)] = row
    return rot


def core(moves):
    d = len(moves[0])
    rot = stars(moves)
    k = 9 * d - len(rot) + 1
    assert k == 8 * d + 1 - sum(map(cycles, moves))
    end = {e: v for v, row in rot.items() for e in row}
    pending = deque(v for v in rot if len(rot[v]) == 1)
    live = {v: set(row) for v, row in rot.items()}
    while pending:
        v = pending.popleft()
        if not live[v]:
            continue
        e = live[v].pop()
        u = end[-e]
        live[u].remove(-e)
        if len(live[u]) == 1:
            pending.append(u)
    branches = {v for v in rot if len(live[v]) > 2}
    if k == 1:
        branches.add(next(v for v in rot if live[v] and v >= 0))
    proj, labels = {}, {}
    for v in branches:
        for start in live[v]:
            if start in proj:
                continue
            e = start
            colours = []
            while True:
                if e > 0 or e == start:
                    colours.append((abs(e) - 1) // d + 1)
                w = end[-e]
                if w in branches:
                    break
                (e,) = live[w] - {-e}
            a = len(labels) + 1
            labels[a] = (
                colours[0],
                colours[-1],
                frozenset.intersection(*(SUPPORT[x] for x in colours)),
            )
            proj[start], proj[-e] = a, -a
    order = {v: [proj[e] for e in rot[v] if e in proj] for v in branches}
    if k >= 2:
        assert len(branches) <= 2 * k - 2 and len(labels) <= 3 * k - 3
    else:
        assert len(labels) == k
    return k, order, labels, proj


def restricted(order, labels, r):
    word = WORDS[r]
    pos = {abs(x): i for i, x in enumerate(word)}

    def col(e):
        return labels[abs(e)][int(e < 0)]

    step = {}
    for v, row in order.items():
        active = [e for e in row if r in labels[abs(e)][2]]
        if not active:
            continue
        if v >= 0:
            active.sort(key=lambda e: pos[col(e)])
        elif -col(active[0]) in word:
            active.reverse()
        step.update(zip([-x for x in active], active[1:] + active[:1]))
    loops = []
    while step:
        i = next(iter(step))
        walk = []
        while i in step:
            walk.append(i)
            i = step.pop(i)
        if w := cyclic_word(walk):
            loops.append(w)
    return sorted(loops)


def compare(moves, order, labels, proj):
    d = len(moves[0])

    def project(e):
        if e in proj and proj[e] > 0:
            return proj[e]
        if -e in proj and proj[-e] > 0:
            return -proj[-e]
        return 0

    def translate(arrow):
        i, v = divmod(abs(arrow) - 1, d)
        a, b = abs(arrow), i * d + moves[i][v] + 1
        if arrow < 0:
            a, b = b, a
        return [project(a), -project(b)]

    for r, w in WORDS.items():
        raw = relations(moves, [w])
        contracted = [
            cyclic_word([x for a in row for x in translate(a)]) for row in raw
        ]
        assert sorted(filter(bool, contracted)) == restricted(order, labels, r)


def expand(paths, order, labels):
    end = {e: v for v, row in order.items() for e in row}
    sites = {v: i for i, v in enumerate(v for v in order if v >= 0)}
    d = len(sites)
    projection = []
    link = {}
    rows = []
    for a, label in labels.items():
        colors = paths[label]
        u, v = end[a], end[-a]
        gaps = list(range(d, d + len(colors) - 1))
        d += len(gaps)
        if u < 0:
            link[a] = gaps[0] if gaps else sites[v]
            projection.append((colors[0], link[a], -a))
        else:
            projection.append((colors[0], sites[u], a))
        if v < 0:
            link[-a] = gaps[-1] if gaps else sites[u]
        names = [sites.get(u)] + gaps + [sites.get(v)]
        for i, c in enumerate(colors):
            pair = names[i : i + 2]
            if None not in pair:
                rows.append((c, pair))
    for v, row in order.items():
        if v < 0:
            (c,) = {labels[abs(e)][int(e < 0)] for e in row}
            rows.append((c, [link[e] for e in row]))
    moves = [list(range(d)) for _ in SUPPORT]
    for c, row in rows:
        for x, y in zip(row, row[1:] + row[:1]):
            assert x != y and moves[c - 1][x] == x
            moves[c - 1][x] = y
    proj = {
        ((c - 1) * d + v + 1) * (1 if a > 0 else -1): abs(a) for c, v, a in projection
    }
    return tuple(map(tuple, moves)), proj


def check(moves, paths):
    assert transitive(*moves)
    k, order, labels, proj = core(moves)
    d = len(moves[0])
    compare(moves, order, labels, proj)
    if k < 2:
        defect = nullity(
            moves, relations(moves, [[i] for i in SUPPORT] + list(WORDS.values()))
        )
        assert defect == int(k == 1 and not labels[1][2])
        return k, d
    short, projection = expand(paths, order, labels)
    assert transitive(*short)
    size = len(short[0])
    assert size <= 11 * (k - 1)
    assert 8 * size + 1 - sum(map(cycles, short)) == k
    compare(short, order, labels, projection)
    return k, size


def main():
    paths = table()
    for n in [3, 7, 14]:
        id_ = perm(n)
        cycle = perm(n, tuple(range(n)))
        assert check([cycle] + [id_] * 8, paths)[0] == 0
        for i in [1, 5]:
            moves = [cycle] + [id_] * 8
            moves[i] = perm(n, (0, 1))
            assert check(moves, paths)[0] == 1
    # A single site of degree four with two loops after suppression.
    # Extra colour-9 edges attach prunable trees.
    n = 121
    rows = [[] for _ in SUPPORT]
    for base, colors in [(0, [0, 1]), (50, [2, 3])]:
        names = [0] + list(range(base + 1, base + 50)) + [0]
        for i, pair in enumerate(itertools.pairwise(names)):
            rows[colors[i % 2]].append(pair)
    rows[8].extend([(0, 50, 100, 101), tuple(range(102, n))])
    rows[6].append((100, 102))
    assert check([perm(n, *row) for row in rows], paths) == (2, 3)

    rng = Random(803)
    for n in range(3, 18):
        for _ in range(5):
            moves = [perm(n, tuple(range(n)))]
            for _ in range(8):
                moves.append(perm(n, tuple(rng.sample(range(n), rng.randrange(n + 1)))))
            if sum(n - cycles(p) for p in moves) >= n + 1:
                check(moves, paths)
    print(
        "331 shortest chain records, 34 restrictions, signed returns before and after shortening"
    )


if __name__ == "__main__":
    main()
