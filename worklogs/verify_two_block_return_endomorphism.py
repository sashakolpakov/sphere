"""Check independent passing roots on one prescribed 24-name action.

Run python3 -B worklogs/verify_two_block_return_endomorphism.py.
"""

from math import factorial

from verify_four_return_descent import verify


def perm(n, *cycles):
    x = list(range(n))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            x[i] = j
    return tuple(x)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def mul(*generators):
    w = generators[-1]
    for g in reversed(generators[:-1]):
        w = tuple(g[i] for i in w)
    return w


def cycles(x):
    n = 0
    unseen = set(x)
    while unseen:
        i = min(unseen)
        n += 1
        while i in unseen:
            unseen.remove(i)
            i = x[i]
    return n


def order(n, generators):
    # Exact point stabilizers using Schreier generators.
    one = perm(n)
    size = 1
    for root in range(n):
        reps = {root: one}
        todo = [root]
        for i in todo:
            for g in generators:
                j = g[i]
                if j not in reps:
                    reps[j] = mul(g, reps[i])
                    todo.append(j)
        size *= len(todo)
        back = {i: inv(u) for i, u in reps.items()}
        generators = {
            mul(back[g[i]], g, u) for i, u in reps.items() for g in generators
        } - {one}
    assert not generators
    return size


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    if len(out) > 1:
        while len(out) > 1 and out[0] == -out[-1]:
            out = out[1:-1]
    return out


def eliminate(words, n):
    # Reversible eliminations, with single occurrences only.
    remaining = set(range(1, n + 1))
    while remaining:
        words = [reduce_word(word) for word in words]
        j, w, x = min(
            (
                (j, w, x)
                for j, w in enumerate(words)
                for x in w
                if sum(abs(t) == abs(x) for t in w) == 1
            ),
            key=lambda v: len(v[1]),
        )
        i = w.index(x)
        rest = w[i + 1 :] + w[:i]
        inverse = [-y for y in reversed(rest)]
        words.pop(j)
        words = [
            [y for t in word for y in (inverse if t == x else rest if t == -x else [t])]
            for word in words
        ]
        remaining.remove(abs(x))
    assert all(not reduce_word(w) for w in words)


def two_blocks(first, second, swap=False):
    n = len(first)
    return tuple(i + n * swap for i in first) + tuple(
        i + n * (not swap) for i in second
    )


def check():
    n = 12
    y = perm(n, (0, 8), (7, 10))
    z = perm(n, tuple(range(7)), (7, 8), (9, 10, 11))
    assert order(n, {y, z}) == factorial(n)
    identity = perm(n)
    s = two_blocks(identity, inv(z), True)
    target = two_blocks(identity, inv(y))
    assert cycles(s) + cycles(target) + cycles(mul(target, inv(s))) == 2 * n + 2
    images = []
    for b in (perm(n, (6, 11), (8, 9)), perm(n, (5, 9), (6, 7))):
        k = mul(b, z)
        assert mul(k, k) == mul(y, k, z)
        v = two_blocks(identity, b)
        a = mul(v, inv(s))
        assert a == two_blocks(k, identity, True)
        assert mul(a, a, v, inv(a), inv(a)) == target
        assert mul(inv(a), inv(a), inv(target), a, a, inv(s), inv(a)) == perm(2 * n)
        assert verify(target, s, a) == (0, 0, 0)
        si = inv(s)
        words = [
            [i + 1, a[i] + 1, a[a[i]] + 1, -1 - a[si[i]], -1 - si[i]]
            for i in range(2 * n)
        ]
        assert [reduce_word(w) for w in words[n:]] == [[i + 1] for i in range(n, 2 * n)]
        assert [[x for x in w if abs(x) <= n] for w in words[:n]] == [
            [i + 1, k[i] + 1, -1 - z[i]] for i in range(n)
        ]
        eliminate(words, 2 * n)
        images.append(v)
    # The common coefficients generate the diagonal copy of G. The quotient
    # of the two v images is nontrivial on one block only.
    diff = mul(images[0], inv(images[1]))
    assert diff[:n] == identity and diff[n:] != tuple(range(n, 2 * n))
    assert (2 * n - cycles(diff)) % 2 == 0
    print("Two passing roots on 24 names. Coefficient fibre order", factorial(n))


if __name__ == "__main__":
    check()
