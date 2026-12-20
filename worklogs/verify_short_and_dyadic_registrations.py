"""Check both cycle restrictions through the final two-registration action."""

from collections import defaultdict

from verify_alternating_transport_products import many
from verify_positive_to_three import (
    Pair,
    choose_intervals,
    deficiencies,
    face,
    first,
    labels,
    pairing,
    realize,
    subdivide,
    universal,
    use,
    verify_action,
)
from verify_positive_to_two import check
from verify_residue_complements import cycles, inv


def parity_set(p, q):
    f = face(p, q)
    h = labels(f)
    n = len(p)
    # Variables index the original p arrows. Face divergence equals
    # one at every even face. The selected count on each q cycle
    # agrees in parity with the length of that cycle.
    rows = dict.fromkeys(h, 0)
    for i, j in enumerate(p):
        rows[h[i]] ^= 1 << i
        rows[h[j]] ^= 1 << i
    vectors = [(rows[c[0]], (len(c) + 1) % 2) for c in cycles(f)]
    vectors += [(sum(1 << i for i in c), len(c) % 2) for c in cycles(q)]
    assert n % 9 == 0
    m = n // 9
    excluded = set(range(3 * m, 5 * m, 2))
    permitted = sum(1 << i for i in range(n) if i not in excluded)
    basis = {}
    for v, z in vectors:
        v &= permitted
        while v and v.bit_length() in basis:
            u, w = basis[v.bit_length()]
            v ^= u
            z ^= w
        if v:
            basis[v.bit_length()] = (v, z)
        else:
            assert not z
    assert len(basis) == len(vectors) - 1
    x = 0
    for k, (v, z) in sorted(basis.items()):
        if z ^ ((x & v).bit_count() % 2):
            x |= 1 << (k - 1)
    assert all((x & v).bit_count() % 2 == z for v, z in vectors)
    assert not x & ~permitted and x.bit_count() <= 5 * m + 1
    return [i for i in range(n) if x >> i & 1]


def parity_paths(p, h, selected):
    ends = defaultdict(list)
    to = {}
    for i in selected:
        a, b = h[i], h[p[i]]
        ends[a].append((i, 1))
        ends[b].append((i, -1))
        to[i, 1] = b
        to[i, -1] = a
    across = {}
    starts = {}
    for v, L in ends.items():
        if len(L) % 2:
            starts[v] = L.pop()
        while L:
            a, b = L.pop(), L.pop()
            across[a] = b
            across[b] = a
    used = set()

    def trace(i, s):
        path = []
        while True:
            used.add(i)
            path.append((i, s))
            last = to[i, s]
            if (i, -s) not in across:
                break
            i, s = across[i, -s]
            if i in used:
                break
        return last, path

    pairs = []
    active = set(starts)
    for v, (i, s) in starts.items():
        if v in active:
            w, path = trace(i, s)
            active.remove(v)
            active.remove(w)
            pairs.append((v, w, path))
    assert not active
    loops = []
    for i in selected:
        if i not in used:
            w, path = trace(i, 1)
            assert w == h[i]
            loops += path
    assert used == set(selected)
    return pairs, loops


def parity_stage(p, q, dyadic):
    f = face(p, q)
    h = labels(f)
    if dyadic:
        active = parity_set(p, q)
        a, loops = parity_paths(p, h, active)
    else:
        a, loops = pairing(f, p), []
    b = pairing(f, q)
    adj = defaultdict(list)
    for i, j, _ in a + b:
        adj[i].append(j)
        adj[j].append(i)
    sign = {}
    for x in adj:
        todo = [x]
        sign.setdefault(x, 1)
        for u in todo:
            for v in adj[u]:
                if v not in sign:
                    sign[v] = -sign[u]
                    todo.append(v)
                assert sign[v] == -sign[u]
    flow = dict(loops)
    for i, j, path in a:
        for v, s in path:
            assert v not in flow
            flow[v] = sign[i] * s
    if sum(flow.values()) < 0:
        flow = {i: -s for i, s in flow.items()}
    delta = defaultdict(int)
    u, v = subdivide(p, q)
    t = Pair(u, v)
    L = labels(face(u, v))
    for i, s in flow.items():
        delta[h[i]] += s
        delta[h[p[i]]] -= s
        x = 5 * q[i]
        assert L[5 * i] == L[x + 1] == L[5 * i + 4]
        assert L[5 * p[i]] == L[x + 2] == L[5 * i + 3]
        if dyadic:
            t.pad(5 * i + 4)
            if s < 0:
                t.pad(5 * i + 3)
                t.pad(5 * i + 3)
        else:
            t.pad(x + (1 if s > 0 else 2))
    assert any(all(delta[v] == eps * sign.get(v, 0) for v in h) for eps in (-1, 1))
    r, s = t.value()
    assert (first(r, len(u)), first(s, len(u))) == (u, v)
    assert all(len(c) % 2 for c in cycles(face(r, s)))
    assert all(z <= 0 for z, _ in deficiencies(r, s))
    assert max(map(len, cycles(r))) <= 3
    n = len(p) // 9
    if dyadic:
        assert len(r) <= 65 * n + 4
        assert all(len(c) in (1, 2, 4) for c in cycles(s))
    else:
        assert len(r) <= 47 * n + 2
        assert max(map(len, cycles(s))) <= 3
    return r, s


