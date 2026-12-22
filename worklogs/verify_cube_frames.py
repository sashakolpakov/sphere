"""Two report slots, common frames on split paths, and inverse recovery."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_cube_block_tree import tree, y_of
from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def seq(*ps):
    return mul(*reversed(ps))


def frame(p, g):
    return seq(inv(g), p, g)


def structure(t, z, stats):
    owner, pin, _, edges = tree(t, z)
    root = owner[pin]
    key = {root: [pin]}
    child = {}
    for v, w, start in edges:
        a = t[start]
        sites = [a] if t[t[a]] == a else [a, t[t[a]]]
        key[w] = sites
        for i in sites:
            assert owner[t[i]] == v
            child[t[i]] = w
    g = list(range(len(t)))
    paths = {}
    turn = {}
    route = {}
    for v in reversed(key):
        here = {i for i in t if owner[i] == v}
        used = set(key[v])
        for i in key[v]:
            visits = []
            j = z[i]
            while j not in key[v]:
                assert j in here and j not in used
                used.add(j)
                q = g[j]
                visits.append(q)
                route[q] = i
                j = z[q]
            paths[i] = (visits, j)
        assert used == here
        exchange = paths[key[v][0]][1] != key[v][0]
        turn[v] = exchange
        if len(key[v]) == 2 and not exchange:
            a, b = [t[i] for i in key[v]]
            g[a], g[b] = b, a
        stats["two" if len(key[v]) == 1 else "swap" if exchange else "fixed"] += 1
        for w in {child[j] for j in here - set(key[v])}:
            if len(key[w]) == 2:
                a, b = key[w]
                if route[t[a]] != route[t[b]]:
                    assert len(key[v]) == 2 and turn[v] != turn[w]
                    stats["split"] += 1
                else:
                    stats["combined"] += 1
    return key, root, child, g, paths, turn


def trial(t, z, f, rng, stats):
    assert c(mul(t, z)) == 1 and c(y_of(t, z)) + c(z) == len(z) + 1
    key, root, child, g, paths, turn = structure(t, z, stats)
    identity = tuple(range(f))

    split = rng.randrange(7) == 0

    def draw():
        if split:
            a = f // 2
            return tuple(rng.sample(range(a), a) + rng.sample(range(a, f), f - a))
        return tuple(rng.sample(range(f), f))

    x = [draw() for _ in t]
    l = [draw() for _ in t]

    def rhs(j):
        return seq(x[j], x[t[j]], x[t[t[j]]])

    r = [seq(inv(x[z[i]]), inv(l[i]), rhs(i)) for i in range(len(t))]

    def routing(v, gv, xs):
        # Assign a frame to each coefficient and to each child.
        assigned = {}
        raw = {}
        for i in key[v]:
            if turn[v]:
                left, right = gv, seq(inv(xs[t[t[i]]]), gv)
            else:
                left, right = seq(xs[i], gv), gv
            raw[i] = (left, right)
            for j in paths[i][0]:
                raw[j] = (left, right)
                w = child[j]
                value = right if turn[w] else left
                assert assigned.setdefault(w, value) == value
        return assigned, raw

    # The actual assignment uses the solution upstairs.
    gauges = {root: identity}
    sent = {}
    for v in key:
        assigned, raw = routing(v, gauges[v], x)
        gauges.update(assigned)
        for j, (a, b) in raw.items():
            assert j not in sent
            sent[j] = (frame(l[j], a), frame(r[j], b))
    assert len(sent) == len(t)
    stats["different frames"] += sum(u != identity for u in gauges.values())

    # Compute the two reports directly in their implicit frames.
    reports = {}
    for v in reversed(key):
        values = []
        for i in key[v]:
            left, right = sent[i]
            for j in paths[i][0]:
                m, n = reports[j]
                a, b = sent[j]
                left = seq(left, inv(m), a)
                right = seq(b, inv(n), right)
            values.append(seq(left, right))
        if v == root:
            assert values == [seq(x[i], x[i])]
        elif turn[v]:
            for i, val in zip(key[v], reversed(values), strict=True):
                reports[t[i]] = (identity, val)
        else:
            for i, val in zip(key[v], values, strict=True):
                reports[t[i]] = (val, identity)

    # Recover all row frames up to the pin by (6) and (7).
    pin = key[root][0]
    q = values[0]
    row = {pin: (identity, identity)}
    even = {root: True}
    site_even = {}
    transform = {}
    arrows = []
    for v in key:
        owners = {}
        for i in key[v]:
            a, b = row[i]
            sites, end = paths[i]
            suffix = identity
            transform[end] = seq(a, inv(b))
            for j in (i, *sites):
                site_even[j] = even[v]
                which = 0 if even[v] else 1
                arrows.append(
                    ((l[j], r[j])[which], frame(sent[j][which], inv(row[i][which])))
                )
            for j in reversed(sites):
                m, n = reports[j]
                left, right = sent[j]
                suffix = seq(inv(m), left, suffix, right, inv(n))
                transform[g[j]] = seq(a, suffix, inv(b))
                w = child[j]
                fact = b if turn[w] else a
                assert owners.setdefault(w, fact) == fact
        for w, fact in owners.items():
            even[w] = not even[v]
            for a in key[w]:
                if turn[w]:
                    u = t[t[a]]
                    row[a] = (fact, seq(transform[t[u]], fact, inv(reports[t[a]][1])))
                else:
                    j = t[t[t[a]]]
                    row[a] = (seq(inv(transform[j]), fact, reports[j][0]), fact)
    assert len(arrows) == len(t)
    assert all(frame(p, x[pin]) == r0 for p, r0 in arrows)
    for j in t:
        assert x[j] == (
            seq(x[pin], transform[j])
            if site_even[j]
            else seq(transform[j], inv(x[pin]))
        )
    if len(orbs(x[pin], *(u for u, _ in arrows))) == 1:
        generators = [(q, q)]
        for u, ux in arrows:
            generators.extend([(u, ux), (ux, frame(u, q))])
        found = {0: x[pin][0]}
        queue = [0]
        for a in queue:
            for u, v in generators:
                if u[a] not in found:
                    found[u[a]] = v[found[a]]
                    queue.append(u[a])
        assert found == dict(enumerate(x[pin]))
        stats["Schreier"] += 1

    # Check both binary label arguments even when the rank hypothesis fails.
    def lift(p, part=()):
        return tuple(
            2 * p[i // 2] + ((i % 2) ^ int(i // 2 in part)) for i in range(2 * f)
        )

    for left in (True, False):
        selected = [l[j] if site_even[j] == left else r[j] for j in t]
        for part in orbs(x[pin], *selected):
            stats["proper labels"] += int(len(part) != f)
            star = lift(x[pin], part)
            x2 = []
            for j in range(len(t)):
                if site_even[j] == left:
                    value = lift(seq(inv(x[pin]), x[j]))
                    x2.append(seq(star, value))
                else:
                    value = lift(seq(x[j], inv(x[pin])))
                    x2.append(seq(value, star))
            assert x2[pin] == star
            for i in t:
                assert seq(lift(l[i]), x2[z[i]], lift(r[i])) == seq(
                    x2[i], x2[t[i]], x2[t[t[i]]]
                )

    # Only the pin, the original coefficients and the reports are used below.
    pin = key[root][0]
    actual = {pin: x[pin]}
    frames = {root: identity}
    raw_reports = {}
    for v in key:
        assigned, _ = routing(v, frames[v], actual)
        frames.update(assigned)
        for w, gw in assigned.items():
            for a in key[w]:
                j = t[a]
                raw_reports[j] = tuple(frame(p, inv(gw)) for p in reports[j])
        for i in key[v]:
            visit, _ = paths[i]
            for j in reversed(visit):
                m, n = raw_reports[j]
                actual[g[j]] = seq(inv(m), l[j], actual[z[j]], r[j], inv(n))
        for w in assigned:
            for a in key[w]:
                j = t[a]
                if turn[w]:
                    other = t[t[j]]
                    actual[a] = seq(raw_reports[other][1], inv(actual[j]))
                elif len(key[w]) == 2:
                    other = t[t[j]]
                    actual[a] = seq(inv(actual[other]), raw_reports[other][0])
                else:
                    actual[a] = seq(inv(actual[j]), raw_reports[j][0])
    assert frames == gauges and actual == dict(enumerate(x))
    for j, (m, n) in raw_reports.items():
        assert seq(m, actual[g[j]], n) == rhs(j)
    stats["tables"] += 1


def chain(length, leaf_swap, pattern):
    n = 4 * length + 1
    t = cyc(n, *(tuple(range(i, i + 4)) for i in range(1, n, 4)))
    z = list(range(n))
    if leaf_swap:
        z[-4], z[-2] = z[-2], z[-4]
    swap = leaf_swap
    for i in reversed(range(1, length)):
        a = 4 * i - 3
        b, c, d = a + 5, a + 2, a + 7
        if pattern and i % 3 == 0:
            q = cyc(n, (a, b, d, c) if i % 2 else (a, b, d))
            following = bool(i % 2)
        else:
            q = cyc(n, (a, b, c, d) if not swap else (a, b), (c, d) if swap else ())
            following = not swap
        if not swap:
            q = mul(q, cyc(n, (b, d)))
        for j in (a, b, c, d):
            z[j] = q[j]
        swap = following
    q = cyc(n, (0, 2, 4))
    if not swap:
        q = mul(q, cyc(n, (2, 4)))
    for j in (0, 2, 4):
        z[j] = q[j]
    return t, tuple(z)


def main():
    stats = Counter()
    rng = Random(9237)
    for n in (1, 3, 5, 7):
        s = cyc(n, tuple(range(n)))
        for t in permutations(range(n)):
            if c(mul(t, t, t, t)) != n:
                continue
            z = mul(s, inv(t))
            if c(z) + c(y_of(t, z)) != n + 1:
                continue
            trial(t, z, 7, rng, stats)
    for depth in (2, 6, 31, 81):
        for swap in (True, False):
            for folded in (True, False):
                trial(*chain(depth, swap, folded), 11, rng, stats)
    assert all(
        stats[k]
        for k in (
            "two",
            "fixed",
            "swap",
            "split",
            "combined",
            "different frames",
            "proper labels",
            "Schreier",
        )
    )
    print(stats)


if __name__ == "__main__":
    main()
