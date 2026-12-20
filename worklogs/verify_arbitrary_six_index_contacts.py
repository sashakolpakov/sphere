"""Check insertion and packet decoding in the four-block mother."""

from collections import Counter, deque
from random import Random

from verify_five_directed_returns import parts
from verify_oriented_klein_triples import four
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def free(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def rev(word):
    return tuple(-x for x in reversed(word))


def canonical(word):
    w = free(word)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min((w[i:] + w[:i] for i in range(len(w))), default=())


def contacts(a, s, p):
    z = inv(a)
    b = [free(rev(p[z[i]]) + p[i] + p[s[i]]) for i in range(len(a))]
    return [b[i] for i in s], [free(x + y) for x, y in zip(p, b)]


def rows(a, h, s, p):
    left, right = contacts(a, s, p)
    return [free(left[i] + right[h[i]]) for i in range(len(a))]


def letter(i):
    return (i + 1,)


def extend(host):
    a, h, s = host
    n = len(a)

    def tail(*cyc):
        return tuple(i + n for i in perm(6, *cyc))

    return (
        a + tail((2, 3)),
        h + tail((0, 5, 2)),
        s + tail((0, 1, 2), (3, 4, 5)),
    )


def check_eliminations():
    a, h, s = extend(((), (), ()))
    p = [letter(i) for i in range(6)]
    for i, j, expr in (
        (0, 5, lambda p: rev(p[2]) + rev(p[3])),
        (1, 3, lambda p: p[2] + p[0] + p[1] + p[2]),
        (2, 0, lambda p: rev(p[1]) * 2),
        (3, 4, lambda p: rev(p[3]) + p[2] * 2),
        (5, 2, lambda p: p[1]),
    ):
        target = free(expr(p))
        rel = rows(a, h, s, p)[i]
        assert canonical(rel) in (
            canonical(p[j] + rev(target)),
            canonical(target + rev(p[j])),
        )
        p = [
            free(
                tuple(
                    y
                    for x in w
                    for y in (
                        target if x == j + 1 else rev(target) if x == -j - 1 else (x,)
                    )
                )
            )
            for w in p
        ]
    assert p == [(-2, -2), (2,), (2,), (2,), (2,), (-2, -2)]
    left, right = contacts(a, s, p)
    assert (left[4], right[4]) == ((2,), (-2,))


def last(a, h, s):
    j = inv(s)
    return mul(a, j, a, h, j, h, j)


def insert_test(host, i):
    a, h, s = host
    m = len(a)
    ar, hr, sr = extend(host)
    sw = perm(m + 6, (i, m + 4))
    hn = mul(hr, sw)
    before = last(ar, hr, sr)
    after = last(ar, hn, sr)
    j = inv(sr)
    z = mul(j, hr, j)
    assert after == mul(before, inv(z), sw, z, sr, sw, j)
    assert before[m:] == tuple(m + x for x in perm(6, (0, 3), (1, 2, 4, 5)))
    shared = any({s[i], s[inv(h)[s[i]]]} <= set(row) for row in parts(last(*host)))
    assert cycles(after) == cycles(last(*host)) + 2 * shared
    assert cycles(ar) + cycles(hn) == cycles(a) + cycles(h) + 8
    assert transitive(ar, hn, mul(sr, ar, j), mul(j, hn, sr))

    words = [letter(k) for k in range(m)]
    b = contacts(a, s, words)[0][i]
    old = rows(a, h, s, words)
    new = rows(ar, hn, sr, words + [rev(b) * 2, b, b, b, b, rev(b) * 2])
    assert new[i] == () and new[m + 4] == old[i]
    assert all(new[k] == old[k] for k in range(m) if k != i)
    assert not any(new[m : m + 4] + new[m + 5 :])
    return (ar, hn, sr), shared


def initial(triples, mode):
    m = 3 * triples + 1
    root = ("o", 0)
    labels = [root]
    a = h = perm(m)
    for i in range(1, m, 6):
        if mode == "singles" or i + 5 >= m:
            for k in range(i, min(i + 6, m), 3):
                labels.extend(("s", j) for j in range(3))
                a = mul(a, perm(m, (k, k + 1)))
        else:
            labels.extend((mode, j) for j in range(6))
            if mode == "six":
                h = mul(h, perm(m, (i, i + 5, i + 2)))
            elif mode == "two":
                h = mul(h, perm(m, (i, i + 3), (i + 1, i + 5)))
            elif mode == "both":
                a = mul(a, perm(m, (i, i + 1)))
                h = mul(h, perm(m, (i + 1, i + 4)))
            else:
                raise ValueError(mode)
    return a, h, labels


def rotations(a, h, s, a0, h0):
    m = len(s)
    j = inv(s)
    p = mul(inv(a0), a)
    q = mul(inv(h0), h)
    # Four copies in order U,V,q,D.
    tau = tuple(
        m * ((r + 1) % 4) + j[x] if r < 3 else x
        for r, g in enumerate([a0, a0, h0, h0])
        for x in g
    )
    pi = tuple(m * r + x for r, g in enumerate([p, p, q, q]) for x in g)
    joint = mul(tau, pi)
    back = mul(joint, joint, joint, joint)[2 * m : 3 * m]
    assert back == tuple(2 * m + x for x in mul(j, last(a, h, s), s))
    assert cycles(joint) == cycles(last(a, h, s))
    assert cycles(tau) == cycles(s)
    return tau, pi


def recover(tau, pi, labels):
    orbits = parts(tau)
    ids = {x: i for i, row in enumerate(orbits) for x in row}
    lookup = [{labels[x]: x for x in row} for row in orbits]
    assert all(len(row) == len(table) for row, table in zip(orbits, lookup))
    mates = {}
    todo = deque()
    for x, (kind, slot, r) in enumerate(labels):
        if (kind, slot, r ^ 1) in lookup[ids[x]]:
            todo.append((x, lookup[ids[x]][kind, slot, r ^ 1]))
    seeded = len(todo)
    while todo:
        x, y = todo.popleft()
        if x in mates:
            assert mates[x] == y
            continue
        kind, slot, r = labels[x]
        assert labels[y] == (kind, slot, r ^ 1)
        assert y not in mates
        mates[x] = y
        mates[y] = x
        todo.append((pi[x], pi[y]))
        if ids[x] != ids[y]:
            table = lookup[ids[x]] | lookup[ids[y]]
            for (u, v, d), w in table.items():
                todo.append((w, table[u, v, d ^ 1]))
    return mates, seeded


def binary(a, h, s, x):
    p = [letter(k) if v else () for k, v in enumerate(x)]
    return all(len(y) % 2 == 0 for y in rows(a, h, s, p))


def check(host, mode, rng, counters, passing=False):
    a, h, s = host
    m = len(s)
    t = (m - 1) // 3
    a0, h0, tags = initial(t, mode)
    tau, pi = rotations(a, h, s, a0, h0)

    # Remove every packet name before running the decoder.
    names = list(range(4 * m))
    rng.shuffle(names)

    def conjugate(g):
        return mul(tuple(names), g, inv(names))

    labels = [None] * (4 * m)
    for i, z in enumerate(names):
        labels[z] = (*tags[i % m], i // m)
    recovered, seeds = recover(conjugate(tau), conjugate(pi), labels)
    for i, z in enumerate(names):
        if z in recovered:
            assert recovered[z] == names[((i // m) ^ 1) * m + i % m]
    unknown = [int(names[i] not in recovered) for i in range(m)]
    assert binary(*host, unknown)
    if len(recovered) < 4 * m:
        assert any(unknown)
        counters["unresolved witnesses"] += 1
    if len(recovered) > seeds:
        counters["propagation"] += 1

    for comp in parts(tau, pi):
        hits = set(comp)
        bits = [int((i in hits) != (m + i in hits)) for i in range(m)]
        assert binary(*host, bits)
        if len(hits) < 4 * m and transitive(a, h, s):
            assert any(bits)

    if passing:
        assert len(recovered) == 4 * m and transitive(tau, pi)
        assert cycles(a) + cycles(h) == 4 * t + 2
        assert cycles(last(*host)) == t + 1
        p = mul(inv(a0), a)
        q = mul(inv(h0), h)
        delta = 2 * m - cycles(p) - cycles(q) - t
        assert delta >= 0 and delta % 2 == 0
        defect = 4 * m + 2 - cycles(tau) - cycles(pi) - cycles(mul(tau, pi))
        assert defect == 2 * delta
        counters["positive defect" if delta else "prefix"] += 1


def main():
    check_eliminations()
    rng = Random(223)
    counters = Counter()
    host = ((0,), (0,), (0,))
    for _ in range(10):
        options = []
        for i in range(len(host[0])):
            new, ok = insert_test(host, i)
            counters["same cycle" if ok else "different cycles"] += 1
            if ok:
                options.append(new)
        host = rng.choice(options)
        a, h, s = host
        c, w = four(a, mul(h, inv(s)), s)
        assert transitive(c, mul(inv(w), c, w))
        for mode in ("six", "two", "both", "singles"):
            check(host, mode, rng, counters, True)
        # All contact cycles permitted. Deliberately leave a packet
        # without any link to force the unresolved-mate witness.
        m = len(a)
        a0, h0, _ = initial((m - 1) // 3, "six")
        check((a0, h0, s), "six", rng, counters)
        p = perm(m, tuple(range(m)))
        q = perm(m, tuple(range(m - 1, -1, -1)))
        check((p, mul(h0, q), s), "six", rng, counters)
    assert len(counters) == 6 and min(counters.values()) > 0
    print("Arbitrary six-index contacts:", dict(counters))


if __name__ == "__main__":
    main()
