"""Decode erasures from marks, first returns and an anonymous map."""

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


def reverse(table):
    return {x: i for i, x in table.items()}


def trace(paths, W, K, hidden, I):
    """Trace deterministic directions across all-wholly-erased cycles."""
    # Each slot has an index (end,position) or is already named.
    slots = {i: (None, i) for i in I}
    for i, path in paths.items():
        for j, x in enumerate(path):
            slots[x] = (i, j) if i in W else (None, i, j)
    assert not set(hidden) & set(slots)
    assert len(hidden) + len(slots) == len(K)
    directions = (K, inv(K), hidden, reverse(hidden))
    # To avoid exponential traversal use deterministic BFS, consistent
    # under all isomorphisms of the four directions.
    adj = {i: {} for i in W}
    seeds = {}

    def bfs(x):
        seen = {x}
        todo = deque([(x, ())])
        while todo:
            y, word = todo.popleft()
            if y in slots:
                yield slots[y], word
            for j, d in enumerate(directions):
                if j >= 2 and y not in d:
                    continue
                z = d[y]
                if z not in seen:
                    seen.add(z)
                    todo.append((z, word + (j,)))

    for x, tag in slots.items():
        for found, word in bfs(x):
            if found[0] not in W:
                continue
            if tag[0] in W:
                adj[tag[0]][tag[1], word, found[1]] = found[0]
            else:
                seeds[tag, word, found[1]] = found[0]
    return adj, seeds


