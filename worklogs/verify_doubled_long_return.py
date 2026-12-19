"""Compare the parity lift to the raw relators before any bank elimination."""

from collections import Counter

from verify_seven_block_lifts import cycles, inverse, mul, orbit_count


def matchings(sites):
    if not sites:
        yield ()
        return
    for k in range(1, len(sites)):
        for tail in matchings(sites[1:k] + sites[k + 1 :]):
            yield ((sites[0], sites[k]),) + tail


def pair(data):
    p = list(range(2 * len(data)))
    for i, j in data:
        p[i], p[j] = j, i
    return tuple(p)


def verify(p, h, k, l):
    n = len(p)
    H = mul(inverse(h), l)
    C = mul(H, k, inverse(H))
    if mul(C, l) != mul(p, C):
        return 0, 0
    j = mul(inverse(H), h, H, H)
    eta = [(1 + i + H[i]) % 2 for i in range(n)]

    def lift(t, bit):
        return tuple(2 * t[i] + (u ^ bit) for i in range(n) for u in range(2))

    pk, hk, kk, Hk = lift(p, 1), lift(h, 0), lift(k, 1), lift(H, 1)
    assert mul(Hk, kk, inverse(Hk), hk, Hk, Hk) == mul(pk, Hk, kk)
    jk = mul(inverse(Hk), hk, Hk, Hk)
    for i in range(n):
        for e in range(2):
            f = e ^ eta[i] ^ eta[H[i]] ^ eta[j[i]]
            assert f ^ eta[k[j[i]]] ^ eta[k[i]] == e
            w = 2 * i + (e ^ (i % 2))
            raw = (w, Hk[w], jk[w], kk[jk[w]], kk[w])
            assert tuple((x // 2, (x % 2) ^ ((x // 2) % 2)) for x in raw) == (
                (i, e),
                (H[i], e ^ eta[i]),
                (j[i], f),
                (k[j[i]], f),
                (k[i], e),
            )
    a, b, g = h, mul(p, h, p), mul(p, l)
    s = mul(g, a)
    c = mul(inverse(s), b)
    u = mul(inverse(c), a, c)
    q = mul(c, c, c)
    assert q == mul(b, u, inverse(b), inverse(u))
    assert c == mul(inverse(h), l, h, p)
    assert all(k % 2 == 0 for k in Counter(map(len, cycles(c))).values())
    assert len(cycles(b)) + len(cycles(u)) == n + 2
    t = sum(len(w) % 3 == 0 for w in cycles(c))
    aa, bb = orbit_count(b, q), orbit_count(u, q)
    assert aa + bb >= len(cycles(q)) + 2
    if max(aa, bb) <= min(t + 2, len(cycles(c)) + 1):
        assert len(cycles(q)) == 2 and not t
        assert orbit_count(b, u) == 2
        assert not any(eta)
    return 1, int(any(eta))


def main():
    checked = mixed = 0
    for n in (2, 4, 6, 8, 10):
        k = tuple(range(1, n)) + (0,)
        choices = [pair(data) for data in matchings(tuple(range(n)))]
        for p in choices:
            h = mul(k, p)
            if len(cycles(h)) == n // 2 + 1:
                for l in choices:
                    i, j = verify(p, h, k, l)
                    checked += i
                    mixed += j
    print(
        f"Compared both sheet readings and the commutator bounds on {checked} solutions including {mixed} with nonzero parity character."
    )


if __name__ == "__main__":
    main()
