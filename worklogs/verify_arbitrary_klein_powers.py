"""Check arbitrary three-power lists, label substitutions and both rotations."""

from itertools import chain, product
from random import Random

from verify_imprimitive_klein_registrations import lift
from verify_klein_fifth_power import H as H13
from verify_klein_fifth_power import read, reduce_word
from verify_noncrossing_klein_generator import H as H11
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm, transitive


def word_lists(p, q, r, eps):
    s = p + q - 1
    d = s * r + eps
    word = ([-1] * r + [-2]) * q + [1] * d + [3] + ([-1] * r + [3]) * (p - 1)
    v = len(word)
    u = [list(range(j * (r + 1), j * (r + 1) + r)) for j in range(q)]
    start = q * (r + 1)
    pos = list(range(start, start + d))
    b = [list(range(v - j * (r + 1), v - j * (r + 1) + r)) for j in range(p - 1, 0, -1)]
    phi = (
        u[0]
        + list(chain.from_iterable(b[::-1]))
        + pos[::-1]
        + list(chain.from_iterable(u[:0:-1]))
    )
    n = len(phi)
    assert n == 2 * s * r + eps
    order = [phi[(r - 1 - r * j) % n] for j in range(n)]
    m = order[-(p - 1) :] + order[: -(p - 1)]
    cuts = [x[-1] for x in b + u] + [pos[0]]
    assert m[: p + q] == cuts
    nxt = dict(zip(phi, phi[1:] + phi[:1], strict=True))
    assert [nxt[i] for i in cuts] == [pos[-1]] + [x[0] for x in b + u]
    for i in set(order) - set(cuts):
        assert nxt[i] == i - word[i]
    orders = (
        order,
        [v] + [i for i, x in enumerate(word) if x == -2],
        [v + 1] + [i for i in reversed(range(v)) if word[i] == 3],
    )
    assert sorted(chain.from_iterable(orders)) == list(range(v + 2))
    return word, orders


def rotation(p, q, r, eps):
    word, orders = word_lists(p, q, r, eps)
    k = (p + q - 1) * (2 * r + 1) + eps
    v = k + 1
    assert len(word) == v
    a = tuple(i ^ 1 for i in range(4 * k))
    z = tuple(i ^ 2 for i in range(4 * k))
    groups = [[] for _ in range(v + 2)]
    off = 0
    refs = []
    for letter, order in enumerate(orders, 1):
        if letter > 1:
            refs.append(off)
        for i, pos in enumerate(order):
            slots = ([off - 3] if i else []) + ([off] if i + 1 < len(order) else [])
            if i + 1 < len(order):
                off += 4
            if pos >= v:
                assert i == 0 and pos == v + letter - 2
                edge = (pos, pos)
            else:
                assert abs(word[pos]) == letter
                edge = (pos, (pos + 1) % v)
                if word[pos] < 0:
                    edge = edge[::-1]
            groups[edge[0]].append(slots)
            groups[edge[1]].append([x + 2 for x in reversed(slots)])
    assert off == len(a)
    turns = [list(chain.from_iterable(groups[0]))] + [
        list(chain.from_iterable(g[::-1])) for g in groups[1:]
    ]
    f, t = refs
    u = turns[0][0]
    bare = perm(4 * k, *turns)
    aa = mul(bare, a)
    assert transitive(bare, a) and cycles(aa) == v - 2
    corners = [t + 2]
    cur = aa[t + 2]
    while cur != t + 2:
        if cur in (u, f + 2):
            corners.append(cur)
        cur = aa[cur]
    assert corners == [t + 2, u, f + 2]
    turns = turns[:v]
    turns[0].extend((t + 2, t, f + 2, f))
    h = perm(4 * k, *turns)
    assert h == mul(perm(4 * k, (u, t + 2, f + 2)), bare)
    assert cycles(h) == cycles(mul(h, a)) == cycles(mul(h, z)) == v
    assert transitive(h, a) and transitive(h, z)
    assert transitive(h, perm(4 * k, *((i, i + 2) for i in range(1, 4 * k, 4))))
    j = mul(h, z)
    assert j[f] == f and j[t] == t and j[t + 2] == f + 2
    if (p, q, r) == (2, 3, 1):
        assert h == (H11 if eps == -1 else H13)
    # Unreduced labels on the three formal arrows, without imposing closure.
    names = {i: j for j, b in enumerate(turns) for i in b}
    g = [[]]
    for x in word[:-1]:
        g.append(reduce_word(g[-1] + [-x]))
    for i in range(0, 4 * k, 4):
        for slot in (i, i + 1):
            if slot in (t, f):
                assert names[slot] == names[z[slot]] == 0
                continue
            tail, head = names[slot], names[z[slot]]
            value = reduce_word(inverse(g[head]) + g[tail])
            if {tail, head} == {0, v - 1}:
                assert value == reduce_word(inverse(word[:-1][::-1]))
            else:
                assert value == [1 if slot < f else 2 if slot < t else 3]
    return word, names, h, a, z, f, t