def decode(K, N, Q, X, D0, immediate, anonymous, choose, stats):
    I = set(D0)
    n = len(K)
    D = {}

    def install(i, j):
        assert i not in D or D[i] == j
        D[i] = j

    for x in immediate:
        y = D0[x]
        install(x, y)
        install(N[x], Q[y])
    U = X - set(D)
    V = X - set(D.values())
    assert set(range(n)) - set(D) == U | {N[i] for i in U}
    assert set(range(n)) - set(D.values()) == V | {Q[i] for i in V}
    internal = {i: j for i, j in D.items() if i in X and j in X}
    ends = {}
    paths = {}
    for x in X - set(internal.values()):
        path = [x]
        while path[-1] in internal:
            path.append(internal[path[-1]])
        ends[x] = path[-1]
        paths[path[-1]] = path
    Z = X - {v for path in paths.values() for v in path}
    starts = reverse(ends)
    targets = {ends[v] for v in V}
    W = set(U)
    W0 = reverse(D0)
    if Z:
        stats["hidden_cycles"] += 1
    if any(len(path) > 1 for path in paths.values()):
        stats["nontrivial_chains"] += 1

    def complete(v, z):
        install(N[v], starts[z])
        install(v, Q[starts[z]])

    for w in targets - U:
        stats["open_paths"] += 1
        while w in targets:
            v = N[W0[D[w]]]
            complete(v, w)
            W.remove(v)
            w = v
    L = {v: ends[Q[D0[N[v]]]] for v in W}
    assert set(L.values()) == W
    tau = {}
    if W:
        stats["cycle_residue"] += 1
    if anonymous is None:
        assert not Z
        assert all(K[x] == x for x in X)
        for v in W:
            orb = [v]
            while L[orb[-1]] != v:
                orb.append(L[orb[-1]])
            assert len(orb) % 2
            tau[v] = orb[(len(orb) + 1) // 2 % len(orb)]
            stats["odd_length_max"] = max(stats["odd_length_max"], len(orb))
    elif W:
        AK, AD = anonymous
        apaths = {}
        covered = set(I)
        for i in I:
            y = AD[i]
            path = []
            while y not in I:
                path.append(y)
                y = AD[y]
            if not path:
                continue
            covered.update(path)
            if N[i] in W:
                apaths[N[i]] = path
            else:
                y = D[i]
                while y in internal:
                    y = D[y]
                apaths[y] = path
        az = {i: AD[i] for i in range(n) if i not in covered}
        hidden = {i: D[i] for i in Z}
        A, seeds = trace(paths, W, K, hidden, I)
        AST, aseeds = trace(apaths, W, AK, az, I)
        assert set(seeds) == set(aseeds)
        graph = {i: {L[i]} | set(A[i].values()) | set(AST[i].values()) for i in W}
        for i in W:
            for j in list(graph[i]):
                graph[j].add(i)

        def grow(i, j):
            todo = [(i, j)]
            while todo:
                v, z = todo.pop()
                if v in tau:
                    assert tau[v] == z
                    continue
                tau[v] = z
                todo.extend(((L[v], L[z]), (z, L[v])))
                for tag, w in AST[v].items():
                    todo.append((w, A[z][tag]))
                for tag, w in A[v].items():
                    todo.append((w, L[AST[reverse(L)[z]][tag]]))

        for tag in seeds:
            grow(aseeds[tag], seeds[tag])
        if tau:
            stats["free_seeds"] += 1
        while W - set(tau):
            i = min(W - set(tau))
            todo = [i]
            cp = set()
            while todo:
                w = todo.pop()
                if w not in cp:
                    cp.add(w)
                    todo.extend(graph[w])
            assert not cp & set(tau)
            # Sender only chooses an ordinal within the known component.
            j = choose(i, cp, ends)
            assert j in cp
            stats["supplied_component"] += 1
            grow(i, j)
            assert cp <= set(tau)
    assert set(tau) == set(tau.values()) == W
    for v in W:
        assert tau[tau[v]] == L[v]
        if tau[v] != v and L[v] == v:
            stats["even_involution"] += 1
        complete(v, tau[v])
    return tuple(D[i] for i in range(n))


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
        # The first and last choices point at the two centre edges.
        for pos in (0, -1):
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
        b[j] = idx[N[i]] if N[i] in I else idx[Q[N[i]]] + 1
        b[j + 1] = idx[Q[i]] + 1 if Q[i] in I else idx[N[Q[i]]]
    a, b, c = tuple(a), tuple(b), tuple(c)
    assert plane(a, b) and plane(a, c)
    assert len(list(components(b, c))) == len(tours)
    # Evaluate (8) symbolically after arbitrary y substitution.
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

    tests = [(leaves, False)] if independent(leaves) else []
    # Test arbitrary independent erasures, including one shore of N,Q.
    for _ in range(8):
        xs = list(range(n))
        rng.shuffle(xs)
        X = set()
        for i in xs:
            if N[i] not in X and Q[i] not in X:
                X.add(i)
        tests.append((X, True))
    if n <= 8:
        for k in range(1, n // 2 + 1):
            tests.extend(
                (set(S), True) for S in combinations(range(n), k) if independent(set(S))
            )
    assert rank(rows, 2) == n // 2 - 1
    for cut in range(1, len(leaves) + 1):
        X = set(sorted(leaves)[:cut])
        if independent(X) and any(
            i not in X and j not in X
            for match in (N, Q)
            for i, j in signed_words(match)
        ):
            check_words(K, N, Q, D, X, stats)
    for X, large in tests:
        I = set(range(n)) - X
        D0 = first_return(D, I)
        immediate = {i for i in I if D[i] in I}
        assert len(I - immediate) <= len(X)
        if not large:
            sites = sorted(I)
            kr = tuple(sites.index(K[i]) for i in sites)
            dr = tuple(sites.index(D0[i]) for i in sites)
            assert plane(kr, inv(dr))
            stats["leaf"] += 1
            anon = None
        else:
            sites = list(X)
            rng.shuffle(sites)
            p = list(range(n))
            for i, j in zip(sorted(X), sites, strict=True):
                p[i] = j
            anon = mul(p, K, inv(p)), mul(p, D, inv(p))
            stats["independent"] += 1

        def choose(i, cp, eta):
            return eta[D[N[i]]]

        assert decode(K, N, Q, X, D0, immediate, anon, choose, stats) == D


def odd_leaf_cycle(r):
    n = 2 * r
    K = tuple((i - 2) % r if i < r else i for i in range(n))
    N = tuple((i + r) % n for i in range(n))
    D = tuple((i + 1) % r + (r if i < r else 0) for i in range(n))
    return K, N, D


if __name__ == "__main__":
    from verify_universal_signed_matching import encode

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
    assert stats["odd_length_max"] == 9
    for key in (
        "free_seeds",
        "supplied_component",
        "different_projected",
        "nontrivial_chains",
        "hidden_cycles",
        "open_paths",
        "even_involution",
    ):
        assert stats[key]
    print(stats)
