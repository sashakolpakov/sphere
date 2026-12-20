"""Check bundle propagation and the residual component graph in the modular mother."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_modular_edge_phases import (
    INS,
    OUTS,
    certificate,
    diagram,
    k,
    rank,
    rotation,
)
from verify_residue_complements import cycles, mul


def parts(points, *maps):
    """Orbit index of each point under maps that preserve this set."""
    idx = {}
    for i in points:
        if i in idx:
            continue
        idx[i] = i
        todo = [i]
        for j in todo:
            for p in maps:
                if p[j] not in idx:
                    idx[p[j]] = i
                    todo.append(p[j])
    return idx


def slots(graph):
    """Compute pi,delta,alpha directly from the vertex turns and the links."""
    tree, extra, edges = graph
    step, to, blocks = {}, {}, {}
    for a, b, t in edges:
        for x, y in enumerate(t):
            r, u = divmod(x, 3)
            s, v = divmod(y, 3)
            i = (a, b)[r]
            h = (a, b)[s]
            src = 3 * i + u
            if r != s and (a, b) in extra:
                to[src] = (h, v)
                blocks.setdefault(i, []).append(src)
            else:
                step[src] = 3 * rotation(h, v) + v
    out = sorted(to)
    num = {x: i for i, x in enumerate(out)}
    delta = {}
    for row in blocks.values():
        seq = sorted(row, key=lambda t: OUTS[t % 3])
        delta.update(zip(seq, seq[1:] + seq[:1], strict=True))
    a, d, p = ({} for _ in range(3))
    for x, (i, v) in to.items():
        dest = min(blocks[i], key=lambda q: (OUTS[q % 3] - INS[v]) % 6)
        a[num[x]] = num[dest]
        d[num[x]] = num[delta[x]]
        t = 3 * rotation(i, v) + v
        while t in step:
            t = step[t]
        p[num[dest]] = num[t]

    def asperm(table):
        return tuple(table[i] for i in range(len(out)))

    return (
        asperm(p),
        asperm(d),
        asperm(a),
        sum(k(t) >= 2 for _, _, t in edges[: len(tree)]),
    )


def excess(psi, delta):
    v = parts(range(len(psi)), psi)
    edges = {tuple(sorted((v[i], v[j]))) for i, j in enumerate(delta) if v[i] != v[j]}
    c = parts(range(len(psi)), psi, delta)
    return len(edges) - len(set(v.values())) + len(set(c.values()))


def marked(psi, delta):
    """Local decorations only, without the names of opposite bundle ends."""
    v = parts(range(len(psi)), psi)
    known = {i: j for i, j in enumerate(delta) if v[i] == v[j]}
    groups = {}
    for u in cycles(psi):
        by_neighbour = {}
        for i in u:
            if i not in known:
                by_neighbour.setdefault(v[delta[i]], []).append(i)
        for row in by_neighbour.values():
            for a, b in zip(row, row[1:] + row[:1], strict=True):
                groups[a] = b
        names = [
            v[delta[i]] if i not in known else ("loop", min(i, delta[i])) for i in u
        ]
        for a, b, c, d in combinations(names, 4):
            assert a != c or b != d or a == b
    return known, groups


def install(known, groups, beta, seeds):
    prev = {j: i for i, j in groups.items()}
    todo = list(seeds)
    while todo:
        i, j = todo.pop()
        if i in known:
            assert known[i] == j
            continue
        known[i] = j
        todo.extend([(j, i), (beta[i], beta[j])])
        if i in groups:
            todo.append((groups[i], prev[j]))


def recovery(psi, beta, delta, stats):
    """Verify both the bridge argument and propagation from individual root marks."""
    n = len(psi)
    names = range(n)
    owner = parts(names, psi, beta)
    count = len(set(owner.values()))
    assert len(cycles(psi)) + len(cycles(mul(psi, beta))) == n // 2 + 2 * count
    known, groups = marked(psi, delta)
    out = {}
    install(out, groups, beta, known.items())
    assert all(owner[i] == owner[j] and j == delta[i] for i, j in out.items())
    left = [i for i in names if i not in out]
    ends = parts(left, groups, beta)
    assert all(delta[i] in ends and owner[ends[i]] == owner[i] for i in left)
    pairs = {tuple(sorted((ends[i], ends[delta[i]]))) for i in left}
    assert len(pairs) == len(set(parts(left, groups, beta, delta).values()))
    base = len(set(parts(names, psi, delta, beta).values()))
    r = len(pairs) - count + base
    assert 0 <= r <= excess(psi, delta)
    stats["paired_components"] += len(pairs)
    stats["forest_attachments"] += count - base
    stats["surplus"] += r
    stats["self"] += sum(i == j for i, j in pairs)
    for u, v in pairs:
        assert ends[delta[u]] == v
        install(out, groups, beta, [(u, delta[u])])
    assert tuple(out[i] for i in names) == delta


def check(pi, delta, alpha, stats, b=None, gauges=0):
    n = len(pi)
    names = range(n)
    assert mul(alpha, alpha) == mul(delta, delta) == tuple(names)
    beta = mul(delta, alpha)
    assert beta == mul(alpha, delta) and all(
        i not in (alpha[i], beta[i]) for i in names
    )
    psi = mul(pi, delta)
    phi = mul(pi, alpha)
    own = parts(names, pi, delta)
    assert len(cycles(pi)) + len(cycles(psi)) + len(cycles(delta)) == n + 2 * len(
        set(own.values())
    )
    s = max(excess(psi, delta), excess(pi, delta))
    if b is not None:
        assert s <= b
    letters = parts(names, delta, alpha)
    rows = [[letters[i] + 1 for i in row] for row in cycles(phi)]
    stats["tested"] += 1
    if rank(rows) != len(set(letters.values())) - gauges:
        return False
    stats["passes"] += 1
    stats["acyclic"] += s == 0
    assert (
        len(set(own.values())) - len(set(parts(names, pi, delta, alpha).values()))
        == gauges
    )
    recovery(pi, alpha, delta, stats)
    recovery(psi, beta, delta, stats)
    return True


def forest_checks(links, rng, stats):
    """Use all three phases, with a prescribed triangle type at each vertex."""
    shifts = {}
    for l in links:
        if (
            k(l) == 2
            and any(l[i] == i for i in [1, 2])
            and any(l[i] == i for i in [4, 5])
        ):
            shifts.setdefault(
                (
                    next(i for i in range(3) if l[i] < 3),
                    next(i for i in range(3) if l[i + 3] >= 3),
                ),
                [],
            ).append(l)
    for r in range(1, 10):
        for _ in range(50):
            tr, co, _ = diagram(r, list(links), rng)
            all_edges = tr + co
            color = [rng.randrange(1, 3) for _ in range(2 * r)]
            edge = [
                (a, b, rng.choice(shifts[color[a // 3], color[b // 3]]))
                for a, b in all_edges
            ]
            passing = None
            for target in [1, 2, 0]:
                index = list(range(2 * r))

                def root(i, index=index):
                    while index[i] != i:
                        i = index[i]
                    return i

                tree = []
                outside = []
                for u, v in all_edges:
                    i, j = root(u // 3), root(v // 3)
                    if i != j and color[i] == color[j] == target:
                        tree.append((u, v))
                        index[j] = i
                    else:
                        outside.append((u, v))
                pi, delta, alpha, _ = slots((tree, outside, edge))
                psi = mul(pi, delta)
                for tag, perm in [(1, psi), (2, pi)]:
                    assert excess(perm, delta) == len(
                        {root(i) for i, x in enumerate(color) if x == tag}
                    )
                assert len(
                    set(parts(range(len(pi)), pi, delta).values())
                ) == 2 * r - len(tree)
                result = check(pi, delta, alpha, stats, gauges=2 * r - len(tree) - 1)
                if passing is None:
                    passing = result
                assert result == passing


def main():
    links = certificate()
    tables = {a: [t for t in links if k(t) == a] for a in range(4)}
    rng = Random(12389)
    stats = Counter()
    for r in range(1, 10):
        for case in range(120):
            tree, cotree, _ = diagram(r, list(links), rng)
            choices = [1] if case % 2 else [1, 2, 3]
            ends = [2] if case % 3 else [1, 2]
            edge = [(u, v, rng.choice(tables[rng.choice(choices)])) for u, v in tree]
            edge.extend((u, v, rng.choice(tables[rng.choice(ends)])) for u, v in cotree)
            p, d, a, b = slots((tree, cotree, edge))
            check(p, d, a, stats, b)
    forest_checks(links, rng, stats)
    assert stats["passes"] and stats["acyclic"] and stats["paired_components"]
    print(dict(stats))


if __name__ == "__main__":
    main()
