"""Check folded orders on both sheets, including repeated physical slots."""

from itertools import combinations, pairwise, permutations, product
from random import Random


def cycles(p):
    unused = set(p)
    while unused:
        i = min(unused)
        c = []
        while i in unused:
            c.append(i)
            unused.remove(i)
            i = p[i]
        assert i == c[0]
        yield c


def noncrossing(ordered, random):
    # Repeatedly remove an adjacent pair in a circular list.
    lst = list(ordered)
    assert len(lst) % 2 == 0
    out = {}
    while lst:
        k = random.randrange(len(lst))
        j = lst.pop(k)
        i = lst.pop(k % len(lst))
        out[i] = j
        out[j] = i
    return out


def check(f, bits, random):
    d = len(f) - 1
    path = list(range(d + 1)) + list(range(d - 1, 0, -1))
    n = 2 * d
    m = 4 * d
    visits = range(n)
    mirror = {i: -i % n for i in visits}
    alpha = {}
    for i, v in enumerate(path):
        j = f[v]
        if (i > d) ^ bits[v]:
            j = -j % n
        alpha[i] = j
    pi = {i: (1 - i) % n for i in visits}
    beta = {i: (alpha[pi[i]] + 1) % n for i in visits}
    assert all(j[j[i]] == i and i != j[i] for j in (pi, alpha, beta) for i in visits)
    p = {}
    h = {}
    for i in visits:
        p[i] = n + i
        p[n + i] = pi[i]
        h[i] = alpha[i]
        h[n + i] = n + beta[i]
    names = range(m)
    # A physical edge is (type, name, sheet of origin).
    # Each end at a given sheet has a unique physical edge.
    words = []

    def lifts(base, kind):
        assert len(base) % 2 == 0
        for s in (0, 1):
            w = []
            for ty, i, sign in base:
                w.append(((ty, i, s ^ (sign < 0)), sign))
                s ^= 1
            words.append((kind, w))

    for j in names:
        lifts([("x", j, 1), ("y", j, -1)], "link")
    for ty, perm in [("x", p), ("y", h)]:
        for c in cycles(perm):
            lifts([(ty, j, 1) for j in c], ty)
    for i in visits:
        lifts([("x", n + i, 1), ("x", pi[i], 1)], "smooth")
    assert sum(len(w) for _, w in words) == 10 * m

    # Build the original circuits solely from the lifted words.
    network = [{}, {}]
    for idx, (kind, w) in enumerate(words):
        for k, ((edge, sign), (nxt, next_sign)) in enumerate(zip(w, w[1:] + w[:1])):
            s = edge[2] ^ (sign > 0)
            assert nxt[2] ^ (next_sign < 0) == s
            for i, j in [(edge, nxt), (nxt, edge)]:
                assert kind not in network[s].setdefault(i, {})
                network[s][i][kind] = (j, idx, k)
    order = []
    for s in (0, 1):
        seq = []
        edge = ("x", 0, 1 - s)
        kind = "link"
        while not seq or edge != seq[0]:
            seq.append(edge)
            edge = network[s][edge][kind][0]
            kind = edge[0] if kind == "link" else "link"
        assert len(seq) == len(network[s]) == 4 * m
        order.append(seq)
    assert all(order[0][8 * i] == ("x", i, 1) for i in visits)
    assert all(order[1][8 * i] == ("x", i, 0) for i in visits)
    for i in visits:
        for k in range(8):
            j = alpha[i] if k < 4 else mirror[alpha[i]]
            assert order[0][8 * i + k] == order[1][8 * j + 4 * (k // 4) + 3 - k % 4]

    # Reduce the length-two equations as literal equalities of transports
    # when all physical edges are oriented from sheet 1 to sheet 0.
    components = {}
    for _, w in words:
        if len(w) == 2:
            a, b = (e for e, _ in w)
            components.setdefault(a, set()).add(b)
            components.setdefault(b, set()).add(a)
    labels = {}
    for v in range(d + 1):
        todo = [("x", v, 1)]
        assert todo[0] not in labels
        while todo:
            edge = todo.pop()
            if edge not in labels:
                labels[edge] = v
                todo.extend(components[edge])
    assert len(labels) == 4 * m
    for s in (0, 1):
        for k, edge in enumerate(order[s]):
            v = path[k // 8]
            assert labels[edge] == (f[v] if s else v)
    for _, w in words:
        reduced = []
        for edge, sign in w:
            val = (labels[edge] + 1) * sign * (1 if edge[2] == 1 else -1)
            if reduced and reduced[-1] == -val:
                reduced.pop()
            else:
                reduced.append(val)
        assert not reduced

    # Choose unrelated expanded noncrossing matchings, with ties.
    lengths = {e: random.randrange(4) for e in order[0]}
    lengths[order[0][0]] += sum(lengths.values()) % 2
    slots = {e: [("extra", e, k) for k in range(v)] for e, v in lengths.items()}
    extra = []
    for s in (0, 1):
        expanded = [
            t for e in order[s] for t in (slots[e] if s == 0 else reversed(slots[e]))
        ]
        extra.append(noncrossing(expanded, random))

    # At each end take the two original turns in circuit order, then
    # use opposite sides for the smoothings and the extra words.
    rotations = [{}, {}]
    for s in (0, 1):
        at = order[s]
        partner = {}
        rotation = {}
        for k, edge in enumerate(at):
            prev, nxt = at[k - 1], at[(k + 1) % len(at)]
            old = {}
            for kind, (other, i, j) in network[s][edge].items():
                token = (kind, edge, i, j)
                old["smooth" if kind == "smooth" else other] = token
                partner[token] = (kind, other, i, j)
            smooth = [old["smooth"]] if "smooth" in old else []
            for t in slots[edge]:
                partner[t] = extra[s][t]
            left, right = smooth, (slots[edge] if s == 0 else slots[edge][::-1])
            around = [old[prev], *left, old[nxt], *reversed(right)]
            rotation.update(zip(around, around[1:] + around[:1]))
            rotations[s][edge] = around
        faces = {t: rotation[partner[t]] for t in rotation}
        assert len(at) - len(rotation) // 2 + len(list(cycles(faces))) == 2

    def occurrence(s, token):
        if token[0] == "extra":
            return token
        _kind, edge, i, j = token
        w = words[i][1]
        if w[j][0] == edge and (edge[2] ^ (w[j][1] > 0)) == s:
            return i, j
        assert w[(j + 1) % len(w)][0] == edge
        return i, (j + 1) % len(w)

    for e in order[0]:
        a = [occurrence(0, t) for t in rotations[0][e]]
        b = [occurrence(1, t) for t in reversed(rotations[1][e])]
        j = b.index(a[0])
        assert a == b[j:] + b[:j]
    # Slot words correspond to actual closed alternating edge walks.
    unused = set(extra[0])
    while unused:
        start = next(iter(unused))
        t = start
        s = 0
        while True:
            assert t in unused
            unused.remove(t)
            edge = t[1]
            incoming_sign = 1 if edge[2] != s else -1
            assert incoming_sign * (1 if edge[2] else -1) == (1 if s == 0 else -1)
            t = extra[s][t]
            s = 1 - s
            if t == start:
                break
        assert s == 0


def check_embedding(k, first, perm, random):
    # Coordinates 0..d on the forward traversal of each contour after
    # reversing the second one and beginning it at visit d.
    d = 16 * k + 3

    def ref(i):
        return d - i

    def tile(i):
        return 4 * (i + 1)

    g = {i: i for i in range(d + 1)}
    src = [tile(i) for i in first]
    dst = [tile(i) for i in range(2 * k) if tile(i) not in src]
    for j, u in enumerate(src):
        g[u] = dst[perm[j]]
    for u, v in zip(dst, src):
        g[u] = v
    for u in range(1, 8 * k + 1):
        g[ref(g[u])] = ref(u)
    f = {u: ref(v) for u, v in g.items()}
    assert all(f[v] == u and (u - v) % 2 for u, v in f.items())
    dummy = dst + [ref(i) for i in reversed(src)]
    active = src + [ref(i) for i in reversed(dst)]
    assert sorted(map(g.get, dummy)) == list(map(g.get, dummy))
    neutral = [u for u in g if u not in dummy + active]
    assert all(g[u] == u for u in neutral)
    bits = [0] * (d + 1)
    # Slots are entered as (source position, source half, target half).
    # Half 0 is forward, half 1 backward. Endpoints have only one visit.
    # For slots shared by several contacts, pass the contact's label.
    specs = {}
    pin = []

    def add(label, u, a, b):
        specs[label] = (u, a, b)

    def tie(u, v, a, b):
        label = len(pin)
        add((label, 0), u, a, b)
        add((label, 1), v, a, b)
        pin.append(((label, 0), (label, 1)))

    for u, v in pairwise(neutral):
        if v == u + 1:
            tie(u, v, 1, 1)
        else:
            assert v == u + 2
            a = int(u + 1 in active)
            tie(u, v, a, 1 - a)
            bits[u] = a
            bits[v] = 1 - a
    assert all(bits[i] == bits[f[i]] for i in g)
    for u, v in zip([0] + dummy, dummy):
        tie(u, v, 1, 1)
    # Generate an arbitrary pair of template matchings, including
    # empty neutral blocks. Give each variable three slots.
    counts = [random.randrange(4) for _ in range(2 * k)]
    if sum(counts) > 3 * k:
        counts = [3 - i for i in counts]
    if (sum(counts) + 3 * k) % 2:
        if sum(counts):
            counts[next(i for i, c in enumerate(counts) if c)] -= 1
        else:
            counts[0] += 1
    primary = {}
    for j, c in enumerate(counts):
        u = tile(j) - 2
        primary[u] = c
    for u in src:
        primary[u] = 3
    for u, c in primary.items():
        for j in range(c):
            add(("data", u, j), u, 0, 0)
            add(("copy", u, j), ref(g[u]), 0, 0)

    order = [[], []]
    # Expand one physical slot per visit and chosen block, reversing
    # its order and shape together with the target contour.
    for label, (u, a, b) in specs.items():
        # Endpoints have no assigned half, so use the same block
        # for all of their (backward) ties.
        block = a ^ b ^ bits[u]
        for side, vertex, half in [(0, u, a), (1, g[u], b)]:
            pos = (-vertex if half else vertex) % (2 * d)
            under = block ^ side
            if label[0] == "data":
                rank = label[2]
            elif label[0] == "copy":
                rank = -label[2]
            else:
                # Reverse the order of the two incident edges at a
                # shared endpoint in the same backward slot.
                e = label[0]
                other = specs[(e, 1 - label[1])][0]
                rank = (other - u) % (2 * d)
            order[side].append(((pos, under, rank), label))
    match = [{}, {}]
    for side in (0, 1):
        for u, v in pin:
            match[side].update({u: v, v: u})
        order[side] = [v for _, v in sorted(order[side])]
    for side in (0, 1):
        original = [t for t in order[side] if t[0] == "data"]
        expected = [
            ("data", u, j)
            for u in sorted(primary, key=(g.get if side else None))
            for j in range(primary[u])
        ]
        assert original == expected
        lifted = [t for t in order[1 - side] if t[0] == "copy"]
        assert lifted == [("copy", u, j) for _, u, j in reversed(original)]
        edges = noncrossing(original, random)
        match[side].update(edges)
        for (_, u, j), (_, v, h) in edges.items():
            match[1 - side]["copy", u, j] = ("copy", v, h)
    for side in (0, 1):
        stack = []
        for t in order[side]:
            if stack and match[side][t] == stack[-1]:
                stack.pop()
            else:
                stack.append(t)
        assert not stack, (k, first, side, stack)
    assert len(specs) <= 3 * d
    return f, bits


def main():
    random = Random(41)
    total = 0
    for k in range(5):
        d = 2 * k + 1
        for perm in permutations(range(2, d, 2)):
            for choices in product([0, 1], repeat=k):
                f = {0: d, d: 0}
                bits = {0: 0, d: 0}
                for j, w in enumerate(perm):
                    v = 2 * j + 1
                    f[v] = w
                    f[w] = v
                    bits[w] = bits[v] = choices[j]
                check(f, bits, random)
                total += 1
    print(f"{total} two-sided rotation and group checks passed")
    total = 0
    for k in range(1, 5):
        for src in combinations(range(2 * k), k):
            for perm in permutations(range(k)):
                check_embedding(k, src, perm, random)
                total += 1
    print(f"{total} embeddings of staggered triples passed")


if __name__ == "__main__":
    main()
