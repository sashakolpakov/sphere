"""Check packet gauges, directed words, both plane pairs and the two decoding rules."""

from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_five_directed_returns import parts, plane
from verify_modular_edge_phases import rank
from verify_packet_clock_and_steps import chords, reduced, relations
from verify_residue_complements import (
    clock,
    cycles,
    from_cycles,
    inv,
    length,
    mul,
    prefix,
)
from verify_three_active_roles import ids


def arrow_words(d, v, vertices):
    """Return the directed equations and one forest of pinning relations."""
    edge = {}
    forest = []
    labels = list(vertices)
    for number, row in enumerate(cycles(v), start=1):
        a, b = vertices[row[0]], vertices[d[row[0]]]
        for i in row:
            assert (vertices[i], vertices[d[i]]) == (a, b)
            edge[i] = number
        x, y = labels[a], labels[b]
        if x != y:
            forest.append((number,))
            labels = [x if z == y else z for z in labels]
    walks = [tuple(edge[i] for i in row) for row in cycles(d)]
    assert len(set(labels)) == len(parts(d, v))
    return walks + forest


def word(*letters):
    stack = []
    for a in letters:
        if stack and stack[-1] == -a:
            stack.pop()
        else:
            stack.append(a)
    return tuple(stack)


def inverse(w):
    return tuple(-a for a in reversed(w))


def word_propagation(u, d):
    """Start with one free letter per u cycle and check the inverse map exactly."""
    a = [(i + 1,) for i in ids(u)]
    diff = [word(*x, *inverse(a[j])) for x, j in zip(a, d)]
    for row in cycles(d):
        assert not word(*(a for i in row for a in diff[i]))
    known = {0: ()}
    todo = [0]
    for i in todo:
        for j, w in ((u[i], known[i]), (d[i], word(*inverse(diff[i]), *known[i]))):
            if j not in known:
                known[j] = w
                todo.append(j)
            assert known[j] == w
    assert [known[i] for i in range(len(u))] == [word(*x, *inverse(a[0])) for x in a]


def packet_gauges(s, d, v, l):
    """Solve lambda_s = mu_v k_j on the incidence tree using free words."""
    vertex, packet, component = ids(v, l), ids(s), ids(d, v)
    right = {component[0]: ()}
    left = {}
    todo = set(vertex)
    while todo:
        old = len(todo)
        for i in tuple(todo):
            p, j = packet[i], component[i]
            if j in right:
                assert p not in left
                left[p] = word(i + 1, *right[j])
            elif p in left:
                right[j] = word(-i - 1, *left[p])
            else:
                continue
            todo.remove(i)
        assert len(todo) < old
    for i, j in enumerate(d):
        assert word(*left[packet[i]], *inverse(left[packet[j]])) == word(
            vertex[i] + 1, -vertex[j] - 1
        )


def recover_from_faces(d, v, l, rng):
    """Match independently renumbered vertex records to X via marked cycles and shifts."""
    other = mul(inv(v), d, v)
    x = mul(other, inv(d))
    assert x == mul(inv(v), l)
    records = {}
    for orbit in parts(v, l):
        rng.shuffle(orbit)
        name = {a: i for i, a in enumerate(orbit)}
        p, q = (tuple(name[f[a]] for a in orbit) for f in (v, l))
        starts = [orbit[row[0]] for row in cycles(mul(inv(p), q))]
        records[min(cycles_at(x, starts[0]))] = p, q, starts
    out_v, out_l = [-1] * len(v), [-1] * len(v)
    extras = []
    for mark, (p, q, starts) in sorted(records.items()):
        mapping = {}
        for row, base in zip(cycles(mul(inv(p), q)), starts, strict=True):
            a = base
            for k in row:
                mapping[k] = a
                a = x[a]
            assert a == base
        assert min(cycles_at(x, starts[0])) == mark
        extras.extend(min(cycles_at(x, base)) for base in starts[1:])
        for i, j in mapping.items():
            out_v[j] = mapping[p[i]]
            out_l[j] = mapping[q[i]]
    assert sorted(extras) == [row[0] for row in cycles(x) if row[0] not in records]
    assert tuple(out_v) == v and tuple(out_l) == l
    return len(extras)


def cycles_at(x, i):
    row = [i]
    while x[row[-1]] != i:
        row.append(x[row[-1]])
    return row


def recover_from_long_cycles(d, v, l):
    """Seed D precisely on the long cycles, plus wholly involutory components."""
    e = mul(d, d)
    known = {i: d[i] for i, j in enumerate(e) if j != i}
    vertex = ids(v, l)
    for orbit in parts(d, v):
        here = {vertex[i] for i in orbit}
        support = {vertex[i] for i in orbit if i in known}
        if support:
            assert here == support
        else:
            assert len(here) <= 2
            for a in here:
                known[a] = d[a]
    f = mul(e, v, inv(e))
    todo = list(known)
    for i in todo:
        for j, k in ((v[i], l[known[i]]), (l[i], f[known[i]])):
            if j not in known:
                known[j] = k
                todo.append(j)
            assert known[j] == k
    assert tuple(known[i] for i in range(len(d))) == d


