"""Perfect second bank, four-site expansion of the cubic pin action."""

from collections import Counter
from itertools import combinations, product

from verify_positive_dipole import binary_rank
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def cubics(points, pin=True):
    if not points:
        yield ()
        return
    if pin:
        for rest in cubics(points[1:], False):
            yield ((points[0],), *rest)
    for x, y in combinations(points[1:], 2):
        left = [s for s in points[1:] if s != x and s != y]
        for rest in cubics(left, pin):
            yield ((points[0], x, y), *rest)
            yield ((points[0], y, x), *rest)


def cyclic_word(row):
    stack = []
    for i in row:
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    while stack and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    w = tuple(stack)
    return min((w[j:] + w[:j] for j in range(len(w))), default=())


def combine(m, *parts):
    ans = {}
    for sources, targets in parts:
        for a, b in zip(sources, targets, strict=True):
            ans[a] = b
    assert len(ans) == len(set(ans.values())) == m
    return tuple(ans[i] for i in range(m))


def expand(U, V, W, J, stats):
    m = len(U)
    n = 4 * m
    k = (m - 1) // 3
    a, b, r, d = (tuple(range(i, n, 4)) for i in range(4))
    D = combine(n, (a, r), (r, mul(b, J)), (b, d), (d, mul(a, U)))
    assert c(D) == 1
    B = cyc(n, *zip(r, mul(a, V)), *zip(b, mul(d, V)))
    A = mul(B, D)
    assert mul(A, inv(D)) == B
    assert Counter(map(len, cycles(B))) == {2: 2 * m}
    assert Counter(map(len, cycles(A))) == {1: 2, 2: k + 1, 3: 2 * k, 4: k}
    H = (cyc(n, *zip(d, mul(a, U))), cyc(n, *zip(r, b)))
    P = tuple(mul(inv(A), h, A) for h in H)
    pages = (
        cyc(n, *zip(d, mul(a, U)), *zip(r, mul(b, inv(W)))),
        cyc(n, *zip(d, a), *zip(r, b)),
    )
    for h, p, page in zip(H, P, pages, strict=True):
        assert mul(B, page, B) == page
        pre = mul(D, p, inv(D))
        assert mul(h, pre) == page
        assert all((h[i] == i) != (pre[i] == i) for i in D)
        assert c(mul(D, page)) == n // 2 + 1
        assert c(mul(p, h, D)) == 1 + (n - c(p)) + (n - c(h))
    assert Counter(map(len, orbs(*pages))) == {2: 2, 6: 2 * k}
    assert {
        frozenset(part) for part in orbs(mul(pages[0], D), mul(pages[1], pages[0]))
    } == {frozenset((*a, *b))} | {
        frozenset(r[i] for i in part) for part in cycles(W)
    } | {frozenset(d[i] for i in part) for part in cycles(U)}
    h = mul(*H)
    assert Counter(map(len, orbs(h, B))) == {4: 1, 12: k}

    # Signed union of all h and B equations, choosing a positive a site
    # as the first representative in each component.
    expected = {i: j + 1 for j, block in enumerate(cycles(U)) for i in block}
    signed = {}
    for i in range(m):
        if a[i] in signed:
            continue
        signed[a[i]] = expected[i]
        todo = [a[i]]
        for x in todo:
            for y, eps in ((h[x], 1), (B[x], -1)):
                want = eps * signed[x]
                if y not in signed:
                    signed[y] = want
                    todo.append(y)
                assert signed[y] == want
    assert len(signed) == n
    for i in range(m):
        assert signed[a[i]] == signed[d[i]] == expected[i]
        assert signed[b[i]] == signed[r[i]] == -expected[V[i]]
    old = [tuple(expected[i] for i in row) for row in cycles(V)]
    target = Counter(cyclic_word(w) for w in old)
    target.update(cyclic_word(-i for i in reversed(w)) for w in old)
    actual = Counter(cyclic_word(signed[i] for i in row) for row in cycles(A))
    assert actual.pop(()) == 2 * k + 1
    assert actual == target

    odd = {i for row in cycles(A) if len(row) % 2 for i in row}
    options = [set(s) for s in cycles(mul(D, D, D, D)) if s[0] in odd]
    assert len(options) == 2 and set(a) in options
    back = {x: i for i, x in enumerate(a)}
    assert tuple(back[h[D[h[D[x]]]]] for x in a) == U
    assert tuple(back[A[x]] for x in a) == V
    stats["trees"] += 1
    if any(len(set(w)) == 3 for w in old):
        stats["distinct"] += 1


def noncrossing(indices):
    if not indices:
        yield ()
        return
    for j in range(1, len(indices), 2):
        for left in noncrossing(indices[1:j]):
            for right in noncrossing(indices[j + 1 :]):
                yield ((indices[0], indices[j]), *left, *right)


def signed_match(E, F, parts):
    if not parts:
        yield (), {}
        return
    first = parts[0]
    for t, other in enumerate(parts[1:], 1):
        if len(first) != len(other):
            continue
        for pairs, z in signed_match(E, F, parts[1:t] + parts[t + 1 :]):
            for j in other:
                mates = {first[0]: j}
                todo = [first[0]]
                for i in todo:
                    for p in E, F:
                        if p[i] not in mates:
                            todo.append(p[i])
                            mates[p[i]] = p[mates[i]]
                        assert mates[p[i]] == p[mates[i]]
                key = len(parts) // 2
                yield (
                    (*pairs, *mates.items()),
                    z | dict.fromkeys(first, key) | dict.fromkeys(other, -key),
                )


