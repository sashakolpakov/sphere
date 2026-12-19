"""Check diagonal projection by minors and independent signed square elimination."""

from math import gcd

from verify_common_cycle_reorder import group, vertices
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import mul, perm, reduce_word, transitive


def det(matrix):
    a = [row.copy() for row in matrix]
    sign = prev = 1
    for k in range(len(a)):
        r = next((i for i in range(k, len(a)) if a[i][k]), None)
        if r is None:
            return 0
        if k != r:
            sign *= -1
            a[k], a[r] = a[r], a[k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                t = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                assert t % prev == 0
                a[i][j] = t // prev
        prev = a[k][k]
    return sign * prev


def cyclic_order(h):
    # Independent Tietze reductions of the square rows, with letter 1 pinned.
    rows = [reduce_word(t for t in row if abs(t) != 1) for row in group(h)]
    for _ in range(len(h[0]) // 2 - 2):
        i, w, x = min(
            (
                (i, w, x)
                for i, w in enumerate(rows)
                for x in w
                if sum(abs(t) == abs(x) for t in w) == 1
            ),
            key=lambda triple: len(triple[1]),
        )
        rows.pop(i)
        j = w.index(x)
        tail = w[j + 1 :] + w[:j]
        sub = {x: [-z for z in reversed(tail)], -x: tail}
        rows = [reduce_word(z for t in r for z in sub.get(t, [t])) for r in rows]
    assert len({abs(t) for r in rows for t in r}) <= 1
    return gcd(*(len(w) for w in rows))


def projection(h, s, t, section):
    a, d, _, _ = vertices(h)
    # Pin A at s and D at s, with D_t as the final column of the old basis.
    sets = [set(c) for c in parts(a) if s not in c]
    sets += [set(c) for c in parts(d) if s not in c and t not in c]
    sets += [next(set(c) for c in parts(d) if t in c)]

    def basis(cols):
        return [[(j in c) - (i in c) for c in cols] for i, j in parts(h[1])]

    denominator = det(basis(sets))
    assert abs(denominator) == 1
    return det(basis(sets[:-1] + [section])) // denominator


def bridge_distance(h, s, t, section):
    _, x, _ = h
    d = vertices(h)[1]
    outside = tuple(
        i if (i in section) != (j in section) else j for i, j in enumerate(x)
    )
    blocks = parts(d, outside)
    tail = {i: k for k, c in enumerate(blocks) for i in c}
    cut = [(i, x[i]) for i in section if x[i] not in section]
    if len(blocks) != len(cut) + 1:
        return None
    edges = [[] for _ in blocks]
    for i, j in cut:
        edges[tail[i]].append((tail[j], 1))
        edges[tail[j]].append((tail[i], -1))
    distance = {tail[s]: 0}
    queue = [tail[s]]
    for v in queue:
        for w, delta in edges[v]:
            if w not in distance:
                distance[w] = distance[v] + delta
                queue.append(w)
    assert len(distance) == len(blocks)
    return distance[tail[t]]


def check(h, s, t):
    a, x, y = h
    for p, same in zip(vertices(h), (True, False, False, True)):
        assert any(s in c and t in c for c in parts(p)) == same
    new = mul(perm(len(a), (s, t)), a), x, y
    aa, dd, pp, qq = vertices(new)
    for p, q in ((aa, dd), (pp, qq), (aa, pp), (dd, qq)):
        assert transitive(p, q)
        assert len(parts(p)) + len(parts(q)) == len(a) // 2 + 2
    section = next(set(c) for c in parts(aa) if s in c)
    projected = projection(h, s, t, section)
    k = bridge_distance(h, s, t, section)
    if k is not None:
        assert k == -projected
    assert cyclic_order(new) == abs(projected)
    return k, new


def reflection(m):
    n = 2 * m
    return tuple(
        tuple((b + a * i) % n for i in range(n)) for a, b in ((1, 1), (-1, 1), (-1, -1))
    )


def main():
    assert check(reflection(2), 0, 3)[0] == 0
    for m in range(3, 35):
        h = reflection(m)
        assert transitive(h[1], h[2])
        assert cyclic_order(h) == 1
        assert check(h, 0, m)[0] == 2 - m

    # A unit swap and the inverse diagonal. The inverse cuts nonbridges.
    k, new = check(reflection(3), 0, 3)
    assert k == -1
    a, x, y = new
    reverse, _ = check((mul(a, y), x, y), 0, 3)
    assert reverse is None
    print(
        "Diagonal swaps, projection and signed cyclic groups checked through order 32."
    )


if __name__ == "__main__":
    main()
