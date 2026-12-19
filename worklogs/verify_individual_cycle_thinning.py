"""Cycle deletions, the two-generator quotient and recovery from arrow counts."""

from collections import Counter
from itertools import permutations

from verify_five_directed_returns import parts
from verify_return_tour_deletions import differences, gap
from verify_shortened_schreier_cycles import return_dimension
from verify_two_stem_rotation_transfers import rank
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def graph_components(n, edges):
    labels = list(range(n))
    for i, j in edges:
        a, b = labels[i], labels[j]
        labels = [a if c == b else c for c in labels]
    return len(set(labels))


def rotations(lists):
    p = [None] * sum(map(len, lists))
    for row in lists:
        for a, b in zip(row, row[1:] + row[:1]):
            p[a] = b
    return tuple(p)


def connect(ps, sites, p, q):
    labels = {sites[i][1]: j for j, c in enumerate(parts(p, q)) for i in c}
    core = sites.copy()
    extra = []
    marks = []
    for t, phase in enumerate(ps):
        for i, j in enumerate(phase):
            a, b = labels[i], labels[j]
            if a == b:
                continue
            labels = {s: a if c == b else c for s, c in labels.items()}
            k = len(sites) + len(extra)
            marks.append(k)
            core.append((t, i))
            extra.extend([(t, i), (t, j), (t, len(labels) + len(marks) - 1)])
            q += (k + 1, k + 2, k)
    lists = [[] for _ in range(len(labels) + len(marks))]
    for i, (t, s) in enumerate(sites + extra):
        lists[s].append((t, i))
    p = rotations([[i for t, i in sorted(row)] for row in lists])
    return p, q, marks, core


def decode(vs, counts, p, q, marks):
    # Input consists of the fixed list, multiplicities, marks and anonymous action.
    discard = {i for j in marks for i in (q[j], q[q[j]])}
    pos = {j: i for i, j in enumerate(j for j in range(len(p)) if j not in discard)}
    n, m = len(vs[0]), len(pos)

    def restrict(r):
        out = []
        for i in pos:
            j = r[i]
            while j not in pos:
                j = r[j]
            out.append(pos[j])
        return tuple(out)

    outgoing, incoming = ([[] for _ in range(n)] for _ in range(2))
    names, targets = [], []
    for j, v in enumerate(vs):
        for s in range(n):
            if v[s] == vs[j - 1][s]:
                continue
            for _ in range(counts[j, s]):
                outgoing[s].append(len(names))
                incoming[v[s]].append(len(names))
                names.append(s)
                targets.append(v[s])
    assert len(names) == m
    old = restrict(p), restrict(mul(inv(q), p, q))
    assert transitive(*old)
    new = rotations(outgoing), rotations(incoming)
    for root in range(m):
        f = {0: root}
        todo = [0]
        for i in todo:
            for a, b in zip(old, new):
                if a[i] not in f:
                    f[a[i]] = b[f[i]]
                    todo.append(a[i])
        if any(f[a[i]] != b[f[i]] for a, b in zip(old, new) for i in range(m)):
            continue
        # The incoming vertex associated with the p cycle of i contains q^-1 i.
        pairs = {}
        for c in parts(p):
            if not any(i in pos for i in c):
                continue
            source = next(i for i in c if i in pos)
            target = next(q.index(i) for i in c if q.index(i) in pos)
            pairs[targets[f[pos[target]]]] = names[f[pos[source]]]
        yield tuple(pairs[i] for i in range(n))


