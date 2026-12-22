"""Enumerate the local intertwining maps and the two binary restrictions."""

from collections import Counter
from itertools import permutations, product


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def mul(a, b):
    return tuple(a[i] for i in b)


def support(p):
    return {i for i, v in enumerate(p) if i != v}


def local_arrows(d, active, moved):
    return {i: d[i] for i in active if d[i] in moved}


def full(arrows, z):
    variables = sorted(arrows.values())
    for bits in product((0, 1), repeat=len(variables)):
        val = dict(zip(variables, bits))
        if any(bits) and all(
            val[j] == val.get(i, 0) ^ val.get(z.get(i), 0) for i, j in arrows.items()
        ):
            return False
    return True


def eight(d, e, zp, u, v):
    # The two letters u,v can be ordered either way. Infer the remaining
    # names from the hypothesized first state only.
    p, q = zp[u], zp[v]
    a, b, c = d[p], d[q], d[u]
    if c not in d:
        return False
    f = d[c]
    if len({a, b, c, f, p, q, u, v}) != 8:
        return False
    return (
        d[b] == v
        and d[v] == u
        and e[p] == a
        and e[q] == b
        and e[a] == u
        and e[u] == v
        and e[v] == f
        and e[f] == c
        and e[c] == d[a]
        and e[b] == d[f]
    )


def check(zp):
    # Active moved sites are 0, or 0 and 1. Exterior preimages are 6,7.
    moved = set(zp)
    active = set(zp.values()) | moved
    z = {j: i for i, j in zp.items()}
    counts = Counter()
    # The support of sigma is contained in U and size at most four.
    # For two exterior preimages sigma p sigma^-1 p^-1 is supported
    # on U plus p of the two interior sites. With at most one exterior
    # preimage the same bound six is immediate by union.
    for m in range(max(2, len(moved)), 7):
        w = set(range(m))
        names = [zp.get(i, i) for i in range(m)]
        for raw in permutations(range(m)):
            p = raw + tuple(range(m, 8))
            if support(p) != w:
                continue
            beta = list(range(8))
            for i in range(m):
                beta[names[i]] = names[p[i]]
            alpha = mul(beta, inv(p))
            domain = sorted(support(alpha))
            if len(domain) != m:
                continue
            for targets in permutations(range(m)):
                d = dict(zip(domain, targets))
                if any(d[alpha[i]] != p[d[i]] for i in domain):
                    continue
                counts["intertwiners"] += 1
                assert active <= set(domain)
                # All names of W outside the prescribed domain have
                # distinct exterior images. No choice of those names
                # affects the test or the local arrow identities.
                for t in w - set(domain):
                    d[t] = 8 + t
                e = {i: d[p[i]] for i in d}
                assert set(domain) == {i for i in d if d[i] in w}
                assert active == {i for i in active if e[i] in w}
                a = local_arrows(d, active, moved)
                b = local_arrows(e, active, moved)
                if not full(a, z) or not full(b, z):
                    continue
                counts["binary"] += 1
                assert a != b
                assert m == 6 and len(active) == 4
                assert any(eight(d, e, zp, u, v) for u, v in permutations(moved))
    return counts


def main():
    for zp in ({0: 6}, {0: 6, 1: 7}, {0: 1, 1: 7}, {0: 1, 1: 0}):
        counts = check(zp)
        assert counts["binary"] == (48 if zp == {0: 6, 1: 7} else 0)
        print(zp, dict(counts))


if __name__ == "__main__":
    main()
