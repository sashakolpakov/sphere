"""Verify the gap substitution at the level of ordinary permutations and free words."""

from itertools import chain
from random import Random


def inverse(p):
    return {j: i for i, j in p.items()}


def product(p, q):
    return {i: p[j] for i, j in q.items()}


def cycles(p):
    unseen = set(p)
    while unseen:
        row = []
        i = next(iter(unseen))
        while i in unseen:
            unseen.remove(i)
            row.append(i)
            i = p[i]
        yield row


def entries(lists, names):
    return list(chain.from_iterable(lists[i] for i in names))


def rotation(rows):
    return {i: j for row in rows for i, j in zip(row, row[1:] + row[:1])}


def reduced(word):
    result = []
    for x in word:
        if result and result[-1] == -x:
            result.pop()
        else:
            result.append(x)
    return tuple(result)


def backwards(word):
    return tuple(-x for x in reversed(word))


def check(f, p, short):
    names = set(f)
    u = product(p, inverse(f))
    fi, pi = inverse(f), inverse(p)
    gaps = {i: [i, i + len(f)] for i in f}
    for i in names - short:
        gaps[i].append(i + 2 * len(f))
    z = rotation(entries(gaps, row) for row in cycles(f))
    extended_u = {i: u.get(i, i) for i in z}
    t = product(z, extended_u)
    t2 = product(t, t)
    phi = {i: z[p[i]] if i in short else f[i] for i in f}
    assert phi == {i: t2[z[i]] for i in f}
    y = {i: i for i in z}
    y.update({phi[i]: phi[u[i]] for i in f})
    assert product(t2, t) == product(y, product(t2, z))

    slots = {a: ([fi[a]] if fi[a] not in short else [])
             + ([pi[a]] if pi[a] in short else []) for a in f}
    delta = rotation(entries(slots, row) for row in cycles(f))
    phi_inverse = inverse(phi)
    for i, start in phi.items():
        j = z[start]
        while j not in phi_inverse:
            j = z[j]
        assert phi_inverse[j] == delta[i]

    # Keep the temporary defining letters x_i on short gaps; substitute every
    # g_i = x_i x_ui^-1.  Each auxiliary definition must now be its target row.
    x = {i: (i + 1,) if i in short else () for i in f}
    g = {i: x[i] + backwards(x[u[i]]) for i in f}
    for i in short:
        after_elimination = reduced(g[f[i]] + backwards(x[i]))
        target = reduced(x[f[i]] + backwards(x[p[i]]) + backwards(x[i]))
        assert after_elimination == target

    # In the native row after removing private g's, the two surviving optional
    # symbols are precisely the defining symbols x_ui and x_i.
    for i in z:
        left = [i, t[i], t2[i]]
        right = [z[i], t[z[i]]]
        if i not in names:
            assert left[1:] == right
            continue
        assert [v for v in left if v in names] == [i] + ([f[u[i]]] if u[i] in short else [])
        assert [v for v in right if v in names] == ([f[i]] if i in short else [])


if __name__ == "__main__":
    rng = Random(17319)
    for n in (1, 2, 3, 6, 11, 31):
        for _ in range(10):
            f = dict(enumerate(rng.sample(range(n), n)))
            p = dict(enumerate(rng.sample(range(n), n)))
            check(f, p, set())
            check(f, p, set(f))
            check(f, p, {i for i in f if rng.randrange(2)})
    print("Verified the full cube, short and long gap words, and compressed first returns.")
