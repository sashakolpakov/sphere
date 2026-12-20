"""Check the period-six output table, imprimitive cyclic products and plane completions."""

from itertools import permutations
from random import Random


def inverse(word):
    return tuple(-x for x in reversed(word))


def reduce_word(word):
    result = []
    for x in word:
        if result and result[-1] == -x:
            result.pop()
        else:
            result.append(x)
    return tuple(result)


def cycles(p):
    unseen = set(p)
    while unseen:
        i = min(unseen)
        orbit = []
        while i in unseen:
            unseen.remove(i)
            orbit.append(i)
            i = p[i]
        assert i == orbit[0]
        yield orbit


def count(p):
    return sum(1 for _ in cycles(p))


def components(q, s):
    neighbors = {i: {j} for i, j in enumerate(q)}
    for i, j in s.items():
        neighbors[i].add(j)
        neighbors[j].add(i)
    parts = {}
    for i in neighbors:
        todo = [i]
        while todo:
            j = todo.pop()
            if j not in parts:
                parts[j] = i
                todo.extend(neighbors[j])
    return parts


def packet_table(r, b):
    q, p, x = [], [], []
    outputs = {}
    inputs = []
    for kind in "RS" * r + "C" * b:
        t, v = len(q), len(inputs) + 1
        if kind == "R":
            q.extend(t + (-i) % 6 for i in range(6))
            p.extend(t + (-1 - i) % 6 for i in range(6))
            pairs = [(0, 5), (1, 4), (2, 3)]
            rows = [(0, 2, (v, v + 1)), (5, 3, (v + 1, v + 2))]
        elif kind == "S":
            q.extend(t + (1 - i) % 6 for i in range(6))
            p.extend(t + (-i) % 6 for i in range(6))
            pairs = [(1, 5), (2, 4)]
            rows = [(0, 3, (v, v + 1)), (1, 2, (v,)), (5, 4, (v + 1,))]
        else:
            q.extend(t + 6 + (i - 1) % 6 for i in range(6))
            q.extend(t + (i + 1) % 6 for i in range(6))
            p.extend(t + (i + 6) % 12 for i in range(12))
            pairs = [(i, i + 6) for i in range(6)]
            rows = [
                (i, 6 + (i + 3) % 6, tuple(v + (i + j) % 6 for j in range(4)))
                for i in range(6)
            ]
        x.extend([()] * (len(q) - t))
        for a, z in pairs:
            inputs.append((t + a, t + z))
            x[t + a], x[t + z] = (len(inputs),), (-len(inputs),)
        for a, z, row in rows:
            outputs[t + a, t + z] = row
    a = [q[j] for j in p]
    assert all(len(c) == 6 for c in cycles(a))
    assert count(q) == 7 * r + 6 * b
    k, computed = [], {}
    for i in range(len(p)):
        j, word = i, ()
        for _ in range(4):
            word += x[j]
            j = a[j]
        k.append(q[j])
        assert p[p[i]] == q[q[i]] == i and inverse(x[i]) == x[p[i]]
        assert k[i] == p[a[a[a[i]]]]
        computed[i] = reduce_word(word)
    for (i, j), word in outputs.items():
        assert k[i] == j and k[j] == i
        assert computed.pop(i) == word and computed.pop(j) == inverse(word)
    assert all(k[i] == i and not w for i, w in computed.items())
    assert len(outputs) == len(inputs) == 5 * r + 6 * b
    return q, p, k, inputs, outputs


def wiring(r, b, rng):
    q, p, k, inputs, outputs = packet_table(r, b)
    rng.shuffle(inputs)
    s = {}
    for (i, j), (u, v) in zip(outputs, inputs):
        if rng.randrange(2):
            u, v = v, u
        s[i], s[j] = u, v
    return q, p, k, s


def verify_completion(r, b, rng):
    q, p, k, s = wiring(r, b, rng)
    n = len(q)
    pins = [i for i in range(n) if p[i] == i]
    holes = [i for i in range(n) if k[i] == i]
    parts = components(q, s)
    # The component potential is a solution even when the group is nontrivial.
    x = [parts[p[i]] - parts[i] for i in range(n)]
    for i in range(n):
        j, v = i, 0
        for _ in range(4):
            v += x[j]
            j = q[p[j]]
        assert v == (x[s[i]] if i in s else 0)

    def trace(z):
        paths, internal = {}, set(range(n))
        for i in pins:
            j = q[i] if z else i
            internal.remove(j)
            while j in s:
                j = q[s[j]] if z else s[j]
                internal.remove(j)
            paths[i] = j
        return paths, count({i: (q[s[i]] if z else s[i]) for i in internal})

    left, c1 = trace(False)
    right, c2 = trace(True)
    w = {left[i]: right[i] for i in pins}
    o = len(set(parts.values()))
    best = -1
    for perm in permutations(pins):
        h = dict(zip(holes, perm))
        t = {i: left[j] for i, j in h.items()}
        sig = s | h
        assert all(p[sig[i]] == sig[k[i]] for i in range(n))
        weight = count(sig) + count({i: q[j] for i, j in sig.items()})
        assert weight == c1 + c2 + count(t) + count({i: w[j] for i, j in t.items()})
        if len(set(components(q, sig).values())) == 1:
            best = max(best, weight)
    reps = {parts[i]: i for i in holes}
    if o > 1 and len(reps) < o:
        assert best == -1
        return
    assert best == c1 + c2 + len(holes) + count(w) - 2 * (o - 1) <= 5 * r + 6 * b + 2
    left_inv = {j: i for i, j in left.items()}
    h = left_inv.copy()
    for i in list(reps.values())[1:]:
        h[holes[0]], h[i] = h[i], h[holes[0]]
    sig = s | h
    assert len(set(components(q, sig).values())) == 1
    assert count(sig) + count({i: q[j] for i, j in sig.items()}) == best


def verify_lift(m, rng):
    # A signed plane base, given by target roles for the R,S output table.
    q, p, k, inputs, rows = packet_table(1, 0)
    sig = {1: 9, 4: 6}
    for (i, j), a in zip(rows, [3, 0, 2, 4, 1]):
        sig[i], sig[j] = reversed(inputs[a])
    assert all(p[sig[i]] == sig[k[i]] for i in sig)
    assert len(set(components(q, sig).values())) == 1
    assert count(sig) + count({i: q[j] for i, j in sig.items()}) == 7
    transport = {}
    for c in cycles(k):
        perm = list(range(m))
        rng.shuffle(perm)
        for j in c:
            transport[j] = perm
    deficit = 0
    total = 0
    for base in (sig, {i: q[j] for i, j in sig.items()}):
        actual = {(i, j): (base[i], transport[i][j]) for i in base for j in range(m)}
        expected = 0
        for c in cycles(base):
            t = list(range(m))
            for i in c:
                t = [transport[i][a] for a in t]
            expected += count(t)
            deficit += m - count(t)
        total += count(actual)
        assert count(actual) == expected
    assert (total + count(q) * m - 12 * m) == 2 * m - deficit


def main():
    rng = Random(17)
    for r, b in [(0, 1), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0)]:
        for _ in range(10):
            verify_completion(r, b, rng)
    for m in range(1, 12):
        for _ in range(8):
            verify_lift(m, rng)
    print("Signed period-six table, completion criterion and lift products verified.")


if __name__ == "__main__":
    main()
