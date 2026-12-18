"""Compare the two restricted returns with direct positive-word elimination."""

from itertools import permutations, product

from verify_perfect_matching_cubic_mother import (
    after,
    complete,
    components,
    inverse,
    positive,
    white,
)


def first(p, h):
    result = []
    for i in range(h):
        j = p[i]
        while j >= h:
            j = p[j]
        result.append(j)
    return tuple(result)


def registrations(m):
    u, v = complete(list(range(1, m)) + [0], list(range(m)))
    h = m + 1
    assert v == list(range(h, h + m)) + [m] + list(range(m))
    for theta, beta, mask in product(
        permutations(range(h)), permutations(range(m)), product((False, True), repeat=m)
    ):
        q = [i if bit else h + i for i, bit in enumerate(mask)]
        choices = [v[j] for j in q] + [m]
        t = [choices[i] for i in theta] + [q[i] for i in beta]
        assert white(u, v, t)
        yield u, v, t


def nc(u):
    n = len(u)
    return [
        p
        for p in permutations(range(n))
        if len(components(p)) + len(components(after(u, p))) == n + 1
    ]


def reconstruct(f, g, mask):
    m = len(f) - 1
    rel = after(g, inverse(f))
    iq = inverse(rel)
    beta = [iq[i] if mask[i] else rel[i] for i in range(m)]
    theta = [rel[j] if j < m and mask[j] else j for j in f]
    t = [j + m + 1 if j < m and mask[j] else j for j in theta]
    t += [j if mask[j] else j + m + 1 for j in beta]
    return tuple(t)


def check(m):
    h = m + 1
    u, v, _ = next(registrations(m))
    options = nc(u[:h])
    predicted = set()
    for f, g in product(options, repeat=2):
        delta = after(g, inverse(f))
        if delta[m] != m:
            continue
        orbits = [c for c in components(delta) if m not in c]
        for bits in product((False, True), repeat=len(orbits)):
            mask = [False] * m
            for c, bit in zip(orbits, bits, strict=True):
                for i in c:
                    mask[i] = bit
            t = reconstruct(f, g, mask)
            assert first(t, h) == f and first(after(v, t), h) == g
            assert t not in predicted
            predicted.add(t)
    total = len(predicted)
    for u, v, t in registrations(m):
        group = positive(u, v, t)
        group.simplify()
        if group.countGenerators():
            assert not group.abelianisation().isTrivial()
            assert tuple(t) not in predicted
        else:
            predicted.remove(tuple(t))
    assert not predicted
    print(
        "Star with", m, "original edges verified with", total, "passing registrations."
    )


def check_general_tree():
    # U has a single nontrivial star. The opposite rotation has cycles
    # of three different lengths. No second-tree condition is imposed.
    u = [1, 2, 0, 3, 4, 5]
    v = [3, 5, 2, 4, 0, 1]
    h = 3
    labels = tuple(range(len(u)))
    options = nc(u[:h])
    for t in permutations(labels):
        f, g = first(t, h), first(after(v, t), h)
        full_f, full_g = f + labels[h:], g + labels[h:]
        r = after(inverse(full_f), t)
        s = after(inverse(full_g), after(v, t))
        d = after(inverse(full_g), after(v, full_f))
        assert after(s, inverse(r)) == d
        assert after(full_f, r) == list(t)
        assert all(sum(i < h for i in c) <= 1 for p in (r, s) for c in components(p))
        on_path = len(components(r)) + len(components(s)) == len(u) + len(components(d))
        expected = f in options and g in options and on_path
        group = positive(u, v, t)
        group.simplify()
        assert (group.countGenerators() == 0) == expected
        if not expected:
            assert not group.abelianisation().isTrivial()
    print("Verified the geodesic test without the second-tree condition.")


if __name__ == "__main__":
    check_general_tree()
    for size in (1, 2, 3):
        check(size)
