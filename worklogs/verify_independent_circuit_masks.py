"""Test rank increments for arbitrary masks and fixed circuit sets."""

from random import Random

from verify_schreier_fibre_forests import bank


def interlace(word):
    rows = {}
    for i, v in enumerate(word):
        if v < 0:
            continue
        j = word.index(-v)
        rows[v] = {
            abs(a)
            for a in word[min(i, j) + 1 : max(i, j)]
            if not min(i, j) < word.index(-a) < max(i, j)
        }
    return rows


def principal(rows):
    # Symmetric binary elimination in pairs
    a = {x: set(v) for x, v in rows.items()}
    chosen = set()
    while any(a.values()):
        i = min(x for x in a if a[x])
        j = min(a[i])
        chosen.update((i, j))
        u, v = a.pop(i), a.pop(j)
        for k, ns in a.items():
            if k in u:
                ns ^= v
            if k in v:
                ns ^= u
            assert not {i, j, k} & ns
    return chosen


def turn(word, old, new):
    basis = principal(interlace([u for u in word if abs(u) in old]))
    w = [u for u in word if abs(u) in new | basis]
    if not w:
        return 0
    sites = []
    i = 0
    seen = set()
    while i not in seen:
        seen.add(i)
        if abs(w[i]) in basis:
            i = w.index(-w[i])
        else:
            sites.append(w[i])
        i = (i + 1) % len(w)
    assert len(seen) == len(w)
    return len(principal(interlace(sites)))


def test_masks(word, groups):
    old = set()
    before = 0
    r = len(principal(interlace(word)))
    for k, new in enumerate(groups):
        after = len(principal(interlace([u for u in word if abs(u) in old | new])))
        assert turn(word, old, new) <= after - before
        old.update(new)
        before = after
        assert r - before <= 2 * (len(groups) - k - 1)
    assert before == r
    assert turn(word, old, set(map(abs, word)) - old) == 0


def check(m, x, y):
    a = [-i % m for i in range(m)]
    b = [(1 - i) % m for i in range(m)]
    p, rows = bank(b, x, 0)
    q, extra = bank(a, y, m // 2)
    word = [u for i in range(m) for u in (p[-i], q[-i]) if u]
    sets = [set(map(abs, row)) for row in rows + extra]
    mat = interlace(word)
    r = len(principal(mat))
    adj = {
        i: {j for j, d in enumerate(sets) if sum(len(mat[v] & d) for v in c) % 2}
        for i, c in enumerate(sets)
    }
    kept = principal(adj)
    if len(kept) != r:
        return False
    groups = sorted([sets[i] for i in kept], key=len)
    test_masks(word, groups)
    return True


def vary(rng, b, j):
    p = list(range(len(b)))
    slots = rng.sample(p, 2 * j)
    for x, y in zip(slots[::2], slots[1::2]):
        p[x] = y
        p[y] = x
    return [p[b[v]] for v in p]


if __name__ == "__main__":
    rng = Random(1357)
    tested = 0
    for m in (5, 9, 19, 39):
        a = [-i % m for i in range(m)]
        b = [(1 - i) % m for i in range(m)]
        for _ in range(60):
            j = rng.randrange(m // 4 + 1)
            tested += check(m, vary(rng, b, j), vary(rng, a, j))
            w = rng.sample([i for i in range(-m, m + 1) if i], 2 * m)
            half = set(rng.sample(range(1, m + 1), m // 2))
            ext = set(range(1, m + 1)) - half
            r0 = len(principal(interlace([u for u in w if abs(u) in half])))
            assert turn(w, half, ext) <= len(principal(interlace(w))) - r0
    print(f"Checked {tested} full-rank circuit masks and 240 arbitrary switches.")
