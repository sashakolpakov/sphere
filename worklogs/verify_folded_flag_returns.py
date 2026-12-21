"""Recover the folded edge names and kernel classes without using the missing pairs.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_folded_flag_returns.py
"""

from collections import Counter, defaultdict

from verify_cross_label_components import Forest, rank
from verify_flag_relative_addresses import (
    RNG,
    Relative,
    differences,
    orbits,
    packet_tree,
    raw,
    regina,
    replay,
)
from verify_stallings_projection_ranks import folds


def signatures(columns):
    """Transpose a nullspace basis. Equal signatures mean agreement on the whole kernel."""
    basis = {}
    sig = [0] * len(columns)
    bit = 1
    for i, x in enumerate(columns):
        y = 1 << i
        while x:
            j = x.bit_length() - 1
            if j not in basis:
                basis[j] = x, y
                break
            a, b = basis[j]
            x ^= a
            y ^= b
        if not x:
            for j in range(i + 1):
                if y >> j & 1:
                    sig[j] |= bit
            bit <<= 1
    return sig


def read_ends(s, tree):
    """Create an address record using the true action and hide all end names."""
    z, a, b, c = s
    n = len(z)
    ends = list(orbits(b, c))
    addr = RNG.sample(range(n + len(ends)), n + len(ends))
    diff = [None] * n
    for i, end in enumerate(ends):
        for x in end:
            diff[x] = addr[n + i] - addr[x]
    steps = {i: [addr[y] - addr[x] for x, y in enumerate(s[i])] for i in (1, 2, 3)}
    return replay_ends(z, a, b, tree, steps, diff)


def replay_ends(z, a, b, tree, steps, diff):
    n = len(z)
    state = Relative(n)
    for i, p in ((1, a), (2, b)):
        for x, y in enumerate(p):
            state.link(x, y, steps[i][x])
    for x, y in tree.items():
        state.link(x, y, steps[3][x])
    edges = Forest(range(n))
    while True:
        before = len(state.by_value)
        first = {}
        # Take a snapshot, as successful links can change the coordinate frames.
        keys = [(state.root[x], state.val[x] + diff[x]) for x in range(n)]
        for x, key in enumerate(keys):
            y = first.setdefault(key, x)
            state.link(z[x], z[y], diff[z[x]] - diff[z[y]])
            edges.join(x, y)
            edges.join(x, z[x])
        if before == len(state.by_value):
            break
    return state.root, [edges.root(x) for x in range(n)]


def read(z, a, b, tree, delta):
    n = len(z)
    state = replay(z, a, b, tree, delta)
    # At the same initial state, equality of directed labels is a successful
    # query at an alternating word. Suppress both orientations of each edge.
    edges = Forest(range(n))
    for x in range(n):
        edges.join(x, z[x])
        for w in delta:
            if w[0] == 1:
                continue
            y = state.query(x, delta[w][x])
            if y is not None:
                edges.join(x, y)
    edge = [edges.root(x) for x in range(n)]
    names = {e: i for i, e in enumerate(sorted(set(edge)))}
    known = {}
    for x in range(n):
        y = state.query(x, delta[3,][x])
        if y is not None:
            known[x] = y

    sites = []
    W = []
    for site in orbits(z, a):
        if site[0] in tree:
            continue
        ports = tuple(x for x in site if x < z[x])
        assert len(ports) == 3
        sites.append(ports)
        column = 0
        for x in ports:
            column ^= 1 << names[edge[x]]
        W.append(column)
    sig = signatures(W)
    size = Counter(sig)
    assert all(k % 2 == 0 for k in size.values())
    return state.root, edge, known, sites, W, sig


def suppress(z, b, installed):
    links = {}
    for x in range(len(z)):
        if x in installed or z[x] < x:
            continue
        y = b[x]
        while y in installed:
            y = b[installed[y]]
        links[x] = min(y, z[y])
    assert all(x != y and links[y] == x for x, y in links.items())
    return links


