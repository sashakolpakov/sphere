"""Check adaptive geodesics, their retained nonabelian words, and the native arrays."""

from collections import Counter
from itertools import combinations, pairwise

from verify_batched_rotation_faces import UnionFind, cyclic_reduce
from verify_clock_cycle_substitution import cycles, inverse, six_word_nullity
from verify_two_matching_return_relations import batch


def compose(p, q):
    return [p[i] for i in q]


def length(p):
    return len(p) - len(cycles(p))


def swap(n, i, j):
    p = list(range(n))
    p[i], p[j] = p[j], p[i]
    return p


def join_prefix(T, start, end):
    path = [start]
    while True:
        P = compose(T, path[-1])
        if len(cycles(P)) == 1:
            return path
        D = compose(inverse(path[-1]), end)
        component = {i: b for b, block in enumerate(cycles(P)) for i in block}
        i, j = next(
            (i, j)
            for block in cycles(D)
            for i, j in combinations(block, 2)
            if component[i] != component[j]
        )
        path.append(compose(path[-1], swap(len(T), i, j)))


def diamond(P, D):
    """Try all two-step factorizations rather than assuming a crossing classifier."""
    n = len(P)
    for first_pair in combinations(range(n), 2):
        t = swap(n, *first_pair)
        for second_pair in combinations(range(n), 2):
            if first_pair == second_pair:
                continue
            u = swap(n, *second_pair)
            alpha = compose(t, u)
            if (
                length(compose(inverse(alpha), D)) == length(D) - 2
                and len(cycles(compose(P, alpha))) == 1
            ):
                assert length(compose(u, alpha)) == 1
                return t, u, alpha
    raise AssertionError("No complementary first swaps")


def certificate(T):
    m = len(T)
    identity = list(range(m))
    K = identity[1:] + identity[:1]
    left = join_prefix(T, identity, K)
    suffix = join_prefix(T, K, left[-1])[::-1]
    right = left.copy()
    first = {0: cycles(T)}
    second = {}
    stats = Counter()
    while left[-1] != suffix[0]:
        V = left[-1]
        D = compose(inverse(V), suffix[0])
        t, u, alpha = diamond(compose(T, V), D)
        stats["triple" if any(len(c) == 3 for c in cycles(alpha)) else "cross"] += 1
        for path, store, move in ((left, first, t), (right, second, u)):
            path.append(compose(V, move))
            daughters = cycles(compose(T, path[-1]))
            assert len(daughters) == 2
            store[len(path) - 1] = [min(daughters, key=len)]
            path.append(compose(V, alpha))
    for path in (left, right):
        path.extend(suffix[1:])
        assert len(path) == m
        assert all(length(compose(inverse(a), b)) == 1 for a, b in pairwise(path))
    first[m - 1] = cycles(compose(T, K))
    full_path = left + right[-2:0:-1]
    first.update({len(full_path) - h: words for h, words in second.items()})
    genus = (m + 1 - len(cycles(T)) - len(cycles(compose(T, K)))) // 2
    assert sum(stats.values()) == genus
    return full_path, first, stats


def check_trivial_presentation(m, relators):
    """Tietze-eliminate a letter occurring once in a chosen cyclic word."""
    words = [tuple(i + 1 for i in cycle) for cycle in relators]
    for _ in range(m):
        _, w, pos = min(
            (len(w), w, pos)
            for w in words
            for pos, letter in enumerate(w)
            if sum(abs(j) == abs(letter) for j in w) == 1
        )
        x = w[pos]
        tail = w[pos + 1 :] + w[:pos]
        inv = tuple(-j for j in reversed(tail))
        substitution = {x: inv, -x: tail}
        words = [
            cyclic_reduce(j for a in word for j in substitution.get(a, (a,)))
            for word in words
            if word != w
        ]
    assert not any(words)


def first_return(p, sites):
    named = {a: i for i, a in enumerate(sites)}
    out = []
    for a in sites:
        b = p[a]
        while b not in named:
            b = p[b]
        out.append(named[b])
    return out


