"""Splicing at common first returns, with the full signed interval test."""

from random import Random

from verify_five_directed_returns import orbits, parts
from verify_hamilton_odd_gaps import A, X, Y
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def direct(p, q):
    return p + tuple(i + len(p) for i in q)


def induced(p, domain):
    result = []
    for i in domain:
        j = p[i]
        while j not in domain:
            j = p[j]
        result.append(j - domain.start)
    return tuple(result)


def common(p, q):
    blocks = []
    for a in parts(p):
        for b in parts(q):
            u = [i for i in a if i in b]
            if not u:
                continue
            v = [i for i in b if i in a]
            k = v.index(u[0])
            assert v[k:] + v[:k] == u
            blocks.append(u)
    return blocks


def order(action, rng):
    a, x, _ = action
    x0 = perm(len(a))
    pairs = parts(x)
    rng.shuffle(pairs)
    for i, j in pairs:
        labels = orbits(mul(x0, a))
        if labels[i] != labels[j]:
            x0 = mul(perm(len(a), (i, j)), x0)
    b = mul(x0, a)
    assert cycles(b) == 1
    return x0, b


def test(action, rng):
    a, x, y = action
    d = mul(a, y)
    ax, dx = mul(a, x), mul(d, x)
    n = len(a)
    assert all(transitive(*pair) for pair in [(a, x), (d, x), (a, d), (ax, dx)])
    assert sum(map(cycles, [a, d, ax, dx])) == n + 4
    p = common(a, ax)
    q = common(d, dx)
    x0, b = order(action, rng)
    row = parts(b)[0]
    w = [None] * n
    for k, (i, j) in enumerate(parts(y), 1):
        w[i], w[j] = k, -k
    words = []
    for i, j in parts(x):
        l, r = sorted([row.index(i), row.index(j)])
        words.append([w[s] for s in row[l:r]])
    assert not nullity((perm(n // 2),), words)
    for u in p:
        for i in u:
            for j in u:
                if i == j:
                    continue
                l, r = sorted([row.index(x0[i]), row.index(x0[j])])
                sect = set(row[l:r])
                assert {x[s] for s in sect} == sect
                assert ({y[s] for s in sect} == sect) == any(
                    i in v and j in v for v in q
                )
    return words


def splice(h, j, u, v):
    n = len(h[0])
    a, x, y = [direct(p, q) for p, q in zip(h, j)]
    w = list(range(len(a)))
    for k, i in enumerate(u):
        w[i] = n + v[k]
        w[n + v[k]] = u[k - 1]
    result = mul(w, a)
    first = induced(result, range(n))
    second = mul(induced(mul(result, y), range(n, len(a))), j[2])
    assert (first, second) == (h[0], j[0])
    assert mul(result, inv(direct(first, second))) == tuple(w)
    return result, x, y


def dual(h):
    a, x, y = h
    return mul(a, y), x, y


def main():
    rng = Random(9441)
    example = (
        (3, 5, 1, 4, 0, 6, 2, 7),
        perm(8, (0, 1), (2, 3), (4, 5), (6, 7)),
        perm(8, (0, 4), (1, 5), (2, 7), (3, 6)),
    )
    small = [example, dual(example), (A, X, Y), dual((A, X, Y))]
    for h in small:
        for _ in range(4):
            eliminate(test(h, rng), len(h[0]) // 2)

    def choose(z):
        a, x, _ = z
        return max(common(a, mul(a, x)), key=len)

    maximum = 0
    for _ in range(35):
        h = rng.choice(small)
        for stage in range(4):
            j = rng.choice(small)
            u, v = choose(dual(h)), choose(j)
            r = min(len(u), len(v))
            maximum = max(maximum, r)
            u = [u[i] for i in sorted(rng.sample(range(len(u)), r))]
            v = [v[i] for i in sorted(rng.sample(range(len(v)), r))]
            k = rng.randrange(r)
            h = splice(h, j, u, v[k:] + v[:k])
            eliminate(test(h, rng), len(h[0]) // 2)
            if stage % 2:
                h = dual(h)
    assert maximum >= 3
    print("Four-return splices, both inverses and common-cycle restrictions checked")


if __name__ == "__main__":
    main()
