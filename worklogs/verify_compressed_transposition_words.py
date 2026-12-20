"""Test time-compressed switches against the two involutions in the mother."""

import itertools
from random import Random

from verify_fixed_noncrossing_mother import (
    canonical,
    relations,
    step,
)
from verify_fixed_noncrossing_mother import cycles as orbit_count
from verify_one_walk_free_group import inverse, mul
from verify_shift_four_plane_pairs import count, cycles, pairing, rank


def history(start, switches):
    ps = [list(start)]
    for i, j in switches:
        p = ps[-1].copy()
        p[i], p[j] = p[j], p[i]
        ps.append(p)
    return ps


def lists(p):
    return p, [(j + 1) % len(p) for j in p]


def tree(ps, switches):
    n = len(ps[0])
    b = len(switches)
    edges = []
    last = {}
    for s, p in enumerate(ps):
        for k, q in enumerate(lists(p)):
            u = 2 * s - 1 + k if s else 0
            for a in cycles(q):
                if s and set(a).isdisjoint(switches[s - 1]):
                    continue
                edge = [u, 2 * b + 1, s, k, a]
                edges.append(edge)
                for i in a:
                    if s:
                        last[k, i][1] = u
                    last[k, i] = edge
    assert len(edges) == 3 * b + n + 1
    parent = list(range(2 * b + 2))

    def root(u):
        while u != parent[u]:
            u = parent[u]
        return u

    def priority(e):
        return (e[3] and 0 in e[4], len(e[4]))

    keep = []
    erase = []
    for e in sorted(edges, key=priority, reverse=True):
        u, v = map(root, e[:2])
        if u == v:
            assert not priority(e)[0]
            keep.append(e)
        else:
            parent[u] = v
            erase.append(e)
    assert len(keep) == b + n
    return keep, erase


def signed_slots(ps):
    n = len(ps[0])
    turns = {}
    born = {}
    labels = []
    for s, p in enumerate(ps):
        for i, j in enumerate(p):
            if not s or j != ps[s - 1][i]:
                a = len(labels) + 1
                labels.append((s, i))
                born[2 * i] = a
                born[2 * j + 1] = -a
        for u in range(2 * n):
            turns[s, u] = born[u]
    return turns, labels


def normalized(rows):
    return sorted(canonical(w) for w in rows if w)


