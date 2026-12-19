"""Verify the two chart namings, the common doubled graph, and packet recovery."""

from collections import defaultdict, deque

from verify_four_cycle_rotations import check as native_pass
from verify_repeated_four_cycle_blocks import (
    Stock,
    count,
    cycles,
    inverse,
    length,
    marked,
    mul,
    orbit_labels,
    order_product,
    permutation,
)


def normalize(transports, u, gauges):
    """Choose new gauges making the complement of one edge per Cu circuit pure."""
    m = len(u)
    shift = permutation(m, [list(range(m))])
    lab, size = orbit_labels(u)
    before = [
        mul(gauges[lab[shift[i]]], mul(t, inverse(gauges[lab[i]])))
        for i, t in enumerate(transports)
    ]
    tree = [[] for _ in range(size)]
    for row in cycles(mul(shift, u)):
        for i in row[1:]:
            a, b = lab[i], lab[shift[u[i]]]
            tree[a].append((b, inverse(before[u[i]])))
            tree[b].append((a, before[u[i]]))
    identity = tuple(range(len(transports[0])))
    corrections = {lab[0]: identity}
    queue = [lab[0]]
    while queue:
        a = queue.pop()
        for b, g in tree[a]:
            if b not in corrections:
                corrections[b] = mul(corrections[a], g)
                queue.append(b)
    assert len(corrections) == size
    change = [mul(corrections[a], gauges[a]) for a in lab]
    after = [
        mul(change[shift[i]], mul(t, inverse(change[i])))
        for i, t in enumerate(transports)
    ]
    assert sum(map(length, after)) == len(identity) - 1
    return change, after


def bootstrap(p, u):
    """Run the predecessor merges independently within each u-block."""
    for block in cycles(u):
        slots = list(block)
        b = len(slots)
        rr = tuple(slots.index(p[i]) for i in slots)
        rot = permutation(b, [list(range(b))])
        gap, size = orbit_labels(mul(rot, inverse(rr)))
        pred = [set() for _ in range(size)]
        for i in range(b):
            pred[gap[rot[i]]].add(gap[i])
        merged = list(range(size))
        while True:
            before = merged.copy()
            for h, parents in enumerate(pred):
                vals = {merged[g] for g in parents}
                if merged[h] in vals:
                    merged = [merged[h] if g in vals else g for g in merged]
            if before == merged:
                break
        assert len(set(merged)) == 1


def chart_edges(gaps, blocks, left_transports, edge_transports):
    m = len(gaps)
    edges = []
    for i in range(m):
        src = ("L", gaps[i])
        dst = ("R", gaps[(i - 1) % m], blocks[i])
        edges.append((src, dst, edge_transports[i]))
        edges.append((src, src, left_transports[i]))
    return edges


def identify(source, target, origin, image, k):
    """Only the chosen image of one packet is supplied to the decoder."""
    arrows = defaultdict(list)
    for (a, b, p), (aa, bb, q) in zip(source, target, strict=True):
        assert (a, b) == (aa, bb)
        arrows[a].append((b, p, q))
        arrows[b].append((a, inverse(p), inverse(q)))
    known = {(origin, 0): image}
    todo = deque(known)
    while todo:
        a, j = todo.popleft()
        x = known[a, j]
        for b, p, q in arrows[a]:
            nxt = (b, p[j])
            if nxt in known:
                assert known[nxt] == q[x]
            else:
                known[nxt] = q[x]
                todo.append(nxt)
    assert len(known) == len(arrows) * k
    return {v: tuple(known[v, j] for j in range(k)) for v in arrows}


