"""Check the square-slot decoder without making its hidden matching public."""

from random import Random

from verify_opposite_quartic_conjugations import chain, inv


def triple(p, i, j, k):
    p[i], p[j], p[k] = j, k, i


def model(types, partners, cut):
    n = 3 * len(types) + 1
    fresh = n - 1
    p = list(range(n))
    q = list(range(n))
    for left, right in partners.items():
        a, d, e = range(3 * left, 3 * left + 3)
        c, b, g = range(3 * right, 3 * right + 3)
        f = fresh if left == cut else 3 * ((left + 1) % len(types)) + 2
        h = fresh if right == cut else 3 * ((right + 1) % len(types)) + 2
        triple(p, a, b, f)
        triple(p, c, d, h)
        triple(q, a, c, e)
        triple(q, b, d, g)
    return p, q


def clock_word(types, cut):
    """Read from the old incoming site bypassed when the link is split."""
    size = len(types)
    out = []
    for j in range(size):
        i = (cut + 1 + j) % size
        if types[i] == 0:
            out.extend((3 * i + 2, 3 * i + 1))
        else:
            out.append(3 * i + 2)
    out.append(3 * size)
    for j in range(size):
        i = (cut - j) % size
        out.append(3 * i)
        if types[i] == 1:
            out.append(3 * i + 1)
    return out


def recover(types, k, h):
    size = 3 * len(types) + 1
    known = {size - 1: size - 1}
    for i, role in enumerate(types):
        known[3 * i + 2] = 3 * i + role
    hinv = inv(h)
    while True:
        before = len(known)
        for u, w in list(known.items()):
            known[k[u]] = hinv[w]
            if u == size - 1 or u % 3 == 2:
                continue
            left, right = (u // 3, w // 3) if types[u // 3] == 0 else (w // 3, u // 3)
            a, d, e = range(3 * left, 3 * left + 3)
            c, b, g = range(3 * right, 3 * right + 3)
            known.update({a: c, c: e, b: d, d: g})
        if before == len(known):
            return known


def test(types, partners, cut, k):
    p, q = model(types, partners, cut)
    t = chain(inv(q), p)
    word = clock_word(types, cut)
    assert all(t[i] == j for i, j in zip(word, word[1:] + word[:1]))
    h = chain(inv(q), inv(k), q)
    known = recover(types, k, h)
    assert all(q[i] == j for i, j in known.items())
    value = [int(i not in known) for i in range(len(q))]
    assert value[-1] == 0
    for i, j in enumerate(inv(k)):
        assert value[i] == value[j]
        assert value[p[i]] ^ value[p[p[i]]] == value[q[j]] ^ value[q[q[j]]]
    return int(any(value))


if __name__ == "__main__":
    rng = Random(72873)
    stalled = 0
    complete = 0
    for r in range(1, 17):
        types = [0, 1] * r
        rng.shuffle(types)
        left = [i for i, t in enumerate(types) if t == 0]
        right = [i for i, t in enumerate(types) if t == 1]
        rng.shuffle(right)
        partners = dict(zip(left, right))
        cut = rng.randrange(2 * r)
        n = 6 * r + 1
        for k in (list(range(n)), rng.sample(range(n), n), [(i + 1) % n for i in range(n)]):
            failure = test(types, partners, cut, k)
            stalled += failure
            complete += 1 - failure
    assert stalled and complete
    print("Verified", complete, "full reconstructions and", stalled, "binary witnesses")
