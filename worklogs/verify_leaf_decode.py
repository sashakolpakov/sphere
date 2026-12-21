"""Check the erasure decoders in leaf_decode.md.

Run with PYTHONPATH pointing to the worklogs directory.
"""

from collections import Counter, deque
from itertools import combinations
from random import Random

from verify_signed_dual_pair import (
    components,
    count,
    cycle_names,
    inv,
    mul,
    pairing_family,
    plane,
    rank,
    signed_words,
)
from verify_universal_signed_matching import encode


def first_return(g, I):
    out = {}
    for i in I:
        a = g[i]
        while a not in I:
            a = g[a]
        out[i] = a
    return out


def trace(labels, K, internal, I):
    """Deterministic shortest words from visible sites and hidden path ends."""
    directions = (K, inv(K), internal, {v: k for k, v in internal.items()})
    adj = {i: {} for i in labels.values()}
    seeds = {}
    for x in set(labels) | I:
        seen = {x}
        todo = deque([(x, ())])
        while todo:
            y, word = todo.popleft()
            if y in labels:
                if x in I:
                    seeds[x, word] = labels[y]
                else:
                    adj[labels[x]][word] = labels[y]
            for j, d in enumerate(directions):
                if j >= 2 and y not in d:
                    continue
                z = d[y]
                if z not in seen:
                    seen.add(z)
                    todo.append((z, word + (j,)))
    return adj, seeds


def decode(K, N, Q, X, D0, immediate, extras, anonymous, choose, stats):
    """Q is N prime. The anonymous input is prealigned on visible sites only."""
    I = set(D0)
    V = I - immediate
    n = len(K)
    internal = dict(extras)
    for x in immediate:
        y = D0[x]
        if N[x] in X and Q[y] in X:
            internal[N[x]] = Q[y]
    E = X - set(internal)
    assert len(E) == len(V)
    rho = list(range(n))
    for i, j in internal.items():
        rho[i] = j
    paths = {}
    for x in X - set(internal.values()):
        path = [x]
        while path[-1] in internal:
            path.append(internal[path[-1]])
        paths[path[-1]] = path
        rho[path[-1]] = x
    assert set(paths) == E
    if sum(map(len, paths.values())) < len(X):
        stats["hidden_cycles"] += 1
    if any(len(v) > 1 for v in paths.values()):
        stats["nontrivial_chains"] += 1
    J = tuple(D0.get(i, i) for i in range(n))
    prefix = mul(J, tuple(rho))
    M = mul(inv(prefix), Q, prefix)
    links = {i: {} for i in range(n)}
    seeds = {}
    if anonymous is not None:
        AK, AD = anonymous
        labels = {}
        for v in V:
            j = AD[v]
            while AD[j] in X:
                j = AD[j]
            labels[j] = v
        a_internal = {i: AD[i] for i in X if AD[i] in X}
        A, raw = trace({i: i for i in E}, K, internal, I)
        AST, anon = trace(labels, AK, a_internal, I)
        assert set(raw) == set(anon)
        links.update(A)
        links.update(AST)
        for tag, i in raw.items():
            if i in seeds:
                assert anon[tag] == seeds[i]
            seeds[i] = anon[tag]
    else:
        assert all(K[i] == i for i in X)

    psi = {}

    def grow(i, j):
        todo = [(i, j)]
        while todo:
            v, w = todo.pop()
            if v in psi:
                assert psi[v] == w
                continue
            psi[v] = w
            todo.extend(((w, v), (N[v], M[w]), (M[v], N[w])))
            assert set(links[v]) == set(links[w])
            for tag, x in links[v].items():
                todo.append((x, links[w][tag]))

    for i in set(range(n)) - E - V:
        grow(i, i)
    if psi:
        stats["fixed_images"] += 1
    for i, j in seeds.items():
        if i not in psi:
            stats["visible_seeds"] += 1
        grow(i, j)
    while len(psi) < n:
        i = min(set(range(n)) - set(psi))
        todo = [i]
        cp = set()
        while todo:
            v = todo.pop()
            if v not in cp:
                cp.add(v)
                todo.extend([N[v], M[v], *links[v].values()])
        assert not cp & set(psi)
        if anonymous is None:
            cycle = [i]
            for t in range(1, len(cp)):
                cycle.append((N if t % 2 else M)[cycle[-1]])
            assert set(cycle) == cp and M[cycle[-1]] == i
            h = len(cp) // 2
            assert h % 2
            j = cycle[h]
            stats["odd_length_max"] = max(stats["odd_length_max"], h)
        else:
            j = choose(i, cp, paths)
            assert j in cp
            stats["supplied_component"] += 1
        grow(i, j)
        assert cp <= set(psi)
    assert {psi[v] for v in V} == E
    return mul(prefix, tuple(psi[i] for i in range(n)))