def power(x, n):
    if n < 0:
        return power(inv(x), -n)
    return mul(*([x] * n)) if n else perm(len(x))


def check_lift(parameters, data, sub):
    p, q, r, eps = parameters
    m, ff, tt = (sub[i] for i in (1, 2, 3))
    n = len(m)
    one = perm(n)
    s = mul(tt, ff)
    assert cycles(s) == 1 and cycles(tt) + cycles(ff) == n + 1
    word, names, h, a, z, f, t = data
    k = len(h) // 4
    wp = [1] * r
    wl = inverse(wp) + [3]
    wq = [2] + wp
    exp = (p + q) * r + eps
    left = [1] * exp + wl * p
    right = wq * q
    assert reduce_word(inverse(right) + left) == word
    num, labels = read(word, sub)
    lhs, ll = read(left, sub)
    rhs, rr = read(right, sub)
    for j in range(n):
        assert num[rhs[j]] == lhs[j]
        assert labels[rhs[j]] == reduce_word(inverse(rr[j]) + ll[j])
    x = power(m, r)
    d = mul(power(mul(tt, inv(x)), -p), power(mul(x, ff), q))
    if lhs == rhs:
        assert mul(d, x) == mul(x, d) and power(d, r) == power(x, exp)
        assert m == mul(power(x, -(p + q) * eps), power(d, eps))
    # Label substitution for P=M^r, D=M^a, even on non-solutions.
    wm = (inverse(wp) if eps > 0 else wp) * (p + q) + [eps] * exp
    assert read(wm, sub) == read([1], sub)
    g = [one]
    for i in word:
        g.append(mul(g[-1], power(sub[abs(i)], -1 if i > 0 else 1)))
    assert g.pop() == inv(num)
    hh = [one] * len(h)
    hh[f] = s
    zz = [one] * len(h)
    zz[t], zz[t + 2], zz[f], zz[f + 2] = tt, inv(tt), ff, inv(ff)
    hh = lift(h, hh)
    zz = lift(z, zz)
    aa = lift(a, [one] * len(h))
    shift = lift(perm(len(h)), [g[names[i]] for i in range(len(h))])
    assert transitive(hh, aa) and transitive(hh, zz)
    assert cycles(hh) == cycles(mul(hh, aa)) == cycles(mul(hh, zz)) == k * n + 1
    assert mul(hh, shift) == mul(shift, hh)
    registered = mul(inv(shift), zz, shift)
    assert (mul(registered, aa) == mul(aa, registered)) == (num == one)
    assert m == mul(inv(g[names[2]]), g[names[0]])
    return num == one


def main():
    rng = Random(195)
    for params in product((2, 3, 5), (2, 3, 7), (1, 2, 3, 6), (-1, 1)):
        p, q, _, eps = params
        data = rotation(*params)
        n = 7
        one = perm(n)
        s = perm(n, list(range(n)))
        assert check_lift(params, data, {1: power(s, -p * eps), 2: one, 3: s})
        assert check_lift(params, data, {1: power(s, q * eps), 2: s, 3: one})
        f = perm(n, sorted(rng.sample(range(n), 4)))
        check_lift(
            params, data, {1: tuple(rng.sample(range(n), n)), 2: f, 3: mul(s, inv(f))}
        )
    print("Three powers, both signs, turn splitting, labels and lifted pairs verified.")


if __name__ == "__main__":
    main()
