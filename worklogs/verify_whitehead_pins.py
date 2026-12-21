"""Checks for deleting-pins-in-the-cubic-mother.md. A dart's partner is d ^ 1."""

from collections import Counter
from random import Random


def compose(a, b):
    return {x: a[y] for x, y in b.items()}


def inverse(p):
    return {v: k for k, v in p.items()}


def cycles(p):
    todo = set(p)
    out = []
    while todo:
        x = min(todo)
        row = []
        while x in todo:
            todo.remove(x)
            row.append(x)
            x = p[x]
        assert x == row[0]
        out.append(row)
    return out


def components(*perms):
    todo = set(perms[0])
    out = []
    while todo:
        x = min(todo)
        todo.remove(x)
        seen = {x}
        stack = [x]
        while stack:
            x = stack.pop()
            for p in perms:
                y = p[x]
                if y in todo:
                    todo.remove(y)
                    seen.add(y)
                    stack.append(y)
        out.append(seen)
    return out


def ids(p):
    return {x: i for i, row in enumerate(cycles(p)) for x in row}


def face(r, a):
    # The face at the gap immediately after d is [d] under alpha rho.
    return ids(compose(a, r))


def fold(r, a, z, sign, pins=()):
    f = face(r, a)
    reps = list(range(max(f.values()) + 1))
    first = None

    def link(x, y):
        if reps[x] == reps[y]:
            return False
        reps[:] = [reps[x] if k == reps[y] else k for k in reps]
        return True

    for d in pins:
        link(f[d], f[a[d]])
    while True:
        old = reps.copy()
        seen = {}
        for x in r:
            y = seen.setdefault((z[x], reps[f[x]]), x)
            b = (x if sign[z[x]] == 1 else r[x]) ^ 1
            c = (y if sign[z[y]] == 1 else r[y]) ^ 1
            if link(f[b], f[c]) and first is None:
                first = x, y
        if old == reps:
            return len(set(reps)), first


def rows(a):
    # One orientation of each circuit. Use its departing dart at each symbol.
    todo = set(a)
    words = []
    for w in cycles({x: a[x ^ 1] for x in a}):
        if w[0] in todo:
            assert set(w).isdisjoint({x ^ 1 for x in w})
            for x in w:
                todo.remove(x)
                todo.remove(x ^ 1)
            words.append(w)
    assert not todo
    return words


def reduced(w):
    stack = []
    for x in w:
        if stack and x == -stack[-1]:
            stack.pop()
        else:
            stack.append(x)
    while len(stack) >= 2 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    return min((stack[i:] + stack[:i] for i in range(len(stack))), default=[])


def check_rank(words, z):
    pivots = {}
    for row in words:
        mask = 0
        for d in row:
            mask ^= 1 << abs(z[d])
        while mask and mask.bit_length() in pivots:
            mask ^= pivots[mask.bit_length()]
        assert mask
        pivots[mask.bit_length()] = mask


def expand(r, a, z, sign):
    # Give the darts directions by the oriented circuits, no sign assumption.
    # The order-preserving partner condition is required for this test only.
    outgoing = {d for w in rows(a) for d in w}
    new_r = r.copy()
    new_a = a.copy()
    new_z = z.copy()
    fresh = max(r) + 1
    added = set()
    for x, y in r.items():
        if x % 2 or (x in outgoing) != (y in outgoing):
            continue
        for d in (x, x ^ 1):
            new_r[d] = fresh
            new_r[fresh] = r[d]
            new_z[fresh] = z[d]
            if d not in outgoing:
                outgoing.add(fresh)
            added.add(fresh)
            fresh += 1
    for f in cycles(compose(a, r)):
        slots = [new_r[d] for d in f if new_r[d] in added]
        assert len(slots) % 2 == 0
        for x, y in zip(slots[::2], slots[1::2], strict=True):
            assert (x in outgoing) != (y in outgoing)
            new_a[x] = y
            new_a[y] = x
    assert len(new_a) <= 2 * len(a)
    assert all((x in outgoing) != (y in outgoing) for x, y in new_r.items())
    assert all((new_r[x] ^ 1) == new_r[x ^ 1] for x in new_r)
    # Use the outgoing dart as the site. Its alpha-mate is the incoming dart.
    s = inverse({d: new_r[new_a[d]] for d in outgoing})
    k = {d: new_a[d ^ 1] for d in outgoing}
    t = compose(inverse(s), k)
    square = compose(t, t)
    assert square == {d: new_r[new_r[d]] for d in outgoing}
    assert all(new_z[t[i]] == -new_z[i] for i in t)
    assert len(components(s, square)) == 1
    assert sum(len(cycles(p)) for p in (s, square, compose(s, square))) == len(s) + 2
    assert all(k[x] == a[x ^ 1] for x in outgoing - added)
    pins = [w[0] for w in cycles(k) if w[0] in added]
    assert fold(new_r, new_a, new_z, sign, pins)[0] == fold(r, a, z, sign)[0]


