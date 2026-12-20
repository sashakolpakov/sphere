"""Check subcubic parallel reductions and read registrations without an elimination schedule."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(1781)
stats = Counter()


def pair(d, i, j):
    assert i != j and i not in d and j not in d
    d[i], d[j] = j, i


def circuits(a, c):
    assert a.keys() == c.keys()
    left = set(a)
    result = []
    while left:
        i = next(iter(left))
        col = set()
        while i not in col:
            col.update([i, c[i]])
            i = a[c[i]]
        left.difference_update(col)
        result.append(col)
    return result


def rank(cols):
    pivots = {}
    for col in cols:
        mask = 0
        for i in col:
            mask ^= 1 << i
        while mask:
            p = mask.bit_length()
            if p not in pivots:
                pivots[p] = mask
                break
            mask ^= pivots[p]
    return len(pivots)


def full(a, c):
    mates = {p: q for (p, _), (q, _) in c.items()}
    assert all(mates[p] == q and p != q for (p, _), (q, _) in c.items())
    cols = [[p for p, j in col if p < mates[p]] for col in circuits(a, c)]
    return 2 * rank(cols) == len(mates)


def shrink(a, removed, steps):
    b = {}
    for p in a:
        if p not in removed:
            q = a[p]
            while q in removed:
                q = a[steps[q]]
            b[p] = q
    assert all(p != q and b[q] == p for p, q in b.items())
    return b


def recover_parallel(links, fixed, marks):
    # No current rows, partners or chronological hints are consulted.
    left = set(marks)
    by = dict(fixed)
    found = {}
    while left:
        for u in sorted(left):
            hit = []
            for p in marks[u][1:]:
                q = links[p]
                while q in by:
                    q = links[by[q]]
                if q[0] in left and q in marks[q[0]][1:]:
                    hit.append(q)
            if len(hit) == 2:
                v = hit[0][0]
                assert v != u and set(hit) == set(marks[v][1:])
                beyond = marks[v][0]
                pair(by, marks[u][0], beyond)
                for x, y in zip(marks[u], [beyond, *hit]):
                    pair(found, x, y)
                left -= {u, v}
                break
        else:
            raise AssertionError("fixed links stalled")
    return found


def reduce_chart(links, cross, strip, sites):
    a, c = links.copy(), cross.copy()
    hist = {p: col for col in circuits(a, c) for p in col}
    fixed, marks, parallel, hidden = {}, {}, {}, {}
    terminals = []
    events = []
    # Site matching on current sites includes sites whose ports have all gone.
    mates = sites.copy()
    seeds = 0

    def defect():
        cols = defaultdict(list)
        for col in circuits(a, c):
            parts = {id(hist[p]) for p in col}
            assert len(parts) == 1
            for p, j in col:
                assert mates[p] == c[p, j][0]
                if p < mates[p]:
                    cols[next(iter(parts))].append(p)
        return len(mates) // 2 - rank(cols.values())

    initial = defect()
    drop = {p for edge in strip for p in hist[edge]}
    stats["stripped"] += len(strip)
    a = {i: j for i, j in a.items() if i not in drop}
    c = {i: j for i, j in c.items() if i not in drop}
    while mates:
        assert defect() + seeds <= initial + len(strip)
        by = {p: [] for p in mates}
        for p in a:
            by[p[0]].append(p)
        small = [u for u, ps in by.items() if len(ps) < 3]
        loops = [u for u, ps in by.items() if any(a[p][0] == u for p in ps)]
        multi = [
            (u, v)
            for u, ps in by.items()
            for v, n in Counter(a[p][0] for p in ps).items()
            if v != u and n >= 2 and len(ps) == len(by[v]) == 3
        ]
        if multi and (not (small or loops) or rng.randrange(2)):
            u, v = rng.choice(multi)
            x, y = [p for p in by[u] if a[p][0] == v][:2]
            p = next(t for t in by[u] if t not in (x, y))
            q = next(t for t in by[v] if t not in (a[x], a[y]))
            marks[u] = [p, x, y]
            marks[v] = [q, a[x], a[y]]
            rem = set(by[u] + by[v])
            for i, j in zip(marks[u], marks[v]):
                pair(parallel, i, j)
            a = shrink(a, rem, {p: q, q: p})
            if mates[u] == v:
                mates.pop(u)
                mates.pop(v)
                stats["given"] += 1
                terminals.append((u, v, True))
                c = {i: j for i, j in c.items() if i not in rem}
                continue
            stats["splice"] += 1
            left = mates.pop(u)
            right = mates.pop(v)
            mates[left], mates[right] = right, left
            if len(hist[p]) > len(hist[q]):
                p, q = q, p
            if hist[p] is hist[q]:
                stats["splice seed"] += 1
                seeds += 1
                events.append(("seed", p, 0, marks[u] + marks[v]))
            else:
                assert hist[p].isdisjoint(hist[q])
                events.append(("splice", p, len(hist[p]), marks[u] + marks[v]))
            for t in rem:
                hidden[t] = parallel[t]
            c = shrink(c, rem, hidden)
        else:
            u = rng.choice(loops or small)
            ps = by[u]
            v = mates.pop(u)
            assert mates.pop(v) == u
            if not ps:
                assert not by[v]
                terminals.append((v, u, True))
                stats["empty seed"] += 1
                seeds += 1
                continue
            if len(ps) == 3:
                p = next(t for t in ps if a[t][0] != u)
            else:
                p = min(ps, key=lambda t: len(hist[t]))
            assert v == c[p][0]
            rem = set(ps + by[v])
            if len(ps) == 2:
                q = next(t for t in ps if t != p)
                exceptional = hist[p] is hist[q]
                terminals.append((v, u, exceptional))
                pair(fixed, p, q)
                pair(fixed, c[p], c[q])
                if exceptional:
                    stats["two seed"] += 1
                    seeds += 1
                else:
                    events.append(("two", p, len(hist[p]), [p, q]))
                stats["two"] += 1
            else:
                terminals.append((v, u, False))
                col = {t for t in c if hist[t] is hist[p]}
                live = rem - col
                if live:
                    x, y = [t for t in by[v] if t in live]
                    pair(fixed, x, y)
                tag = "one" if len(ps) == 1 else ("loop" if live else "loop3")
                stats[tag] += 1
                events.append((tag, p, len(hist[p]), [t for t in ps if t != p]))
                rem |= col
            a = shrink(a, rem, fixed)
            c = {i: j for i, j in c.items() if i not in rem}
            if len(ps) != 2:
                continue
        h = hist[p] | hist[q]
        for t in h:
            hist[t] = h
    assert seeds <= initial + len(strip)
    assert recover_parallel(links, fixed, marks) == parallel
    return hidden, terminals, events


def encode(links, cross, strip, sites):
    hidden, terminals, events = reduce_chart(links, cross, strip, sites)
    # Translate each chain into an anonymous list of port maps.
    copy, install, by, wires = {}, {}, {}, links.copy()
    no_ports = {}
    for t, u, known in sorted(terminals):
        chain = [t]
        v = t
        if (v, 0) not in cross:
            assert (u, 0) not in cross and known
            pair(no_ports, u, v)
            continue
        while True:
            w = cross[v, 0][0]
            chain.append(w)
            if w == u:
                break
            v = hidden[w, 0][0]
            chain.append(v)
        stats["max chain"] = max(stats["max chain"], len(chain) // 2 - 1)
        for j, v in enumerate(chain):
            for p in sorted(p for p in cross if p[0] == v):
                cp = (-1, t, j, p[1])
                assert p not in copy
                copy[p] = cp
                if j == 0 or (known and v == u):
                    pair(install, p, cp)
    assert copy.keys() == links.keys()
    for p, q in cross.items():
        if p < q:
            pair(wires, copy[p], copy[q])
    codes, targets, order = {}, {}, []
    for tag, p, mass, slots in events:
        if tag == "seed":
            for t in slots:
                pair(install, t, copy[t])
            continue
        use = {p[0]}
        if tag == "splice":
            use.add(hidden[p][0])
            bypass = {q: hidden[q] for q in slots}
        else:
            bypass = {}
            if slots:
                pair(bypass, *slots)
        for x, y in bypass.items():
            by[x], by[copy[x]] = y, copy[y]
        m = 2 ** (mass.bit_length() - 1)
        # Physical marks identify only local side and slot numbers.
        physical = sorted(q for q in copy if q[0] in use)
        codes[p] = (m, physical)
        targets[copy[p]] = (m, [copy[q] for q in physical])
        order.append(p)
    return wires, install, by, codes, targets, order, copy, no_ports


def trace(wires, known, by, source, m, targets):
    p = source
    for _ in range(2 * m):
        q = wires[p]
        if q in targets and q not in known and targets[q][0] == m:
            yield q
        if q in known:
            p = known[q]
        elif q in by:
            p = by[q]
        else:
            break


def put(known, src, dest, codes, targets):
    for p, q in zip(codes[src][1], targets[dest][1]):
        pair(known, p, q)


def check(links, cross, strip=(), isolated=()):
    sites = {p: q for (p, _), (q, _) in cross.items()}
    for x, y in isolated:
        pair(sites, x, y)
    wires, initial, by, codes, targets, order, copy, no_ports = encode(
        links, cross, strip, sites
    )
    # The progress claim is independent of which true matches went first.
    masks = (
        range(1 << len(codes))
        if len(codes) <= 6
        else [rng.getrandbits(len(codes)) for _ in range(10)]
    )
    for mask in masks:
        known = dict(initial)
        for i, src in enumerate(order):
            if mask >> i & 1:
                put(known, src, copy[src], codes, targets)
        for src in reversed(order):
            if src not in known:
                assert copy[src] in trace(wires, known, by, src, codes[src][0], targets)
                break

    conflict = defaultdict(set)
    own = {v: p for p, v in copy.items()}
    known = dict(initial)
    for _ in codes:
        chosen = None
        for p, (m, _) in sorted(codes.items()):
            if p in known:
                continue
            for t in trace(wires, known, by, p, m, targets):
                if t == copy[p]:
                    chosen = chosen or p
                else:
                    conflict[p].add(own[t])
                    conflict[own[t]].add(p)
        assert chosen is not None
        put(known, chosen, copy[chosen], codes, targets)
    colour = {}
    for p in sorted(codes):
        ban = {colour[q] for q in conflict[p] if q in colour}
        value = next(i for i in range(len(ban) + 1) if i not in ban)
        colour[p] = colour[copy[p]] = value
    # Final decoding does not consult the truth table or chronological order.
    known = initial.copy()
    for _ in codes:
        for p, (m, _) in sorted(codes.items()):
            if p not in known:
                options = [
                    t
                    for t in trace(wires, known, by, p, m, targets)
                    if colour[p] == colour[t]
                ]
                if options:
                    assert len(set(options)) == 1
                    put(known, p, options[0], codes, targets)
                    break
        else:
            raise AssertionError("decoder stalled")
    decoded = {p: known[wires[known[p]]] for p in links}
    assert decoded == cross
    assert {**no_ports, **{p: q for (p, _), (q, _) in decoded.items()}} == sites


def expand(a, c, g, mode):
    # Inverse moves on ranks. Accept only verified full-rank examples.
    p, q = 2 * g, 2 * g + 1
    x = rng.choice(list(a))
    y = a.pop(x)
    del a[y]
    for j in range(3):
        pair(c, (p, j), (q, j))
    if mode == "loop":
        pair(a, (p, 0), (q, 0))
        pair(a, (p, 1), (p, 2))
        pair(a, (q, 1), x)
        pair(a, (q, 2), y)
    else:
        z = rng.choice(
            [
                w
                for w in circuits(
                    {**a, x: y, y: x}, {i: j for i, j in c.items() if i[0] < p}
                )
                if x in w
            ]
        )
        u = rng.choice(sorted(z))
        for j in range(3):
            del c[p, j], c[q, j]
        for j, i in enumerate([u[1], *(k for k in range(3) if k != u[1])]):
            r = (u[0], i)
            s = c.pop(r)
            del c[s]
            pair(c, r, (p, j))
            pair(c, s, (q, j))
        pair(a, (p, 1), (q, 1))
        pair(a, (p, 2), (q, 2))
        pair(a, (p, 0), x)
        pair(a, (q, 0), y)
        if not full(a, c):
            a[x], a[y], a[p, 0], a[q, 0] = (q, 0), (p, 0), y, x
    assert full(a, c)


def involutions(s):
    if not s:
        yield {}
        return
    i, *rest = s
    for j in s:
        for b in involutions([t for t in rest if t != j]):
            yield {**b, i: j, j: i}


def component_ids(p):
    ids = {}
    for start in p:
        i = start
        while i not in ids:
            ids[i] = start
            i = p[i]
    return ids


def square(n, several=False):
    for b in involutions(list(range(n))):
        r = (
            dict(enumerate(rng.sample(range(n), n)))
            if several
            else {i: (i + 1) % n for i in range(n)}
        )
        z = r.__getitem__
        d = {i: b[z(i)] for i in range(n)}
        y = {d[i]: d[b[i]] for i in range(n)}
        t = r.copy()
        start = len(set(component_ids(t).values()))
        if (
            start + len(set(component_ids({i: y[t[i]] for i in t}).values()))
            != sum(i < b[i] for i in b) + 2
        ):
            continue
        for _ in range(start - 1):
            ids = component_ids(t)
            joining = next((i for i in t if ids[i] != ids[y[i]]), None)
            if joining is None:
                break
            x = next(i for i in t if t[i] == joining)
            q = y[joining]
            t[x], t[q] = t[q], t[x]
        if len(set(component_ids(t).values())) != 1:
            continue
        order = [0]
        while len(order) < n:
            order.append(t[order[-1]])
        mates = [order.index(y[i]) for i in order]
        assert not any(
            i < j < mates[i] < mates[j] for i, j in combinations(range(n), 2)
        )
        assert sum(t[i] != z(i) for i in t) <= 2 * start - 2
        cols = []
        a, c, count, cut = {}, {}, Counter(), []

        def visit(i, b=b, c=c, count=count):
            s, t = b[i], i
            u, v = (s, count[s]), (t, count[t])
            pair(c, u, v)
            count[s] += 1
            count[t] += 1
            return u, v

        for i in range(n):
            if i >= b[i]:
                continue
            word = [h for h in (i, d[i], b[d[b[i]]]) if h != b[h]]
            turns = [visit(h) for h in word]
            for (_, p), (q, _) in zip(turns, turns[1:] + turns[:1]):
                pair(a, p, q)
            # Arrows out of i and b[i] give the two turns adjacent
            # to the pivot. For a singleton they yield the same link.
            if t[i] != z(i):
                cut.append(turns[0][1])
            if t[b[i]] != z(b[i]):
                cut.append(turns[0][0])
            cols.append([min(t, b[t]) for t in word])
        # Compare the links built from Y,Z and the activity mask alone.
        adj = defaultdict(list)
        for i in range(n):
            if i != b[i]:
                adj[i].append(z(i))
                adj[z(i)].append(i)
            if i < y[i]:
                adj[i].append(y[i])
                adj[y[i]].append(i)
        for i in range(n):
            if i == b[i] and adj[i]:
                s, t = adj.pop(i)
                adj[s].remove(i)
                adj[t].remove(i)
                adj[s].append(t)
                adj[t].append(s)
        assert Counter((s, t) for s, vs in adj.items() for t in vs) == Counter(
            (p[0], q[0]) for p, q in a.items()
        )
        if several:
            check(a, c, strip=cut)
            stats["multiple"] += start > 1
        elif rank(cols) == len(cols):
            assert full(a, c)
            check(a, c)
            stats["squares"] += 1


def main():
    for n in range(1, 10):
        square(n)
    for n in range(2, 9):
        square(n, True)
    assert stats["multiple"]
    for _ in range(150):
        a, c = {}, {}
        for j in range(3):
            pair(a, (0, j), (1, j))
            pair(c, (0, j), (1, j))
        for g in range(1, rng.randrange(3, 20)):
            expand(a, c, g, rng.choice(["loop", "splice", "splice"]))
        # Include a separate fixed-graph component. Shuffle all ports.
        pair(a, (100, 0), (101, 0))
        pair(c, (100, 0), (101, 0))
        rename = {}
        for i in sorted({u for u, _ in a}):
            ps = sorted(t for t in a if t[0] == i)
            qs = ps.copy()
            rng.shuffle(qs)
            rename.update(zip(ps, qs))
        check(
            {rename[x]: rename[y] for x, y in a.items()},
            {rename[x]: rename[y] for x, y in c.items()},
        )
    # Arbitrary registrations with binary defects, including initially
    # empty pairs and grouped columns split by exceptional reductions.
    for _ in range(350):
        n = rng.randrange(3, 20) * 2
        a, c = {}, {}
        double = rng.choice((False, True))
        for i in range(n):
            pair(a, (i, 0), ((i + 1) % n, 1))
            if not double and i % 2 == 0:
                pair(a, (i, 2), (i + 1, 2))
        vs = rng.sample(range(n), n)
        for v, w in zip(vs[::2], vs[1::2]):
            k = 2 if double else 3
            for i, j in enumerate(rng.sample(range(k), k)):
                pair(c, (v, i), (w, j))
        check(a, c, isolated=[(n, n + 1)])

    # A Hamiltonian graph plus an arbitrary matching becomes a noncrossing
    # chart after deleting all links of the latter matching.
    for _ in range(70):
        n = rng.randrange(2, 10) * 2
        a, c = {}, {}
        cut = []
        vs = rng.sample(range(n), n)
        for v, w in zip(vs[::2], vs[1::2]):
            pair(a, (v, 2), (w, 2))
            cut.append((v, 2))
        for i in range(n):
            pair(a, (i, 0), ((i + 1) % n, 1))
        vs = rng.sample(range(n), n)
        for v, w in zip(vs[::2], vs[1::2]):
            for i, j in enumerate(rng.sample(range(3), 3)):
                pair(c, (v, i), (w, j))
        check(a, c, strip=cut)
    for k in (
        "splice",
        "given",
        "loop",
        "loop3",
        "one",
        "two",
        "splice seed",
        "two seed",
        "empty seed",
        "stripped",
    ):
        assert stats[k]
    print(stats)


if __name__ == "__main__":
    main()
