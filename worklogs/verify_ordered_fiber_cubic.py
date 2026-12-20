"""Check the ordered-fiber cubic equation and the red-star contraction."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import literal
from verify_arbitrary_paired_chords import check as check_chords
from verify_arbitrary_paired_chords import chords, path_rows
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_uniform_eight_cycle import reduce_word


def maps(left, right):
    n = len(left)
    h = [None] * n
    for i in range(n):
        for j in left[i] + right[i]:
            assert h[j] is None
            h[j] = i
    assert None not in h
    return tuple(h)


def noncrossing(left, right):
    stack = []
    for i in range(len(left)):
        for j in left[i] + [i] + right[i]:
            if stack and stack[-1] == j:
                stack.pop()
            else:
                stack.append(j)
    return not stack


def random_lists(n, rng):
    pairs = sorted(chords(list(range(2 * n)), rng))
    goes = {a: i for i, (a, b) in enumerate(pairs)}
    enters = {b: i for i, (a, b) in enumerate(pairs)}
    left, right = [[] for _ in pairs], [[] for _ in pairs]
    for i, (a, _) in enumerate(pairs):
        j = (i + 1) % n
        gap = []
        k = (a + 1) % (2 * n)
        while k not in goes:
            gap.append(enters[k])
            k = (k + 1) % (2 * n)
        cut = rng.randrange(len(gap) + 1)
        right[i], left[j] = gap[:cut], gap[cut:]
    assert noncrossing(left, right)
    return left, right


def check(left, right, k, rng, full=False):
    n = len(k)
    h = maps(left, right)
    square = mul(k, k)
    second_l, second_r = [None] * n, [None] * n
    for i in range(n):
        second_l[k[i]] = [square[j] for j in right[i]]
        second_r[k[i]] = [square[j] for j in left[i]]
    t = maps(second_l, second_r)
    assert mul(t, square) == mul(k, h)
    # Name an occurrence by a type and its original chord index.
    marks = []
    for i in range(n):
        marks.append(("p", i))
        marks.extend(("q", j) for j in left[i])
        marks.append(("w", i))
        marks.extend(("q", j) for j in right[i])
        marks.append(("u", i))
    at = {v: j for j, v in enumerate(marks)}
    red = [(at["p", i], at["u", i]) for i in range(n)]
    blue = [(at["w", i], at["q", i]) for i in range(n)]
    pairs = [(red[k[i]][0], blue[i][0], red[k[i]][1], blue[i][1]) for i in range(n)]
    H = perm(4 * n, list(range(4 * n)))
    D = mul(perm(4 * n, *pairs), H)
    # Compare the actual first return of D to the new matching times its order.
    out = [None] * n
    incoming = [None] * n
    for i in range(n):
        out[k[i]] = red[i][0]
        incoming[square[i]] = blue[i][1]
    compact = []
    for i in range(n):
        compact.extend(incoming[j] for j in second_l[i])
        compact.append(out[i])
        compact.extend(incoming[j] for j in second_r[i])
    mate = {
        u: v for i, j in zip(out, incoming, strict=True) for u, v in ((i, j), (j, i))
    }
    seen = {s for s in compact}
    for i, j in zip(compact, compact[1:] + compact[:1], strict=True):
        a = D[i]
        while a not in seen:
            a = D[a]
        assert a == mate[j]
    assert all(seen.intersection(z) for z in orbits(D))
    assert (cycles(D) == n + 1) == noncrossing(second_l, second_r)
    # A pure permutation with all q before w recovers both prefix tests.
    if len(set(h)) == n and not any(right):
        f = perm(n, list(range(n)))
        assert noncrossing(left, right) == (cycles(h) + cycles(mul(inv(h), f)) == n + 1)
        assert noncrossing(second_l, second_r) == (
            cycles(t) + cycles(mul(t, f)) == n + 1
        )
    ordered_blue = [blue[i] for i in inv(k)]
    raw = path_rows(red, ordered_blue)
    short = [[1 + i, 1 + k[i], -1 - h[i]] for i in range(n)]
    for i in range(n):
        assert reduce_word(raw[k[i]][:-1]) == reduce_word([-1 - i, 1 + h[i]])
    for _ in range(5):
        values = [rng.randrange(6) for i in range(n)]
        assert literal(raw, values) == literal(short, values)
    if full:
        check_chords(red, ordered_blue, True)
    if len(set(h)) == n or all(set(h).intersection(z) for z in orbits(k)):
        active = {j: k[j] for j in set(h)}
        recovered = {}
        for i, j in active.items():
            for old, new in ((left[i], second_r[j]), (right[i], second_l[j])):
                recovered.update(zip(old, new, strict=True))
        queue = list(active)
        for i in queue:
            if active[i] not in active:
                queue.append(active[i])
            assert active.setdefault(active[i], recovered[i]) == recovered[i]
        assert tuple(active[j] for j in range(n)) == k
    else:
        assert invariants(n, short) != (0, [])
    return cycles(D), short


def main():
    rng = Random(9624)
    for n in range(1, 14):
        for _ in range(12):
            k = tuple(rng.sample(range(n), n))
            check(*random_lists(n, rng), k, rng)
            z = tuple(rng.sample(range(n), n))
            check([[i] for i in inv(z)], [[] for i in range(n)], k, rng)
    for lengths in [[1], [2], [3], [5], [1, 1, 2], [2, 4, 2], [3, 5, 2], [1, 4, 2, 6]]:
        n = sum(lengths)
        left, right = [[] for _ in range(n)], [[] for _ in range(n)]
        start = 0
        for width in lengths:
            left[start] = list(reversed(range(start, start + width)))
            start += width
        assert noncrossing(left, right)
        c, rows = check(left, right, perm(n, list(range(n))), rng, n <= 3)
        assert c == n + 1
        assert invariants(n, rows) == (int(all(d % 2 == 0 for d in lengths)), [])
    print(
        "Verified both ordered lists, contracted returns, cubic group and interval examples."
    )


if __name__ == "__main__":
    main()
