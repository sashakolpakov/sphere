"""Witness order, historical pointers, and an independent decoding of each record."""

from collections import Counter
from random import Random

from verify_v4_mergers import chain
from verify_v4_paths import brank, inv, mul


def packet(s):
    a = next(i for i, j in enumerate(s[0]) if i != j)
    return (a, s[0][a], s[0][s[1][a]], s[1][a])


def swaps(num, slots):
    p = list(range(num))
    h = p.copy()
    a, b, c, d = slots
    p[a], p[b], p[c], p[d] = b, a, d, c
    h[a], h[b], h[c], h[d] = d, c, b, a
    return tuple(p), tuple(h)


def apply(state, slots):
    p, h, _ = state
    a, b = swaps(len(p), slots)
    p, h = mul(p, a), mul(h, b)
    return p, h, mul(inv(p), h)


def step(p, x, signed):
    if signed < 0:
        p = inv(p)
    for _ in range(abs(signed)):
        x = p[x]
    return x


def disp(p, x, y):
    a = x
    k, t = 0, None
    while True:
        if y == a:
            t = k
        a = p[a]
        k += 1
        if x == a:
            return min(t, t - k, key=abs) if t is not None else None


def track(i, j):
    return {1: 0, 3: 1, 2: 2}[i ^ j]


def distance(state, slots, i, j):
    return disp(state[track(i, j)], slots[i], slots[j])


def plan(slots, rng):
    n = len(slots) + 1
    state = (tuple(range(n)),) * 3
    last, plans = {}, []
    for k, s in enumerate(slots):
        old = tuple(i for i, x in enumerate(s) if x in last)
        req = {last[s[i]] for i in old}
        edges = [
            (i, j)
            for i in old
            for j in old
            if i < j and distance(state, s, i, j) is not None
        ]
        rng.shuffle(edges)
        forest, parent = [], list(range(4))
        for i, j in edges:
            x, y = parent[i], parent[j]
            if x != y:
                forest.append((i, j))
                parent = [x if z == y else z for z in parent]
        plans.append((old, req, forest))
        last.update((x, k) for x in s)
        state = apply(state, s)
    assert state == (tuple(range(n)),) * 3 and len(last) == n
    assert brank([tuple(x + 1 for x in s) for s in slots]) == n - 1
    return plans


def marker(state, contacts, s, i, j):
    a = track(i, j)
    d = abs(distance(state, s, i, j))
    for t, x in enumerate(contacts):
        u = disp(state[a], x, s[i])
        if u is not None and abs(u) <= d:
            return t, i, a, u
    raise AssertionError("missing marker")


def orient(old, forest, first):
    todo, edges, roots = set(old), [], []
    while todo:
        r = first if first is not None and not roots else min(todo)
        roots.append(r)
        todo.remove(r)
        work = [r]
        for i in work:
            for x, y in forest:
                if x == i or y == i:
                    j = x ^ y ^ i
                    if j in todo:
                        todo.remove(j)
                        edges.append((i, j))
                        work.append(j)
    return roots, edges