def check(s, u, v, rng):
    m = len(s)
    c = clock(m)
    assert reduced(s, u, v)
    cuts = []
    for row in cycles(u):
        cut = [i for i in row if s[i] != u[i]]
        assert len(cut) <= 1
        cuts.append(cut[0] if cut else rng.choice(row))
    anchors = [rng.choice(row) for row in cycles(s)]
    original = relations(s, chords(s, u, cuts), v, anchors)
    d = mul(u, c)
    other = mul(inv(v), d, v)
    l = mul(d, v, inv(d))
    packet, component, vertex = ids(s), ids(d, v), ids(v, l)
    h, g, o = (len(set(p)) for p in (vertex, packet, component))
    assert all(
        (packet[i], component[i]) == (packet[j], component[j])
        for i, j in enumerate(vertex)
    )
    assert prefix(v, s) and prefix(mul(inv(u), inv(l), u), s)
    assert len(parts(s, d)) == 1 and h >= g + o - 1
    word_propagation(u, d)
    words = arrow_words(d, v, vertex)
    edges = len(cycles(v))
    assert m - rank(original) == edges - rank(words) + h - o - g + 1
    if h == g + o - 1:
        packet_gauges(s, d, v, l)
        first, second = reduced_group(m, original), reduced_group(edges, words)
        if max(len(first[0]), len(second[0])) <= 4:
            assert s3_homs(*first) == s3_homs(*second)
    if rank(original) != m:
        return False
    assert h == g + o - 1
    assert length(u) + length(v) == m - g
    assert prefix(d, c) and prefix(other, c)
    assert plane(v, l) and plane(d, other) and ids(d, other) == component
    for orbit in parts(d, v):
        walks, arrows, vertices = (
            len({p[i] for i in orbit}) for p in (ids(d), ids(v), vertex)
        )
        assert walks == arrows - vertices + 1
    extras = recover_from_faces(d, v, l, rng)
    assert 0 <= extras <= o - 1
    recover_from_long_cycles(d, v, l)
    return True


def growing_excess(r, rng):
    def block(j, *sites):
        return tuple(8 * j + i for i in sites)

    def triple(*sites):
        return from_cycles(
            [block(j, *sites) for j in range(r)]
            + [block(j, i) for j in range(r) for i in range(8) if i not in sites]
        )

    d, v = triple(0, 1, 2), triple(2, 1, 3)
    long = tuple(i for j in range(r) for i in block(j, 1, 5))
    u = from_cycles(
        [long]
        + [row for j in range(r) for row in (block(j, 0, 7, 3, 4), block(j, 2, 6))]
    )
    s = from_cycles(
        [
            long
            + tuple(i for j in reversed(range(r)) for i in block(j, 3, 4, 0, 7, 6, 2))
        ]
    )
    c = mul(inv(u), d)
    (order,) = cycles(c)
    l = mul(d, v, inv(d))
    assert len(cycles(mul(inv(v), l))) - len(parts(v, l)) == r
    assert len(parts(d, v)) == 5 * r
    s, u, v = (mul(inv(order), a, order) for a in (s, u, v))
    assert check(s, u, v, rng)


def main():
    rng = Random(465533)
    for r in (1, 2, 3, 6, 11):
        growing_excess(r, rng)
    good = [
        ((3, 2, 4, 1, 0), (4, 2, 1, 3, 0), (0, 2, 1, 4, 3)),
        ((4, 1, 3, 5, 2, 0), (5, 1, 3, 2, 4, 0), (0, 1, 3, 2, 5, 4)),
        ((2, 1, 3, 0), (0, 1, 3, 2), (0, 1, 3, 2)),
    ]
    for s, u, v in good:
        assert check(s, u, v, rng)
    for m in range(1, 17):
        identity = tuple(range(m))
        split = m // 2
        blocks = [tuple(reversed(range(split))), tuple(reversed(range(split, m)))]
        u = from_cycles([part for part in blocks if part])
        assert check(u, u, identity, rng)
        # Joining two packets without a V relation leaves a character.
        if split:
            assert not check(inv(clock(m)), u, identity, rng)
        # Test the recovery maps also on components in isolation.
        d = v = clock(m)
        assert recover_from_faces(d, v, v, rng) == m - 1
        recover_from_long_cycles(d, v, v)
        for _ in range(8):
            d = tuple(rng.sample(range(m), m))
            v = tuple(rng.sample(range(m), m))
            l = mul(d, v, inv(d))
            recover_from_faces(d, v, l, rng)
            recover_from_long_cycles(d, v, l)
    print(
        "Packet gauges, directed words, plane pairs, face and long-cycle recovery verified."
    )


if __name__ == "__main__":
    main()
