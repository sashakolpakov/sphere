"""Verify the actual return words and the dyadic ordered products of a shear."""

from random import Random

from verify_matching_word_insertions import cut, direct, inverse, reduced
from verify_shortening_positive_words import compress, defect, restrict


def expand(path):
    n = len(path)
    assert path[0] == 0 and path[-1] == n - 1
    rank = inverse(path)
    b = [None] * (2 * n)
    for j, h in enumerate(path):
        i = 2 * ((path[(j + 1) % n] + 1) % n)
        b[i] = 2 * h + 1
        b[2 * h + 1] = i
    t, v, values = cut(tuple(b), list(range(0, 2 * n, 2)))
    old = len(t)
    vi = inverse(v)
    m = 4 * n
    s = tuple(b[(i - 1) % (2 * n)] for i in range(2 * n))
    gaps, lam, rows = {}, [], []
    for j, h in enumerate(path):
        end = path[(j + 1) % n]
        i_pos = b[2 * h + 1]
        parts = []
        if j + 1 == n:
            crossings = [(n - 1, True)]
        else:
            crossings = [
                (a, rank[a] < rank[a + 1])
                for a in range(min(h, end), max(h, end))
                if min(rank[a], rank[a + 1]) <= j < max(rank[a], rank[a + 1])
            ]
        for a, forward in crossings:
            i = b[2 * ((a + 1) % n) + 1]
            if forward:
                arrivals = [m + 2 * i + 1, m + 2 * i]
            else:
                arrivals = [3 * m + 2 * s[b[i]], 4 * m + 2 * b[i]]
            parts.append((a, [vi[z] for z in arrivals]))
        # An increasing-rank arc starts on the primary side. Close it
        # in the reverse direction along the potential route.
        if h < end or j + 1 == n:
            p = vi[3 * m + 2 * s[i_pos]]
        else:
            p = vi[m + 2 * b[i_pos]]
        parts.append((None, [p]))
        visits = []
        word = []
        for a, gg in parts:
            first = old + len(lam)
            for g in gg:
                z = len(lam)
                lam.append(z + 1)
                gaps.setdefault(g, []).append(z)
                word.extend(values[g])
            visits.append((a, first))
        lam[-1] = visits[0][1] - old
        assert reduced(word) in ([i_pos // 2 + 1], [-(i_pos // 2 + 1)])
        rows.append(visits)
    t2, v2 = direct(t, v, gaps, tuple(lam))
    assert not defect(t2, v2)
    return t, v, t2, v2, rows


def intervals(lo, hi):
    if hi - lo <= 1:
        return []
    mid = (lo + hi) // 2
    return intervals(lo, mid) + intervals(mid, hi) + [(lo, mid, hi)]


def check(path):
    n = len(path)
    rank = inverse(path)
    t0, v0, t, v, rows = expand(path)
    # Track numerical site names through the native product operation.
    names = list(range(len(t)))
    def merge(first):
        nonlocal t, v, names
        sites = [names[x] for x in first]
        t, v, rs = compress(t, v, sites)
        names = [rs.get(x) for x in names]

    for a in range(n):
        starts = [x for row in rows for tag, x in row if tag == a]
        if starts:
            merge(starts)

    # The original first occurrence persists as the product site.
    groups = [[(a, a + 1, x) for a, x in row if a is not None] for row in rows]
    for lo, mid, hi in intervals(0, n - 1):
        breaks = {0, n - 1}
        for a in range(lo, hi + 1):
            breaks.update([max(0, rank[a] - 1), rank[a], min(n - 1, rank[a] + 1)])
        ends = sorted(breaks)
        for left, right in zip(ends, ends[1:]):
            first = []
            for j in range(left, right):
                low, high = sorted(path[j : j + 2])
                if low > lo or high < hi:
                    continue
                factors = [item for item in groups[j] if lo <= item[0] < hi]
                assert len(factors) <= 2
                if len(factors) == 2:
                    A, B = factors
                    assert A[1] <= mid <= B[0]
                    first.append(A[2])
                    groups[j].remove(B)
            if first:
                merge(first)
        for j in range(n - 1):
            low, high = sorted(path[j : j + 2])
            if low <= lo and hi <= high:
                groups[j] = [
                    (lo, hi, x) if lo <= a < hi else (a, b, x)
                    for a, b, x in groups[j]
                ]
    keep = {names[i] for i in range(len(t0))}
    for p0, p in [(t0, t), (v0, v)]:
        assert restrict(p, keep) == {names[i]: names[x] for i, x in enumerate(p0)}
    assert not defect(t, v)
    return max(len(row) for row in groups)


def main():
    rng = Random(3561)
    for n in [3, 4, 6, 9, 13, 21]:
        for _ in range(8):
            m = list(range(1, n - 1))
            rng.shuffle(m)
            assert check([0] + m + [n - 1]) <= 2 * n.bit_length() + 1
    print("Verified native clock orders, basis words, all products and first returns.")


if __name__ == "__main__":
    main()
