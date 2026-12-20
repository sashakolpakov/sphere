"""Verify the orbit bounds and decode a partial permutation of cycles."""

from random import Random

from verify_double_coset_paths import clock, count, cycles, inv, mul, perm, rank
from verify_two_independent_complements import factors, index


def orbits(*gens):
    unused = set(gens[0])
    out = []
    while unused:
        first = min(unused)
        todo = [first]
        unused.remove(first)
        for i in todo:
            for g in gens:
                j = g[i]
                if j in unused:
                    unused.remove(j)
                    todo.append(j)
        out.append(todo)
    return out


def encode_and_decode(p, lam):
    m = len(p)
    names = index(lam)
    block = {c[0] + 1: c for c in cycles(lam)}
    bad = {i for i in range(m) if p[lam[i]] != lam[p[i]]}
    starts = {lam[i]: p[lam[i]] for i in bad}
    broken = {names[i] for i in bad}
    arrow = {k: names[p[c[0]]] for k, c in block.items() if k not in broken}
    assert len(arrow) == len(set(arrow.values()))
    order = {}
    offset = {}
    for group in orbits(p, lam):
        vertices = {names[i] for i in group}
        starts_here = sorted(vertices - set(arrow.values()))
        record = []
        for first in starts_here or [min(vertices)]:
            i = first
            while True:
                record.append(i)
                if i not in arrow:
                    break
                j = arrow[i]
                offset[i] = block[j].index(p[block[i][0]])
                i = j
                if i == first:
                    break
        assert len(record) == len(vertices) and set(record) == vertices
        order.update(zip(record, record[1:] + record[:1]))
    result = dict(starts)
    for k, r in offset.items():
        result[block[k][0]] = block[order[k]][r]
    todo = list(result)
    for i in todo:
        if lam[i] not in result:
            result[lam[i]] = lam[result[i]]
            todo.append(lam[i])
    assert tuple(result[i] for i in range(m)) == p
    return len(bad)


def check(p, q, d, f, lam):
    n = len(p)
    s = clock(n)
    k = count(p)
    assert mul(lam, q, inv(lam)) == p
    delta = k - len(orbits(p, q))
    assert n - count(mul(p, inv(q))) == 2 * delta
    assert encode_and_decode(p, lam) <= 4 * delta
    j, h = mul(inv(p), s), mul(inv(q), s)
    assert len(orbits(j, h)) == n + 1 - k - delta
    e = mul(f, inv(d))
    T = orbits(p, q, e)
    t, t0 = len(T), len(orbits(p, e))
    size = n - count(e)
    tail = mul(inv(e), inv(q), p)
    assert size + n - count(tail) == 2 * (k - t)
    assert abs(count(tail) - count(e)) <= 2 * delta
    second_p, second_q = mul(inv(d), p, d), mul(inv(f), q, f)
    other = mul(inv(d), lam, f)
    assert mul(other, second_q, inv(other)) == second_p
    assert mul(other, inv(f), d) == mul(inv(d), lam, d)
    assert n - count(mul(inv(d), p, d, inv(f), inv(q), f)) == 2 * (
        k - len(orbits(second_p, second_q))
    )
    assert size - k + t0 <= delta and 0 <= t0 - t <= delta
    a, g, L = len(orbits(lam, e)), len(orbits(lam, p)), count(lam)
    both = mul(lam, e)
    gap = n + 2 * a - count(e) - L - count(both)
    assert gap >= 0 and gap % 2 == 0
    names = index(p)

    def words(w):
        return [[names[i] for i in c] for c in cycles(w)]

    w = words(lam)
    assert k - rank(w) >= k - delta - g
    if rank(w + words(both)) < k:
        return False
    assert all({lam[i] for i in group} == set(group) for group in T)
    assert t == len(orbits(lam, p, e))
    assert k - delta - g <= count(both) - a
    assert gap == 0
    a2 = len(orbits(both, tail))
    assert mul(both, tail) == mul(inv(p), lam, p)
    assert L + count(both) == k + a + a2 - t == n - count(tail) + 2 * a2
    Z = len(orbits(lam, e, tail))
    assert rank(w) == L - Z + t
    assert k - rank(w) == count(both) - a - a2 + Z
    b = L - a - g + t
    assert b >= 0
    assert b + gap <= size - k + t + delta <= 2 * delta
    return True


def centralizer(p, rng):
    image = list(p)
    blocks = list(cycles(p))
    for length in {len(c) for c in blocks}:
        src = [c for c in blocks if len(c) == length]
        for c, h in zip(src, rng.sample(src, len(src))):
            j = rng.randrange(length)
            for i, v in zip(c, h[j:] + h[:j]):
                image[i] = v
    return tuple(image)


def main():
    rng = Random(9081)
    for n in range(1, 24):
        s = clock(n)
        for _ in range(10):
            p, d = factors(s, rng)
            r = centralizer(p, rng)
            assert check(p, p, d, perm(n), perm(n))
            check(p, p, d, mul(inv(p), s), r)
            h = perm(n)
            for _ in range(rng.randrange(n)):
                h = mul(s, h)
            q = mul(inv(h), p, h)
            f = factors(mul(inv(q), s), rng)[0]
            check(p, q, d, f, mul(r, h))
        if n % 3 == 0:
            p = perm(n, *[(i, i + 1) for i in range(0, n, 3)])
            h = perm(n, *[(i, i + 2) for i in range(0, n, 3)])
            q = mul(h, p, h)
            assert check(p, q, mul(inv(p), s), mul(inv(q), s), h)
    print("Checked two-complement ranks, component counts and permutation recovery.")


if __name__ == "__main__":
    main()
