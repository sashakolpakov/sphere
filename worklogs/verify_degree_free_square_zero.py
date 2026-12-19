"""Test recovery by terminal orders at successive degree thresholds."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_compressed_four_block_returns import arcs, delta, merge
from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, path
from verify_four_block_tree_paths import long_chain, sample
from verify_second_image_returns import folded
from verify_square_zero_tree_returns import nested, reduce_linear
from verify_uniform_eight_cycle import cycles, inv, perm


def owners(x):
    return {i: min(c) for c in parts(x) for i in c}


def first(row, subset):
    hits = [i for i in row if i in subset]
    return dict(zip(hits, hits[1:] + hits[:1]))


def restrict(p, subset):
    rows = parts(p)
    return {i: j for row in rows for i, j in first(row, subset).items()}


def rooted_chart(X, Y, i, marks):
    """Anonymous names from a root dart, cyclic orders and one mark per X cycle."""
    rev = inv(Y)
    order = [i]
    for j in order:
        for k in X[j], rev[j]:
            if k not in order:
                order.append(k)
    return (
        tuple(order.index(X[j]) for j in order),
        tuple(order.index(Y[j]) for j in order),
        {k for k, j in enumerate(order) if j in marks},
        order,
    )


def contour(x, y, marks):
    """Kruskal tree in root order with a short leaf preceding each marker."""
    yy = inv(y)
    assert chart(x, yy)
    n = len(x)
    left, right = owners(x), owners(yy)
    names = list(range(2 * n))
    selected = set()
    for i in range(n):
        a, b = names[left[i]], names[n + right[i]]
        if a != b:
            selected.add(i)
            names = [a if k == b else k for k in names]
    assert len({names[k] for k in left.values()}) == 1

    def rotation(p, leaves):
        return [
            [
                j
                for i in row
                for j in ([n + i] if leaves and i in marks else [])
                + ([i] if i in selected else [])
            ]
            for row in parts(p)
        ]

    l = perm(2 * n, *rotation(x, True))
    r = perm(2 * n, *rotation(yy, False))
    walk = path(l, r)
    j = n + min(marks)
    seen = []
    while j not in seen:
        seen.append(j)
        j = walk[j]
    assert set(seen) == selected | {n + i for i in marks}
    return [j - n for j in seen if j >= n]


def carry(data, terminals, wires, X, Y, marks, stats):
    """Give the second orders and only previously unseen anonymous charts."""
    known, charts = data
    for J in sorted(parts(X, Y), key=lambda row: min(row)):
        selected = terminals.intersection(J)
        if not selected:
            continue
        previous = selected.intersection(known)
        anchor = min(previous or selected)
        if previous:
            index, k = known[anchor]
            x, y, m, order = charts[index]
            stats["old components"] += 1
        else:
            index = len(charts)
            x, y, m, order = rooted_chart(X, Y, anchor, marks)
            k = 0
            charts.append((x, y, m, order))
        assert order[k] == anchor
        d = {i: len(c) for c in parts(x) for i in c}
        local = contour(x, y, m)
        allowed = {d[i] for i in m if order[i] in selected}
        local = [j for j in local if d[j] in allowed]
        assert {order[j] for j in local} == selected
        # This cyclic order on the known first order is the second cycle sent.
        second = first([order[j] for j in local], selected)
        cycle = set()
        i = anchor
        while i not in cycle:
            cycle.add(i)
            i = wires[i]
        assert selected <= cycle
        at = anchor
        for j in local[local.index(k) :] + local[: local.index(k)]:
            assert known.setdefault(at, (index, j)) == (index, j)
            assert order[j] == at
            at = second[at]
        assert at == anchor


def check(P, Q, X, stats):
    d = len(P)
    S = path(Q, X)
    order = parts(S)[0]
    Y = path(P, Q, inv(P))
    assert chart(P, X) and len(order) == d and chart(inv(Y), S)
    v = owners(X)
    degree = {min(c): len(c) for c in parts(X)}
    marks = set(degree)
    a = [v[j] + 1 for j in inv(P)]
    f = {v[0]: ()}
    odd = {}
    edges = Counter()
    for i in order:
        u = f[v[i]]
        w = reduce_linear((*u, -a[i]))
        odd[Q[i]] = w
        edges[u, w, a[i]] += 1
        dest = reduce_linear((*w, a[Q[i]]))
        assert f.setdefault(v[S[i]], dest) == dest
    states = set(f.values()) | set(odd.values())
    words = [delta(f[a[i] - 1], f[a[Q[i]] - 1]) for i in order]
    _, rank, _ = folded(words)
    core = arcs(words, rank)
    stats["rank positive" if rank else "square zero"] += 1

    def turns(step, values, back):
        out = {}
        for row in parts(step):
            for value in set(values.values()):
                for i, j in first(row, {k for k in row if values[k] == value}).items():
                    out[i] = back[j]
        return out

    tau = turns(S, {i: f[v[i]] for i in order}, inv(X))
    lam = turns(path(X, Q), odd, inv(Q))
    assert all(a[i] == a[tau[i]] == a[lam[i]] for i in order)

    known, charts = {}, []
    levels = sorted(set(degree.values()), reverse=True)
    for D, lower in zip(levels, levels[1:] + [0]):
        high = {i for i in marks if degree[i] > D}
        assert set(known) == high
        targets = {i for i in marks if degree[i] > lower}
        # Directly trace the circuits on the pair of charts.
        wire = {}
        prev = inv(P)
        for i in order:
            if a[i] - 1 not in high:
                wire[i] = X[tau[i]]
                continue
            index, k = known[a[i] - 1]
            x, y, m, names = charts[index]
            j = names.index(prev[i])
            assert k in m and owners(x)[j] == owners(x)[k]
            j = y[j]
            while v[names[j]] not in high:
                j = y[names.index(prev[lam[P[names[j]]]])]
            wire[i] = X[P[names[j]]]
        size = {u: u for u in states}
        for u, w, z in edges:
            if z - 1 in high:
                size = {
                    k: (size[u] if val == size[w] else val) for k, val in size.items()
                }
        lists = {
            u: [i for i in order if size[f[v[i]]] == u] for u in set(size.values())
        }
        assert wire == {
            i: j for row in lists.values() for i, j in first(row, row).items()
        }
        selected = {u: [i for i in row if i in targets] for u, row in lists.items()}
        groups = {u: u for u in lists}
        for _, word, _ in core:
            if all(abs(z) - 1 in high for z in word):
                continue
            count = 0
            for u in states:
                w = reduce_linear((*u, *word))
                if w in states:
                    count += 1
                    i, j = groups[size[u]], groups[size[w]]
                    groups = {k: (i if val == j else val) for k, val in groups.items()}
            assert count <= D
        adj = {u: {} for u in lists}
        for (u, w, z), b in edges.items():
            if z - 1 not in high:
                assert b <= D
                i, j = size[u], size[w]
                adj[i][j] = adj[j][i] = b

        def join(nodes, selected=selected, adj=adj):
            if len(nodes) == 1:
                return selected[next(iter(nodes))]
            for i, neighbors in adj.items():
                for j, b in neighbors.items():
                    side = [i]
                    for k in side:
                        side.extend(w for w in adj[k] if w != j and w not in side)
                    if nodes.intersection(side) and nodes.difference(side):
                        left = join(nodes.intersection(side))
                        right = join(nodes.difference(side))
                        joint = [z for z in order if z in left or z in right]
                        stats["joins"] += 1
                        return merge(left, right, joint, b)
            raise AssertionError("missing low edge")

        circuit = {}
        for g in set(groups.values()):
            nodes = {i for i in groups if groups[i] == g and selected[i]}
            if nodes:
                row = join(nodes)
                circuit.update(first(row, row))
        assert set(circuit) == targets
        carry((known, charts), targets, circuit, X, Y, marks, stats)
        stats["stages"] += 1
    assert len(charts) == len(parts(X, Y))
    # Read Y solely from the stored anonymous charts and marker assignments.
    table = {}
    for i, (index, j) in known.items():
        x = charts[index][0]
        k = i
        while k not in table:
            table[k] = (index, j)
            k, j = X[k], x[j]
    back = {pair: i for i, pair in table.items()}
    recovered = tuple(back[a, charts[a][1][j]] for a, j in map(table.get, range(d)))
    assert path(inv(P), recovered, P) == Q


def pad(P, Q, X, rng):
    """Add arbitrary numbers of inert slots to selected vertices."""
    x = list(X)
    for row in parts(X):
        i = row[0]
        for _ in range(rng.randrange(13)):
            x.append(x[i])
            x[i] = len(x) - 1
    extra = tuple(range(len(P), len(x)))
    return P + extra, Q + extra, tuple(x)


def main():
    rng = Random(92017)
    stats = Counter()
    for n in range(1, 6):
        s = perm(n, list(range(n)))
        for x in permutations(range(n)):
            q = path(s, inv(x))
            if cycles(x) + cycles(q) != n + 1:
                continue
            for p in permutations(range(n)):
                if chart(p, x) and chart(path(p, inv(q), inv(p)), s):
                    check(p, q, x, stats)
    for k in range(1, 8):
        check(*pad(*nested(k), rng), stats)
        for j in range(25):
            x, q, p = sample(k, rng) if j else long_chain(k)
            if chart(p, x):
                check(*pad(p, q, x, rng), stats)
    assert stats["square zero"] and stats["joins"] and stats["old components"]
    print(dict(stats))


if __name__ == "__main__":
    main()