def tree_code(C, N, root):
    """C,N form a tree of oriented incident darts, rooted at the given dart."""

    def forest(i, parent):
        j = i
        while j != parent:
            yield 1
            yield from forest(C[N[j]], N[j])
            yield 0
            j = C[j]
            if parent is None and j == i:
                return

    return list(forest(root, None))


def read_tree(code):
    it = iter(code)
    C = []

    def vertex(parent):
        order = [] if parent is None else [parent]
        for token in it:
            if token == 0:
                break
            j = len(C)
            C.extend([-1, -1])
            order.append(j)
            vertex(j + 1)
        for p, q in zip(order, order[1:] + order[:1]):
            C[p] = q

    vertex(None)
    assert len(C) == len(code)
    return tuple(C), tuple(i ^ 1 for i in range(len(C)))


def forest_decode(N, B, codes):
    C = {}
    for orbit, code in zip(components(N, B), codes, strict=True):
        a, n = read_tree(code)
        b = mul(a, n, inv(a))
        assert len(a) == len(orbit)
        names = {}
        todo = [(0, min(orbit))]
        while todo:
            i, j = todo.pop()
            if i in names:
                assert names[i] == j
            else:
                names[i] = j
                todo.extend(((n[i], N[j]), (b[i], B[j])))
        assert set(names.values()) == orbit
        for i, j in names.items():
            C[j] = names[a[i]]
    return tuple(C[i] for i in range(len(N)))


def forest_test(K, N, Q, D, X, stats):
    n = len(K)
    I = set(range(n)) - X
    J = tuple(first_return(D, I).get(i, i) for i in range(n))
    C = mul(inv(J), D)
    B = mul(inv(J), Q, J)
    assert mul(C, N, inv(C)) == B
    h = len(list(components(C, N)))
    lam = n // 2 - count(C) + h
    z = count(C) - len(I)
    kl = cycle_names(K)
    q = count(K) - len({kl[i] for i in I})
    hidden_orbits = sum(orb <= X for orb in components(K, N, Q))
    assert lam + z <= len(X) - q + hidden_orbits + 1
    # Compute the rank on the graph of matched-pair vertices independently.
    w = cycle_names(N)
    W = inv(D)
    mat = []
    for x in X:
        row = [0] * n
        row[w[x]] += 1
        row[w[W[x]]] += 1
        mat.append(row)
    assert len(X) - rank(mat, 2) == lam + z
    # Cut a cotree into mutually distinguished leaf pairs.
    blocks = list(cycle_names(C))
    cuts = []
    for i, j in signed_words(N):
        a, b = blocks[i], blocks[j]
        if a == b:
            cuts.append((i, j, C[i], C[j]))
        else:
            blocks = [a if v == b else v for v in blocks]
    assert len(cuts) == lam
    marked_n = [i for i, j, a, b in cuts]
    marked_b = sorted(min(a, b) for i, j, a, b in cuts)
    indices = [marked_b.index(min(a, b)) for i, j, a, b in cuts]
    flips = [int(a > b) for i, j, a, b in cuts]
    assert sorted(indices) == list(range(lam))
    restored = []
    for i, num, flip in zip(marked_n, indices, flips, strict=True):
        v = marked_b[num]
        a = B[v] if flip else v
        restored.append((i, N[i], a, B[a]))
    assert restored == cuts
    if cuts:
        stats["cotree_trials"] += 1
    CC = C + tuple(range(n, n + 2 * lam))
    NN = list(N)
    BB = list(B)
    for i, j, a, b in restored:
        for p, q0 in [(i, a), (j, b)]:
            NN[p] = len(NN)
            NN.append(p)
            BB[q0] = len(BB)
            BB.append(q0)
    NN, BB = tuple(NN), tuple(BB)
    assert mul(CC, NN, inv(CC)) == BB
    assert list(components(CC, NN)) == list(components(NN, BB))
    codes = [tree_code(CC, NN, min(orb)) for orb in components(NN, BB)]
    assert sum(map(len, codes)) == len(CC)
    assert forest_decode(NN, BB, codes) == CC
    if not hidden_orbits and all(K[i] == i for i in X):
        assert list(components(C, N)) == list(components(N, B))
        for comp in components(C, N):
            u = len(comp) // 2 - len({cycle_names(C)[i] for i in comp}) + 1
            assert u in (0, 1)
            if u == 1:
                stats["odd_unicyclic"] += 1
    if not cuts:
        check_trees(C, N, B, J, D, I, stats)
    return lam


