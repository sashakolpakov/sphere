"""Check translated returns, cubic extensions and elimination of inserted letters."""

from collections import Counter, deque
from itertools import pairwise

from verify_bounded_commutator import connected
from verify_positive_to_three import Components, first, labels, many, universal
from verify_residue_complements import cycles, from_cycles, inv


def rank3(rows):
    basis = {}
    for row in rows:
        x = {}
        for i, a in Counter(row).items():
            if a % 3:
                x[i] = a % 3
        while x:
            i = max(x)
            if i not in basis:
                basis[i] = {j: a * x[i] % 3 for j, a in x.items()}
                break
            c = x[i]
            for j, a in basis[i].items():
                b = (x.get(j, 0) - c * a) % 3
                if b:
                    x[j] = b
                else:
                    x.pop(j, None)
    return len(basis)


def orbits(*perms):
    a = Components()
    for p in perms:
        for i, j in enumerate(p):
            a.link(i, j)
    return len({a(i) for i in range(len(perms[0]))})


def verify(j, k, r, plane):
    n = len(j)
    m = n // 3
    assert len(k) == len(r) == n == 3 * m
    for perm in j, k:
        assert set(map(len, cycles(perm))) == {3}
    connected(j, k)
    connected(j, r)
    assert many((k, r)) == many((r, j))
    labels_j = labels(j)
    delta = len(cycles(r)) - m
    assert set(map(len, cycles(r))) <= {2, 3, 6}
    r1 = many((inv(j), r, j))
    r2 = many((j, r, inv(j)))
    q = many((inv(j), k))
    assert q == many((r1, inv(r)))
    o = orbits(r, r1)
    t = orbits(r, r1, r2)
    assert o == orbits(r1, r2) == orbits(r, r2)
    assert 3 * o - t <= 3 * delta
    if n <= 600:
        assert rank3([labels_j[i] for i in row] for row in cycles(r)) == m
        assert rank3(row for u in (r, r1, r2) for row in cycles(u)) == n
    if plane:
        assert len(cycles(q)) == m + 2
        assert t == 3 and o == delta + 1
        col = [None] * n
        queue = [0]
        col[0] = 0
        for i in queue:
            for h in j[i], k[i]:
                if col[h] is None:
                    col[h] = (col[i] + 1) % 3
                    queue.append(h)
                assert col[h] == (col[i] + 1) % 3
            assert col[r[i]] is None or col[r[i]] == col[i]
        assert all(col[r[i]] == col[i] for i in range(n))
    else:
        assert delta == 1 and t == o == 1
        assert len(cycles(q)) <= m
    return m


def base(p, b):
    n = len(p)
    pi, bi = inv(p), inv(b)
    qi = inv(many((b, p, bi)))
    o, z, u, v, s, t = [range(i * n, (i + 1) * n) for i in range(6)]
    j = from_cycles([(i, u[i], v[pi[i]]) for i in o] + [(z[i], s[i], t[i]) for i in o])
    k = from_cycles([(i, s[i], t[qi[i]]) for i in o] + [(z[i], u[i], v[i]) for i in o])
    r = (
        tuple(b)
        + tuple(z[bi[i]] for i in o)
        + tuple(s[bi[i]] for i in o)
        + tuple(t[bi[i]] for i in o)
        + tuple(u[b[i]] for i in o)
        + tuple(v[b[i]] for i in o)
    )
    marks = {z[row[0]]: len(row) for row in cycles(b)}
    marks.update({v[row[0]]: 2 for row in cycles(p)})
    # Verify that the remaining old words recover W(b;p).
    graph = Components()
    for row in cycles(r):
        if row[0] in o:
            continue
        hit = set(row) & marks.keys()
        if hit:
            assert len(hit) == 1 and marks[next(iter(hit))] == len(row)
            continue
        assert len(row) == 2
        i, h = row
        if i in u:
            assert h in s and i - 2 * n == b[h - 4 * n]
        else:
            assert i in v and h in t and i - 3 * n == b[h - 5 * n]
            graph.add(i - 3 * n, p[i - 3 * n])
    assert len({graph(i) for i in o}) == len(cycles(p))
    assert all(graph(i) == graph(p[i]) for i in o)
    assert r[:n] == b
    verify(j, k, r, True)
    return j, k, r, marks


