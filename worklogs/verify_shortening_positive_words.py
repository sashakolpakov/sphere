"""Verify simultaneous substitutions and first returns in positive pairs."""

import itertools
from random import Random

from verify_matching_word_insertions import (
    comm,
    count,
    cycles,
    perm,
    positive_group,
)


def compress(t, v, I):
    m = len(t)
    J = [t[i] for i in I]
    II = set(I)
    JJ = set(J)
    assert all(v[i] == j for i, j in itertools.pairwise(I))
    assert all(v[i] == j for i, j in itertools.pairwise(J))
    assert not II & JJ
    rows = [[i for i in c if i not in JJ] for c in cycles(t)] + [
        [m, m + 1, m + 2],
        [m + 3, m + 4],
    ]
    rem = II | JJ
    cols = []
    for c in cycles(v):
        r = []
        for i in c:
            if i == I[0]:
                r.append(m)
            if i == J[0]:
                r.append(m + 1)
            if i not in rem:
                r.append(i)
        cols.append(r)
    cols += [[m + 2, m + 3], [m + 4] + list(I)]
    rs = {j: i for i, j in enumerate(sorted(set(range(m + 5)) - JJ))}
    translate = lambda a: perm([[rs[i] for i in c] for c in a])
    return translate(rows), translate(cols), rs


def defect(t, v):
    return len(t) + 2 - count(t) - count(v) - count(comm(t, v))


def restrict(p, selected):
    def step(i):
        j = p[i]
        while j not in selected:
            j = p[j]
        return j

    return {i: step(i) for i in selected}


def test_substitution(t, v, I):
    skip = set(I) | {t[i] for i in I}
    keep = set(range(len(t))) - skip
    a, b, rs = compress(t, v, I)
    assert len(a) == len(t) - len(I) + 5
    assert count(a) == count(t) + 2 and count(b) == count(v) + 2
    assert defect(a, b) == defect(t, v)
    for old, new in [(t, a), (v, b)]:
        assert {rs[i]: rs[j] for i, j in restrict(old, keep).items()} == restrict(
            new, {rs[i] for i in keep}
        )
    return a, b, rs


def test_general(rng):
    for m in range(2, 24):
        for rep in range(28):
            k = rng.randint(1, m // 2)
            a = rng.sample(range(m), m)
            I, J = a[:k], a[k : 2 * k]
            tail = a[2 * k :]
            v = perm([a] if rep % 2 else [I, J + tail])
            new = rng.sample(I + tail, m - k)
            t_map = dict(zip(I + J + tail, J + new))
            t = tuple(t_map[i] for i in range(m))
            x, y, _ = test_substitution(t, v, I)
            if rep < 3:
                assert (
                    positive_group(x, y).abelianisation()
                    == positive_group(t, v).abelianisation()
                )


def test_parallel(k, r):
    # Independent letter pins and k rows (A_1 ... A_r D_i).
    rows = [[i] for i in range(r)]
    cols = [[i] for i in range(r)]
    for h in range(k):
        base = r + h * (r + 1)
        rows.append(list(range(base, base + r + 1)))
        for i in range(r):
            cols[i].append(base + i)
        cols.append([base + r])
    t, v = perm(rows), perm(cols)
    assert not defect(t, v) and not positive_group(t, v).countGenerators()
    kept = list(range(r))
    lists = [c[1:] for c in cols[:r]]
    while len(lists) > 1:
        for i in reversed(range(0, len(lists) - 1, 2)):
            assert [t[j] for j in lists[i]] == lists[i + 1]
            t, v, rs = test_substitution(t, v, lists[i])
            lists.pop(i + 1)
            lists = [[rs[j] for j in cell] for cell in lists]
            kept = [rs[j] for j in kept]
    assert len(t) == r + 2 * k + 5 * (r - 1)
    assert all(t[i] == i for i in kept)
    assert restrict(v, set(kept)) == {i: i for i in kept}
    assert not positive_group(t, v).countGenerators()


def main():
    test_general(Random(185))
    for k in [1, 2, 9, 23]:
        for r in [2, 3, 8, 15]:
            test_parallel(k, r)
    print("Checked cycle changes, group evaluations and recovery over repeated rounds.")


if __name__ == "__main__":
    main()
