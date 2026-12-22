"""Direct checks for the two modular returns of a three-layer twisted cube."""

from itertools import combinations, product
from math import comb

from verify_three_letter_square_root import c, inv, mul, orbits, rank2, small


def matchings(items):
    if not items:
        yield {}
        return
    i = items[0]
    for k, j in enumerate(items):
        for other in matchings(items[1:k] + items[k + 1 :]):
            yield {i: j, j: i, **other}


def prefixes(items):
    """Choose the block of the first item, then recurse on the gaps."""
    if not items:
        yield {}
        return
    for size in range(len(items)):
        for tail in combinations(range(1, len(items)), size):
            inds = (0, *tail)
            nodes = tuple(items[i] for i in inds)
            gaps = [
                items[i + 1 : j] for i, j in zip(inds, (*tail, len(items)), strict=True)
            ]
            for choices in product(*(prefixes(t) for t in gaps)):
                out = dict(zip(nodes, nodes[1:] + nodes[:1], strict=True))
                for piece in choices:
                    out.update(piece)
                yield out


def build(w, T, B):
    f = len(B)
    I = tuple(range(f))
    p = mul(w, inv(T))
    R = mul(B, inv(T))
    d = mul(w, inv(B))
    h = d + tuple(q + 2 * f for q in I) + tuple(q + f for q in p)
    Z = tuple(q + f for q in I) + R + tuple(q + 2 * f for q in T)
    Y = tuple(q + 2 * f for q in I) + tuple(q + f for q in T) + I
    assert mul(h, h, h) == mul(Y, h, Z)
    assert c(Z) + c(Y) + c(mul(inv(Y), Z)) == 3 * f + 2 and len(orbits(Y, Z)) == 1
    assert c(R) + c(T) == f + 1
    return h, Z, d, p


def span(rows):
    """Binary echelon rank."""
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return len(pivots)


def verify(B, w, T):
    h, Z, d, p = build(w, T, B)
    f = len(B)
    q = len(orbits(d, p))
    bits = tuple(1 << i for i in range(f))
    # Variables a followed by b. Check the substitution in both directions.
    conditions = [bits[i] ^ bits[j] for g in (d, p) for i, j in enumerate(g)]
    conditions += [
        sum(bits[i] for i in block) << f for g in (d, p) for block in orbits(g)
    ]
    dim = 2 * f - span(conditions)
    assert dim == f - c(d) - c(p) + 2 * q
    x = (
        tuple(bits[i] ^ (bits[j] << f) for i, j in enumerate(d))
        + bits
        + tuple(bits[i] ^ (bits[j] << f) for i, j in enumerate(p))
    )
    lhs = [x[i] ^ x[h[i]] ^ x[h[h[i]]] ^ x[j] for i, j in enumerate(Z)]
    rhs = [0] * (2 * f) + [
        (bits[i] ^ bits[j]) * (1 + (1 << f)) for i, j in enumerate(w)
    ]
    assert (
        span(conditions + [a ^ b for a, b in zip(lhs, rhs, strict=True)]) == 2 * f - dim
    )
    n = rank2(*small(h, Z))
    assert n >= 2 * f - span(conditions + rhs)
    if n != 1:
        return False
    assert c(w) == c(T) and c(w) + c(d) == f + 1
    assert f - span([a & ((1 << f) - 1) for a in conditions]) == q
    assert span(conditions + rhs) == 2 * f - 1 == 2 * f - dim + f - c(w)
    count = 0
    for group in orbits(w, p):
        assert len(group) <= 6
        fixed = sum(w[i] == i for i in group)
        assert fixed + sum(1 for cyc in orbits(p) if cyc[0] in group) == 2
        count += fixed == 0
    assert q == count + 1
    return True


def run(f):
    I = tuple(range(f))
    B = I[1:] + I[:1]
    ws = []
    for g in matchings(I):
        w = tuple(g[i] for i in I)
        d = mul(w, inv(B))
        if mul(d, d, d) == I:
            ws.append(w)
    total = passed = prefixes_seen = 0
    for v in prefixes(I):
        prefixes_seen += 1
        T = tuple(v[i] for i in I)
        ti = inv(T)
        for w in ws:
            p = mul(w, ti)
            if mul(p, p, p) != I:
                continue
            total += 1
            passed += verify(B, w, T)
    assert prefixes_seen == comb(2 * f, f) // (f + 1)
    print(f, total, passed)


if __name__ == "__main__":
    for f in range(1, 10):
        run(f)