def check_trees(C, N, B, J, D, I, stats):
    # Independently choose S4 values on edge variables, subject only to
    # the equations at wholly hidden cycles of C. At a hidden vertex
    # solve the equation for the parent edge, processing leaves first.
    from itertools import permutations

    values = list(permutations(range(4)))
    cn = cycle_names(C)
    vn = cycle_names(N)
    bs = [values[(v * 7 + 2) % 24] for v in vn]
    assert list(components(C, N)) == list(components(N, B))
    for orbit in components(C, N):
        root = min(orbit & I) if orbit & I else min(orbit)
        if not orbit & I:
            for i in orbit:
                bs[i] = values[0]
            continue
        seen = {cn[root]}
        todo = [root]
        for i in todo:
            j = i
            while True:
                if cn[N[j]] not in seen:
                    seen.add(cn[N[j]])
                    todo.append(N[j])
                j = C[j]
                if j == i:
                    break
        for i in reversed(todo[1:]):
            if cn[i] in {cn[t] for t in I}:
                continue
            x = values[0]
            j = C[i]
            while j != i:
                x = mul(bs[j], x)
                j = C[j]
            bs[i] = bs[N[i]] = inv(x)
    if count(C) != len(I):
        stats["extra_hidden_t"] += 1
    delta = [values[0]] * len(C)
    for i in I:
        j = i
        while True:
            delta[i] = mul(bs[j], delta[i])
            j = C[j]
            if j == i:
                break
    v = {}
    for orbit in components(N, B):
        i = min(orbit)
        v[i] = v[N[i]] = values[0]
        while True:
            j = N[B[i]]
            t = mul(inv(delta[B[i]]), delta[i], v[i])
            if j in v:
                assert v[j] == t
                break
            v[j] = v[N[j]] = t
            i = j
    u = [mul(delta[i], v[i]) for i in range(len(C))]
    assert all(u[i] == u[B[i]] for i in range(len(C)))
    assert all(bs[i] == mul(u[C[i]], inv(v[i])) for i in range(len(C)))
    assert all(J[C[i]] == D[i] for i in range(len(C)))
    # Treat the two ends of each visible path as separate terminals,
    # before imposing the visible return equations or the K constraints.
    a = [mul(values[(j + 6) % 24], inv(v[i])) for i, j in enumerate(cn)]
    for i in range(len(C)):
        j = C[i]
        target = mul(a[j], inv(delta[j])) if j in I else a[j]
        assert mul(inv(target), a[i]) == bs[i]
    stats["noncommutative_response"] += 1


def canonical_word(w):
    d = tuple(w)
    e = tuple(-i for i in reversed(w))
    return min(a[j:] + a[:j] for a in (d, e) for j in range(len(a)))


