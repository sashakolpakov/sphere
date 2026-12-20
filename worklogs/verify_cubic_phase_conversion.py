"""Balance arbitrary modular phase charts and check the inverse on actual slots."""

from collections import Counter
from random import Random

from verify_modular_bundle_recovery import parts, slots
from verify_modular_edge_phases import certificate, diagram, k, rank, shift
from verify_residue_complements import cycles, inv, mul
from verify_three_occurrences_on_both_sides import chart, check, free_reduce


def forest(edges):
    """Give a spanning forest by weights in the supplied order."""
    parent = {}

    def root(i):
        while i in parent:
            i = parent[i]
        return i

    chosen = []
    for n, (u, v) in enumerate(edges):
        a, b = root(u), root(v)
        if a != b:
            parent[a] = b
            chosen.append(n)
    return chosen


def plane_face_test(rot, match, rows):
    """Check redundancy certificates on the edge alphabet before letter repeats."""
    n = len(rot)
    v = parts(range(n), rot)
    orbit = parts(range(n), rot, match)
    edges = [i for i in range(n) if i < match[i]]
    tree = forest([(v[i], v[match[i]]) for i in edges])
    spare = set(edges) - {edges[i] for i in tree}
    face = {i: a for a, row in enumerate(rows) for i in row}
    dual = [(face[i], face[match[i]]) for i in spare]
    assert len(dual) == len(forest(dual)) == len(rows) - len(set(orbit.values()))
    return orbit


def pole_check(labels, rows, orders, num):
    assert len(rows) >= len(orders)
    for i, order in enumerate(orders, 1):
        assert all(abs(labels[t]) == i for t in order)
    assert chart(rows, [x > 0 for x in labels], orders) == (num, 2 * num)


def cubic_check(labels, rows, orders):
    """Find genuine owners and run the existing 7g transfer on the result."""
    words = [[labels[i] for i in row] for row in rows]
    ids = [u for row in rows for u in row]
    pos = {u: i for i, u in enumerate(ids)}
    owner = {}

    def match(i, seen):
        for u in rows[i]:
            x = abs(labels[u])
            if x in seen:
                continue
            seen.add(x)
            if x not in owner or match(owner[x][0], seen):
                owner[x] = (i, pos[u])
                return True
        return False

    assert all(match(i, set()) for i in range(len(rows)))
    by_letter = [tuple(pos[u] for u in order) for order in orders]
    check(words, by_letter, [u for _, u in sorted(owner.values())])