def check(start, switches):
    n = len(start)
    b = len(switches)
    ps = history(start, switches)
    assert all(sum(map(count, lists(p))) == n + 1 for p in (ps[0], ps[-1]))
    kept, hidden = tree(ps, switches)
    w = sum(len(e[4]) for e in kept)
    at, _labels = signed_slots(ps)
    names = []
    site = {}
    for i in reversed(range(2 * n)):
        for s in range(b + 1):
            x = at[s, i]
            if not s or x != at[s - 1, i]:
                names.append(x)
                site[x] = i
    assert len(names) == 2 * n + 4 * b == len(site)
    recovered = [[] for _ in range(n)]
    chains = [[] for _ in range(n)]
    for i, j in switches:
        chains[i].append(j)
        chains[j].append(i)
    assert [site[-at[0, 2 * i]] // 2 for i in range(n)] == list(start)
    turns = {}
    match = {}
    rotate = {}

    def add(a, b):
        step(turns, a, b)

    v = -len(names) - 1
    step(match, (-v, "A"), (v, "A"))
    rotate[-v, "A"] = (-v, "A")
    rotate[v, "A"] = (v, "A")
    add((-v, "A"), (names[0], "L"))
    add((v, "A"), (names[-1], "R"))
    for x, y in itertools.pairwise(names):
        add((x, "R"), (y, "L"))
    for x in names:
        if x > 0:
            for f in ("L", "R"):
                step(match, (x, f), (-x, f))
    top = {x: [] for x in names}
    for _, _, s, k, a in kept:
        for i in a:
            u = 2 * i + 1 - k
            x = at[s, u]
            top[x].append(s)
            step(match, (x, "T", s), (-x, "B", s))
            assert u
            add((x, "T", s), (at[s, u - 1], "B", s))
    for x in names:
        seq = (
            [(x, "L")]
            + [(x, "T", s) for s in sorted(top[x])]
            + [(x, "R")]
            + [(x, "B", s) for s in sorted(top[-x], reverse=True)]
        )
        rotate.update(zip(seq, seq[1:] + seq[:1]))
    assert len(match) == 2 * (len(names) + 1 + w)
    assert turns.keys() == rotate.keys() == match.keys()
    assert all(match[rotate[match[rotate[a]]]] == a for a in match)
    assert (
        orbit_count(rotate)
        + orbit_count(turns)
        + orbit_count({a: rotate[turns[a]] for a in match})
        == len(turns) + 2
    )
    for x, y in itertools.pairwise(names):
        if site[x] != site[y] or x < 0:
            continue
        z = match[turns[match[x, "R"]]][0]
        recovered[site[x] // 2].append(site[z] // 2)
    assert recovered == chains
    rows = relations(match, turns, {a: a[0] for a in match})
    extra = [w for w in rows if v in w or -v in w]
    assert len(extra) == 1 and sum(abs(x) == -v for x in extra[0]) == 1
    rows.remove(extra[0])

    def cycle(e):
        return [at[e[2], 2 * i] for i in e[4]]

    selected = [cycle(e) for e in kept]
    for row in selected:
        rows.remove(next(r for r in rows if canonical(r) == canonical(row)))
    comparisons = []
    for s, (i, j) in enumerate(switches, 1):
        old_i, old_j = at[s - 1, 2 * i], at[s - 1, 2 * j]
        a, b1 = at[s, 2 * i], at[s, 2 * j]
        comparisons.append([old_i, -b1, old_j, -a])
    for row in comparisons:
        rows.remove(next(r for r in rows if canonical(r) == canonical(row)))
    boundary = {abs(at[s, i]) for s in (0, b) for i in range(2 * n)}
    assert all(abs(x) in boundary for r in rows for x in r)
    coord = {i + 1: [i + 1] for i in range(n)}
    for s, (i, j) in enumerate(switches, 1):
        for k, z in ((i, n + s), (j, -n - s)):
            coord[at[s, 2 * k]] = coord[at[s - 1, 2 * k]] + [z]

    def project(row):
        return mul(*(coord[x] if x > 0 else inverse(coord[-x]) for x in row))

    assert not any(map(project, comparisons))
    all_rows = [project(cycle(e)) for e in kept + hidden]
    for vtx in range(2 * b + 2):
        incid = [a for a, e in zip(all_rows, kept + hidden) if vtx in e[:2]]
        assert not any(
            sum(row.count(i) + row.count(-i) for row in incid) % 2
            for i in range(1, n + b + 1)
        )
    assert (
        rank(all_rows)
        == rank(all_rows[: n + b])
        == rank(comparisons + selected + rows) - b
    )
    return w


def main():
    rng = Random(24992)
    for n in (1, 2, 3, 5, 9, 17):
        for size in (0, 1, 3, 12):
            p = [i // 2 for i in pairing(n, rng, nc=True)[::2]]
            q = [i // 2 for i in pairing(n, rng, nc=True)[::2]]
            word = [
                tuple(sorted(rng.sample(range(n), 2))) for _ in range(size) if n > 1
            ]
            a = history(p, word)[-1]
            for i, j in enumerate(q):
                if a[i] != j:
                    k = a.index(j)
                    word.append((i, k))
                    a[i], a[k] = a[k], a[i]
            check(p, word)
            check(p, word + word[::-1])
    print(
        "Checked compressed rotations, switch words, local orders, tree deletion and ranks."
    )


if __name__ == "__main__":
    main()
