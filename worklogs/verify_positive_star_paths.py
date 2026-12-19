"""Check the positive root paths, empty tree cuts and the four-block lift."""

from collections import Counter
from itertools import combinations, permutations, product

from verify_four_block_full_return import check_lift
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def rotate(lst, x):
    j = lst.index(x)
    return lst[j:] + lst[:j]


def cyclic_rows(p):
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            row = []
            while i not in seen:
                seen.add(i)
                row.append(i)
                i = p[i]
            yield row


def rotate_blocks(blocks):
    return perm(sum(map(len, blocks)), *blocks)


def rank(n, rows, prime):
    basis = {}
    for row in rows:
        v = {i: k % prime for i, k in Counter(row).items() if k % prime}
        assert all(0 <= i < n for i in v)
        while v:
            pivot = min(v)
            if pivot not in basis:
                scale = pow(v[pivot], -1, prime)
                basis[pivot] = {j: (a * scale) % prime for j, a in v.items()}
                break
            scale = v[pivot]
            for j, a in basis[pivot].items():
                w = (v.get(j, 0) - scale * a) % prime
                if w:
                    v[j] = w
                else:
                    v.pop(j, None)
    return len(basis)


def basis_cases(n):
    # Three contracted phases. Their anchor chart has opposite rotations.
    for ps in product(permutations(range(n)), repeat=3):
        if sum(cycles(p) for p in ps) != n + 2:
            continue
        if any(not transitive(p, q) for p, q in combinations(ps, 2)):
            continue
        if sum(cycles(mul(inv(p), q)) for p, q in combinations(ps, 2)) != n + 2:
            continue
        tagged = [(i, r) for i, p in enumerate(ps) for r in cyclic_rows(p)]
        if rank(n, [r for i, r in tagged], 2) != n:
            continue
        count = 0
        for a, b in combinations(range(n + 2), 2):
            if tagged[a][0] == tagged[b][0]:
                continue
            keep = [v for j, v in enumerate(tagged) if j not in (a, b)]
            rows = [r for i, r in keep]
            if not transitive(*(perm(n, r) for r in rows)):
                continue
            assert rank(n, rows, 2) == n
            labels = next(
                seq
                for seq in permutations(range(n))
                if all(x in r for x, r in zip(seq, rows))
            )
            ordered = [(i, rotate(row, x)) for (i, row), x in zip(keep, labels)]
            ordered.sort(key=lambda r: r[1][0])
            yield ordered
            count += 1
        assert count


def expand(ordered):
    n = len(ordered)
    rows = []
    names = []
    old = []
    original = []
    orders = [[] for _ in range(2 * n)]

    def new(label, old=False):
        k = len(names)
        names.append(label)
        if old:
            original.append(k)
        return k

    # Slot orders at a replaced occurrence are first, auxiliary, last.
    for i, (color, row) in enumerate(ordered):
        u, v, w, y, t = new(i), new(n + i), new(i, True), new(i), new(n + i)
        orders[i].append((color, [u, y, w]))
        orders[n + i].append((color, [v, t]))
        r = [v, w]
        for x in row[1:]:
            j = new(x, True)
            orders[x].append((color, [j]))
            r.append(j)
        rows.extend((r + [u], [y, t]))
        for j in range(len(row)):
            old.append((r[1 + j], row[j], row[(j + 1) % len(row)]))
    orders = [[i for _, ls in sorted(li) for i in ls] for li in orders]
    # Keep the first spanning tree. Cut excess edges, including parallel edges.
    groups = list(range(2 * n))
    extra = {}
    for x, a, b in old:
        u, v = groups[a], groups[b + n]
        if u == v:
            extra[x] = None
        else:
            groups = [u if y == v else y for y in groups]
    assert len(set(groups)) == 1
    for x in extra:
        a = len(orders)
        i, j, k, l, m, f, g, h = (new(a + t) for t in (0, 0, 1, 2, 2, 0, 1, 1))
        orders.extend(([i, j, f], [k, g, h], [l, m]))
        rows.extend(([j], [k, l], [m, f, g, h]))
        extra[x] = i
    rows = [
        [s for x in row for s in ([x, extra[x]] if x in extra else [x])] for row in rows
    ]
    assert all(names[o[0]] == a for a, o in enumerate(orders))
    d = sum(len(r) for _, r in ordered)
    assert len(extra) == d - 2 * n + 1
    assert len(names) == d + 4 * n + 8 * len(extra) <= 15 * n - 10
    return names, orders, rows, original, len(extra)


