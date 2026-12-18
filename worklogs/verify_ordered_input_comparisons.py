"""Verify the extra cube identities, chart coordinates and ordered input relations."""

from random import Random

from verify_opposite_quartic_conjugations import chain, reduced
from verify_thirteen_site_cubic_transport import B_BASE, PAIRS, inverse
from verify_split_cubic_clock import back
from verify_numeric_cubic_routes import set_cycle


def cubic(rng, n):
    sites = rng.sample(range(n), n)
    p = list(range(n))
    for k in range(0, n - 2, 3):
        set_cycle(p, sites[k:k + 3])
    return p


def stock(rng, n):
    u, v = cubic(rng, n), cubic(rng, n)
    t = chain(v, u)
    p = list(range(n)) + [n + u[i] for i in range(n)] + [2 * n + v[i] for i in range(n)]
    d = [n + i for i in range(n)] + [2 * n + i for i in range(n)] + t
    h = chain(inverse(d), inverse(d), p, d)
    assert chain(h, h, h) == chain(p, p, p) == list(range(3 * n))
    assert chain(d, d) == chain(p, d, inverse(h))


def table(rng, n):
    p, h = rng.sample(range(n), n), rng.sample(range(n), n)
    identity = list(range(n))
    b = [B_BASE[t] * n + i for t in range(13) for i in identity]
    s = list(range(13 * n))
    for (a, v), transports in zip(PAIRS, [identity, p, identity, h, identity, identity]):
        for i, j in enumerate(transports):
            set_cycle(s, [a * n + i, v * n + j])
    d = chain(s, inverse(b), s, b)
    w = chain(inverse(d), b, d)
    packet = {}
    for i in identity:
        pos = i
        for _ in range(13):
            packet[pos // n, i] = pos
            pos = d[pos]
        assert pos == i

    aa = [(i + 1,) for i in identity]
    bb = [(n + i + 1,) for i in identity]
    pinv, hinv = inverse(p), inverse(h)
    y = [None] * (13 * n)
    for i in identity:
        left = back(aa[i]) + back(aa[pinv[i]])
        right = back(bb[i]) + back(bb[hinv[i]])
        for t, value in [(0, ()), (1, aa[i]), (2, bb[i]), (3, left), (6, right),
                         (10, back(right)), (8, back(left) + right)]:
            site = t * n + i
            y[site] = y[s[site]] = value
    pre = inverse(d)
    x = {k: reduced(y[pre[site]]) for k, site in packet.items()}
    h2 = chain(h, h)
    hinv2 = inverse(h2)
    p2 = chain(p, p)
    for i in identity:
        rows = [
            (3, aa[p[i]], 8, p[i]),
            (8, aa[p[i]], 4, p[i]),
            (9, aa[p[i]] + aa[p2[i]] + back(bb[p2[i]]) + back(bb[hinv[p2[i]]]), 5, hinv2[p2[i]]),
            (10, bb[h[i]], 0, h[i]),
            (11, bb[h[i]] + bb[h2[i]], 12, h2[i]),
            (12, (), 2, i),
        ]
        for t, value, t1, copy in rows:
            assert x[t, i] == reduced(value) and w[packet[t, i]] == packet[t1, copy]

        # After the first comparison make the substitution a=b_(H^-1)b freely.
        def substitute(word):
            result = ()
            for token in word:
                j = abs(token) - 1
                value = bb[hinv[j]] + bb[j] if j < n else bb[j - n]
                result += value if token > 0 else back(value)
            return reduced(result)

        assert substitute(x[8, i]) == x[11, hinv2[p[i]]]
        assert substitute(x[9, i]) == substitute(aa[p[i]])
        assert x[10, hinv[p[i]]] == bb[p[i]]


if __name__ == "__main__":
    rng = Random(88921)
    for n in range(1, 40):
        stock(rng, n)
        table(rng, n)
    print("The two cubes, six physical chart entries and both ordered substitutions verified.")
