"""Verify construction and inverse of the perfect matching on one full K cycle."""

from verify_involution_square_trees import construct, flag_matchings, regina
from verify_long_coprime_changes import marker, validate
from verify_three_moved_letters import cycles, inverse, mul


def combine(*perms):
    result = tuple(range(len(perms[0])))
    for p in reversed(perms):
        result = mul(p, result)
    return result


def tree(m, k):
    owner = {i: r for r, cyc in enumerate(cycles(k)) for i in cyc}
    labels = list(range(len(set(owner.values()))))

    def root(i):
        a = owner[i]
        while a != labels[a]:
            a = labels[a]
        return a

    chosen = []
    for i, j in enumerate(m):
        if i < j and root(i) != root(j):
            chosen.append((i, j))
            labels[root(i)] = root(j)
    assert len(chosen) == len(labels) - 1
    return chosen


def join(m, y, z):
    k = mul(m, z)
    assert y == combine(k, m, inverse(k))
    assert all(m[i] != i or m[k[i]] != k[i] for i in range(len(k)))
    chosen = tree(m, k)
    for i, j in chosen:
        n = len(k)
        m, y, z = marker(m, y, z, i, j, 1)
        l = mul(m, z)
        assert (l[i], l[n + 1]) == (n + 1, k[j])
        assert (l[j], l[n + 2], l[n + 3], l[n]) == (n + 2, n + 3, n, k[i])
        assert len(cycles(l)) == len(cycles(k)) - 1
        k = l
    assert len(cycles(k)) == 1
    assert y == combine(k, m, inverse(k))
    validate(k, y, z)
    return m, k


def replace(m, k):
    n = len(m)
    l = list(k)
    pred = inverse(k)
    out = list(m)
    for d in range(n):
        if m[d] != d:
            continue
        a = len(out)
        b, c = a + 1, a + 2
        l[pred[d]] = a
        l.extend([b, c, d])
        out[d] = a
        out.extend([d, c, b])
    return tuple(out), tuple(l)


def shrink(m, k):
    z = mul(m, k)
    l = list(k)
    out = list(m)
    pred = inverse(k)
    erased = set()
    for b in range(len(k)):
        if b != z[b]:
            continue
        a, c = pred[b], k[b]
        d = k[c]
        assert m[a] == d and m[b] == c
        assert not erased.intersection((a, b, c, d))
        erased.update((a, b, c))
        l[pred[a]] = d
        out[d] = d
    assert erased == set(range(len(k) - len(erased), len(k)))
    n = len(k) - len(erased)
    return tuple(out[:n]), tuple(l[:n])


def unjoin(m, k):
    n = len(m)
    z = list(mul(m, k))
    p = inverse(k)
    fixed = {i for i in range(n) if m[i] == i}
    erased = set()
    for f in fixed:
        if k[f] not in fixed:
            continue
        g = k[f]
        x = k[g]
        t = m[x]
        j = p[f]
        i = p[t]
        assert p[g] == f and m[i] == j
        assert not erased.intersection((f, g, x, t))
        erased.update((f, g, x, t))
        z[i], z[x] = z[x], z[i]
        z[j], z[t] = z[t], z[j]
    assert erased == set(range(n - len(erased), n))
    return m[: n - len(erased)], tuple(z[: n - len(erased)])


def check(m, y, z):
    inter = join(m, y, z)
    perfect, l = replace(*inter)
    assert len(cycles(l)) == 1
    assert all(i != j and perfect[j] == i for i, j in enumerate(perfect))
    z1 = mul(perfect, l)
    y1 = combine(l, perfect, inverse(l))
    validate(l, y1, z1)
    assert shrink(perfect, l) == inter
    assert unjoin(*inter) == (m, z)
    assert len(l) == len(m) + 3 * sum(i == j for i, j in enumerate(m)) + 10 * (
        len(cycles(mul(m, z))) - 1
    )
    return len(l), max(map(len, cycles(z1)))


def main():
    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        n = example.size()
        rows = flag_matchings(example)
        rows = (tuple(range(len(rows[0]))), *rows)
        m, y, z, _, pairs = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        assert pairs == 180 * n
        assert len(cycles(mul(m, z))) == 22 * n
        size, bound = check(m, y, z)
        assert size == 4 * len(m) - 860 * n - 10
        assert bound <= 12
        print(
            f"{n} input tetrahedra, {size} names, largest Z cycle {bound}. Both inverse operations verified."
        )


if __name__ == "__main__":
    main()
