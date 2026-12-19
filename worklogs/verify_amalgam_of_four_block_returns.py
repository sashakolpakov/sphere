"""Check the separated binary ranks and both noncrossing prefix equations."""

from itertools import product
from random import Random

from verify_doubled_triangle_mother import count, inv, mul, orbits
from verify_four_block_matching_tree import matchings, random_matching, rank


def filled_homology(perms, words):
    """First-return binary rank on a possibly disconnected action of a free group."""
    n = len(perms[0])
    inverses = [inv(g) for g in perms]
    basis = {}
    for word in words:
        todo = set(range(n))
        while todo:
            start = site = min(todo)
            row = 0
            while True:
                todo.remove(site)
                for letter in word:
                    k = abs(letter) - 1
                    target = (perms if letter > 0 else inverses)[k][site]
                    row ^= 1 << (k * n + (site if letter > 0 else target))
                    site = target
                if site == start:
                    break
            while row:
                pivot = row.bit_length()
                if pivot not in basis:
                    basis[pivot] = row
                    break
                row ^= basis[pivot]
    return (len(perms) - 1) * n + count(*perms) - len(basis)


def check(r, w, p):
    n = len(r)
    if rank(p, r, w) != 2 * n + 1:
        return False
    s = mul(p, w)
    t = mul(inv(s), r, s)
    c = mul(r, t)
    beta = mul(r, s, r)
    gamma = mul(inv(beta), p)
    assert gamma == mul(c, w)
    assert count(s) + count(w) == count(beta) + count(gamma) == n + 1
    assert count(s, beta) + count(w, gamma) == 1 + count(c)

    d_components = list(orbits(r, s))
    l_components = list(orbits(r, t, w))
    assert count(r, t) == len(d_components) + len(l_components) - 1
    assert filled_homology((r, s), [(1,), (2,), (1, -2, 1, 2)]) == 0
    assert (
        filled_homology((r, t, w), [(1,), (2,), (3,), (1, 2), (1, 3), (2, 3, 1)]) == 0
    )
    # The first fusions of the three-matching graph also give plane rotation maps.
    for u, v in [(mul(r, t), w), (t, mul(w, r))]:
        assert count(u) + count(v) + count(mul(u, v)) == n + 2 * count(u, v)
    if len(l_components) == 1:
        assert count(r, t) <= 2
    return True


def main():
    rng = Random(19412)
    total = good = 0
    for n in range(1, 7):
        p = tuple((i + 1) % n for i in range(n))
        for r, w in product(matchings(list(range(n)), n), repeat=2):
            total += 1
            good += check(r, w, p)
    for n in range(7, 30):
        p = tuple((i + 1) % n for i in range(n))
        for _ in range(30):
            r = random_matching(n, rng)
            w = random_matching(n, rng)
            good += check(r, w, p)
            total += 1
    print(
        f"Checked {total} tables; all {good} binary passes satisfy the separated tests."
    )


if __name__ == "__main__":
    main()