def check_native(T, path, selected):
    """Build the shortened occurrence array, then the 5B-sheet permutation triple."""
    m, k = len(T), len(path)
    r = [((h + 1) % k) * m + i for h in range(k) for i in range(m)]
    f = [h * m + i for h, V in enumerate(path) for i in compose(T, V)]
    s = compose(inverse(f), compose(r, f))
    beta = r.copy()
    while len(cycles(beta)) > 1:
        owner = {a: i for i, group in enumerate(cycles(beta)) for a in group}
        i, j = next(
            (a, b)
            for c in cycles(compose(inverse(beta), s))
            for a, b in combinations(c, 2)
            if owner[a] != owner[b]
        )
        beta[i], beta[j] = beta[j], beta[i]
    retained = {h * m + i for h, words in selected.items() for word in words for i in word}
    sites = [i for i in cycles(beta)[0] if i in retained]
    u, f_reduced, s_reduced = [first_return(p, sites) for p in (r, f, s)]
    assert s_reduced == compose(inverse(f_reduced), compose(u, f_reduced))
    B = len(sites)
    circular = list(range(1, B)) + [0]
    assert all(length(v) + length(compose(inverse(v), circular)) == B - 1 for v in (u, s_reduced))
    # Decode from the two protected layers after forgetting all intermediate stages.
    blocks = cycles(u)
    owner = {a: i for i, block in enumerate(blocks) for a in block}
    endpoints = []
    for h in (0, m - 1):
        protected = {i for i, original in enumerate(sites) if original // m == h}
        assert all(len(protected.intersection(block)) == 1 for block in blocks)
        row = [0] * len(blocks)
        for i in protected:
            row[owner[i]] = owner[f_reduced[i]]
        endpoints.append(row)
    k_recovered = compose(inverse(endpoints[0]), endpoints[1])
    order = cycles(k_recovered)
    assert len(order) == 1
    reindexed = first_return(endpoints[0], order[0])
    assert any([(x - start) % m for x in T[start:] + T[:start]] == reindexed for start in range(m))
    n = 2 * B
    pi = list(range(1, n)) + [0]
    tau = [0] * n
    for i, j in enumerate(f_reduced):
        tau[2 * i], tau[2 * j + 1] = 2 * j + 1, (2 * i + 2) % n

    def cross(order):
        return [n + i for i in inverse(order)] + list(order)

    previous = [(i - 1) % B for i in range(B)]
    x, y, z = batch(
        tuple(map(cross, (pi, range(n), tau))), list(range(0, n, 2)), previous, previous
    )
    for i, j in enumerate(u):
        y[n + 2 * i + 1] = 2 * j + 1
    assert len(y) == 5 * B and six_word_nullity((x, y, z)) == 0


def unprotected_lifetimes(snapshots, endpoints):
    k = len(snapshots)
    edges = []
    occurrences = 0
    for h, snapshot in enumerate(snapshots):
        for word in snapshot - snapshots[h - 1]:
            layers = [h]
            nxt = (h + 1) % k
            while word in snapshots[nxt]:
                layers.append(nxt)
                nxt = (nxt + 1) % k
            occurrences += len(layers)
            if endpoints.isdisjoint(layers):
                edges.append(((h - 1) % k, (nxt - 1) % k, len(word)))
    assert occurrences == sum(map(len, snapshots))
    return edges


def protected_kruskal_cost(m, snapshots, endpoints):
    edges = unprotected_lifetimes(snapshots, endpoints)
    components = UnionFind(len(snapshots))
    retained = len(endpoints) * m
    for a, b, weight in sorted(edges, key=lambda edge: -edge[2]):
        if not components.join(a, b):
            retained += weight
    return retained


def check_lifetime_cost(T, path):
    snapshots = [set(map(tuple, cycles(compose(T, V)))) for V in path]
    m, k = len(T), len(path)
    endpoints = {0, m - 1}
    mandatory = sorted(snapshots[0]) + sorted(snapshots[m - 1])
    edges = unprotected_lifetimes(snapshots, endpoints)

    def nullity(subgraph):
        components = UnionFind(k)
        return sum(not components.join(a, b) for a, b, _ in subgraph)

    integral = 2 * m + sum(nullity([e for e in edges if e[2] >= q]) for q in range(1, m + 1))
    saved = max(
        sum(w for _, _, w in subset)
        for count in range(len(edges) + 1)
        for subset in combinations(edges, count)
        if nullity(subset) == 0
    )
    assert integral == 2 * m + sum(w for _, _, w in edges) - saved
    assert integral == protected_kruskal_cost(m, snapshots, endpoints)

    # Independently enumerate sets of optional physical words. Duplicate copies of an
    # optional word never improve rank; both protected layers are still paid in full.
    options = sorted(set.union(*snapshots) - set(mandatory))
    best = None
    for count in range(len(options) + 1):
        for extra in combinations(options, count):
            cost = 2 * m + sum(map(len, extra))
            if best and cost >= best[0]:
                continue
            words = mandatory + list(extra)
            pivots = {}
            for word in words:
                vector = sum(1 << i for i in word)
                while vector and vector.bit_length() in pivots:
                    vector ^= pivots[vector.bit_length()]
                if vector:
                    pivots[vector.bit_length()] = vector
            if len(pivots) == m:
                best = (cost, words)
    assert best and best[0] == integral
    # Mod-two rank is a necessary test. Exact nonabelian elimination attains
    # that lower bound on these fixtures and proves the true minimum here.
    check_trivial_presentation(m, best[1])
    return integral


def check_matching_slide():
    m = 16
    circle = list(range(1, m)) + [0]
    rounds = [
        ((0, 8), (4, 12)),
        ((1, 5), (6, 10)),
        ((9, 2), (7, 3)),
        ((11, 14), (13, 15)),
    ]
    outward = [chord for pair in rounds for chord in pair]
    alternate = [chord for pair in rounds for chord in reversed(pair)]
    assert sorted(i for chord in outward for i in chord) == list(range(m))
    contracted = UnionFind(m)
    for a, b in outward:
        contracted.join(a, b)
    excursions = []
    for i, j in enumerate(circle):
        if contracted.join(i, j):
            excursions.extend([(i, j), (i, j)])

    def schedule(first):
        p = circle
        snapshots = []
        for a, b in first + alternate[::-1] + excursions:
            snapshots.append(set(map(tuple, cycles(p))))
            p = compose(p, swap(m, a, b))
        assert p == circle and len(snapshots) == 2 * (m - 1)
        assert len(snapshots[len(outward)]) == 1
        return snapshots

    original = schedule(outward)
    slid_order = outward.copy()
    slid_order[1], slid_order[2] = slid_order[2], slid_order[1]
    slid = schedule(slid_order)
    assert original[:2] == slid[:2] and original[3:] == slid[3:]
    assert sorted(map(len, original[1])) == [8, 8]
    assert sorted(map(len, slid[2])) == [4, 4, 8]
    endpoints = {0, len(outward)}
    costs = tuple(protected_kruskal_cost(m, s, endpoints) for s in (original, slid))
    assert costs == (88, 84)
    return costs


if __name__ == "__main__":
    totals = Counter()
    for T in (
        [0, 1, 2, 3],
        [1, 3, 0, 2],
        [1, 3, 0, 4, 2],
        [2, 0, 5, 1, 6, 3, 4],
        [3, 6, 5, 0, 2, 1, 4],
    ):
        path, selected, stats = certificate(T)
        totals.update(stats)
        words = [word for layer in selected.values() for word in layer]
        check_trivial_presentation(len(T), words)
        check_native(T, path, selected)
        if len(T) <= 5:
            check_lifetime_cost(T, path)
    assert totals["triple"] and totals["cross"]
    original, slid = check_matching_slide()
    print(
        "Adaptive paths, Tietze eliminations, native rows and two-endpoint lifetime costs verified."
        f" Matching slide lowers the exact protected cost from {original} to {slid}."
    )
