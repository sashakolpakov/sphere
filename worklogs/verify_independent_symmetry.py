"""Check local image restrictions and the inverse-action array identity."""

from itertools import permutations, product
from math import comb, factorial

from verify_residue_complements import inv
from verify_simultaneous_forest import comp


def even(p):
    return sum(x > y for i, x in enumerate(p) for y in p[i + 1 :]) % 2 == 0


def check_images(k):
    perms = [p for p in permutations(range(k)) if even(p)]
    for i, u, v in product(range(k), repeat=3):
        if i == u == v:
            continue
        # Two active labels versus the condition of fixing i.
        if i not in (u, v):
            assert any(p[i] != i and p[u] == u and p[v] == v for p in perms)
        else:
            assert any(p[i] == i and (p[u] != u or p[v] != v) for p in perms)
    for v, w, j in product(range(k), repeat=3):
        if v == j:
            continue
        choices = [p for p in perms if p[v] == w]
        assert {p[j] for p in choices} == set(range(k)) - {w}
        for s in range(k):
            if s in (j, v):
                continue
            assert len({(p[j], p[s]) for p in choices}) == (k - 1) * (k - 2)


def array(k):
    # k sites x_i and k^2 sites z_{v,w}. On the array the two
    # actions move columns and rows, respectively.
    def z(v, w):
        return k + v * k + w

    n = k + k * k
    q = tuple(
        [z(i, i) for i in range(k)]
        + [v if v == w else z(w, v) for v, w in product(range(k), repeat=2)]
    )
    assert all(q[i] != i and q[q[i]] == i for i in range(n))
    seen = set()
    for p in permutations(range(k)):
        a = tuple(p) + tuple(z(v, p[w]) for v, w in product(range(k), repeat=2))
        b = tuple(range(k)) + tuple(z(p[v], w) for v, w in product(range(k), repeat=2))
        left = comp(a, comp(q, inv(a)))
        assert left == comp(inv(b), comp(q, b))
        seen.add(left)
    assert len(seen) == factorial(k)


if __name__ == "__main__":
    check_images(6)
    for k in range(2, 7):
        array(k)
    for k in range(15, 50):
        assert factorial(k - 2) > k * 4 ** (k - 1)
        assert comb(k - 1, 3) > comb(k, 2)
        assert (k - 1) * (k - 3) > comb(k, 2)
    print("Natural-copy restrictions and inverse arrays verified.")