def example(p, u, q, transports):
    m, k = len(p), len(q[0])
    identity = tuple(range(k))
    shift = permutation(m, [list(range(m))])
    assert any(q[i] != q[u[i]] for i in range(m))
    lab, num_blocks = orbit_labels(u)
    gaps, num_gaps = orbit_labels(mul(inverse(shift), inverse(p)))
    assert all(q[p[i]] == q[i] for i in range(m))
    bootstrap(p, u)
    stock = Stock(p, u, inverse(p), transports, [inverse(x) for x in q])
    phi, pc, uc, _, tau = stock.site_permutations()
    second_u = mul(inverse(tau), mul(uc, tau))
    assert count(phi) == 1
    for rot in [pc, uc, second_u]:
        assert count(phi) + count(rot) + count(mul(phi, rot)) == len(phi) + 2
    assert orbit_labels(mul(phi, pc), mul(uc, inverse(pc)))[1] == 1
    x, uu, kk, j = marked(stock)
    assert count(x) == count(mul(x, j))
    for a in [kk, inverse(uu)]:
        assert (
            orbit_labels(x, a)[1] == 1
            and count(x) + count(a) + count(mul(x, a)) == len(x) + 2
        )

    # The two full cycles in genuinely independent numberings of each u-block.
    alt = [mul(inverse(q[shift[i]]), mul(t, q[i])) for i, t in enumerate(transports)]
    pre = [tuple((j + b + 1) % k for j in range(k)) for b in range(num_blocks)]
    sec = [tuple((b - j - 1) % k for j in range(k)) for b in range(num_blocks)]
    g, T = normalize(transports, u, pre)
    h, S = normalize(alt, u, sec)
    b = [mul(g[i], mul(q[i], inverse(h[i]))) for i in range(m)]
    hidden = [mul(g[i], mul(q[i], inverse(g[i]))) for i in range(m)]
    assert all(b[p[i]] == b[i] for i in range(m))
    assert S == [mul(inverse(b[shift[i]]), mul(T[i], b[i])) for i in range(m)]
    for gap in range(num_gaps):
        inds = [i for i in range(m) if gaps[i] == gap]
        orbits, _ = orbit_labels(*(T[i] for i in inds))
        for i in inds:
            change = mul(b[i], inverse(b[inds[0]]))
            assert all(orbits[change[j]] == orbits[j] for j in range(k))
    pos = order_product([mul(T[i], hidden[i]) for i in reversed(range(m))])
    loss = sum(length(order_product([hidden[i] for i in row])) for row in cycles(p))
    assert count(pos) == 1 + loss
    assert 2 * k - sum(map(length, T)) - loss - length(pos) == 2

    # The map fibres are renamed once per global gap, independently of both charts.
    cap_name = [
        tuple((j * (1 if gap % 2 else -1) + gap + 2) % k for j in range(k))
        for gap in range(num_gaps)
    ]
    source = chart_edges(gaps, lab, [inverse(t) for t in T], [inverse(a) for a in b])
    map_loops = [
        mul(cap_name[gaps[i]], mul(inverse(T[i]), inverse(cap_name[gaps[i]])))
        for i in range(m)
    ]
    map_arrows = [
        mul(
            cap_name[gaps[(i - 1) % m]],
            mul(inverse(hidden[i]), inverse(cap_name[gaps[i]])),
        )
        for i in range(m)
    ]
    cap = chart_edges(gaps, lab, map_loops, map_arrows)
    correspond = identify(source, cap, ("L", gaps[0]), cap_name[gaps[0]][0], k)
    found = {}
    for i in range(m):
        gap = gaps[(i - 1) % m]
        decoded = inverse(
            mul(inverse(correspond["L", gap]), correspond["R", gap, lab[i]])
        )
        assert found.get(lab[i], decoded) == decoded
        found[lab[i]] = decoded
    assert [mul(b[i], found[lab[i]]) for i in range(m)] == hidden
    assert any(z != identity for z in found.values())
    # Run the independent original 13n-site tests too, retaining their actual answer.
    n = m * k
    rename = (
        *range(2 * n),
        *[2 * n + i for i in inverse(tau)],
        *[3 * n + i for i in inverse(tau)],
    )
    v = mul(rename, mul(mul(x, inverse(uu)), inverse(rename)))
    return native_pass(tau, v)


def main():
    k = 6
    unit = tuple(range(k))
    a, b, c, d, e = [permutation(k, [(i, i + 1)]) for i in range(k - 1)]
    # Nested blocks, a shared attachment gap, and two noncommuting registrations.
    records = [
        (
            permutation(3, [(0, 2)]),
            permutation(3, [(0, 2, 1)]),
            [unit, b, unit],
            [mul(a, c), b, mul(d, e)],
        ),
        (
            permutation(5, [(0, 2)]),
            permutation(5, [(0, 4, 2)]),
            [unit, a, unit, unit, b],
            [c, a, d, e, b],
        ),
        (
            permutation(6, [(0, 2), (3, 5)]),
            permutation(6, [(0, 2, 1), (3, 5, 4)]),
            [unit, a, unit, unit, b, unit],
            [c, a, d, e, b, unit],
        ),
    ]
    assert all(example(*r) for r in records)
    print(
        "Verified the local orbit tests and decoded all three noncommuting winding tables. "
        "All three pass the original native tests."
    )


if __name__ == "__main__":
    main()
