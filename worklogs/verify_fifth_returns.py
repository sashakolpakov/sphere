"""Replay weighted ternary pivots over the rationals and finite fields."""

from collections import Counter
from random import Random

from verify_quarter_returns import fixture, ranks, replay


def sign(i):
    return 1 if i > 0 else -1


def occurrences(w):
    return list(map(abs, w))


def execute(words, p, L, rng, stats):
    n = len(words)
    if ranks(words, p) != n:
        return
    graph, degrees, mate, name = fixture(words, rng)
    weight = {x: 1 + degrees[name[x]].bit_length() for x in range(1, n + 1)}
    trees = {x: {x: 1} for x in weight}
    explicit = []
    walks = []
    later = []
    known = set()
    base = set(range(n))
    history = []

    def register(tree, allowed=None):
        pending = set(tree)
        if allowed is None:
            x = min(pending)
            explicit.append((name[x], name[-x]))
        else:
            x = min(pending)
            # The divergence also puts all members of the tree in the same component.
            start = name[x]
            paths = {start: ()}
            todo = [start]
            for i in todo:
                if i == mate[start]:
                    break
                for j in range(degrees[i]):
                    y, h = graph[i, j]
                    a = [j]
                    while y in known:
                        y, h = graph[mate[y], h]
                        a.append(-1)
                        assert len(a) <= 3
                    if y in allowed and y not in paths:
                        paths[y] = paths[i] + tuple(a)
                        todo.append(y)
            walks.append((start, paths[mate[start]]))
        pending.remove(x)
        known.update([name[x], name[-x]])
        while pending:
            for y in sorted(pending):
                i = name[y]
                for j in range(degrees[i]):
                    a = [j]
                    z, h = graph[i, j]
                    while z in known:
                        z, h = graph[mate[z], h]
                        a.append(-1)
                        assert len(a) <= 3
                    if z == mate[i]:
                        break
                else:
                    continue
                walks.append((i, tuple(a)))
                known.update((i, mate[i]))
                pending.remove(y)
                break
            else:
                raise AssertionError("No tree propagation")

    def poles(group):
        return {name[s * i] for i in group for s in (-1, 1)}

    def project():
        who = {v: i * s for i, g in trees.items() for v, s in g.items()}
        return {
            j: [sign(a) * who[abs(a)] for a in words[j] if abs(a) in who]
            for j in sorted(base)
        }

    def ordinary(w):
        return len(set(occurrences(w))) == 3

    def merge(pair):
        a, b = pair
        assert abs(a) != abs(b)
        u = trees[abs(a)]
        d = -sign(a) * sign(b)
        u.update({j: s * d for j, s in trees.pop(abs(b)).items()})

    def remove(v, kind, drop=None, witness=None):
        row = (
            drop
            if drop is not None
            else next(j for j in base if abs(v) in occurrences(m[j]) and minor(j, v))
        )
        base.remove(row)
        if kind == "defer":
            assert all(v not in occurrences(m[j]) for j in base)
            later.append(trees.pop(v))
        else:
            allowed = None
            if witness is not None:
                allowed = set().union(
                    *(poles(trees[u]) for w in witness for u in occurrences(w))
                )
                assert (
                    sum(
                        sum(weight[x] for x in trees[u])
                        for u in {a for w in witness for a in occurrences(w)}
                    )
                    <= 72 * L
                )
            register(trees.pop(v), allowed)
        history.append(kind)

    def minor(j, v):
        return (
            ranks([[i for i in w if abs(i) != v] for h, w in m.items() if j != h], p)
            == len(m) - 1
        )

    while trees:
        r = len(trees)
        m = project()
        assert len(base) == ranks(m.values(), p) == r
        large = next(
            (i for i, g in trees.items() if sum(weight[x] for x in g) > L), None
        )
        if large:
            remove(large, "large")
            continue
        binary = next(
            (j for j, w in m.items() if len(w) == 2 and abs(w[0]) != abs(w[1])), None
        )
        if binary is not None:
            base.remove(binary)
            merge(m[binary])
            history.append("merge")
            continue
        exc = [j for j, w in m.items() if not ordinary(w)]
        if exc:
            j = exc[0]
            w = m[j]
            coeff = {u: sum(sign(x) for x in w if abs(x) == u) for u in occurrences(w)}
            affected = [u for u, d in coeff.items() if (d % p if p else d)]
            if len(affected) == 1:
                v = affected[0]
            else:
                stats["repeat"] += 1
                v = next(i for i in affected if occurrences(w).count(i) == 2)
            if len(exc) == 1 and all(v not in occurrences(m[h]) for h in base - {j}):
                remove(v, "defer", j)
            else:
                remove(v, "charged", witness=[w])
            continue
        deg = Counter(x for w in m.values() for x in occurrences(w))
        leaf = next((i for i, d in deg.items() if d == 1), None)
        if leaf:
            remove(leaf, "defer")
            continue
        top = max(deg.values())
        v = next(
            i
            for i in trees
            if deg[i] == top
            and (
                top >= 5
                or any(
                    i in occurrences(w)
                    and sum(deg[u] for u in occurrences(w) if i != u) >= 6
                    for w in m.values()
                )
            )
        )
        d = min(5, top)
        chosen = [j for j in base if v in occurrences(m[j])][:d]
        legs = {j: [i for i in m[j] if abs(i) != v] for j in chosen}
        if ranks(legs.values(), p) < d:
            stats["dependent"] += 1
            remove(v, "charged", witness=[m[j] for j in chosen])
            continue
        parts = {x: {x} for w in legs.values() for x in occurrences(w)}
        for a, b in legs.values():
            u = parts[abs(a)] | parts[abs(b)]
            for x in u:
                parts[x] = u
        avoid = {v}
        if top < 5:
            j = next(
                j for j in chosen if sum(deg[x] for x in occurrences(legs[j])) >= 6
            )
            avoid |= parts[abs(legs[j][0])]
        drop = next(
            (j for j in base if avoid.isdisjoint(occurrences(m[j])) and minor(j, v)),
            None,
        )
        if drop is None:
            witness = [w for w in m.values() if avoid.intersection(occurrences(w))]
            assert top < 5 and len(witness) <= 24
            stats["support"] += 1
            remove(v, "charged", witness=witness)
            continue

        remove(v, d + 1, drop)
        base -= set(chosen)
        for root, comp in parts.items():
            if root != min(comp):
                continue
            edges = [j for j, w in legs.items() if abs(w[0]) in comp]
            if len(edges) == len(comp):
                stats["unicyclic"] += 1
                together = {x for i in comp for x in trees.pop(i)}
                register(together, poles(together))
            else:
                assert len(edges) == len(comp) - 1
                for j in edges:
                    pair = project_row(words[j], trees)
                    merge(pair)
        assert len(trees) == r - d - 1
        if top < 5:
            post = project()
            assert (
                any(not ordinary(w) for w in post.values())
                or max(
                    Counter(
                        x for row in post.values() for x in occurrences(row)
                    ).values(),
                    default=0,
                )
                >= 4
            )
    for tree in reversed(later):
        register(tree, poles(tree))
    assert len(known) == 2 * n
    rng.shuffle(walks)
    assert replay(graph, degrees, explicit, dict(walks)) == mate
    s = sum(type(j) is int for j in history)
    t = history.count("charged")
    assert 10 * s + t <= 2 * (n + 1)
    assert sum(i if type(i) is int else 1 for i in history) == n
    for j, a in enumerate(history):
        if a == "charged":
            assert history[j + 1] in ("merge", "large", "charged", "defer")
    stats.update(history)
    stats["systems"] += 1