def union(vertices, edges):
    names = list(range(vertices))
    for u, v in edges:
        a, b = names[u], names[v]
        names = [a if x == b else x for x in names]
    return names


def backwards(w):
    return tuple(-i for i in reversed(w))


def test_links(D, E, F, B, z, stats):
    T, X, M, A = mul(F, E), mul(E, D), mul(B, E), mul(B, D)
    assert mul(M, X) == A and mul(M, T, M) == inv(T)
    assert all(z[M[i]] == -z[i] for i in D)
    orbit = orbs(X, T)
    v = {i: j for j, part in enumerate(orbit) for i in part}
    s = max(z.values())
    assert len(orbit) == 2 * s + 1
    links = {i: [] for i in range(1, s + 1)}
    arc = {}
    for row in cycles(T):
        if z[row[0]] > 0:
            continue
        i = row[0]
        edge = v[i], v[M[i]]
        index = -z[i]
        k = len(links[index])
        links[index].append(edge)
        for j in row:
            assert (v[j], v[M[j]]) == edge
            arc[j], arc[M[j]] = (k, index), (k, -index)
    assert all(len(pair) == 2 for pair in links.values())
    for row in cycles(A):
        assert cyclic_word(z[i] for i in row) == cyclic_word(arc[X[i]][1] for i in row)
    components = union(len(orbit), [e for pair in links.values() for e in pair])
    l = len(set(components))
    rows = [tuple(z[i] for i in row) for row in cycles(A)]
    rank = binary_rank(rows)
    assert rank <= l - 1 <= s
    if rank < s:
        stats["lower rank"] += 1
        return
    stats["full rank"] += 1
    # The two endpoint links project to distinct components.
    assert all(components[v[i]] != components[v[E[i]]] for i in D)
    selections = []
    for seq in product((0, 1), repeat=s):
        chosen = {i: links[i][k] for i, k in enumerate(seq, 1)}
        test = union(len(orbit), chosen.values())
        if len(set(test)) == l:
            selections.append(seq)
    assert len(selections) == 1
    (seq,) = selections
    degree = Counter(v[row[0]] for row in cycles(T))
    if max(degree.values()) == 2 * s:
        centre = degree.most_common(1)[0][0]
        for i, k in enumerate(seq, 1):
            assert centre not in links[i][k]
            assert links[i][1 - k] == (centre, centre)
        stats["star"] += 1
    else:
        stats["nonstar"] += 1

    # Read the free substitution in the direction expressing x in terms of y.
    todo = set(components)
    values = {}
    while todo:
        for comp in sorted(todo):
            vertices = [u for u in range(len(orbit)) if components[u] == comp]
            tree = {
                j: links[j][k]
                for j, k in enumerate(seq, 1)
                if components[links[j][k][0]] == comp
            }
            if not tree.keys() <= values.keys():
                continue
            potential = {vertices[0]: ()}
            while len(potential) < len(vertices):
                for j, (u, w) in tree.items():
                    if u in potential and w not in potential:
                        potential[w] = potential[u] + values[j]
                        break
                    if w in potential and u not in potential:
                        potential[u] = potential[w] + backwards(values[j])
                        break
                else:
                    raise AssertionError("not spanning")
            for j, k in enumerate(seq, 1):
                u, w = links[j][1 - k]
                if u in potential:
                    assert j not in values
                    values[j] = backwards(potential[u]) + (j,) + potential[w]
                    values[-j] = backwards(values[j])
                    if len(values[j]) > 1:
                        stats["nontrivial substitution"] += 1
            todo.remove(comp)
            break
        else:
            raise AssertionError("cycle of orientations")
    for row in cycles(A):
        actual = cyclic_word(t for i in row for t in values[z[i]])
        expected = cyclic_word(
            j for i in row for k, j in (arc[X[i]],) if seq[abs(j) - 1] != k
        )
        assert actual == expected


def links_regression():
    stats = Counter()
    for n in range(4, 13, 2):
        D = cyc(n, tuple(range(n)))
        mats = [cyc(n, *p) for p in noncrossing(tuple(range(n)))]
        for E, F in product(mats, repeat=2):
            parts = orbs(E, F)
            if any(t % 2 for t in Counter(map(len, parts)).values()):
                continue
            for pairs, z in signed_match(E, F, parts):
                test_links(D, E, F, cyc(n, *pairs), z, stats)
    assert stats["nontrivial substitution"] and stats["nonstar"]
    print("Two trees", stats)


def main():
    links_regression()
    stats = Counter()
    for k in (1, 2, 3):
        m = 3 * k + 1
        U = cyc(m, *(tuple(range(i, i + 3)) for i in range(0, m - 1, 3)))
        for parts in cubics(list(range(m))):
            V = cyc(m, *parts)
            W = mul(inv(V), U, V)
            if o(U, W) != 1 or c(mul(U, inv(W))) != k + 1:
                continue
            stats["inputs"] += 1
            choices = [combinations(z, 2) for z in cycles(W) if len(z) == 3]
            found = False
            for pairs in product(*choices):
                J = cyc(m, *pairs)
                if c(mul(U, J)) != 1:
                    continue
                expand(U, V, W, J, stats)
                found = True
                if k == 3:
                    break
            assert found
    assert stats["distinct"]
    print("Perfect second bank", stats)


if __name__ == "__main__":
    main()