def check(s):
    z, a, b, c = s
    n = len(z)
    g = n // 24 + 1
    tree = packet_tree(s)
    delta, _ = differences(s, RNG.sample(range(n), n))
    vertex, edge, known, sites, W, sig = read(z, a, b, tree, delta)
    assert len(sites) == 2 * g
    hv, he = read_ends(s, tree)
    for v, w in ((hv, vertex), (he, edge)):
        assert len(set(v)) == len(set(w)) == len(set(zip(v, w, strict=True)))
    corners = Forest(range(n))
    for p in (a, b):
        for x, y in enumerate(p):
            corners.join(x, y)
    for x, y in tree.items():
        corners.join(x, y)
    assert corners.count == g + 2
    old = {}
    tail = {}
    for end in orbits(b, c):
        if end[0] in old:
            continue
        p = len(tail)
        tail[p] = end
        for x in end:
            old[x] = old[z[x]] = p
    assert len(tail) == g and len(old) == n
    arcs = {
        (p, corners.root(x), corners.root(z[x])) for p, end in tail.items() for x in end
    }
    f = folds({corners.root(x) for x in range(n)}, arcs)
    V = set(f.values())
    E = {(p, f[x], f[y]) for p, x, y in arcs}
    assert (
        len(V)
        == len(set(vertex))
        == len({(f[corners.root(x)], vertex[x]) for x in range(n)})
    )
    assert (
        len(E)
        == len(set(edge))
        == len(
            {
                (p, vertex[x], vertex[z[x]], edge[x])
                for p, end in tail.items()
                for x in end
            }
        )
    )
    h = len(E) - len(V) + 1
    assert rank(W) == h

    def other(x):
        return min(c[x], z[c[x]])

    at = {x: i for i, site in enumerate(sites) for x in site}
    mate = [at[other(site[0])] for site in sites]
    M = []
    for i, site in enumerate(sites):
        assert {other(x) for x in site} == set(sites[mate[i]])
        assert mate[i] != i and mate[mate[i]] == i
        col = 0
        for x in site:
            col ^= 1 << old[x]
        M.append(col)
    assert all(M[i] == M[j] for i, j in enumerate(mate))
    assert rank(M) == g
    assert all(sig[i] == sig[j] for i, j in enumerate(mate))
    r = h - g
    d = g - len(set(sig))
    assert 0 <= d <= r
    assert rank([W[i] ^ W[j] for i, j in enumerate(mate)]) == r
    assert all(c[x] == y for x, y in known.items())
    active = [i for i, j in enumerate(mate) if i < j and sites[i][0] not in known]
    assert all(len({x in known for x in site}) == 1 for site in sites)
    assert all(W[i] == W[j] for i, j in enumerate(mate) if sites[i][0] in known)
    stats = Counter(
        trials=1, nonempty=int(bool(active)), known=g - len(active), excess=r, deficit=d
    )
    for cutoff in (0, 1, 2, 4, 8):
        size = Counter(sig)
        installed = dict(known)
        for x, i in at.items():
            if size[sig[i]] <= 2 * cutoff:
                installed[x] = c[x]
                installed[z[x]] = c[z[x]]
        links = suppress(z, b, installed)
        t = len(links) // 6
        assert len(links) == 6 * t
        if cutoff:
            assert t * cutoff <= (cutoff + 1) * d
        seen = defaultdict(set)
        left = {i: m for m, i in enumerate(i for i in active if sites[i][0] in links)}
        assert len(left) == t
        for x in links:
            assert other(x) in links and old[links[x]] == old[x]
            seen[old[x]].add(x)
        compressed = Forest(links)
        for x, y in links.items():
            compressed.join(x, y)
            compressed.join(x, other(x))
        assert compressed.count == len(seen)
        assert all(
            len({compressed.root(x) for x in values}) == 1 for values in seen.values()
        )
        if not cutoff:
            assert all(len(values) >= 4 for values in seen.values())
        small = [0] * t
        for x in links:
            if at[x] in left:
                small[left[at[x]]] ^= 1 << old[x]
        assert small == [M[i] for i in left] and rank(small) == t
        stats["residual checks"] += int(t > 0)
    return stats


if __name__ == "__main__":
    stats = Counter()
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.poincare(),
        regina.Example3.lens(11, 4),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        s = raw(example)
        for _ in range(5):
            stats.update(check(s))
    assert 0 < stats["nonempty"] < stats["trials"]
    assert stats["residual checks"] and stats["deficit"]
    print(dict(stats))