def signed_test(p, q):
    # Contract a spanning tree and eliminate the actual free-mother return words.
    gens = p, q
    tree = set()
    seen = {0}
    todo = [0]
    for i in todo:
        for j, g in enumerate(gens):
            if g[i] not in seen:
                seen.add(g[i])
                tree.add((j, i))
                todo.append(g[i])
    label = {}
    for i in range(len(p)):
        for j in range(2):
            if (j, i) not in tree:
                label[j, i] = len(label) + 1
    rows = []
    for word in ((1,), (2,), (2, 1, -2, -1)):
        left = set(range(len(p)))
        while left:
            i = min(left)
            row = []
            while i in left:
                left.remove(i)
                for x in word:
                    j = abs(x) - 1
                    g = gens[j]
                    if x < 0:
                        i = g.index(i)
                    if (j, i) in label:
                        row.append(label[j, i] * (1 if x > 0 else -1))
                    if x > 0:
                        i = g[i]
            rows.append(row)
    eliminate(rows, len(label))


def verify(vs, sigma, signed=False):
    ps = [mul(v, sigma) for v in vs]
    n, k = len(sigma), len(ps)
    assert transitive(*differences(ps)) and gap(ps) == 2 * n - 2
    nodes = []
    orbit = {}
    for j in range(k):
        for c in parts(ps[j], ps[(j + 1) % k]):
            for i in c:
                orbit[j, i] = len(nodes)
            nodes.append(c)
    words = [(j, c) for j in range(k) for c in parts(ps[j])]
    edges = [(orbit[(j - 1) % k, c[0]], orbit[j, c[0]]) for j, c in words]
    rows = [sum(1 << i for i in c) for _, c in words]
    assert rank(rows) == n
    runs = sum(v[i] != vs[j - 1][i] for j, v in enumerate(vs) for i in range(n))
    assert runs <= 4 * n - 4
    missing = False
    for mask in range(1 << len(words)):
        omitted = [e for i, e in enumerate(edges) if mask >> i & 1]
        nullity = len(omitted) - len(nodes) + graph_components(len(nodes), omitted)
        assert (
            n - rank(row for i, row in enumerate(rows) if not (mask >> i & 1))
            == nullity
        )
        if nullity:
            continue
        sites = [
            (j, s) for i, (j, c) in enumerate(words) if not (mask >> i & 1) for s in c
        ]
        index = {v: i for i, v in enumerate(sites)}
        q = tuple(index[j, ps[j][s]] for j, s in sites)
        p = rotations(
            [[i for i, (_, v) in enumerate(sites) if s == v] for s in range(n)]
        )
        incoming = mul(inv(q), p, q)
        components = len(parts(p, incoming))
        assert components == len(parts(p, q))
        assert cycles(mul(inv(p), incoming)) == len(p) - 2 * n + 2 * components
        p, q, marks, core = connect(ps, sites, p, q)
        assert len(p) == len(sites) + 3 * (components - 1)
        incoming = mul(inv(q), p, q)
        assert transitive(p, incoming)
        assert cycles(mul(inv(p), incoming)) == len(p) - 2 * cycles(p) + 2
        assert return_dimension(p, q) == 0
        if signed:
            signed_test(p, q)
        counts = Counter()
        for j, s in core:
            while ps[j][s] == ps[j - 1][s]:
                j = (j - 1) % k
            counts[j, sigma[s]] += 1
        assert sigma in set(decode(vs, counts, p, q, marks))
        missing |= len(counts) < runs
    return missing


def main():
    sample = [perm(3), perm(3, (0, 1)), perm(3, (0, 1, 2)), perm(3, (1, 2))]
    assert verify(sample, perm(3), signed=True)
    # Joining singleton components can require two contacts at the same time.
    verify([perm(4), perm(4, (0, 1, 2, 3)), perm(4)], perm(4), signed=True)
    for n in (3, 4):
        star = [z for i in range(1, n) for z in (perm(n), perm(n, (0, i)))]
        for tail in permutations(range(1, n)):
            sigma = perm(n, (0,) + tail)
            verify(star, sigma)
    # An additional repeated phase tests cyclic runs through the time origin.
    verify(sample + [sample[0]], perm(3))
    print(
        "Deletion ranks, missing runs, signed returns and anonymous decoding checked."
    )


if __name__ == "__main__":
    main()