def check_words(K, N, Q, D, X, stats):
    n = len(K)
    I = sorted(set(range(n)) - X)
    D0 = first_return(D, I)
    J = tuple(D0.get(i, i) for i in range(n))
    B = mul(inv(J), Q, J)
    C = mul(inv(J), D)
    assert mul(C, N, inv(C)) == B
    assert count(C) == len(I)
    words = []
    for comp in components(C, N):
        assert 2 * len(comp & set(I)) == len(comp) + 2
        # Colour the tree and record the signed local words.
        ls = {}
        for i in comp & set(I):
            path = [i]
            while C[path[-1]] != i:
                path.append(C[path[-1]])
            assert set(path[1:]) <= X
            ls[i] = path
        cc = {u: i for i, v in ls.items() for u in v}
        stack = [(min(ls), 1)]
        colour = {}
        while stack:
            v, sign = stack.pop()
            if v in colour:
                assert colour[v] == sign
                continue
            colour[v] = sign
            for slot in ls[v]:
                stack.append((cc[N[slot]], -sign))
        assert set(colour) == set(ls)
        for pos, match in ((0, N), (-1, Q)):
            if all(match[x] not in X for x in X):
                deg = Counter(min(ls[i][pos], N[ls[i][pos]]) for i in ls)
                assert sorted(deg.values()) == [1] * (len(ls) - 2) + [2]

        def bslot(i):
            return n + 1 + min(i, N[i])

        local = []
        for i, path in ls.items():
            w = [-i - 1] + [bslot(k) for k in path[::-1]]
            if colour[i] < 0:
                w = [-j for j in reversed(w)]
            local.append(w)
        while len(local) > 1:
            j = next(u for w in local for u in w if u > n)
            a = next(w for w in local if j in w)
            b = next(w for w in local if -j in w)
            local.remove(a)
            local.remove(b)
            ai = a.index(j)
            bi = b.index(-j)
            local.append(a[ai + 1 :] + a[:ai] + b[bi + 1 :] + b[:bi])
        words.append(canonical_word(local[0]))
    tours = []
    for part in components(N, B):
        start = min(part)
        i = start
        w = []
        seen = set()
        while i not in seen:
            if i in I:
                w.append(-i - 1)
            if B[i] in I:
                w.append(B[i] + 1)
            seen.update((i, B[i]))
            i = N[B[i]]
        assert seen == part
        tours.append(canonical_word(w))
    assert sorted(tours) == sorted(words)
    assert len(tours) == len(I) - n // 2
    idx = {x: 2 * j for j, x in enumerate(I)}
    a, b, c = [[-1] * (2 * len(I)) for _ in range(3)]
    for i in I:
        j = idx[i]
        a[j], a[j + 1] = j + 1, idx[K[i]]
        c[j], c[idx[D0[i]] + 1] = idx[D0[i]] + 1, j
        for sign in (0, 1):
            x = i
            u = sign
            while True:
                x = (Q if u else N)[x]
                if x in I:
                    break
                u = 1 - u
            b[j + sign] = idx[x] + u
    a, b, c = tuple(a), tuple(b), tuple(c)
    assert plane(a, b) and plane(a, c)
    assert len(list(components(b, c))) == len(tours)
    # Evaluate (7) symbolically after arbitrary y substitution.
    for word in tours:
        stack = []
        for token in word:
            j = idx[abs(token) - 1]
            delta = (1 + min(c[j], b[c[j]]), -1 - min(j, b[j]))
            if token < 0:
                delta = tuple(-k for k in reversed(delta))
            for letter in delta:
                if stack and stack[-1] == -letter:
                    stack.pop()
                else:
                    stack.append(letter)
        assert not stack
    stats["compressed"] += 1
    stats["longest_tree"] = max(stats["longest_tree"], max(map(len, tours)))


def check(K, N, D, stats, rng):
    n = len(K)
    Q = mul(D, N, inv(D))
    G = mul(N, K, Q)
    F = mul(G, D)
    assert F == mul(N, K, D, N)
    assert plane(K, inv(D))
    assert count(K) == count(G) == n // 2 + 1
    assert len(list(components(K, N, Q))) == 1
    assert plane(F, D)
    labels = cycle_names(K)
    rows = []
    for i, j in signed_words(N):
        row = [0] * n
        for k in i, D[j]:
            row[labels[k]] += 1
        for k in j, D[i]:
            row[labels[k]] -= 1
        rows.append(row)
    assert rank(rows, 101) == n // 2
    if Counter(
        tuple(sorted((labels[i], labels[j]))) for i, j in signed_words(N)
    ) != Counter(tuple(sorted((labels[i], labels[j]))) for i, j in signed_words(Q)):
        stats["different_projected"] += 1
    leaves = {i for i in range(n) if i == K[i]}

    def independent(X):
        return all(N[i] not in X and Q[i] not in X for i in X)

    cases = {frozenset(leaves)}
    for _ in range(8):
        xs = list(range(n))
        rng.shuffle(xs)
        X = set()
        for i in xs:
            if N[i] not in X and Q[i] not in X:
                X.add(i)
        cases.add(frozenset(X))
        cases.add(frozenset(xs[: rng.randrange(n)]))
    if n <= 8:
        for k in range(n):
            cases.update(map(frozenset, combinations(range(n), k)))
    for cut in range(1, len(leaves) + 1):
        cases.add(frozenset(sorted(leaves)[:cut]))
    assert rank(rows, 2) == n // 2 - 1
    for X in sorted(cases, key=lambda v: sorted(v)):
        X = set(X)
        if len(X) == n:
            continue
        I = set(range(n)) - X
        D0 = first_return(D, I)
        immediate = {i for i in I if D[i] in I}
        assert len(I - immediate) <= len(X)
        extras = {i: D[i] for i in X if D[i] in X and N[i] not in immediate}
        too_many = any(
            sum(t in X for t in (i, j, D[i], D[j])) > 2 for i, j in signed_words(N)
        )
        assert bool(extras) == too_many
        if extras:
            stats["with_exceptions"] += 1
        elif not independent(X):
            stats["not_independent"] += 1
        else:
            stats["independent"] += 1
        lam = forest_test(K, N, Q, D, X, stats)
        if X <= leaves:
            sites = sorted(I)
            kr = tuple(sites.index(K[i]) for i in sites)
            dr = tuple(sites.index(D0[i]) for i in sites)
            assert plane(kr, inv(dr))
            stats["leaf"] += 1
            if any(
                i in I and j in I for match in (N, Q) for i, j in signed_words(match)
            ):
                assert lam == 0
            if lam == 0:
                check_words(K, N, Q, D, X, stats)
            anon = None
        else:
            sites = list(X)
            rng.shuffle(sites)
            p = list(range(n))
            for i, j in zip(sorted(X), sites, strict=True):
                p[i] = j
            anon = mul(p, K, inv(p)), mul(p, D, inv(p))

        def choose(i, cp, paths, I=I):
            j = (
                next(j for j, path in paths.items() if path[0] == D[i])
                if i in I
                else inv(D)[paths[i][0]]
            )
            assert j in cp
            return j

        assert decode(K, N, Q, X, D0, immediate, extras, anon, choose, stats) == D


