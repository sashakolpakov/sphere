"""Verify each of the twelve contacts and the literal planar unit charts."""

from itertools import combinations, permutations

from verify_canonical_partial_clock import record
from verify_four_comparisons_for_paired_doublets import compose, inverse
from verify_order_three_planar_barbell_fibres import rows


def planted(pi):
    m = len(pi)
    n = 20*m
    p = [i-i%5+(i+2)%5 for i in range(n)]
    b = list(range(n))

    def link(i, j):
        b[i], b[j] = j, i

    for i in range(4*m-1):
        link(5*i + 4, 5*(i+1))
    for i, j in enumerate(pi):
        link(15*i+2, 15*i+12)
        link(15*i+7, 5*(3*m+j)+2)
    return p, b


def verify(pi):
    m = len(pi)
    p, b = planted(pi)
    n = len(p)
    _, x, y, _ = rows(p, b, 0)
    f = compose(inverse(y), x)
    t = compose(f, y)
    t_order = [3*n]
    for _ in range(8*n-1):
        t_order.append(t[t_order[-1]])
    assert len(set(t_order)) == 8*n
    position = inverse(t_order)
    true_f = compose(position, compose(f, t_order))
    successor = list(range(1, 8*n)) + [0]
    red = [t_order[3*i]-3*n for i in range(n)]
    blue = [t_order[3*n+3*i] for i in range(n)]
    for i in range(n):
        assert blue[i] == b[red[-i]]
    for i, image in enumerate(pi):
        for index, (u, v) in enumerate(((15*i+2, 15*i+12),
                                        (15*i+4, 15*i+5),
                                        (15*i+9, 15*i+10))):
            for e in (u, v):
                for role in (0, 4):
                    source = position[role*n + e]
                    target = true_f[source]
                    if role == 0:
                        src, dst = divmod(source-3*n, 3), divmod(target, 3)
                        assert src[1] == 0 and dst[1] == 1
                        pair = {dst[0], -src[0] % n}
                    else:
                        dst, slot = divmod(target-3*n, 3)
                        assert slot == 1
                        pair = {source-6*n, -dst % n}
                    middle = next(a for a in pair if 4*m <= a < 16*m)
                    other, = pair - {middle}
                    assert (middle-4*m)//12 == image
                    if index == 0:
                        assert other//4 == i
                    else:
                        assert (n-1-other)//3 == i

    for length in range(1, m+1):
        for ids in combinations(range(m), length):
            pattern = [pi[i] for i in ids]
            for increasing, offset in ((True, 12), (False, 4)):
                if pattern != sorted(pattern, reverse=not increasing):
                    continue
                keep = {position[4*n + 15*i + offset] for i in ids}
                assert not keep.intersection(true_f[i] for i in keep)
                assert not keep.intersection(successor[i] for i in keep)
                assert record(successor, true_f, keep)[1]


if __name__ == '__main__':
    for m in range(1, 6):
        for pi in permutations(range(m)):
            verify(pi)
        print(f"all {m}-symbol orders, twelve contacts per symbol and "
              "every monotone-subsequence sphere chart verified", flush=True)