def splice(r, a, z, sign, x, y, stats):
    f = face(r, a)

    def gap(d):
        return (d if sign[z[d]] == 1 else r[d]) ^ 1

    u, v = gap(x), gap(y)
    assert z[x] == z[y] and f[x] == f[y] and f[u] != f[v]
    rr = r.copy()
    rr[x], rr[y] = rr[y], rr[x]
    parts = components(rr, a)
    assert len(parts) == 2
    inside = next(c for c in parts if x ^ 1 not in c)
    periphery = {d for d in inside if z[d] == z[x]}
    removed = periphery | {d ^ 1 for d in periphery}
    rr[u], rr[v] = rr[v], rr[u]
    assert len(components(rr, a)) == 2
    assert len(set(face(rr, a).values())) == len(set(f.values()))
    ns = sign.copy()
    if sign[z[x]] == 1:
        ir = inverse(rr)
        for d in inside:
            rr[d] = ir[d]
            if d not in periphery and (d ^ 1) not in inside:
                ns[z[d]] = ns[-z[d]] = -sign[z[d]]
        stats["reversals"] += 1
    # Temporary cycle. Its two sides must trace the original split faces.
    darts = next(w for w in cycles(rr) if w[0] in periphery)
    assert set(darts) == periphery
    aux = rr.copy()
    edges = a.copy()
    first = max(rr) + 1
    for j, d in enumerate(darts):
        assert rr[d ^ 1] == darts[j - 1] ^ 1
        g = first + 2 * j
        h = first + 2 * ((j - 1) % len(darts)) + 1
        edges[g], edges[g + 1] = g + 1, g
        aux[d], aux[g], aux[d ^ 1], aux[h] = g, d ^ 1, h, d
    assert len(components(aux, edges)) == 1
    old_faces = cycles(compose(a, rr))
    new_faces = cycles(compose(edges, aux))
    assert sorted(sorted(row) for row in old_faces) == sorted(
        sorted(d for d in row if d < first) for row in new_faces
    )
    assert len(cycles(aux)) - len(edges) // 2 + len(new_faces) == 2

    new_r = {d: w for d, w in rr.items() if d not in removed}
    new_a = {}
    for d in new_r:
        w = a[d]
        while w in removed:
            w = a[w ^ 1]
        new_a[d] = w
    # Check the deleted occurrences and the free-group substitution separately.
    letter = z[x]
    interior = {z[d] for d in inside - periphery}
    for row in rows(a):
        short = [d for d in row if d not in removed]
        assert short
        assert all(
            new_a[d ^ 1] == short[(j + 1) % len(short)] for j, d in enumerate(short)
        )
        word = []
        for d in row:
            if z[d] in interior:
                word.append(letter)
            word.append(z[d])
            if -z[d] in interior:
                word.append(-letter)
        assert reduced(word) == reduced([z[d] for d in short])
    pieces = components(new_r, new_a)
    assert len(pieces) <= len(darts)
    stats["splices"] += 1
    stats["long cuts"] += len(darts) > 1
    stats["disconnections"] += len(pieces) > 1
    if stats["two_vertex"]:
        assert len(pieces) == 1
    for c in pieces:
        assert all((d ^ 1) in c for d in c)
        check({d: new_r[d] for d in c}, {d: new_a[d] for d in c}, z, ns, stats)


def check(r, a, z, sign, stats):
    words = rows(a)
    k = len(cycles(r)) // 2
    assert len(words) == k + stats["two_vertex"]
    assert len(set(face(r, a).values())) == len(a) // 2 - 2 * k + 2
    ir = inverse(r)
    assert all((r[d] ^ 1) == (r if sign[z[d]] == 1 else ir)[d ^ 1] for d in r)
    check_rank(words[:k], z)
    count, first = fold(r, a, z, sign)
    assert count == 1 + stats["two_vertex"]
    if first:
        splice(r, a, z, sign, *first, stats)
    elif stats["two_vertex"]:
        assert len(a) // 2 == 2 * k
        assert all(len(c) == 2 for c in cycles(r))
        tree = {}
        for i, row in enumerate(words):
            for d in row:
                tree.setdefault(abs(z[d]), []).append(i)
        assert all(len(edge) == 2 and len(set(edge)) == 2 for edge in tree.values())
        reached = {0}
        while (
            more := {
                u for edge in tree.values() if reached.intersection(edge) for u in edge
            }
            - reached
        ):
            reached.update(more)
        assert len(reached) == k + 1
        stats["terminal cycles"] += 1
    else:
        assert len(a) // 2 == 2 * k - 1
        while words:
            degrees = Counter(abs(z[d]) for row in words for d in row)
            leaf = next(i for i, n in degrees.items() if n == 1)
            words = [row for row in words if all(abs(z[d]) != leaf for d in row)]
        stats["trees"] += 1


def sample(rng, k, preserve):
    degree = [1] * k
    for _ in range(rng.randint(k - 1, 2 * k)):
        degree[rng.randrange(k)] += 1
    z, r, sign = {}, {}, {}
    start = 0
    for j, n in enumerate(degree, 1):
        s = 1 if preserve else rng.choice((-1, 1))
        sign[j] = sign[-j] = s
        for i in range(n):
            for b in (0, 1):
                d = start + 2 * i + b
                z[d] = (-1) ** b * j
                r[d] = start + 2 * ((i + (s if b else 1)) % n) + b
        start += 2 * n
    order = rng.sample(range(start), start)
    a = {x: order[i ^ 1] for i, x in enumerate(order)}
    return r, a, z, sign


def main():
    rng = Random(21)
    stats = Counter()
    for k in (2, 3, 4, 5):
        for j in range(6000):
            r, a, z, sign = sample(rng, k, j % 2 == 0)
            if (
                len(cycles(compose(a, r))) != len(a) // 2 - 2 * k + 2
                or len(components(r, a)) != 1
            ):
                continue
            if all(s == 1 for s in sign.values()):
                expand(r, a, z, sign)
                stats["expansions"] += 1
            if len(rows(a)) == k and fold(r, a, z, sign)[0] == 1:
                check(r, a, z, sign, stats)
                stats["inputs"] += 1
    for key in (
        "expansions",
        "splices",
        "long cuts",
        "disconnections",
        "reversals",
        "trees",
    ):
        assert stats[key] > 0
    print(dict(stats))


if __name__ == "__main__":
    main()