def convert(pi, delta, alpha, stats):
    n = len(pi)
    names = range(n)
    psi = mul(pi, delta)
    beta = mul(inv(delta), alpha)
    phi = mul(pi, alpha)
    assert phi == mul(psi, beta)
    rows = [list(row) for row in cycles(phi)]
    labels = [0] * n
    orders = []
    for pole in cycles(delta):
        if labels[pole[0]]:
            continue
        z = len(orders) + 1
        orders.append([])
        for i in pole:
            labels[i], labels[alpha[i]] = z, -z
            orders[-1].extend([alpha[i], i])
    m = len(orders)
    if rank([[labels[i] for i in r] for r in rows]) != m:
        return
    stats["passing"] += 1
    old_rows = [r[:] for r in rows]
    old_orders = [r[:] for r in orders]
    old_labels = labels[:]
    atoms = parts(names, pi, delta)
    reps = sorted(set(atoms.values()))
    count = len(reps)
    pole_check(labels, rows, orders, count)
    a = plane_face_test(pi, alpha, rows)
    b = plane_face_test(psi, beta, rows)
    black = parts(names, pi)
    white = parts(names, psi)
    edges = [(a[r[0]], n + b[r[0]]) for r in rows]
    tree = forest(edges)
    assert len(tree) == len(rows) - m
    cuts = []
    choices = {}
    for i in tree:
        row = rows[i]
        j = row[i % len(row)]
        h = row.index(j)
        cuts.append((black[alpha[j]], n + white[phi[j]]))
        assert a[alpha[j]] == edges[i][0] and n + b[phi[j]] == edges[i][1]
        choices.setdefault(atoms[j], len(labels))
        row.insert(h + 1, len(labels))
        orders.append([len(labels)])
        labels.append(len(orders))
    assert len(forest(cuts)) == len(cuts)
    stats["cuts"] += len(cuts)
    pole_check(labels, rows, orders, count)
    assert len(rows) == len(orders)
    joins = []
    for i in reversed(range(count - 1)):
        u, v = choices[reps[i]], choices[reps[i + 1]]
        row = next(r for r in rows if u in r)
        joins.append((u, len(labels)))
        orders[labels[v] - 1].append(len(labels))
        row.insert(row.index(u) + 1, len(labels))
        labels.append(labels[v])
        pole_check(labels, rows, orders, i + 1)
        stats["joins"] += 1
    before = [list(r) for r in rows]
    original = labels[:]
    stages = []
    image = list(range(len(orders) + 1))
    for z, order in enumerate(orders, 1):
        stats[len(order)] += 1
        if len(order) == 3:
            continue
        t = len(labels)
        y = len(orders) + 1
        if len(order) > 3:
            old, tail = order[:2], order[2:]
            for i in tail:
                labels[i] = y if labels[i] > 0 else -y
            labels.extend((z, -y))
            orders[z - 1] = old + [t]
            orders.append(tail + [t + 1])
            rows.append([t, t + 1])
            image.append(image[z])
            stages.append((z, y, t))
        elif len(order) == 2:
            a = next(i for i in order if labels[i] > 0)
            row = next(r for r in rows if a in r)
            row[row.index(a) : row.index(a)] = [t, t + 1]
            labels.extend((y, -y, z, -y))
            order.insert(order.index(a) + 1, t + 2)
            orders.append([t, t + 3, t + 1])
            rows.append([t + 2, t + 3])
            image.append(image[z])
        else:
            u = order[0]
            assert labels[u] > 0
            row = next(r for r in rows if u in r)
            row[row.index(u) + 1 : row.index(u) + 1] = [t, t + 1]
            labels.extend((-z, z))
            order.extend([t, t + 1])
        pole_check(labels, rows, orders, 1)
    assert all(len(o) == 3 for o in orders)
    assert len(rows) == len(orders) <= 10 * m

    def undo(x):
        return image[abs(x)] * (1 if x > 0 else -1)

    for j, row in enumerate(rows):
        old = [original[i] for i in before[j]] if j < len(before) else []
        assert free_reduce([undo(labels[i]) for i in row]) == free_reduce(old)
    # Restore the old pole lists by splicing positive equality slots.
    restored = [o[:] for o in orders]
    for z, y, t in reversed(stages):
        assert restored[z - 1][-1] == t and restored[y - 1][-1] == t + 1
        restored[z - 1] = restored[z - 1][:-1] + restored[y - 1][:-1]
    assert all(
        [i for i in r if i < n] == expected
        for r, expected in zip(restored[:m], old_orders, strict=True)
    )
    assert all(
        [i for i in r if i < n] == expected
        for r, expected in zip(rows[: len(old_rows)], old_rows, strict=True)
    )
    assert [undo(x) for x in labels[:n]] == old_labels
    assert all(
        undo(labels[u]) == original[u] and undo(labels[v]) == original[v]
        for u, v in joins
    )
    # The two signs at an occurrence reconstruct the through matching.
    read = {}
    for order in old_orders:
        for pole in (order, order[::-1]):
            for u, v in zip(pole, pole[1:] + pole[:1], strict=True):
                if (old_labels[u] < 0) == (pole is order):
                    read[u] = v
    assert tuple(read[i] for i in names) == alpha
    assert mul(phi, alpha) == pi
    cubic_check(labels, rows, orders)


def alternating(links):
    """Verify actual phase tables against matched exits and pole rotations."""
    positive = (3, 5, 2, 1, 4, 0)
    negative = (5, 3, 2, 0, 4, 1)
    assert positive in links and negative in links
    rng = Random(41940)
    for h in [1, 2, 3, 7, 13]:
        n = 3 * h
        word = [list(range(i, i + 3)) for i in range(0, n, 3)]
        perm = list(range(n))
        rng.shuffle(perm)
        pos = {u: i for i, u in enumerate(perm)}
        for s in range(8):
            signed = [bool(s >> (u % 3) & 1) for u in range(n)]
            pairs = [(u, n + pos[u]) for u in range(n)]
            links_used = [(a, b, positive if signed[a] else negative) for a, b in pairs]
            pi, _, alpha, _ = slots(([], pairs, links_used))
            phi = mul(pi, alpha)
            for u in range(n):
                assert alpha[2 * u] == 2 * (n + pos[u]) + int(not signed[u])
            turn = {}
            for row in word:
                for u, v in zip(row, row[1:] + row[:1], strict=True):
                    x = 2 * (n + pos[u]) + int(not signed[u])
                    y = 2 * (n + pos[v]) + int(signed[v])
                    turn[x], turn[y] = y, x
            for x, y in turn.items():
                i, r = divmod(y, 2)
                j, t = divmod(i, 3)
                target = 6 * j + 2 * ((t + (1 if r else -1)) % 3) + r
                assert phi[phi[x]] == target


def main():
    links = certificate()
    alternating(links)
    tables = {i: [x for x in links if k(x) == i] for i in range(1, 4)}
    stats = Counter()
    rng = Random(71324592)
    for r in range(1, 9):
        for mode in range(180):
            tree, extra, _ = diagram(r, list(links), rng)

            def sample(a, b, mode=mode):
                if mode % 4 == 0:
                    return a, b, shift(1)
                c = 1 + mode % 3 if mode % 4 == 1 else rng.randrange(1, 4)
                return a, b, rng.choice(tables[c])

            all_edges = [sample(a, b) for a, b in tree + extra]
            pi, delta, alpha, _ = slots((tree, extra, all_edges))
            convert(pi, delta, alpha, stats)
    assert all(stats[x] for x in [1, 2, 4, 6, "joins", "cuts"])
    print(dict(stats))


if __name__ == "__main__":
    main()