def encode(slots, rng, stats):
    n = len(slots) + 1
    plans = plan(slots, rng)
    rho = sum(max(0, len(old) - len(forest) - 1) for old, _, forest in plans)
    name, done, pointers = {}, set(), {}
    out, stack, order = [], [], []
    state = (tuple(range(n)),) * 3
    count = 0
    while len(done) < len(slots):
        if stack:
            choices = [i for i, (a, _, _) in pointers.items() if a == stack[-1][0]]
            if not choices:
                out.append(None)
                stack.pop()
                continue
        else:
            assert not pointers
            choices = [
                i for i, (old, _, _) in enumerate(plans) if not old and i not in done
            ]
        k = rng.choice(choices)
        s = slots[k]
        old, req, forest = plans[k]
        assert req <= done and k not in done
        assert set(old) == {i for i, x in enumerate(s) if x in name}
        pointer, first = None, None
        if old:
            record, pointer, edge = pointers.pop(k)
            t, first, a, u = pointer
            saved, contacts, post = stack[-1]
            assert saved == record and step(post[a], contacts[t], u) == s[first]
            if edge:
                assert abs(u) <= abs(distance(state, s, *edge))
                if state[a] != post[a]:
                    stats["historical"] += 1
        roots, tree = orient(old, forest, first)
        direct = [(i, name[s[i]]) for i in roots[1:]]
        count += len(direct)
        tree = [(i, j, distance(state, s, i, j)) for i, j in tree]
        assert all(d is not None for _, _, d in tree)
        out.append((pointer, direct, tree))
        for x in s:
            if x not in name:
                name[x] = len(name)
        order.append(k)
        done.add(k)
        before = state
        state = apply(state, s)
        stack.append((k, s, state))
        for w, (old, req, forest) in enumerate(plans):
            if not old or w in done or not req <= done:
                continue
            v = slots[w]
            if any(distance(state, v, *e) is None for e in forest):
                assert w not in pointers
                continue
            if w in pointers:
                _, (_, _, _, u), e = pointers[w]
                if e is None or abs(u) <= abs(distance(state, v, *e)):
                    continue
                stats["replaced"] += 1
            elif k in req:
                t = next(i for i in range(4) if s[i] in v)
                pointers[w] = (k, (t, v.index(s[t]), 0, 0), None)
                continue
            else:
                e = next(e for e in forest if distance(before, v, *e) is None)
                stats["exposed"] += 1
            pointers[w] = (k, marker(state, s, v, *e), e)
    assert rho == count
    assert len(out) <= 2 * n
    if order != sorted(order):
        stats["reordered"] += 1
    assert all(
        [i for i in order if x in slots[i]] == sorted(i for i in order if x in slots[i])
        for x in name
    )
    return out, [tuple(name[x] for x in slots[i]) for i in order]


def decode(n, records):
    state = (tuple(range(n)),) * 3
    output, stack = [], []
    next_name = 0
    for r in records:
        if r is None:
            stack.pop()
            continue
        pointer, direct, tree = r
        names = dict(direct)
        if pointer:
            s, saved = stack[-1]
            t, i, a, u = pointer
            names[i] = step(saved[a], s[t], u)
        for i, j, d in tree:
            names[j] = step(state[track(i, j)], names[i], d)
        for i in range(4):
            if i not in names:
                names[i] = next_name
                next_name += 1
        s = tuple(names[i] for i in range(4))
        state = apply(state, s)
        stack.append((s, state))
        output.append(s)
    assert next_name == n
    return output


def pointer_test(rng):
    # Isolate both kinds of changes on arbitrary permutation states, even
    # if these states do not arise on the small complete examples below.
    hits = Counter()
    for _ in range(5000):
        s = rng.sample(range(23), 8)
        p, h = (tuple(rng.sample(range(23), 23)) for _ in range(2))
        before = p, h, mul(inv(p), h)
        new = apply(before, s[:4])
        for i in range(4):
            for j in range(i):
                a = track(i, j)
                d, u = (distance(state, s[4:], i, j) for state in (before, new))
                if u is None or (d is not None and abs(u) >= abs(d)):
                    continue
                t, _, _, length = marker(new, s[:4], s[4:], i, j)
                assert step(new[a], s[t], length) == s[i + 4]
                assert abs(length) <= abs(u)
                hits[a, d is None] += 1
    assert len(hits) == 6
    print(
        "Checked",
        sum(hits.values()),
        "new or shortened split arcs on all three tracks.",
    )


def test():
    rng = Random(1771)
    pointer_test(rng)
    stats = Counter()
    for size in (1, 2, 4, 7):
        for _ in range(25):
            rows = chain(size, rng)
            i = rng.randrange(len(rows))
            slots = list(map(packet, rows[i:] + rows[:i]))
            for _ in range(3):
                tape, expect = encode(slots, rng, stats)
                assert decode(len(slots) + 1, tape) == expect
                stats["cases"] += 1
    assert stats["reordered"] > 0
    print("Full-rank synchronization and replay", dict(stats))


if __name__ == "__main__":
    test()