def quota(marks):
    k = len(marks)
    d = k // 8
    assert k == 8 * d and Counter(marks.values()) == {2: 7 * d, 3: d}
    s = (3 - 14 * d) % 3
    q = (14 * d - 3 + s) // 3
    doublets = sorted(i for i in marks if marks[i] == 2)
    sizes = {i: 3 for i in marks}
    sizes.update({i: 4 if j < q else 1 for j, i in enumerate(doublets)})
    slots = sorted(sizes, key=lambda i: (sizes[i], i))
    pending = deque()
    words = {}
    for a, i in enumerate(slots[:-1]):
        words[i] = [a] + [pending.popleft() for _ in range(sizes[i] - 1)]
        pending.extend((a, a))
    extras = []
    for j in range(s):
        a, b = k - 1 + 2 * j, k + 2 * j
        extras.extend(((a, b), (a, a, b)))
        pending.append(b)
    words[slots[-1]] = list(pending)
    assert all(len(words[i]) == sizes[i] for i in marks)
    assert Counter(x for w in list(words.values()) + extras for x in w) == {
        i: 3 for i in range(k - 1 + 2 * s)
    }
    return words, extras


def extend(j, k, r, marks):
    words, extras = quota(marks)
    n = len(j)
    paths = [[i] for i in range(n)]
    incoming = {}
    outgoing = {}
    R = list(r)
    for i, w in words.items():
        for a in w:
            incoming.setdefault(a, []).append(paths[i][-1])
            outgoing.setdefault(a, []).append(len(R))
            R[paths[i][-1]] = len(R)
            paths[i].append(len(R))
            R.append(r[i])
    pure = []
    for w in extras:
        sites = list(range(len(R), len(R) + len(w)))
        for a, i in zip(w, sites, strict=True):
            incoming.setdefault(a, []).append(sites[sites.index(i) - 1])
            outgoing.setdefault(a, []).append(i)
        R.extend(sites[1:] + sites[:1])
        pure.append(sites)
    J = from_cycles(list(cycles(j)) + list(outgoing.values()))
    K = from_cycles(
        [[paths[i][-1] for i in h] for h in cycles(k)] + list(incoming.values())
    )
    R = tuple(R)
    m = verify(J, K, R, False)
    assert first(R, n) == r and J[:n] == j
    assert n // 3 + len(outgoing) == m

    # Check every extra or changed word on the actual new letters.
    names = labels(J)
    lookup = {names[w[0]]: a for a, w in outgoing.items()}
    assert len(lookup) == len(outgoing)
    for path in paths:
        assert all(R[i] == h for i, h in pairwise(path))
        assert R[path[-1]] == r[path[0]]
        assert [lookup[names[i]] for i in path[1:]] == words.get(path[0], [])
    for row, w in zip(pure, extras, strict=True):
        assert [lookup[names[i]] for i in row] == list(w)
        assert all(R[i] == h for i, h in pairwise(row + row[:1]))
    killed = set()
    for i in range(0, len(extras), 2):
        a, b = extras[i]
        assert extras[i + 1] == (a, a, b)
        killed.update((a, b))
    for w in words.values():
        live = [i for i in w if i not in killed]
        assert len(live) <= 1
        killed.update(live)
    assert killed == set(outgoing)
    return m


if __name__ == "__main__":
    for size in (1, 2, 3, 4, 5, 6, 17, 79, 233):
        m = extend(*base(*universal(size)))
        print("input", 9 * size, "triple letters", m, "return rows", m + 1)