def odd_leaf_cycle(r):
    n = 2 * r
    K = tuple((i - 2) % r if i < r else i for i in range(n))
    N = tuple((i + r) % n for i in range(n))
    D = tuple((i + 1) % r + (r if i < r else 0) for i in range(n))
    return K, N, D


def disconnected(r, stats):
    # Insert r wholly hidden two-site coefficient orbits into one path.
    K, N, D = odd_leaf_cycle(5)
    for _ in range(r):
        m = len(K)
        a, b = 0, N[0]
        t = list(D) + [D[a], D[b]]
        t[a], t[b] = m, m + 1
        D = tuple(t)
        N += (m + 1, m)
        K += (m, m + 1)
    Q = mul(D, N, inv(D))
    G = mul(N, K, Q)
    F = mul(G, D)
    o = len(list(components(K, N, Q)))
    assert o == r + 1 and count(K) == count(G) == len(K) // 2 + o
    assert plane(K, inv(D)) and plane(F, D)
    w = cycle_names(K)
    mat = []
    for i, j in signed_words(N):
        row = [0] * len(K)
        for v, sign in [(i, 1), (j, -1), (D[i], -1), (D[j], 1)]:
            row[w[v]] += sign
        mat.append(row)
    assert rank(mat, 2) == len(K) // 2 - 1 and rank(mat, 101) == len(K) // 2
    choices = [
        set(range(10, len(K))),
        {i for i, j in enumerate(K) if i == j},
        set(range(len(K))),
    ]
    for X in choices:
        lam = forest_test(K, N, Q, D, X, stats)
        if X == choices[0]:
            assert lam == r
        stats["disconnected"] += 1


if __name__ == "__main__":
    rng = Random(1245)
    stats = Counter()
    for r in (2, 3, 4, 5, 7, 9):
        m = 2 * r
        c = tuple(i ^ 1 for i in range(m))
        a = tuple((i + 1) % m for i in range(m))
        b = tuple(
            i if i in (0, m - 1) else (i + 1 if i % 2 else i - 1) for i in range(m)
        )
        for F, D, N in (pairing_family(r), encode(a, b, c, 0), encode(b, a, c, 0)):
            for Ft in (F, mul(N, F, N)):
                K = mul(N, Ft, inv(D), D, N, inv(D))
                check(K, N, D, stats, rng)
        if r % 2:
            check(*odd_leaf_cycle(r), stats, rng)
        disconnected(r, stats)
    assert stats["odd_length_max"] == 9
    for key in (
        "visible_seeds",
        "supplied_component",
        "different_projected",
        "nontrivial_chains",
        "hidden_cycles",
        "fixed_images",
        "not_independent",
        "with_exceptions",
        "cotree_trials",
        "compressed",
        "noncommutative_response",
    ):
        assert stats[key]
    print(stats)
