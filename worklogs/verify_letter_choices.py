"""Literal noncommuting checks of both insertions and the alternating update."""

from itertools import permutations, product
from random import Random

from verify_paired_activations import components, compose, cycles


def inv(p):
    q = list(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def chart(r, p):
    q = compose(compose(p, r), inv(p))
    return (
        len(components(r, q)),
        2 * len(cycles(r)) + len(cycles(compose(r, q))) - len(r),
    )


class Symmetric:
    def __init__(self, n):
        elements = list(permutations(range(n)))
        rank = {e: i for i, e in enumerate(elements)}
        self.back = [rank[inv(e)] for e in elements]
        self.table = [[rank[compose(i, j)] for j in elements] for i in elements]

    def __call__(self, *args):
        out = 0
        for x in args:
            out = self.table[out][x]
        return out

    def power(self, a, k):
        return self(*([a if k >= 0 else self.back[a]] * abs(k)))


def expand(r, p, k):
    old = cycles(p)
    r, p = list(r), list(p)
    insertions, h = [], set()
    for i, power in enumerate(k):
        for _ in range(abs(power)):
            a = len(p)
            j = p.index(i)
            p[j] = a
            if power > 0:
                b, s = a + 1, a + 2
                p.extend((b, i, s))
                r.extend((b, s, a))
                h.add(s)
            else:
                s = a + 1
                p.extend((i, s))
                r.extend((s, a))
            insertions.append((i, a, s))
    assert [[i for i in c if i < len(k)] for c in cycles(p)][: len(old)] == old
    return r, p, insertions, h


def valid(group, r, p, x, powers):
    w = [group(x[r[i]], group.back[x[i]]) for i in range(len(p))]
    if any(group(w[i], x[i]) != group(x[i], w[p[i]]) for i in range(len(p))):
        return False
    for c in cycles(p):
        i = c[0]
        k = sum(powers[j] for j in c)
        if group(group.power(w[i], k), *(x[j] for j in c)):
            return False
        if 0 <= k <= len(c):
            for start in range(len(c)):
                order = c[start:] + c[:start]
                assert (
                    group(*(x[r[j]] if a < k else x[j] for a, j in enumerate(order)))
                    == 0
                )
    return True


def check_expansion(r, p, k, group):
    new_r, new_p, additions, h = expand(r, p, k)
    assert chart(r, p) == chart(new_r, new_p)
    powers = [int(i in h) for i in range(len(new_r))]
    for values in product(range(len(group.back)), repeat=len(r)):
        x = list(values)
        for i, a, s in additions:
            w = group(x[r[i]], group.back[x[i]])
            assert a == len(x)
            if s in h:
                x.extend((0, w, group(w, w)))
            else:
                x.extend((group.back[w], 0))
        assert valid(group, r, p, values, k) == valid(group, new_r, new_p, x, powers)


def update(group, u, v, sign):
    a, b = [], []
    for i in range(len(u)):
        c = group(*(x for pair in zip(u[i:] + u[:i], v[i:] + v[:i]) for x in pair))
        a.append(group(group.power(c, -sign), u[i]))
        b.append(group(group.back[u[i]], group.power(c, sign), u[i], v[i]))
    for i in range(len(u)):
        assert group(u[i], v[i]) == group(a[i], b[i])
        assert group(v[i - 1], u[i]) == group(b[i - 1], a[i])
    word = group(*(x for pair in zip(u, b) for x in pair))
    w = group(a[0], group.back[u[0]])
    assert group(group.power(w, len(u) + sign), word) == 0
    return a, b


def main():
    rng = Random(8529)
    group = Symmetric(3)
    for n in range(1, 5):
        for _ in range(5):
            r, p = (rng.sample(range(n), n) for _ in range(2))
            check_expansion(r, p, [rng.randrange(-2, 3) for _ in p], group)
    check_expansion([1, 0, 3, 2], [2, 3, 0, 1], [1, -1, 0, 1], group)
    group = Symmetric(5)
    for n in range(1, 13):
        for sign in (-1, 1):
            u, v = ([rng.randrange(120) for _ in range(n)] for _ in range(2))
            a, b = update(group, u, v, sign)
            assert update(group, a, b, -sign) == (u, v)
    print("Checked both signed insertions, rotations, words and inverse updates.")


if __name__ == "__main__":
    main()
