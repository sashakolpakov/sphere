"""Verify the modular one-word transfer and its two local substitutions."""

from random import Random

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, mul, perm, reduce_word, transitive
from verify_visible_component_pins import transports

TWO = ((2, 3), (4, 6), (5, 9), (7, 12), (8, 15), (10, 16), (11, 14), (13, 17))
FIX = ((0, 15), (1, 3), (2, 6), (4, 9), (5, 12), (7, 13), (8, 10), (11, 14))
RETURNS = [(1,), (2,), (-2, 1, 2, 1, 2, 1)]


def local(two):
    n = 18 if two else 15
    z = perm(n, *[list(range(i, i + 3)) for i in range(0, n, 3)])
    j = inv(z)
    pairs = TWO if two else FIX
    m = perm(n if two else n + 1, *pairs)
    labels = {}
    for k, (u, v) in enumerate(pairs[5:]):
        labels[u] = "abc"[k]
        labels[v] = "ABC"[k]
    assert transitive(m, z if two else z + (15,))
    seen = set()
    paths = []
    closed = []
    for s in range(n):
        for t in range(3):
            if (s, t) in seen:
                continue
            i, p = s, t
            length = 0
            word = ""
            while (i, p) not in seen:
                seen.add((i, p))
                i = (j if p == 0 else z)[i]
                length += 1
                p = (p + 1) % 3
                if (two and i < 2) or (not two and i == 0):
                    assert (i, p) == ((1 - s, (t + 1) % 3) if two else (0, t))
                    paths.append(length)
                    break
                word += labels.get(i, "")
                i = m[i]
            else:
                assert (i, p) == (s, t)
                closed.append((length, word))
    assert len(seen) == 3 * n
    assert paths == ([7, 1, 1, 1, 10, 10] if two else [6, 6, 9])
    assert closed == list(
        zip([18, 3, 3], ["abCBcAb", "c", "aCB"] if two else ["abcBBaC", "C", "bcA"])
    )


def normalize(b, z):
    m = list(b)
    u = list(z)
    groups = []

    def add(names, pairs):
        for i, j in pairs:
            m[names[i]] = names[j]
            m[names[j]] = names[i]
        for i in range(0, 18 if pairs == TWO else 15, 3):
            a, c, d = names[i : i + 3]
            u[a], u[c], u[d] = c, d, a
        groups.append((pairs, names))

    for cycle in parts(z):
        if len(cycle) == 3:
            continue
        assert len(cycle) == 2
        start = len(u)
        u.extend([-1] * 16)
        m.extend([-1] * 16)
        add(cycle + list(range(start, start + 16)), TWO)
    for i in range(len(b)):
        if b[i] != i:
            continue
        start = len(u)
        u.extend([-1] * 15)
        m.extend([-1] * 15)
        add(list(range(start, start + 15)) + [i], FIX)
    assert all(i != h and m[h] == i for i, h in enumerate(m))
    assert all(len(c) == 3 for c in parts(tuple(u)))
    rb = m[: len(b)]
    rz = u[: len(z)]
    for pairs, slots in groups:
        if pairs == TWO:
            i, j = slots[:2]
            rz[i], rz[j] = j, i
        else:
            rb[slots[15]] = slots[15]
    assert tuple(rb) == b and tuple(rz) == z

    def count(x, y):
        return cycles(mul(x, y, x, y, x, inv(y)))

    M, U = tuple(m), tuple(u)
    assert count(M, U) == count(b, z) + 3 * len(groups)
    return M, U, groups


def five(b, z):
    d = len(z)
    a = perm(5, (0, 1, 2), (3, 4))
    w = perm(5, (0, 1, 4), (2, 3))
    p = mul(z, inv(b))
    one = perm(d)
    steps = [one, p, one, one, z]
    A = tuple(d * a[i] + h for i in range(5) for h in one)
    W = tuple(d * w[i] + h for i in range(5) for h in mul(inv(steps[w[i]]), steps[i]))
    assert transitive(A, W) == transitive(b, z)
    assert cycles(A) == cycles(W) == 2 * d
    assert nullity((A, W), relations((A, W), [(1,), (2,), (-2, -1, 2, 1)])) == nullity(
        (b, z), relations((b, z), RETURNS)
    )
    e = [0, 1, 0, 0, 2]
    raw = []
    c = mul(a, w, inv(a), inv(w))
    assert parts(c) == [[0], [1, 4, 2], [3]]
    for cycle in parts(c):
        word = []
        for i in cycle:
            j = inv(w)[i]
            k = inv(a)[j]
            word.extend([e[i], -e[j], e[k], -e[w[k]]])
        raw.append(reduce_word([v for v in word if v]))
    assert raw == [[-2], [1, 2, -1, -1, 2], [1, -2]]
    return A, W


def quotient(rows):
    m = len(rows[0])
    b, z = transports(rows)
    B, Z, records = normalize(b, z)
    b0, z0 = transports([(0,)] * 4)
    a, c, ref = normalize(b0, z0)
    assert len(B) == 174 * m and len(a) == 174
    target = {tuple(ports[:2]): ports for _, ports in ref}
    image = [-1] * len(B)
    for i in range(30 * m):
        for l, r in [(0, 6), (6, 12), (12, 18), (18, 24), (24, 30)]:
            if l * m <= i < r * m:
                image[i] = l + (i - l * m) % (r - l)
    for _, ports in records:
        base = target[image[ports[0]], image[ports[1]]]
        for x, y in zip(ports[2:], base[2:]):
            image[x] = y
    assert all(i >= 0 for i in image)
    assert all((image[B[i]], image[Z[i]]) == (a[j], c[j]) for i, j in enumerate(image))
    assert transitive(B, Z)
    assert nullity((B, Z), relations((B, Z), RETURNS)) == nullity(
        (b, z), relations((b, z), RETURNS)
    )


def main():
    local(False)
    local(True)
    rng = Random(71)
    for m in range(1, 7):
        one = perm(m)
        quotient(
            [
                one,
                perm(m, list(one)),
                tuple(rng.sample(one, m)),
                tuple(rng.sample(one, m)),
            ]
        )
    for i in range(1, 21):
        n = 6 * i
        z = perm(n, *[list(range(j, j + 3)) for j in range(0, n, 3)])
        pp = rng.sample(range(n), n)
        b = perm(n, *zip(pp[::2], pp[1::2]))
        five(b, z)
    print("Both phase tables, six projections and twenty five-block lifts passed.")


if __name__ == "__main__":
    main()
