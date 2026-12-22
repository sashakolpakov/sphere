"""Check alternating omissions, singleton insertion and both short-cycle splits."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_free_cubic_trees import labels
from verify_one_extra_return import orbits
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_two_cut_doubling import check, exchange, first_return, size, swap


def direct(*parts):
    out = []
    for p in parts:
        shift = len(out)
        out.extend(i + shift for i in p)
    return tuple(out)


def balanced(a, b, pi):
    n = len(pi)
    assert size(a) + size(b) == n // 2 + 2
    for x, y in combinations((a, b, pi), 2):
        assert orbits(x, y) == 1
        assert size(x) + size(y) + size(mul(x, inv(y))) == n + 2


def pad(a, b, pi, i):
    n = len(a)
    h, l = n, n + 1
    aa = list(a) + [h, a[i]]
    aa[i] = l
    bb = list(b) + [l, b[i]]
    bb[i] = h
    pp = pi + (l, h)
    assert mul(aa, inv(bb)) == mul(a, inv(b)) + (l, h)
    assert first_return(aa, {l})[:n] == a
    assert first_return(bb, {h, l})[:n] == b
    assert mul(aa, pp)[pi[i]] == l and mul(aa, pp)[l] == h
    assert mul(bb, pp)[l] == l and mul(bb, pp)[pi[i]] == h
    return tuple(aa), tuple(bb), pp


def independent(columns):
    pivots = {}
    for x in columns:
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
        else:
            return False
    return True


def transversal(k, pi, rng):
    n = len(pi)
    lab = labels(k[: 2 * n])
    d = [(1 << lab[i]) ^ (1 << lab[n + i]) for i in range(n)]
    pairs = list(cycles(pi))
    rng.shuffle(pairs)
    columns = [d[i] ^ d[j] for i, j in pairs]
    assert independent(columns)
    selected = set()
    for t, (i, j) in enumerate(pairs):
        if rng.randrange(2):
            i, j = j, i
        columns[t] = d[i]
        if not independent(columns):
            i = j
            columns[t] = d[j]
        assert independent(columns)
        selected.add(i)
    return selected


def exceptional_split(k, x, j, omitted, a):
    m = len(k)
    n = m // 3
    p = first_return(k, omitted)
    k0 = exchange(k, p)
    b = k[a]
    c = k[b]
    d = inv(p)[c]
    row = (m + a, a, m + b, b, m + c, d)
    assert all(k0[i] == r for i, r in zip(row, row[1:] + row[:1]))
    kk = mul(swap(2 * m, a, m + c), k0)
    assert Counter(map(len, cycles(kk))) == {2: n + 1, 3: 2, 4: n - 2}
    assert sum((i < m) == (t < m) for i, t in enumerate(kk)) == 2
    xx = direct(x, x)
    vv = mul(xx, kk, inv(xx))
    ff = mul(kk, inv(vv))
    assert size(ff) == 2 * n
    assert orbits(kk, vv) == 1
    assert labels(ff)[m + j] == labels(ff)[m + x[j]]

    # Simulate all forced cancellations, including the formerly missing equality.
    lab = labels(kk)
    assert lab[m + a] == lab[m + c] and lab[m + b] == lab[b] == lab[a]
    assert all(lab[i] == lab[m + k[i]] for i in range(m) if i != b)
    assert all(lab[i] == lab[m + i] for i in omitted if i != a)
    while True:
        for triple in cycles(x):
            diff = [i for i in triple if lab[i] != lab[m + i]]
            if len(diff) == 1:
                (i,) = diff
                l, r = lab[i], lab[m + i]
                lab = {j: l if t == r else t for j, t in lab.items()}
                break
        else:
            break
    assert all(lab[i] == lab[m + i] == lab[m + k[i]] for i in range(m))
    assert len(set(lab.values())) == size(k)


def test(a, b, pi, s, rng, padded):
    balanced(a, b, pi)
    n = len(pi)
    q = n // 2
    x = tuple((i + n) % (3 * n) for i in range(3 * n))
    k = mul(swap(3 * n, s, n + s), direct(a, b, pi))
    chosen = transversal(k, pi, rng)
    assert s not in chosen and len(chosen) == q
    edges = chosen | {s}
    residual = set(range(n)) - edges
    rho = direct(a, inv(b))
    j = tuple((i + n) % (2 * n) if i % n in edges else i for i in range(2 * n))
    (boundary,) = cycles(mul(rho, j))
    order = [i for i in boundary if i % n in residual]
    colour = {i: pos % 2 for pos, i in enumerate(order)}
    for i in residual:
        assert colour[i] != colour[n + i]
    for i, value in colour.items():
        if k[i] in colour:
            assert colour[k[i]] != value

    stats = Counter()
    for bit in (0, 1):
        omitted = (
            {2 * n + i for i in chosen} | {s} | {i for i in colour if colour[i] == bit}
        )
        assert len(omitted) == n and len({i % n for i in omitted}) == n
        if k[s] in omitted or (padded and inv(k)[s] in omitted):
            continue
        # The pin, if inserted, separates all omissions.
        pinned = mul(swap(3 * n + 1, 3 * n, s), k + (3 * n,))
        assert all(pinned[i] not in omitted for i in omitted)
        bad = [i for i in omitted if k[i] in omitted]
        p = first_return(k, omitted)
        if bad:
            assert bad == [inv(k)[s]] and not padded
            exceptional_split(k, x, s, omitted, bad[0])
            stats["exceptional"] += 1
        else:
            check(x, k, s, omitted, s, rng)
            kk = mul(swap(6 * n, s, 3 * n + k[s]), exchange(k, p))
            assert Counter(map(len, cycles(kk))) == {1: 1, 2: n, 3: 1, 4: n - 1}
            stats["padded" if padded else "ordinary"] += 1
    assert stats
    return stats


def sample(q, rng):
    # Noncrossing pairs, one endpoint per pair a private letter of A or B.
    rows = []
    for t in range(q):
        i = rng.randrange(2 * t + 1)
        rows = [tuple(j + 2 if j >= i else j for j in row) for row in rows]
        rows.append((i, i + 1))
    singleton = [set(), set()]
    for row in rows:
        rng.choice(singleton).add(rng.choice(row))
    a, b = (
        from_cycles(
            [tuple(i for i in range(2 * q) if i not in part)] + [(i,) for i in part]
        )
        for part in singleton
    )
    return a, b, from_cycles(rows)


def main():
    rng = Random(3291)
    stats = Counter()
    for q in (1, 2, 3, 4, 5, 8, 15, 26, 41):
        for _ in range(4):
            a, b, pi = sample(q, rng)
            for s in {0, 2 * q - 1, rng.randrange(2 * q)}:
                stats.update(test(a, b, pi, s, rng, False))
                stats.update(test(*pad(a, b, pi, s), 2 * q, rng, True))
    for name in ("ordinary", "exceptional", "padded"):
        assert stats[name]
        print("checked short-cycle split", name, stats[name])


if __name__ == "__main__":
    main()