def tree_walk(p, q, roots):
    # A dart with sign 1 is at a source. At a cut, record the end and turn locally.
    ip, iq = inv(p), inv(q)
    seen = set()
    stubs = []
    dart = (1, 0)
    while dart not in seen:
        sign, i = dart
        seen.add(dart)
        target = q[i] if sign == 1 else i
        if target in roots:
            stubs.append((sign, target))
        else:
            i = q[i] if sign == 1 else iq[i]
            sign = -sign
        dart = (sign, p[i] if sign == 1 else ip[i])
    assert len(seen) == 2 * len(p)
    if stubs[0][0] < 0:
        stubs = stubs[1:] + stubs[:1]
    assert [s for s, x in stubs] == [1, -1] * len(roots)
    return [i for s, i in stubs if s > 0], [i for s, i in stubs if s < 0]


def verify(ordered, lift):
    names, orders, rows, original, e = expand(ordered)
    d = len(names)
    q = rotate_blocks(rows)
    Q = rotate_blocks(orders)
    roots = {r[0] for r in rows}
    assert sorted(names[x] for x in roots) == list(range(len(rows)))
    source, target = tree_walk(Q, q, roots)
    C = list(range(d))
    for i, j in zip(source, target):
        C[i] = j
    C = tuple(C)
    X = perm(d, target)
    H = mul(C, q)
    full = mul(X, Q)
    packet = mul(H, Q, inv(H))
    assert cycles(C) == d - e and mul(C, C) == perm(d)
    assert (
        cycles(full) == 1 and cycles(packet) + cycles(mul(inv(packet), full)) == d + 1
    )
    assert cycles(H) + cycles(X) + cycles(mul(X, inv(H))) == d + 2
    assert cycles(C) + cycles(mul(inv(C), X)) == d + cycles(X)
    assert all(2 <= len(o) <= 5 for o in orders)
    read = {}
    for root in roots:
        r = [root]
        while H[r[-1]] not in roots:
            r.append(H[r[-1]])
        assert H[r[-1]] == C[root]
        if C[root] != root:
            assert len(r) in (1, 2) and Q[Q[Q[root]]] == root
        read[root] = r
    for root in roots:
        if C[root] != root:
            assert sorted((len(read[root]), len(read[C[root]]))) == [1, 2]
    assert sorted(read.values()) == sorted(rows)
    # Keep the original slots only. This is the inverse without insertion order.
    restored = []
    for r in read.values():
        w = [names[i] for i in r if i in original]
        if w:
            restored.append(w)
    assert sorted(restored) == [r for _, r in ordered]
    for prime in (2, 3, 5):
        old = len(ordered) - rank(len(ordered), restored, prime)
        assert (
            len(rows) - rank(len(rows), [[names[x] for x in r] for r in rows], prime)
            == old
        )
    if lift:
        assert check_lift(inv(H), Q, X) == 0
    return e


def main():
    stats = Counter()
    lifts = 0
    for n in range(1, 5):
        for k, ordered in enumerate(basis_cases(n)):
            lift = k < 5 or k % 997 == 0
            e = verify(ordered, lift)
            stats[n, e] += 1
            lifts += lift
    print("Star transfers by input size and excess", dict(stats))
    print("Total transfers and signed lifts", sum(stats.values()), lifts)


if __name__ == "__main__":
    main()
