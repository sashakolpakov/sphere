"""Test rank drops and decode shuffled short walks with no circuit labels."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from random import Random

from verify_higher_roots import mul, orbits, perm, size
from verify_ternary_cubic import cycles


def ranks(rows, p):
    basis = {}
    for row in rows:
        a = defaultdict(int)
        for j in row:
            a[abs(j)] += 1 if j > 0 else -1
        while True:
            a = {j: x % p if p else x for j, x in a.items() if (x % p if p else x)}
            if not a:
                break
            i = min(a)
            if i not in basis:
                d = pow(a[i], -1, p) if p else Fraction(1, a[i])
                basis[i] = {j: x * d for j, x in a.items()}
                break
            h = a[i]
            for j, x in basis[i].items():
                a[j] = a.get(j, 0) - h * x
    return len(basis)


def bipolar(rows, unknown, p):
    residual = [tuple(x for x in w if abs(x) in unknown) for w in rows]
    short = [w for w in residual if 0 < len(w) <= 2]
    groups = {x: {x} for x in unknown}
    for w in short:
        if len(w) == 2:
            a, b = map(abs, w)
            merged = groups[a] | groups[b]
            for x in merged:
                groups[x] = merged
    return [g for i, g in groups.items() if i == min(g)], len(unknown) - ranks(short, p)


def fixture(rows, rng):
    # The two ports of a crossing get the same local ordinal at opposite poles.
    ports = defaultdict(list)
    turns = {}
    used = Counter()
    for w in rows:
        visits = []
        for a in w:
            j = used[abs(a)]
            used[abs(a)] += 1
            visits.append((a, j))
            ports[a].append(j)
            ports[-a].append(j)
        for (a, i), (b, j) in zip(visits, visits[1:] + visits[:1]):
            turns[-a, i] = (b, j)
            turns[b, j] = (-a, i)
    assert len(turns) == sum(map(len, ports.values()))
    poles = rng.sample(list(ports), len(ports))
    rename = {x: i for i, x in enumerate(poles)}
    graph = {(rename[x], j): (rename[y], h) for (x, j), (y, h) in turns.items()}
    degrees = [len(ports[x]) for x in poles]
    mate = [rename[-x] for x in poles]
    return graph, degrees, mate, rename


def path(graph, degrees, mate, known, start):
    # BFS in the shortened graph. Instructions are in the original graph.
    todo = [start]
    walks = {start: ()}
    for i in todo:
        if i == mate[start]:
            return walks[i]
        for j in range(degrees[i]):
            y, t = graph[i, j]
            add = [j]
            while y in known:
                y, t = graph[mate[y], t]
                add.append(-1)
                assert len(add) <= 3
            if y not in walks:
                todo.append(y)
                walks[y] = walks[i] + tuple(add)
    return None


def replay(graph, degrees, explicit, walks):
    mate = {}

    def add(x, y):
        assert x != y and x not in mate and y not in mate
        assert degrees[x] == degrees[y]
        mate[x] = y
        mate[y] = x

    for x, y in explicit:
        add(x, y)
    while walks:
        n = len(mate)
        for x, steps in list(walks.items()):
            i = x
            j = None
            for s in steps:
                if s == -1:
                    if i not in mate:
                        break
                    i, j = graph[mate[i], j]
                else:
                    i, j = graph[i, s]
            else:
                add(x, i)
                del walks[x]
        assert len(mate) > n
    return [mate[i] for i in range(len(degrees))]


def check(rows, p, rng, stats, L=4):
    unknown = {abs(j) for row in rows for j in row}
    m = len(unknown)
    if ranks(rows, p) != m:
        return
    graph, degrees, mate, rename = fixture(rows, rng)
    known = set()
    explicit = []
    walks = []
    paid = 0

    def install(x, cost):
        i = rename[x]
        if cost:
            explicit.append((i, mate[i]))
        else:
            w = path(graph, degrees, mate, known, i)
            assert w and len(w) <= 63 * L
            walks.append((i, w))
        known.update((i, mate[i]))
        unknown.remove(x)

    while unknown:
        parts, r = bipolar(rows, unknown, p)
        big = next((g for g in parts if len(g) > L), None)
        if big:
            group = big
            kind = "large"
        else:
            group = next(
                (g for g in parts if bipolar(rows, unknown - g, p)[1] <= r - 4), None
            )
            if group:
                kind = "drop"
                paid += 1
            else:
                # The proof guarantees a short witness if there is no drop of four.
                kind = "path"
                group = next(
                    g
                    for g in parts
                    if path(graph, degrees, mate, known, rename[min(g)]) is not None
                )
        stats[kind] += 1
        # The short path may start at a nonroot member. Among members choose shortest.
        if kind == "path":
            candidates = []
            for y in unknown:
                w = path(graph, degrees, mate, known, rename[y])
                if w:
                    candidates.append((len(w), y))
            _, x = min(candidates)
            group = next(g for g in parts if x in g)
        else:
            x = min(group)
        install(x, kind != "path")
        while group & unknown:
            i = next(
                y
                for y in group & unknown
                if (w := path(graph, degrees, mate, known, rename[y]))
                and len(w) <= 3
                and all(z == -1 for z in w[1:])
            )
            install(i, False)
    assert 4 * paid <= m
    assert len(explicit) <= paid + m // (L + 1)
    rng.shuffle(walks)
    assert mate == replay(graph, degrees, explicit, dict(walks))
    stats["inputs"] += 1


def transpose(m, tau, lam, stats, rng):
    n = 6 * m
    rho = perm(n, *(tuple(range(i, i + 3)) for i in range(0, n, 3)))
    assert len(orbits(rho, tau)) == 1 and size(mul(rho, tau)) == m + 2
    sig = mul(tau, lam)
    kap = mul(rho, lam)
    assert mul(kap, kap) == tuple(range(n)) and size(kap) == n // 2
    assert mul(kap, lam) == rho and mul(sig, lam) == tau

    def signed(p):
        labels = {}
        rows = []
        for w in cycles(p):
            if w[0] in labels:
                continue
            rows.append(w)
            for j in w:
                labels[j] = len(rows)
                labels[lam[j]] = -len(rows)
        assert len(labels) == n
        return rows, labels

    v, left = signed(rho)
    u, right = signed(sig)
    old = [tuple(left[i] for i in r) for r in u]
    new = [tuple(right[i] for i in r) for r in v]
    assert all(
        a.count(i) - a.count(-i) == b.count(j) - b.count(-j)
        for i, b in enumerate(new, 1)
        for j, a in enumerate(old, 1)
    )
    if ranks(old, 0) < m:
        return
    components = orbits(sig, kap)
    parts = {i: k for k, g in enumerate(components) for i in g}
    e = len(u)
    assert e - m + 1 == len(components)
    tree = set()
    for j, r in enumerate(u, 1):
        a, b = parts[r[0]], parts[lam[r[0]]]
        if a != b:
            tree.add(j)
            parts = {i: a if t == b else t for i, t in parts.items()}
    assert len(tree) == e - m
    short = [tuple(x for x in w if abs(x) not in tree) for w in new]
    assert ranks(short, 0) == m
    check(short, 0, rng, stats)
    stats["transpose"] += 1
    stats["multiple"] += int(e > m)


def main():
    rng = Random(7941)
    stats = Counter()
    # Fixed rotations on four triples, with all choices of the opposite triple matches.
    tau = perm(12, (0, 3), (1, 6), (2, 9), (4, 11), (5, 7), (8, 10))
    for x, y, z in permutations([1, 2, 3]):
        for r, s in product(range(3), repeat=2):
            lam = perm(
                12,
                *[(j, 3 * x + (r - j) % 3) for j in range(3)],
                *[(3 * y + j, 3 * z + (s - j) % 3) for j in range(3)],
            )
            transpose(2, tau, lam, stats, rng)
    assert stats["multiple"] > 0
    # Unbalanced 2-cycles, degenerate rows, and repeated components.
    for words in (
        ((1, 2), (1, -2)),
        ((1, 1, 2), (1, -1, 2)),
        ((1, 2), (2, 3), (1, 3, 2)),
        ((1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)),
    ):
        for p in (0, 2, 3):
            check(words, p, rng, stats)
    for n in range(2, 24):
        for _ in range(6):
            visits = list(range(1, n + 1)) * 3
            rng.shuffle(visits)
            rows = [
                tuple(x * rng.choice((-1, 1)) for x in visits[i : i + 3])
                for i in range(0, 3 * n, 3)
            ]
            for p in (2, 0):
                check(rows, p, rng, stats)
    assert all(stats[x] for x in ("path", "large", "drop"))
    print(
        "Replayed signed word systems, including transposed rank-full actions.",
        dict(stats),
    )


if __name__ == "__main__":
    main()
