"""Decode split partners by short distances and verify the integer potential bound."""

from math import prod
from random import Random

from verify_arbitrary_guest_splice import orbits, prefix, returns
from verify_common_cycle_reorder import star, vertices
from verify_connected_site_recorder import choose, connected, record
from verify_splice_mother import dual, induced
from verify_uniform_eight_cycle import inv, mul, perm


def weight(p):
    return prod(map(len, orbits(p)))


def split(p, s, k, rng):
    n = len(p)
    assert prefix(k, returns(p, s))
    start = p
    cost = 1
    mask = perm(n)
    blocks = orbits(k)
    rng.shuffle(blocks)
    for row in blocks:
        i = rng.randrange(len(row))
        order = [s[j] for j in row[i:] + row[:i]]
        mask = mul(mask, perm(n, order))
        base = order[0]
        for j in order[:0:-1]:
            c = next(c for c in orbits(p) if base in c)
            assert j in c
            t = (c.index(j) - c.index(base)) % len(c)
            direction = t > len(c) - t
            dist = min(t, len(c) - t)
            q = inv(p) if direction else p
            end = base
            for _ in range(dist):
                end = q[end]
            assert end == j
            after = mul(perm(n, (base, j)), p)
            assert weight(p) * dist <= 2 * weight(after)
            cost *= dist
            p = after
    assert p == mul(inv(mask), start)
    return p, cost


def main():
    rng = Random(424)
    for m in [3, 4, 7, 12]:
        h = star(m)
        wt = prod(map(weight, vertices(h)))
        total = 1
        terms = 0
        for r in [2, 3, 4, 6, 9]:
            if rng.randrange(2):
                h = dual(h)
            s = connected(h, r, rng)
            a, d, b, e = vertices(h)
            P, Q = returns(a, s), returns(b, s)
            state = rng.getstate()
            k, l = choose(P, Q)
            if rng.randrange(2):
                l, k = choose(Q, P)
            aa, cost = split(a, s, k, rng)
            bb, cost2 = split(b, s, l, rng)
            rng.setstate(state)
            out = record(h, s, rng)
            for p, v in zip(vertices(out), (aa, d, bb, e)):
                assert induced(p, range(len(v))) == v
                assert weight(p) >= weight(v)
            total *= cost * cost2
            terms += r - 1
            h = out
            assert total * wt <= 2**terms * prod(map(weight, vertices(h)))
    print("Short distances, return splits and telescoping verified over the integers")


if __name__ == "__main__":
    main()
