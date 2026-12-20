"""Recover oriented visits from the one-letter conjugator identity."""

from itertools import pairwise
from random import Random

from verify_one_walk_free_group import inverse, mul
from verify_two_block_free_identity import inserted


def conjugate(x, a):
    return mul(x, a, inverse(x))


def read(pi, active, ends, flip):
    result = {}
    for sign, order in [(1, range(len(pi))), (-1, pi)]:
        gap = 0
        for j in order:
            if j in active:
                assert gap not in result
                result[gap] = (sign * flip, j)
            if j in ends:
                gap += 1
        assert gap == 2 * len(active) - 1
    return [result[j] for j in range(2 * len(active))]


def check(visits, x, a):
    n = len(a)
    assert x[0] == []
    steps = [mul(inverse(u), v) for u, v in pairwise(x)]
    assert max(map(len, a.values())) <= 3
    assert max(map(len, steps)) <= 6
    assert sum(map(len, steps)) <= 3 * n
    flip = 1 if visits[0] > 0 else -1
    v = [flip * t for t in visits]
    h = {i: [n + i] for i in a}
    others = [i for i in a if i != v[0]]
    b = {i: [2 * n + j] for j, i in enumerate(others, 1)}
    b[v[0]] = []
    k = [b[t] if t > 0 else b[-t] + inverse(h[-t]) for t in v]
    assert k[0] == []
    rank = 3 * n - 1
    words = {i: conjugate(inverse(b[i]), a[i]) for i in a}
    gaps = []
    e = [[]]
    for j, step in enumerate(steps):
        d = mul(inverse(k[j]), step, k[j + 1])
        assert 1 <= len(d) <= 10
        run = []
        while len(d) > 3:
            rank += 1
            tag = -rank
            words[tag] = d[:2] + [rank]
            run.append(tag)
            d = [-rank] + d[2:]
        tag = -j - 1
        words[tag] = d
        run.append(tag)
        gaps.append(run)
        e.append(mul(e[-1], *(words[i] for i in run)))
        assert e[-1] == mul(x[j + 1], k[j + 1])
    assert rank == len(words) <= 12 * n
    for i in a:
        s, t = v.index(i), v.index(-i)
        assert conjugate(e[s], words[i]) == conjugate(x[s], a[i])
        assert mul(e[t], h[i], inverse(e[s])) == mul(x[t], inverse(x[s]))
        assert mul(inverse(k[t]), k[s]) == h[i]

    def order(sign):
        out = []
        for j, t in enumerate(v):
            if t * sign > 0:
                out.append(abs(t))
            if j < len(gaps):
                out.extend(gaps[j])
        return out

    f, g = order(1), order(-1)
    assert len(f) == len(g) == rank and set(f) == set(g) == set(words)
    assert mul(*(words[i] for i in f)) == mul(
        *(conjugate(h.get(i, []), words[i]) for i in g)
    )
    index = {i: j for j, i in enumerate(f)}
    pi = [index[i] for i in g]
    active = {index[i] for i in a}
    ends = {index[run[-1]] for run in gaps}
    assert read(pi, active, ends, flip) == [
        (1 if t > 0 else -1, index[abs(t)]) for t in visits
    ]
    return rank - (3 * n - 1)


def main():
    rng = Random(17403)
    cases = 0
    extra = 0
    for n in range(1, 32):
        for _ in range(30):
            pi = rng.sample(range(1, n + 1), n)
            a = inserted(pi, [-1] * n)
            if max(map(len, a.values())) > 3:
                pi = []
                for j in range(1, n + 1, 3):
                    r = list(range(j, min(n + 1, j + 3)))
                    rng.shuffle(r)
                    pi.extend(r)
                a = inserted(pi, [-1] * n)
            positions = set(rng.sample(range(2 * n), n))
            p, q = iter(pi), iter(range(1, n + 1))
            visits = [next(p) if j in positions else -next(q) for j in range(2 * n)]
            x = [[] if i > 0 else [-i] for i in visits]
            x = [mul(inverse(x[0]), w) for w in x]
            extra += check(visits, x, a)
            cases += 1
    assert extra > 0
    print(f"Recovered all {cases} oriented pairings after {extra} shortening steps.")


if __name__ == "__main__":
    main()
