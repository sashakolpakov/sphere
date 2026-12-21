"""Check folding-the-transports-in-the-cubic-mother.md using finite permutation groups and free words."""

from itertools import permutations, product


def multiply(p, q):
    return tuple(p[j] for j in q)


def inverse(p):
    out = list(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def rows(p):
    result = []
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            row = []
            while i not in seen:
                row.append(i)
                seen.add(i)
                i = p[i]
            result.append(row)
    return result


def permutation(*cycles):
    p = [None] * sum(map(len, cycles))
    for c in cycles:
        for i, j in zip(c, c[1:] + c[:1], strict=True):
            assert p[i] is None
            p[i] = j
    return tuple(p)


def blocks(p):
    out = [None] * len(p)
    for nr, c in enumerate(rows(p)):
        for i in c:
            out[i] = nr
    return out


def connected(s, d):
    seen = {0}
    while more := {p[i] for p in (s, d) for i in seen} - seen:
        seen.update(more)
    return len(seen) == len(s)


def plane(s, d):
    return len(rows(s)) + len(rows(d)) + len(rows(multiply(d, s))) == len(
        s
    ) + 2 and connected(s, d)


def graph(s, t):
    k = multiply(s, t)
    d = multiply(t, t)
    left = blocks(multiply(t, k))
    right = blocks(s)
    color = blocks(d)
    off = max(left) + 1
    edges = [(left[i], off + right[i], color[j]) for i, j in enumerate(t)]
    bar = [None] * (max(color) + 1)
    for i, j in enumerate(t):
        bar[color[i]] = color[j]
    assert all(i != j and bar[j] == i for i, j in enumerate(bar))
    return edges, bar


def incidence_rank(s, t):
    c = blocks(t)
    pivots = {}
    r = rows(multiply(s, t))
    for row in r:
        w = 0
        for i in row:
            w ^= 1 << c[i]
        while w:
            p = w.bit_length() - 1
            if p not in pivots:
                pivots[p] = w
                break
            w ^= pivots[p]
    return len(r), len(pivots)


def vertices(edges):
    return {i for a, b, _ in edges for i in (a, b)}


def folds(edges):
    """Merge endpoints without ever discarding the original site indices."""
    parent = {v: v for v in vertices(edges)}
    while True:
        seen = {}
        for a, b, r in edges:
            a, b = parent[a], parent[b]
            if (a, r) in seen and seen[a, r] != b:
                new, old = seen[a, r], b
                break
            if (b, r) in seen and seen[b, r] != a:
                new, old = seen[b, r], a
                break
            seen[a, r], seen[b, r] = b, a
        else:
            return parent
        parent = {v: (new if x == old else x) for v, x in parent.items()}


def reduce_word(w):
    out = []
    for x in w:
        if not x:
            continue
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def reverse_word(w):
    return tuple(-x for x in reversed(w))


def paths(edges, root):
    """Paths and loop generators in F. Reference colour 0 contributes no letter."""
    f = {root: ()}
    size = 0
    while size != len(f):
        size = len(f)
        for a, b, i in edges:
            if a in f and b not in f:
                f[b] = reduce_word((i, *f[a]))
            if b in f and a not in f:
                f[a] = reduce_word((-i, *f[b]))
    loop = [reduce_word((*reverse_word(f[b]), i, *f[a])) for a, b, i in edges if a in f]
    return f, [w for w in loop if w]


def subgroup_machine(loop):
    """Based membership in the free f letters by folding the generator bouquet."""
    edges = []
    n = 1
    for w in loop:
        p = 0
        for j, x in enumerate(w):
            q = 0 if j + 1 == len(w) else n
            n += int(q != 0)
            edges.extend([(p, x, q), (q, -x, p)])
            p = q
    # This is a directed graph with signed labels, unlike the original graph.
    while True:
        seen = {}
        for a, x, b in edges:
            key = a, x
            if key in seen and seen[key] != b:
                low, high = sorted([b, seen[key]])
                break
            seen[key] = b
        else:
            return seen
        edges = [
            (low if a == high else a, x, low if b == high else b) for a, x, b in edges
        ]


def accepts(machine, w):
    v = 0
    for x in w:
        v = machine.get((v, x))
        if v is None:
            return False
    return v == 0


def check_membership(s, t):
    edges, bar = graph(s, t)
    f = folds(edges)
    q, rank = incidence_rank(s, t)
    for e in (edges, [(b, a, i) for a, b, i in edges]):
        shore = {a for a, _, _ in e}
        for root in shore:
            path, loop = paths(e, root)
            if q - rank == 1:
                assert len(path) == len(f)
                assert len(e) - len(f) + 1 == len(bar) - 1
            machine = subgroup_machine(loop)
            for target in shore:
                in_subgroup = target in path and accepts(machine, path[target])
                assert (f[target] == f[root]) == in_subgroup, (s, t, root, target)
    return len(set(f.values())) == 2


def finite_hnn(edges, bar):
    # Test the complete multiple HNN presentation over S3 by comparing
    # independent assignments before and after tree elimination.
    group = list(permutations(range(3)))
    identity = group[0]
    covered = set()
    pieces = []
    for root in sorted({a for a, _, _ in edges}):
        if root not in covered:
            path, loop = paths(edges, root)
            covered.update(path)
            pieces.append((root, loop))

    def evaluate(w, values):
        z = identity
        for j in w:
            x = values[abs(j)]
            z = multiply(z, x if j > 0 else inverse(x))
        return z

    def transport(edge_values, roots):
        labels = roots.copy()
        prev = 0
        while len(labels) != prev:
            prev = len(labels)
            for a, b, r in edges:
                left, right = edge_values[r], edge_values[bar[r]]
                if a in labels:
                    x = multiply(left, multiply(labels[a], right))
                    if b in labels and labels[b] != x:
                        return False
                    labels[b] = x
                elif b in labels:
                    labels[a] = multiply(
                        inverse(left), multiply(labels[b], inverse(right))
                    )
        assert len(labels) == len(covered)
        return True

    tested = 0
    for c in product(group, repeat=len(bar)):
        f = [multiply(inverse(c[0]), x) for x in c]
        tau = [multiply(f[bar[0]], inverse(f[j])) for j in bar]
        for extra in product(group, repeat=len(pieces) - 1):
            z = {r: x for (r, _), x in zip(pieces, (identity, *extra), strict=True)}
            direct = transport(c, z)
            via_hnn = True
            for root, loop in pieces:
                stable = multiply(z[root], c[0])
                for w in loop:
                    if multiply(evaluate(w, f), stable) != multiply(
                        stable, evaluate(w, tau)
                    ):
                        via_hnn = False
            assert via_hnn == direct
            tested += 1
    return tested


def small():
    for parts in [(2,), (4,), (2, 2), (6,), (4, 2), (2, 2, 2)]:
        data = []
        n = 0
        for length in parts:
            data.append(list(range(n, n + length)))
            n += length
        t = permutation(*data)
        d = multiply(t, t)
        for s in permutations(range(n)):
            if plane(s, d):
                yield s, t


def generated(a, v):
    seen = {tuple(range(len(a)))}
    while more := {multiply(g, h) for g in seen for h in (a, v)} - seen:
        seen.update(more)
    return seen


def witness(s, t):
    # These permutations satisfy both the two-letter presentation and
    # the original group including the slopes and both d transports.
    identity = tuple(range(8))
    a = permutation([0, 1, 2, 3, 4, 5, 6], [7])
    v = permutation([7, 6, 3, 2, 5, 4, 1], [0])

    def word(*args):
        out = identity
        for arg in args:
            out = multiply(out, arg)
        return out

    delta = word(a, v, a)
    assert delta == word(v, a, v)
    assert word(delta, delta) == word(*([v] * 7)) == identity
    assert len(generated(a, v)) == 168
    d = word(v, inverse(a))
    h = word(inverse(a), d, a)
    xi = [a, h, word(inverse(h), a), identity, d, word(a, inverse(d)), identity, a]
    u = [word(xi[i], xi[j]) for i, j in enumerate(t)]
    assert len(set(u)) > 1
    k = multiply(s, t)
    for i, j in enumerate(t):
        assert u[k[i]] == word(xi[j], xi[i])

    def cyclic(p, letters):
        values = list(letters)
        for c in rows(p):
            for j, i in enumerate(c):
                values[i] = word(*(letters[x] for x in c[j:] + c[:j]))
        return values

    sums = cyclic(k, xi)
    long = set(rows(k)[0])
    assert all(
        y == (word(u[i], u[i], u[i]) if i in long else u[i]) for i, y in enumerate(sums)
    )
    x = xi.copy()
    x[0] = word(inverse(u[0]), inverse(u[0]), xi[0])
    assert cyclic(k, x) == u
    aux = [None] * 8
    for i, j in enumerate(t):
        aux[j] = word(x[j], inverse(u[i]), x[i])
    for i in range(0, 8, 2):
        j = t[i]
        assert aux[j] == word(inverse(x[i]), aux[i], x[i])
        assert aux[i] == word(inverse(x[j]), aux[j], x[j])
        if i == 0:
            assert word(inverse(aux[i]), x[i], x[j], x[i], x[j]) == identity
        else:
            assert aux[i] == identity


def main():
    n = complete = 0
    disjoint = None
    for s, t in small():
        n += 1
        complete += check_membership(s, t)
        e, bar = graph(s, t)
        if disjoint is None and len(paths(e, e[0][0])[0]) < len(vertices(e)):
            disjoint = e, bar
    assert disjoint is not None
    tested = finite_hnn(*disjoint)
    t = permutation([0, 1, 2, 3], [4, 5, 6, 7])
    yes = permutation([0, 7, 4, 3], [1, 6, 2], [5])
    no = permutation([0, 1, 4], [2, 7, 3], [5, 6])
    for s in (yes, no):
        d = multiply(t, t)
        assert plane(s, d)
        assert len(rows(s)) == len(rows(multiply(d, s))) == 3
        assert incidence_rank(s, t) == (3, 2)
        e, bar = graph(s, t)
        assert check_membership(s, t) == (s == yes)
        if s == no:
            assert len(set(folds(e).values())) == 6
        tested += finite_hnn(e, bar)
    assert rows(multiply(yes, t)) == [[0, 6, 4, 5, 2], [1], [3, 7]]
    assert rows(multiply(no, t)) == [[0, 4, 6, 3, 1, 7], [2], [5]]
    witness(no, t)
    print(f"{n} fold and loop tests, {complete} complete folds")
    print(f"{tested} S3 assignments for HNN elimination")
    print("Eight-site actions checked, negative example has a quotient of order 168")


if __name__ == "__main__":
    main()
