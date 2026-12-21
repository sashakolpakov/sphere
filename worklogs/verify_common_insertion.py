"""Check the F2 four-return insertion and the binary matrix test."""

from itertools import permutations
from random import Random

from verify_binary_four_return_rank import incidence, rank
from verify_transport_folds import (
    blocks,
    connected,
    rows,
)
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_two_block_return_endomorphism import eliminate


def insert(p, t):
    result = list(p) + [p[t]]
    result[t] = len(p)
    return tuple(result)


def delete(p):
    return tuple(i if i != len(p) - 1 else p[-1] for i in p[:-1])


def pair(f, g):
    return tuple(len(f) + i for i in f) + inv(g)


def system(p, y):
    return [p, y, mul(inv(p), y), mul(p, y)]


def check_binary(p, y):
    assert connected(p, y)
    m = len(p)
    a, b, r, q = system(p, y)
    nr, nc = len(rows(a)), len(rows(b))
    assert nr + nc + len(rows(r)) + len(rows(q)) == m + 3
    assert all(sum(len(w) % 2 for w in rows(z)) == 1 for z in (a, b))
    vectors = []
    for h in (r, q):
        for row in rows(h):
            v = 0
            for i in row:
                v ^= (1 << i) ^ (1 << y[i])
            vectors.append(v)
    full = rank(vectors) == m + 1 - nr - nc
    assert full == (rank(incidence(p, y)) == nr == nc)
    return full


def eliminate_edges(p, y, omit=()):
    # Give letters only to edges outside an incidence spanning tree.
    a, b = blocks(p), blocks(y)
    n = 1 + max(a)
    root = list(range(n + 1 + max(b)))
    x = {}
    for i in range(len(p)):
        u, v = root[a[i]], root[n + b[i]]
        if u == v:
            x[i] = 1 + len(x)
        else:
            root = [u if j == v else j for j in root]
    assert len(set(root)) == 1
    relators = []
    for j, h in enumerate(system(p, y)[2:]):
        for row in rows(h):
            if j and set(omit).intersection(row):
                continue
            relators.append(
                [s * x[z] for i in row for z, s in [(i, 1), (y[i], -1)] if z in x]
            )
    eliminate(relators, len(x))


def check(f, t, proof):
    a, b, c, d = f
    p, y = pair(a, b), pair(c, d)
    if not connected(p, y):
        return
    s = system(p, y)
    assert sum(len(rows(h)) for h in s) == sum(
        len(rows(mul(inv(f[i]), f[j]))) for i in range(4) for j in range(i)
    )
    m = len(p)
    pp, yy = insert(p, t), insert(y, t)
    assert delete(pp) == p and delete(yy) == y
    assert inv(pp)[m] == t == inv(yy)[m]
    r, q = system(pp, yy)[2:]
    assert r[t] == t and len(rows(s[2])) + 1 == len(rows(r))
    u = inv(y)[t]
    assert blocks(s[3])[u] != blocks(s[3])[t]
    assert blocks(q)[u] == blocks(q)[t] and len(rows(q)) + 1 == len(rows(s[3]))
    if proof:
        assert check_binary(pp, yy)
        assert rank(incidence(p, y)) == len(rows(p)) - 1
        eliminate_edges(p, y, (t, u))
        eliminate_edges(pp, yy)


def main():
    rng = Random(251)
    for d in (1, 2, 3, 7, 12, 25):
        one = tuple(range(d))
        full = one[1:] + one[:1]
        for f in set(permutations((one, one, full, full))):
            check(f, d // 2, True)
        for _ in range(5):
            check([tuple(rng.sample(range(d), d)) for _ in range(4)], 0, False)
    # Also test arbitrary odd profiles outside the insertion class.
    verdicts = set()
    for m in (3, 5, 7, 9):
        for _ in range(1000):
            p, y = (tuple(rng.sample(range(m), m)) for _ in range(2))
            if (
                connected(p, y)
                and all(sum(len(c) % 2 for c in rows(z)) == 1 for z in (p, y))
                and sum(len(rows(z)) for z in system(p, y)) == m + 3
            ):
                verdicts.add(check_binary(p, y))
    assert verdicts == {False, True}
    print("Four returns, two omitted words, marked inverse and binary test passed")


if __name__ == "__main__":
    main()
