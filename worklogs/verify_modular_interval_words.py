"""Direct interval words on two cyclic orders of paired marks."""

from random import Random

from verify_five_directed_returns import parts, plane
from verify_nine_k33_returns import cyclic_word
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def free(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        elif x:
            out.append(x)
    return out


def prefixes(p, g):
    prefix = {0: []}
    i = 0
    for _ in p:
        x = (i // 2 + 1) * (-1 if i % 2 else 1) if i < 2 * g else 0
        j = p[i]
        w = free([*prefix[i], x])
        if j in prefix:
            assert prefix[j] == w
        prefix[j] = w
        i = j
    assert len(prefix) == len(p)
    return prefix


def test(p, q):
    n = len(p)
    g = n // 4
    r = perm(n, *[(2 * i, 2 * i + 1) for i in range(g)])
    gamma = mul(inv(p), q)
    u, v = mul(p, r), mul(q, r)
    assert cycles(u) == cycles(v) == g + 1
    a, b = prefixes(p, g), prefixes(q, g)
    h = [free(b[i] + inverse(a[i])) for i in range(n)]
    for i in range(n):
        assert a[i] == a[u[i]] and b[i] == b[v[i]]
        assert h[i] == h[r[i]]
        assert free(inverse(a[i]) + a[p[i]]) == free(inverse(b[i]) + b[q[i]])
    gaps = [[1]] + [[i + 1, -i - 2] for i in range(0, n, 2)]
    for row in parts(gamma):
        word = []
        for i in row:
            assert mul(inv(u), v)[r[i]] == r[gamma[i]]
            word.extend([-i - 1, q[i] + 1])
        gaps.append(word)
        assert not free(
            [z for x in word for z in (h[x - 1] if x > 0 else inverse(h[-x - 1]))]
        )
    words = []
    for i in range(2 * g, n, 2):
        j = i + 1
        z = free(inverse(a[i]) + a[j] + inverse(b[j]) + b[i])
        assert cyclic_word(z) == cyclic_word(inverse(h[i]) + h[j])
        words.append(z)
    d = nullity((perm(g),), words)
    e = nullity((perm(n),), gaps)
    if not d:
        assert transitive(u, v) and cycles(gamma) <= 2 * g
    if cycles(gamma) == 2 * g:
        if transitive(u, v):
            assert plane(u, v) and d == e
        else:
            assert min(d, e) > 0
    return cycles(gamma), d, words


def generate(g, rng):
    row = []
    for c in (0, 2 * g):
        for i in range(c, c + 2 * g, 2):
            j = rng.randrange(len(row) + 1)
            row[j:j] = [i, i + 1] if rng.randrange(2) else [i + 1, i]
    picks = [0] * (2 * g) + [1] * (2 * g)
    rng.shuffle(picks)
    banks = [[x for x in row if x < 2 * g], [x for x in row if x >= 2 * g]]
    return perm(4 * g, tuple(banks[c].pop() for c in picks))


def main():
    rng = Random(2918)
    for g in (1, 2, 3, 4, 8, 17):
        n = 4 * g
        p = perm(
            n,
            tuple(
                k
                for i in range(0, 2 * g, 2)
                for k in [i, i + 2 * g, i + 1, i + 2 * g + 1]
            ),
        )
        q = perm(
            n,
            tuple(
                k
                for i in range(0, 2 * g, 2)
                for k in [i, i + 1, i + 2 * g, i + 2 * g + 1]
            ),
        )
        count, d, words = test(p, q)
        assert (count, d) == (2 * g, 0)
        assert all(cyclic_word(z) == (-i,) for i, z in enumerate(words, 1))
        for _ in range(20):
            test(generate(g, rng), generate(g, rng))
    assert test(perm(4, (0, 2, 1, 3)), perm(4, (0, 3, 1, 2)))[:2] == (2, 1)
    print(
        "Two intervals, red potentials, signed circuit words and the relative cycle bound"
    )


if __name__ == "__main__":
    main()