def project_row(w, trees):
    who = {v: i * s for i, g in trees.items() for v, s in g.items()}
    return [sign(a) * who[abs(a)] for a in w if abs(a) in who]


def main():
    rng = Random(1878)
    stats = Counter()
    for p in (0, 2, 3):
        for w in (
            [(1, 1, 2), (1, -2)],
            [(1, 2), (2, 1, 3), (1, -2, 3)],
            [(1, 2), (-1, 2)],
            [(1, 1, 1)],
        ):
            execute(w, p, 40, rng, stats)
        for n in range(4, 16):
            for _ in range(5):
                raw = list(range(1, n + 1)) * 3
                rng.shuffle(raw)
                rows = [
                    [x * rng.choice((-1, 1)) for x in raw[i : i + 3]]
                    for i in range(0, len(raw), 3)
                ]
                execute(rows, p, rng.choice([4, 30]), rng, stats)
        for n in range(8, 19):
            for d in (2, 3):
                w = [[(i + j) % n + 1 for j in (0, 1, d)] for i in range(n)]
                execute(w, p, 45, rng, stats)
    for n in (31, 37, 43, 53):
        for d in (3, 5, 7):
            w = [[(i + j) % n + 1 for j in (0, 1, d)] for i in range(n)]
            execute(w, 2, 80, rng, stats)
    # Five independent signed pairs, including an unbalanced parallel pair.
    execute(
        [(1, 2, 3), (1, 2, -3), (1, 4, 5), (1, 5, 6), (1, 4, 6), (2, 3, 4)],
        0,
        80,
        rng,
        stats,
    )
    assert all(
        stats[k]
        for k in (
            4,
            5,
            6,
            "charged",
            "large",
            "defer",
            "merge",
            "repeat",
            "unicyclic",
            "support",
            "dependent",
        )
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
