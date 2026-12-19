"""Forward and reverse checks for the two interval insertions."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_modular_interval_words import free
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def slot(row, i, new):
    k = row.index(i) + 1
    return row[:k] + list(new) + row[k:]


def relative(p, q):
    n = len(p)
    return mul(inv(perm(n, tuple(p))), perm(n, tuple(q)))


def final_step(p, q, pred):
    n = len(p)
    # y=n-1 is the old name, x=n and u=n+1 are new.
    y, x, u = n - 1, n, n + 1
    i = p.index(y)
    bigp = p[:i] + [x, u] + p[i:]
    j = q.index(y)
    bigq = slot(q[:j] + [x] + q[j:], pred, [u])
    old = relative(p, q)
    new = relative(bigp, bigq)
    assert new[x] == u and new[u] < n
    assert tuple(new[u] if v == x else v for v in new[:n]) == old
    assert cycles(new) == cycles(old)
    return bigp, bigq


def blue(i):
    return i % 4 >= 2


def gaps(row):
    # Gap class after a mark, equality means a blue cut is possible.
    active = set()
    out = {}
    for i in row:
        if blue(i):
            active.symmetric_difference_update({i // 4})
        out[i] = frozenset(active)
    return {i: {j for j in row if out[j] == v} for i, v in out.items()}


def words(row):
    n = len(row)
    assert set(row) == set(range(n))
    for colour in (False, True):
        assert not free(
            [(i // 4 + 1) * (-1 if i % 2 else 1) for i in row if blue(i) == colour]
        )

    def read(i):
        j = row.index(i)
        seq = row[j:] + row[:j]
        return free(
            [
                (v // 4 + 1) * (-1 if v % 2 else 1)
                for v in seq[: seq.index(i + 1)]
                if not blue(v)
            ]
        )

    return [read(i) for i in range(2, n, 4)]


def insertions(p, q, rng):
    n = len(p)
    v = n
    y, x, u = n + 1, n + 2, n + 3
    ren = {v: n + 3, y: n + 1, x: n, u: n + 2}
    d, e = gaps(p), gaps(q)
    wp, wq = words(p), words(q)
    count = 0
    seen = set()
    for orbit in parts(relative(p, q)):
        for a in orbit:
            for b in orbit:
                left, right = slot(p, a, [v]), slot(q, b, [v])
                orbs = parts(relative(left, right))
                assert len(orbs) == n // 2 + 1
                for i in d[a] | {v}:
                    for j in next(o for o in orbs if i in o):
                        allowed = e[b] | {v}
                        choices = allowed | ({y} if j in allowed else set())
                        count += len(e[b]) + 1 + (j in allowed)
                        for pred in choices:
                            s, t = final_step(
                                slot(left, i, [y]), slot(right, j, [y]), pred
                            )
                            assert cycles(relative(s, t)) == n // 2 + 2
                            assert (
                                s[(s.index(x) + 1) % len(s)],
                                s[(s.index(x) + 2) % len(s)],
                            ) == (u, y)
                            assert t[(t.index(x) + 1) % len(t)] == y
                            assert [z for z in s if z < n] == p
                            assert [z for z in t if z < n] == q
                            newp, newq = (
                                [ren.get(z, z) for z in row] for row in (s, t)
                            )
                            lp, lq = words(newp), words(newq)
                            assert lp[:-1] == wp and lq[:-1] == wq
                            assert (
                                sum(abs(z) == n // 4 + 1 for z in lp[-1] + lq[-1]) == 1
                            )
                            seen.add((tuple(newp), tuple(newq)))
    assert len(seen) == count
    z, w = rng.choice(sorted(seen))
    return list(z), list(w)


def main():
    for n in range(1, 6):
        p = list(range(n))
        for q in permutations(range(n)):
            for i in p:
                final_step(p, list(q), i)
    rng = Random(19268)
    for _ in range(3):
        p, q = [0, 2, 1, 3], [0, 1, 2, 3]
        for _ in range(3):
            p, q = insertions(p, q, rng)
    print(
        "Cycle splices, exact slot count, inverse reading and single-letter eliminations"
    )


if __name__ == "__main__":
    main()