def dyadic_intervals(p, q, patterns):
    # Assemble the revised physical action directly from its local cycles.
    d = len(p)
    T = Pair(p, q)
    F = face(p, q)
    pred = inv(p)
    markers = []
    for i in range(d):
        x, y = T.pad(i)
        markers.append((x, y, *T.dual(x)))
    X, Y, Z, W = zip(*markers, strict=True)
    segments = []
    rep = {}
    for i in range(d):
        row = (Z[i], W[i], i, Y[pred[i]], X[F[i]])
        if i in patterns:
            segments.append((row, ((0, 1, 4),), ((0, 3), (1, 2))))
            rep[i] = Z[i]
        else:
            segments.append((row, ((0, 1), (2, 4)), ((1, 3, 2),)))
            rep[i] = i
    phases = [[], []]

    def insert(z, forest):
        cursor = z
        helpers = []
        slots = []
        for k, (flip, kids) in enumerate(forest):
            # Local indices agree with the two displayed segment tables.
            a = [None, cursor]
            a.extend(T.pad(cursor))
            a.extend(T.pad(a[2]))
            if flip:
                a.extend(T.pad(a[5]))
                a.extend(T.dual(a[3]))
                a.extend(T.dual(a[9]))
                R = [a[j] for j in (10, 3, 11, 8, 6, 5, 4, 7, 2)]
                segments.append(
                    (R, ((0, 5, 8), (1, 4), (2, 3)), ((0, 7), (1, 2), (3, 6, 5)))
                )
                left, right = a[9], a[10]
            else:
                a.extend(T.dual(a[3]))
                a.extend(T.dual(a[5]))
                L = [a[j] for j in (7, 3, 6, 9, 5)]
                R = [a[j] for j in (8, 4, 2)]
                segments.append((L, ((0, 3, 4),), ((0, 1), (2, 4))))
                segments.append((R, ((0, 2),), ((0, 1),)))
                left, right = a[7], a[8]
            assert T.q[cursor] == a[2]
            assert T.p[right] == (left if flip else a[5])
            slots.extend((left, *insert(right, kids), right))
            if k + 1 < len(forest):
                helpers.append(T.dual(a[2]))
                cursor = helpers[-1][0]
        # The two involutions make one path starting at zero.
        suffix = [(z, None), *reversed(helpers)]
        parent = 0
        for k in range(len(helpers)):
            child = (1 - k % 2 - parent) % len(suffix)
            phases[k % 2].append((*suffix[child], suffix[parent][0]))
            parent = child
        return slots

    active = {i: insert(Z[i], pat) for i, pat in patterns.items()}
    pp, qq = T.value()
    assert first(pp, d) == p and first(qq, d) == q
    n = len(pp)
    assert n <= 71 * d
    M = [list(range(n)), list(range(n))]
    for slots, b, s in segments:
        for perm, rows in zip(M, (b, s), strict=True):
            for row in rows:
                for i, j in zip(row, row[1:] + row[:1], strict=True):
                    perm[slots[i]] = slots[j]
    U = use(n, phases[0])
    V = use(n, phases[1])
    first_pair = tuple(many((u, m)) for u, m in zip(U, M, strict=True))
    B, S = list(range(n)), list(range(n))
    for c in cycles(F):
        if len(c) == 1:
            continue
        k = next(k for k, i in enumerate(c) if i in active)
        old = c[k:] + c[:k]
        slots = [rep[i] for i in old] + active[old[0]]
        r = len(slots)
        for k, x in enumerate(slots):
            B[x] = slots[-k % r]
            S[x] = slots[((r + 1) // 2 - k) % r]
    second_pair = many((V[0], B)), many((V[1], S))
    pairs = [first_pair, second_pair]
    verify_action(pp, qq, pairs)
    return pp, qq, pairs


def main():
    for n in (1, 2, 3):
        p, q = universal(n)
        for dyadic in (False, True):
            r, s = parity_stage(p, q, dyadic)
            patterns = choose_intervals(r, s)
            if dyadic:
                action = dyadic_intervals(r, s, patterns)
            else:
                action = realize(r, s, patterns, True, return_action=True)
            P, Q, B, S = check(*action)
            assert len(P) <= (355 * (65 * n + 4) if dyadic else 300 * (47 * n + 2))
            if dyadic:
                assert all(len(c) in (1, 2, 4, 8) for c in cycles(Q))
            else:
                assert max(map(len, cycles(Q))) <= 6
            assert all(
                max(map(len, cycles(v))) <= k for v, k in ((P, 12), (B, 3), (S, 6))
            )
            print(
                "dyadic" if dyadic else "short",
                9 * n,
                len(P),
                sorted(set(map(len, cycles(Q)))),
            )


if __name__ == "__main__":
    main()
